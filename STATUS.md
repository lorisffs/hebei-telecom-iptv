# 源状态（云端复检）

- 复检日期：2026-12-08（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、305 条源；云端验活 270 条（其中 1920 宽及以上 169 条）、半验活 14 条、云端被拦（家里试）3 条、云端确认失效 18 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 5 | 5 | 1 | 0 | 1 |
| CCTV2 | 6 | 2 | 2 | 0 | 0 |
| CCTV3 | 5 | 5 | 1 | 0 | 1 |
| CCTV4 | 3 | 3 | 1 | 0 | 1 |
| CCTV5 | 5 | 5 | 0 | 0 | 1 |
| CCTV6 | 3 | 3 | 0 | 0 | 1 |
| CCTV7 | 4 | 4 | 0 | 0 | 1 |
| CCTV8 | 3 | 3 | 1 | 0 | 0 |
| CCTV9 | 5 | 5 | 1 | 0 | 2 |
| CCTV10 | 3 | 3 | 1 | 0 | 0 |
| CCTV11 | 6 | 6 | 1 | 0 | 0 |
| CCTV12 | 5 | 5 | 0 | 0 | 1 |
| CCTV13 | 3 | 3 | 1 | 0 | 0 |
| CCTV14 | 6 | 2 | 1 | 0 | 1 |
| CCTV15 | 6 | 6 | 0 | 0 | 2 |
| CCTV16 | 1 | 0 | 0 | 1 | 1 |
| CCTV17 | 3 | 3 | 0 | 0 | 1 |
| CCTV5+ | 6 | 6 | 0 | 0 | 1 |
| CCTV4K | 3 | 3 | 0 | 1 | 0 |
| 湖南卫视 | 5 | 5 | 0 | 0 | 0 |
| 浙江卫视 | 8 | 7 | 0 | 0 | 0 |
| 江苏卫视 | 6 | 5 | 0 | 0 | 0 |
| 东方卫视 | 6 | 6 | 1 | 0 | 0 |
| 北京卫视 | 3 | 1 | 0 | 0 | 1 |
| 广东卫视 | 6 | 3 | 1 | 0 | 0 |
| 山东卫视 | 4 | 4 | 0 | 0 | 1 |
| 安徽卫视 | 8 | 2 | 0 | 0 | 0 |
| 四川卫视 | 8 | 2 | 0 | 0 | 0 |
| 河南卫视 | 7 | 4 | 1 | 0 | 0 |
| 湖北卫视 | 8 | 1 | 0 | 0 | 0 |
| 江西卫视 | 4 | 4 | 0 | 0 | 0 |
| 辽宁卫视 | 6 | 6 | 0 | 0 | 0 |
| 黑龙江卫视 | 7 | 0 | 0 | 0 | 0 |
| 吉林卫视 | 5 | 2 | 0 | 0 | 1 |
| 河北卫视 | 8 | 2 | 0 | 0 | 0 |
| 山西卫视 | 4 | 1 | 0 | 0 | 0 |
| 陕西卫视 | 4 | 2 | 0 | 0 | 0 |
| 甘肃卫视 | 6 | 4 | 0 | 0 | 0 |
| 青海卫视 | 6 | 1 | 0 | 0 | 0 |
| 宁夏卫视 | 6 | 3 | 0 | 0 | 0 |
| 新疆卫视 | 5 | 2 | 0 | 0 | 0 |
| 云南卫视 | 8 | 1 | 0 | 0 | 0 |
| 贵州卫视 | 8 | 2 | 0 | 0 | 0 |
| 广西卫视 | 5 | 3 | 0 | 0 | 0 |
| 海南卫视 | 3 | 3 | 0 | 1 | 0 |
| 重庆卫视 | 4 | 4 | 0 | 0 | 0 |
| 天津卫视 | 6 | 5 | 0 | 0 | 0 |
| 深圳卫视 | 5 | 4 | 0 | 0 | 0 |
| 东南卫视 | 8 | 2 | 0 | 0 | 0 |
| 西藏卫视 | 5 | 3 | 0 | 0 | 0 |
| 内蒙古卫视 | 7 | 3 | 0 | 0 | 0 |

## 云端确认失效（待人工确认后移除）

- CCTV1：<urlopen error timed out>
- CCTV3：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV5：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- CCTV6：<urlopen error timed out>
- CCTV7：<urlopen error timed out>
- CCTV9：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- CCTV9：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- CCTV12：<urlopen error timed out>
- CCTV14：<urlopen error timed out>
- CCTV15：<urlopen error timed out>
- CCTV15：timed out
- CCTV16：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV5+：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- 北京卫视：timed out
- 山东卫视：timed out
- 吉林卫视：timed out
