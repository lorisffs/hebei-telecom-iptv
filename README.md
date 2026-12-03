# 河北电信 IPTV 直播源（没开 IPTV 也能用）

为河北电信宽带整理的可播直播源：CCTV 1–17、5+、4K 与 32 个卫视，共 50 个频道。家里没开通 IPTV 业务也能用主清单；以后开通了 IPTV，仓库里也备好了组播清单。

## 先看这里：你是哪种情况

| 情况 | 用什么 |
| --- | --- |
| 没开 IPTV，只想直接看（多数人） | `hebei-telecom.m3u` 主清单，订阅或导入播放器即可 |
| 想最稳、画质最好，家里有 N1/软路由/小主机 | 在家里部署央视频官方源服务，见 `yangshipin/`，分片直连官方 CDN |
| 已开通电信 IPTV，想用组播源 | `multicast/` 里的组播清单 + udpxy 转单播，见 `multicast/README.md` |

重要区别：河北电信的组播（239.254.200.x / 201.x）和 IPTV 内网单播（rtsp://192.168.34.150/…）都必须先有 IPTV 业务、走 IPTV 内网才能播。没开 IPTV 时抓到这些地址也播不了，所以本仓库主清单只用公网单播源，组播清单单列为开通 IPTV 后的备用。

## 订阅地址

电视盒子/播放器（TVBox、我的电视、Kodi、VLC 等）直接订阅：

```text
https://raw.githubusercontent.com/lorisffs/hebei-telecom-iptv/main/hebei-telecom.m3u
```

家里测试小文件（8 个台、约 5 分钟测完）：

```text
https://raw.githubusercontent.com/lorisffs/hebei-telecom-iptv/main/home-test.m3u
```

节目单已在清单头关联（`x-tvg-url`），支持 EPG 的播放器会自动加载。仓库更新后播放器刷新订阅即可拿到新版。家里想走局域网托管（断外网也能拿到清单）见 `docs/n1-lan-subscription.md`。

## 源的标记是什么意思

- `★1 / ★2 …`：云端验活源。播放列表和视频分片都真实返回才给 ★。★ 多为海外中继源，云端活着不保证家里晚高峰不卡。
- `★n·1080p / ·720p / ·576p`：★ 后面的数字是该源的分辨率（优先取视频分片实测值，无实测时取播放列表声明值）。每台的 ★ 源已按分辨率从高到低排，1080p（1920×1080）在最前。标 `待确认台标` 的请在家里确认播的确实是该频道。
- `◐半验活·家里试`：播放列表能返回、分片云端没验通，家里顺手试。
- `百视/备·云端被拦家里试`：云端境外出口被拦或断开，云端判不了家里能否播，保留为后备。家里能播的会在下一版排到 ★ 前面。

每台的顺序就是推荐尝试顺序：先 ★，不行依次往后换。家里实测回报后会按家里结果重排。

## 家里怎么测（5 分钟）

1. 晚高峰导入 `home-test.m3u`，从头测到尾：CCTV1、CCTV5、湖南卫视、浙江卫视、河北卫视、CCTV13、海南卫视、CCTV4K。
2. 每台等 10 秒，出画面后再看半分钟卡不卡；不行就换同台下一条源。
3. 直播先直连（不进 Passwall 等代理），卡的话再对比走代理。
4. 回报格式：`台名 + 哪条源 + 现象`，例如「河北卫视 ★1 出画面但晚高峰卡，★2 流畅」。只回报不行的也可以；CCTV5+ 新源请顺手确认台标。

## 文件一览

- `hebei-telecom.m3u`：主清单，50 台 405 条源（2026-12-03 扩源版，每台最多 8 条，1080p 验活源排最前）。
- `home-test.m3u`：8 台家里测试小文件（32 条，每台前几条为 1080p 验活源）。
- `STATUS.md`：云端复检结果与每台验活数。
- `sources.json`：机器可读的源状态（与 STATUS 同步）。
- `tools/check.py`：复检脚本（仅标准库），验活标准为播放列表 + 分片双返回。
- `docs/n1-lan-subscription.md`：N1 局域网托管订阅（可选）。
- `yangshipin/`：央视频官方源自建服务部署说明（63 频道，含 CCTV4K/8K 与 EPG）。
- `multicast/`：河北电信组播清单（369 台）与 udpxy 模板，开通 IPTV 后使用。

## 更新方式

- GitHub Actions 每日云端复检并更新 `STATUS.md` 与 `sources.json`；云端被拦的后备源不会被自动删除。
- 家里实测结果优先于云端结果：家里能播的排最前，家里确认死的会移除。
- 源会自然失效，订阅地址不变，播放器刷新即可拿到新版。

## 来源与说明

- 主清单源池来自公开单播源整理与云端预筛；2026-12-03 扩源抓取自多个公开聚合池（best-fan/iptv-sources、Guovin iptv-api、CCSH/IPTV、dickens0904/crab-tv-live、WangMCweijia/m3u-auto、gchust/iptv-daily、stonearro/iptv-playlist、doulinwan/aptv-live、hujingguang/ChinaIPTV、cupid940322/iptv-playlist），逐条云端验活并实测分辨率后并入，感谢各原作者。
- 组播清单来自 akumajac/hebei-iptv（2025-10-04 更新，河北电信 0313 区域实测整理），感谢原作者。
- 央视频服务来自 leeMK/yangshipin-iptv（GPL-3.0），本仓库只提供部署说明，不打包其代码。
- 本仓库仅整理公开直播地址供个人学习与家庭观看，不提供、不存储任何节目内容；直播版权归各电视台与权利方所有。如有侵权，请联系删除对应地址。
