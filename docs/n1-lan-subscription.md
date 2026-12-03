# N1 局域网托管订阅（可选）

本仓库为公开仓库，电视可直接订阅 GitHub 链接（见根目录 README）。局域网托管是可选的家里方案：把仓库同步到 N1，再用局域网 HTTP 提供清单，电视订阅局域网地址；好处是清单获取不依赖外网、更新由 N1 自动拉取。若以后把仓库改为私有，也必须用这种方式订阅。

## 准备

- N1（iStoreOS）能访问 GitHub，且已装 git（iStoreOS 软件包里可装）或 Docker。
- 公开仓库同步不需要凭据，HTTPS 克隆即可。若以后改为私有，再二选一：SSH 部署密钥（公钥加到仓库 Settings → Deploy keys，只读）或只给本仓库 Contents 只读的 Fine-grained 令牌；凭据只留在 N1，不要发到聊天或写进公开文件。

## 同步仓库到 N1

```bash
git clone https://github.com/lorisffs/hebei-telecom-iptv.git /opt/hebei-telecom-iptv
```

定时更新（crontab 每小时拉一次）：

```cron
7 * * * * cd /opt/hebei-telecom-iptv && git pull --ff-only >/dev/null 2>&1
```

## 提供局域网清单

任选一种，端口示例 8088：

```bash
# 方式一：Python 静态服务（简单，适合长期挂着）
cd /opt/hebei-telecom-iptv && python3 -m http.server 8088 --bind 0.0.0.0
```

或用 iStoreOS 的文件共享/网页服务把仓库目录挂出来；或用 xupnpd 把清单做成 DLNA，局域网设备自动发现。

## 电视订阅地址

```text
http://<N1的局域网IP>:8088/hebei-telecom.m3u
http://<N1的局域网IP>:8088/home-test.m3u
```

在 TVBox/我的电视/Kodi/VLC 的直播源里填主清单地址；家里测试时临时换成 home-test 地址，测完换回主清单。

## 安全提醒

- 局域网 HTTP 只在家里用，不要把 8088 端口映射到公网。
- 若以后改为私有并使用部署密钥/令牌，只给本仓库只读权限；怀疑泄露时在 GitHub 立刻删除对应密钥/令牌并更换。
