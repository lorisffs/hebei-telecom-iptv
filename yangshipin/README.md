# 央视频官方源（家里自建，最稳的一路）

把央视频官方匿名开放的 63 个公开频道（CCTV 全系含 4K/8K、CGTN 多语种、30 余个省级卫视等）转换成标准 IPTV 订阅，带节目单（EPG）。服务只负责取票和生成清单，视频分片由播放器直连央视官方 CDN，所以在河北电信家里通常比海外中继源更稳、更快。

上游项目：leeMK/yangshipin-iptv（GPL-3.0，纯 Node.js、零第三方依赖，常驻内存约 31 MiB）。本目录只提供部署说明，不打包上游代码。

## 2026-12-03 云端实测记录

- 服务自检（上游测试 12 项）全部通过，播放列表可正常生成（63 频道）。
- 云端境外出口调用央视频取票接口超时，10 个抽测频道（CCTV1、CCTV5、CCTV5+、CCTV13、CCTV16 4K、CCTV4K、浙江、湖南、海南、河北卫视）均返回 503「请求超时」。这是境外出口受限，不代表家里不可用；请在家里部署后实测。

## 在 N1（iStoreOS）上部署

### 方式一：Docker（推荐）

N1 已装 Docker 时，在本目录执行：

```bash
docker compose up -d
```

然后播放器订阅（把 IP 换成 N1 的局域网地址）：

```text
http://<N1的IP>:1910/playlist.m3u8
```

节目单会由清单头自动带出；需要手填时用 `http://<N1的IP>:1910/epg.xml`。健康检查：`http://<N1的IP>:1910/healthz`。

### 方式二：直接跑 Node（需 Node ≥ 20）

```bash
git clone https://github.com/leeMK/yangshipin-iptv.git
cd yangshipin-iptv
node src/server.js
```

长期运行可用 iStoreOS 的进程守护或 systemd/pm2 托管；端口默认 1910，可用环境变量 `YSP_PORT` 修改。

## 注意事项

- 播放器需要能直连互联网（分片走官方 CDN）；直播流量建议直连，不必进 Passwall。
- 个别体育/版权节目在官方平台会停播或限制，这是官方版权策略，服务会按节目单冷却，属正常现象。
- 服务默认只接受央视官方 HTTPS 域名，容器以非 root 运行；不要把 1910 端口直接映射到公网，家里内网用即可。
- 部署后建议先测 CCTV1、CCTV5、CCTV4K、湖南卫视、河北卫视，确认出画面与流畅度，再把订阅设为播放器主源；公网单播主清单可保留作后备。
