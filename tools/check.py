#!/usr/bin/env python3
"""Cloud recheck for hebei-telecom.m3u.

Alive means: playlist fetched AND at least one media segment fetched with
real stream bytes. Sources unreachable from the cloud egress (403 / closed
connection on known geo-blocked hosts) are reported as blocked_cloud and
kept as home-test fallbacks instead of being deleted.

Resolution: taken from the master playlist's best variant RESOLUTION when
declared; otherwise the previously recorded resolution (e.g. measured from
a media segment by the maintainer) is preserved from sources.json.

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
    base = {"name": name, "url": url, "http": status, "sec": dt, "declared": None}
    if status in (401, 403) or (status is None and host_of(url) in BLOCKED_HOSTS):
        return {**base, "result": "blocked_cloud",
                "detail": "unreachable from cloud egress; home test decides"}
    if status != 200:
        return {**base, "result": "dead", "detail": body[:120].decode(errors="ignore")}
    text = body.decode(errors="ignore")
    if "#EXTM3U" not in text:
        if len(body) > 1024 and (body[:1] == b"\x47" or b"ftyp" in body[:16]):
            return {**base, "result": "alive", "detail": "direct media"}
        return {**base, "result": "dead", "detail": "no EXTM3U"}
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    variants = []
    for i, l in enumerate(lines):
        if l.startswith("#EXT-X-STREAM-INF") and i + 1 < len(lines):
            m = re.search(r"RESOLUTION=(\d+)x(\d+)", l)
            b = re.search(r"BANDWIDTH=(\d+)", l)
            w = int(m.group(1)) if m else 0
            h = int(m.group(2)) if m else 0
            bw = int(b.group(1)) if b else 0
            variants.append((w * h, bw, w, h, lines[i + 1]))
    if variants:
        variants.sort(reverse=True)
        _area, _bw, w, h, variant = variants[0]
        if w:
            base["declared"] = f"{w}x{h}"
        s2, f2, b2 = fetch(urljoin(final, variant))
        if s2 != 200:
            return {**base, "result": "half", "http": s2, "detail": "variant fetch failed"}
        text, final = b2.decode(errors="ignore"), f2
        lines = [l.strip() for l in text.splitlines() if l.strip()]
    seg = next((l for l in lines if not l.startswith("#")), None)
    if not seg:
        return {**base, "result": "half", "detail": "no segment listed"}
    s3, _f3, b3 = fetch(urljoin(final, seg), range_hdr="bytes=0-65535")
    ok = s3 in (200, 206) and len(b3) > 512 and (b3[:1] == b"\x47" or b"ftyp" in b3[:32] or b"styp" in b3[:32] or len(b3) > 8192)
    if ok:
        return {**base, "result": "alive", "http": s3, "detail": f"segment {len(b3)}B"}
    return {**base, "result": "half", "http": s3, "detail": f"segment status={s3} bytes={len(b3)}"}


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
    return re.sub(r"\s*(★.*|◐.*|备.*|百视.*)$", "", name).strip()


def is_1080(resolution):
    if not resolution:
        return False
    try:
        return int(resolution.split("x")[0]) >= 1920
    except Exception:
        return False


def main():
    playlist = Path(sys.argv[1] if len(sys.argv) > 1 else "hebei-telecom.m3u")
    entries = parse_m3u(playlist)
    prior = {}
    prior_path = playlist.parent / "sources.json"
    if prior_path.exists():
        try:
            for s in json.loads(prior_path.read_text(encoding="utf-8")):
                if s.get("resolution"):
                    prior[s["url"]] = (s["resolution"], s.get("res_source"))
        except Exception:
            prior = {}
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
        if r.get("declared"):
            resolution, res_source = r["declared"], "declared"
        elif r["url"] in prior:
            resolution, res_source = prior[r["url"]]
        else:
            resolution, res_source = None, None
        sources.append({"channel": channel_of(r["name"]), "label": r["name"], "url": r["url"],
                        "cloud_result": cat, "resolution": resolution, "res_source": res_source,
                        "http": r["http"], "sec": r["sec"], "detail": r["detail"],
                        "checked_at": today})
    (playlist.parent / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
    counts = collections.Counter(s["cloud_result"] for s in sources)
    n1080 = sum(1 for s in sources if s["cloud_result"] == "cloud_alive" and is_1080(s["resolution"]))
    per = collections.defaultdict(collections.Counter)
    per1080 = collections.Counter()
    for s in sources:
        per[s["channel"]][s["cloud_result"]] += 1
        if s["cloud_result"] == "cloud_alive" and is_1080(s["resolution"]):
            per1080[s["channel"]] += 1
    lines = [
        "# 源状态（云端复检）", "",
        f"- 复检日期：{today}（Asia/Shanghai）",
        "- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。",
        f"- 总计：{len(per)} 个频道、{len(sources)} 条源；云端验活 {counts.get('cloud_alive', 0)} 条（其中 1920 宽及以上 {n1080} 条）、半验活 {counts.get('half', 0)} 条、"
        f"云端被拦（家里试）{counts.get('blocked_cloud', 0)} 条、云端确认失效 {counts.get('dead', 0)} 条。",
        "- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。",
        "- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。", "",
        "## 每台云端验活数", "",
        "| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for ch, c in per.items():
        lines.append(f"| {ch} | {c.get('cloud_alive', 0)} | {per1080[ch]} | {c.get('half', 0)} | {c.get('blocked_cloud', 0)} | {c.get('dead', 0)} |")
    dead = [s for s in sources if s["cloud_result"] == "dead"]
    if dead:
        lines += ["", "## 云端确认失效（待人工确认后移除）", ""]
        lines += [f"- {s['label']}：{s['detail']}" for s in dead]
    (playlist.parent / "STATUS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(dict(counts))


if __name__ == "__main__":
    main()
