# 河北电信组播源（开通 IPTV 后使用）

本目录是河北电信 IPTV 组播频道表，共 369 台，来自 akumajac/hebei-iptv（2025-10-04 更新，0313 区域实测整理，感谢原作者）。

## 没开 IPTV 能用吗？不能

组播地址（239.254.200.x / 201.x）和 IPTV 内网单播（rtsp://192.168.34.150/…）只在电信 IPTV 内网里有效。没有开通 IPTV 业务、没有走 IPTV VLAN 时，抓到地址也播不了。没开 IPTV 请用仓库根目录的主清单 `hebei-telecom.m3u`。

## 文件

- `hebei-telecom-multicast.txt`：原始组播表（频道名,igmp://地址），TVBox/影视仓风格可直接用。
- `hebei-telecom-rtp.m3u`：rtp:// 形式清单，支持组播直连的播放器用。
- `hebei-telecom-udpxy.m3u`：udpxy 转单播模板。把里面的 `192.168.1.1` 换成你家里 udpxy 的地址（路由器/N1 的局域网 IP），端口默认 4022。

## 开通 IPTV 后的大致步骤

1. 光猫侧划分 IPTV VLAN（河北电信常见 VLAN 43，以自家光猫配置为准），上网与 IPTV 分开。
2. 路由器新建 IPTV 接口，DHCP 发送 Vendor Class `HEITV`（option60），主机名按机顶盒 STBID 填写，开启 IGMP 代理/侦听。
3. 路由器或 N1 安装 udpxy，源接口指向 IPTV 接口，绑定局域网，端口 4022；防火墙放行 UDP 转发。
4. 播放器订阅改好地址的 `hebei-telecom-udpxy.m3u` 即可全屋观看。

细节随光猫/路由器型号不同而不同，请对照 akumajac/hebei-iptv 与 fgfyo/hebei-iptv 的教程操作；涉及光猫管理员密码与抓包时请自行保管账号信息，不要把密码发到公开仓库或聊天里。

## 与本地旧表的关系

本表 369 台覆盖了此前本地整理的 231 台组播表中的 225 台，并新增 144 台；旧表独有的 6 台未并入（可能已调整或下线），开通 IPTV 后以实际能播为准。
