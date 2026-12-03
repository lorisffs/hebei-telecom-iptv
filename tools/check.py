#!/usr/bin/env python3
"""Cloud recheck for hebei-telecom.m3u.

Alive means: playlist fetched AND at least one media segment fetched with
real stream bytes. Sources unreachable from the cloud egress (403 / closed
connection on known geo-blocked hosts) are reported as blocked_cloud and
kept as home-test fallbacks instead of being deleted.

Usage: python3 tools/check.py [playlist] 
Writes STATUS.md and sources.json next to the playlist.
Stdlib only.
"""
import collections
import datetime
import json
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) VLC/3.0", "Accept": "*/*"}
BLOCKED_HOSTS = {"live.v1.mk", "tv.cnbeijing.xyz"}


def fetch(url, timeout=12, max_bytes=262144, range_hdr=None):
    req = urllib.request.Request(url, headers=dict(UA))
    if range_hdr:
        req.add_header("Range", range_hdr)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.geturl(), r.read(max_bytes)
    except urllib.error.HTTPError as e:
        try:
            body = e.read(4096)
        except Exception:
            body = b""
        return e.code, url, body
    except Exception as e:  # timeout, reset, DNS, ...
        return None, url, str(e).encode()


def host_of(url):
    m = re.search(r"://([^/:]+)", url)
    return m.group(1) if m else ""


def check_one(entry):
    name, url = entry
    t0 = time.time()
    status, final, body = fetch(url)
    if status is None:
        status, final, body = fetch(url, timeout=15)
    dt = round(time.time() - t0, 2)
    if status in (401, 403) or (status is None and host_of(url) in BLOCKED_HOSTS):
        return {"name": name, "url": url, "result": "blocked_cloud", "http": status, "sec": dt,
                "detail": "unreachable from cloud egress; home test decides"}
    if status != 200:
        return {"name": name, "url": url, "result": "dead", "http": status, "sec": dt,
                "detail": body[:120].decode(errors="ignore")}
    text = body.decode(errors="ignore")
    if "#EXTM3U" not in text:
        if len(body) > 1024 and (body[:1] == b"\x47" or b"ftyp" in body[:16]):
            return {"name": name, "url": url, "result": "alive", "http": status, "sec": dt, "detail": "direct media"}
        return {"name": name, "url": url, "result": "dead", "http": status, "sec": dt, "detail": "no EXTM3U"}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    variant = None
    for i, l in enumerate(lines):
        if l.startswith("#EXT-X-STREAM-INF") and i + 1 < len(lines):
            variant = lines[i + 1]
            break
    if variant:
        s2, f2, b2 = fetch(urljoin(final, variant))
        if s2 != 200:
            return {"name": name, "url": url, "result": "half", "http": s2, "sec": dt, "detail": "variant fetch failed"}
        text, final = b2.decode(errors="ignore"), f2
        lines = [l.strip() for l in text.splitlines() if l.strip()]
    seg = next((l for l in lines if not l.startswith("#")), None)
    if not seg:
        return {"name": name, "url": url, "result": "half", "http": status, "sec": dt, "detail": "no segment listed"}
    s3, _f3, b3 = fetch(urljoin(final, seg), range_hdr="bytes=0-65535")
    ok = s3 in (200, 206) and len(b3) > 512 and (b3[:1] == b"\x47" or b"ftyp" in b3[:32] or b"styp" in b3[:32] or len(b3) > 8192)
    if ok:
        return {"name": name, "url": url, "result": "alive", "http": s3, "sec": dt, "detail": f"segment {len(b3)}B"}
    return {"name": name, "url": url, "result": "half", "http": s3, "sec": dt, "detail": f"segment status={s3} bytes={len(b3)}"}


def parse_m3u(path):
    entries, name = [], None
    for ln in Path(path).read_text(encoding="utf-8", errors="ignore").splitlines():
        ln = ln.strip()
        if ln.startswith("#EXTINF"):
            name = ln.rsplit(",", 1)[-1].strip()
        elif ln.startswith("http") and name:
            entries.append((name, ln))
            name = None
    return entries


def channel_of(name):
    return re.sub(r"\s*(★\d.*|百视.*|备.*|◐.*)$", "", name).strip()


def main():
    playlist = Path(sys.argv[1] if len(sys.argv) > 1 else "hebei-telecom.m3u")
    entries = parse_m3u(playlist)
    results = []
    with ThreadPoolExecutor(max_workers=16) as ex:
        futs = {ex.submit(check_one, e): e for e in entries}
        for f in as_completed(futs):
            results.append(f.result())
    order = {e[1] + e[0]: i for i, e in enumerate(entries)}
    results.sort(key=lambda r: order.get(r["url"] + r["name"], 9999))
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%Y-%m-%d")
    sources = []
    for r in results:
        cat = {"alive": "cloud_alive", "half": "half", "blocked_cloud": "blocked_cloud", "dead": "dead"}[r["result"]]
        sources.append({"channel": channel_of(r["name"]), "label": r["name"], "url": r["url"],
                        "cloud_result": cat, "http": r["http"], "sec": r["sec"], "detail": r["detail"],
                        "checked_at": today})
    (playlist.parent / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
    counts = collections.Counter(s["cloud_result"] for s in sources)
    per = collections.defaultdict(collections.Counter)
    for s in sources:
        per[s["channel"]][s["cloud_result"]] += 1
    lines = [
        "# 源状态（云端复检）", "",
        f"- 复检日期：{today}（Asia/Shanghai）",
        "- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。",
        f"- 总计：{len(per)} 个频道、{len(sources)} 条源；云端验活 {counts.get('cloud_alive', 0)} 条、半验活 {counts.get('half', 0)} 条、"
        f"云端被拦（家里试）{counts.get('blocked_cloud', 0)} 条、云端确认失效 {counts.get('dead', 0)} 条。",
        "- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。", "",
        "## 每台云端验活数", "",
        "| 频道 | 云端验活 | 半验活 | 云端被拦（家里试） | 云端确认失效 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for ch, c in per.items():
        lines.append(f"| {ch} | {c.get('cloud_alive', 0)} | {c.get('half', 0)} | {c.get('blocked_cloud', 0)} | {c.get('dead', 0)} |")
    dead = [s for s in sources if s["cloud_result"] == "dead"]
    if dead:
        lines += ["", "## 云端确认失效（待人工确认后移除）", ""]
        lines += [f"- {s['label']}：{s['detail']}" for s in dead]
    (playlist.parent / "STATUS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(dict(counts))


if __name__ == "__main__":
    main()
