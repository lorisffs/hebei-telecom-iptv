# 源状态（云端复检）

- 复检日期：2026-12-31（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、305 条源；云端验活 177 条（其中 1920 宽及以上 93 条）、半验活 5 条、云端被拦（家里试）3 条、云端确认失效 120 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 6 | 6 | 0 | 0 | 1 |
| CCTV2 | 5 | 2 | 0 | 0 | 3 |
| CCTV3 | 4 | 4 | 0 | 0 | 3 |
| CCTV4 | 2 | 2 | 1 | 0 | 2 |
| CCTV5 | 1 | 1 | 0 | 0 | 5 |
| CCTV6 | 1 | 1 | 0 | 0 | 3 |
| CCTV7 | 1 | 1 | 0 | 0 | 4 |
| CCTV8 | 2 | 2 | 0 | 0 | 2 |
| CCTV9 | 4 | 4 | 0 | 0 | 4 |
| CCTV10 | 1 | 1 | 0 | 0 | 3 |
| CCTV11 | 3 | 3 | 0 | 0 | 4 |
| CCTV12 | 3 | 3 | 0 | 0 | 3 |
| CCTV13 | 1 | 1 | 0 | 0 | 3 |
| CCTV14 | 4 | 1 | 0 | 0 | 4 |
| CCTV15 | 3 | 3 | 0 | 0 | 5 |
| CCTV16 | 1 | 0 | 0 | 1 | 1 |
| CCTV17 | 0 | 0 | 0 | 0 | 4 |
| CCTV5+ | 5 | 5 | 0 | 0 | 2 |
| CCTV4K | 3 | 3 | 0 | 1 | 0 |
| 湖南卫视 | 4 | 4 | 0 | 0 | 1 |
| 浙江卫视 | 6 | 5 | 1 | 0 | 1 |
| 江苏卫视 | 4 | 3 | 1 | 0 | 1 |
| 东方卫视 | 3 | 3 | 1 | 0 | 3 |
| 北京卫视 | 4 | 2 | 0 | 0 | 0 |
| 广东卫视 | 5 | 2 | 0 | 0 | 2 |
| 山东卫视 | 4 | 4 | 0 | 0 | 1 |
| 安徽卫视 | 7 | 1 | 0 | 0 | 1 |
| 四川卫视 | 4 | 1 | 0 | 0 | 4 |
| 河南卫视 | 5 | 2 | 1 | 0 | 2 |
| 湖北卫视 | 5 | 0 | 0 | 0 | 3 |
| 江西卫视 | 2 | 2 | 0 | 0 | 2 |
| 辽宁卫视 | 2 | 2 | 0 | 0 | 4 |
| 黑龙江卫视 | 5 | 0 | 0 | 0 | 2 |
| 吉林卫视 | 4 | 0 | 0 | 0 | 2 |
| 河北卫视 | 8 | 2 | 0 | 0 | 0 |
| 山西卫视 | 3 | 1 | 0 | 0 | 1 |
| 陕西卫视 | 1 | 1 | 0 | 0 | 3 |
| 甘肃卫视 | 5 | 3 | 0 | 0 | 1 |
| 青海卫视 | 5 | 0 | 0 | 0 | 1 |
| 宁夏卫视 | 3 | 1 | 0 | 0 | 3 |
| 新疆卫视 | 2 | 0 | 0 | 0 | 3 |
| 云南卫视 | 5 | 0 | 0 | 0 | 3 |
| 贵州卫视 | 6 | 0 | 0 | 0 | 2 |
| 广西卫视 | 4 | 2 | 0 | 0 | 1 |
| 海南卫视 | 2 | 2 | 0 | 1 | 1 |
| 重庆卫视 | 1 | 1 | 0 | 0 | 3 |
| 天津卫视 | 3 | 2 | 0 | 0 | 3 |
| 深圳卫视 | 4 | 3 | 0 | 0 | 1 |
| 东南卫视 | 6 | 0 | 0 | 0 | 2 |
| 西藏卫视 | 1 | 0 | 0 | 0 | 4 |
| 内蒙古卫视 | 4 | 1 | 0 | 0 | 3 |

## 云端确认失效（待人工确认后移除）

- CCTV1：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV3：<urlopen error timed out>
- CCTV3：<urlopen error timed out>
- CCTV3：<urlopen error [Errno 111] Connection refused>
- CCTV4：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV5：<urlopen error timed out>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV5：<urlopen error timed out>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV6：<urlopen error timed out>
- CCTV6：<urlopen error [Errno 111] Connection refused>
- CCTV6：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error timed out>
- CCTV8：<urlopen error timed out>
- CCTV8：<urlopen error timed out>
- CCTV9：<urlopen error timed out>
- CCTV9：<urlopen error timed out>
- CCTV9：<urlopen error timed out>
- CCTV9：<urlopen error [Errno 111] Connection refused>
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error [Errno 111] Connection refused>
- CCTV10：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV11：<urlopen error [Errno 111] Connection refused>
- CCTV11：<urlopen error [Errno 111] Connection refused>
- CCTV11：<urlopen error timed out>
- CCTV12：<urlopen error timed out>
- CCTV12：<urlopen error [Errno 111] Connection refused>
- CCTV12：<urlopen error [Errno 111] Connection refused>
- CCTV13：<urlopen error timed out>
- CCTV13：<urlopen error [Errno 111] Connection refused>
- CCTV13：<urlopen error [Errno 111] Connection refused>
- CCTV14：<urlopen error timed out>
- CCTV14：<urlopen error [Errno 111] Connection refused>
- CCTV14：<urlopen error timed out>
- CCTV14：<urlopen error timed out>
- CCTV15：<urlopen error timed out>
- CCTV15：<urlopen error timed out>
- CCTV15：<urlopen error [Errno 111] Connection refused>
- CCTV15：<urlopen error [Errno 111] Connection refused>
- CCTV15：<urlopen error timed out>
- CCTV16：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error [Errno 111] Connection refused>
- CCTV17：<urlopen error timed out>
- CCTV5+：<urlopen error timed out>
- CCTV5+：<urlopen error timed out>
- 湖南卫视：<urlopen error timed out>
- 浙江卫视：<urlopen error timed out>
- 江苏卫视：<urlopen error timed out>
- 东方卫视：<urlopen error timed out>
- 东方卫视：<urlopen error timed out>
- 东方卫视：<urlopen error timed out>
- 广东卫视：<urlopen error timed out>
- 广东卫视：<urlopen error timed out>
- 山东卫视：<urlopen error timed out>
- 安徽卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 河南卫视：<urlopen error timed out>
- 河南卫视：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- 湖北卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 江西卫视：<urlopen error timed out>
- 江西卫视：<urlopen error [Errno 111] Connection refused>
- 辽宁卫视：<urlopen error timed out>
- 辽宁卫视：<urlopen error timed out>
- 辽宁卫视：<urlopen error timed out>
- 辽宁卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error [Errno 111] Connection refused>
- 吉林卫视：<urlopen error timed out>
- 吉林卫视：<urlopen error timed out>
- 山西卫视：<urlopen error timed out>
- 陕西卫视：<urlopen error [Errno 111] Connection refused>
- 陕西卫视：<urlopen error timed out>
- 陕西卫视：<urlopen error timed out>
- 甘肃卫视：<urlopen error timed out>
- 青海卫视：<urlopen error timed out>
- 宁夏卫视：<urlopen error [Errno 111] Connection refused>
- 宁夏卫视：<urlopen error [Errno 111] Connection refused>
- 宁夏卫视：<urlopen error timed out>
- 新疆卫视：<urlopen error [Errno 111] Connection refused>
- 新疆卫视：<urlopen error [Errno 111] Connection refused>
- 新疆卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 贵州卫视：<urlopen error timed out>
- 贵州卫视：<urlopen error timed out>
- 广西卫视：<urlopen error timed out>
- 海南卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error [Errno 111] Connection refused>
- 重庆卫视：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- 天津卫视：<urlopen error timed out>
- 天津卫视：<urlopen error timed out>
- 天津卫视：<urlopen error [Errno 111] Connection refused>
- 深圳卫视：<urlopen error timed out>
- 东南卫视：<urlopen error timed out>
- 东南卫视：<urlopen error [Errno 111] Connection refused>
- 西藏卫视：<urlopen error [Errno 111] Connection refused>
- 西藏卫视：<urlopen error timed out>
- 西藏卫视：<urlopen error [Errno 111] Connection refused>
- 西藏卫视：<urlopen error timed out>
- 内蒙古卫视：<urlopen error [Errno 111] Connection refused>
- 内蒙古卫视：<urlopen error [Errno 111] Connection refused>
- 内蒙古卫视：<urlopen error timed out>
