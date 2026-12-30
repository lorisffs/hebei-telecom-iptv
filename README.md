# 河北电信 IPTV 直播源（没开 IPTV 也能用）

为河北电信宽带整理的可播直播源：CCTV 1–17、5+、4K 与 32 个卫视，共 51 个频道。家里没开通 IPTV 业务也能用主清单；以后开通了 IPTV，仓库里也备好了组播清单。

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

节目单已在清单头关联（`x-tvg-url` 与 `url-tvg`），支持 EPG 的播放器会自动加载。仓库更新后播放器刷新订阅即可拿到新版。家里想走局域网托管（断外网也能拿到清单）见 `docs/n1-lan-subscription.md`。

## 节目单（EPG）

- 主节目单：`https://live.fanmingming.cn/e.xml`（镜像：`https://epg.zsdc.eu.org/t.xml`，内容相同，主源家里打不开时换镜像）
- 备节目单：`https://epg.112114.xyz/pp.xml`（与主源同 id 命名空间；主源里黑龙江卫视、青海卫视只有占位信息，这两个台用备源节目单补齐。备源缺 CCTV1，不能单独当主源用）
- 清单里每个频道的 `tvg-id`、`tvg-name` 与显示名都和节目单的频道 id 一致（如 `CCTV1`、`湖南卫视`），同一频道的多条源共用同一个显示名，播放器会把它们合并成一个频道的多条线路，节目单按频道自动匹配。

### 索映播放器（0.19）节目单设置

1. 先把索映更新到 0.19：设置 → 关于 → 检查更新，或到官网 suoying.ceaule.com 下载覆盖安装（播放源和收藏会保留）。正式版需要 Android 9 以上；Android 7.0–8.1 的盒子用官网兼容版。
2. 刷新直播源订阅后，打开电视端的节目单时间表，应能看到各频道节目；还可以按节目名搜索、从节目单播放回看源。
3. 个别频道节目单空白时，用 0.19 的「手动匹配 XMLTV 节目单」给该频道选节目单：优先选主节目单地址，黑龙江卫视、青海卫视选备节目单地址；时间对不上时在同一处校正时间偏差。
4. 若更新后仍无节目单，把设置页截图发给维护者对照菜单。

## 源的顺序与标记（v6）

- v5（2026-12-07）起每条源都抽帧验过台标：标错频道的已归位或删除，验过台标的排前面，台标没验成的排每台最后。详见 `V5_REPORT_20261207.md`。
- v6（2026-12-07 晚）全量复查更正：家里实测发现 v5 的 CCTV1 第 6 条实际是 CCTV12，复查 323 条后移正 3 条、删错标/测试画面 8 条、删已死 8 条。详见 `V6_REPORT_20261207.md`。

- v4 起显示名不再带 ★ 后缀：同一频道多条源共用干净显示名（如 `CCTV1`），方便播放器合并线路并匹配节目单。每台的条目顺序就是推荐尝试顺序（第 1 条先试，不行换下一条）。
- 排序策略：国内 IP / 国内域名云端验活源在前（1080p 优先），其次其他域名源、半验活与云端被拦的家里试源，境外 IP 中继源排最后（每台最多保留 2 条，CCTV4K 例外）。依据：家里反馈很多源不能看，境外中继在河北电信晚高峰最容易卡或被拦。
- 分辨率、验活状态、来源池等信息不在显示名里，见 `STATUS.md` 与 `sources.json`（`line` 字段与清单内顺序一致）。
- 云端验活只证明源从境外出口活着，不保证家里晚高峰不卡；家里实测结果优先，回报后会按家里结果重排。CCTV5+ 的源请在家里顺手确认台标。

## 家里怎么测（5 分钟）

1. 晚高峰导入 `home-test.m3u`，从头测到尾：CCTV1、CCTV5、湖南卫视、浙江卫视、河北卫视、CCTV13、海南卫视、CCTV4K。
2. 每台等 10 秒，出画面后再看半分钟卡不卡；不行就换同台下一条源。
3. 直播先直连（不进 Passwall 等代理），卡的话再对比走代理。
4. 回报格式：`台名 + 第几条线路 + 现象`，例如「河北卫视 第1条 出画面但晚高峰卡，第2条流畅」。只回报不行的也可以；CCTV5+ 请顺手确认台标。

## 文件一览

- `hebei-telecom.m3u`：主清单，51 台 305 条源（2026-12-07 v6 全量复查更正版，每台最多 8 条，验台标源排最前，显示名无后缀）。
- `home-test.m3u`：8 台家里测试小文件（CCTV1、CCTV5、CCTV6、CCTV4K、湖南、浙江、河北、海南，顺序与主清单一致）。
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

## 支持维护 / Support

这个清单每天自动复检、删死源、核台标，订阅地址保持不变。如果它帮你省了找源的时间，欢迎打赏一点 BTC 支持继续维护，金额随意，不打赏也完全不影响使用。

This playlist is rechecked daily (dead sources removed, channel logos verified) and the subscription URL stays the same. If it saves you time, a small BTC tip helps keep it maintained. Tipping is optional and never affects use.

BTC（Bitcoin 网络 / Bitcoin network only）：

```text
3An4gbKcNvvr8rNNd3ouxy8SDED3yv3kfN
```

![BTC tip QR](btc-tip-qr.svg)

请只往这个地址转 Bitcoin 网络的 BTC，不要转 ETH、USDT 等其他网络的币，转错无法找回。
Please send BTC on the Bitcoin network only. Do not send ETH, USDT, or coins from other networks; wrong-network transfers cannot be recovered.

## 来源与说明

- 主清单源池来自公开单播源整理与云端预筛；2026-12-03 扩源抓取自多个公开聚合池（best-fan/iptv-sources、Guovin iptv-api、CCSH/IPTV、dickens0904/crab-tv-live、WangMCweijia/m3u-auto、gchust/iptv-daily、stonearro/iptv-playlist、doulinwan/aptv-live、hujingguang/ChinaIPTV、cupid940322/iptv-playlist），逐条云端验活并实测分辨率后并入，感谢各原作者。
- 组播清单来自 akumajac/hebei-iptv（2025-10-04 更新，河北电信 0313 区域实测整理），感谢原作者。
- 央视频服务来自 leeMK/yangshipin-iptv（GPL-3.0），本仓库只提供部署说明，不打包其代码。
- 本仓库仅整理公开直播地址供个人学习与家庭观看，不提供、不存储任何节目内容；直播版权归各电视台与权利方所有。如有侵权，请联系删除对应地址。
