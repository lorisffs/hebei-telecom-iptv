# 源状态（云端复检）

- 复检日期：2026-12-07（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、405 条源；云端验活 284 条（其中 1920 宽及以上 224 条）、半验活 9 条、云端被拦（家里试）4 条、云端确认失效 108 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 5 | 5 | 0 | 0 | 3 |
| CCTV2 | 4 | 4 | 0 | 0 | 4 |
| CCTV3 | 7 | 7 | 0 | 0 | 1 |
| CCTV4 | 5 | 5 | 0 | 0 | 3 |
| CCTV5 | 6 | 6 | 0 | 0 | 2 |
| CCTV6 | 6 | 6 | 0 | 0 | 2 |
| CCTV7 | 6 | 6 | 0 | 0 | 2 |
| CCTV8 | 6 | 6 | 0 | 0 | 2 |
| CCTV9 | 7 | 7 | 0 | 0 | 1 |
| CCTV10 | 4 | 4 | 0 | 0 | 4 |
| CCTV11 | 3 | 3 | 2 | 0 | 3 |
| CCTV12 | 6 | 6 | 0 | 0 | 2 |
| CCTV13 | 6 | 6 | 0 | 0 | 2 |
| CCTV14 | 6 | 6 | 0 | 0 | 2 |
| CCTV15 | 7 | 7 | 0 | 0 | 1 |
| CCTV16 | 7 | 7 | 0 | 1 | 0 |
| CCTV17 | 5 | 5 | 0 | 0 | 3 |
| CCTV5+ | 6 | 6 | 1 | 0 | 1 |
| CCTV4K | 3 | 3 | 1 | 1 | 0 |
| 湖南卫视 | 7 | 6 | 0 | 0 | 1 |
| 浙江卫视 | 5 | 4 | 1 | 0 | 2 |
| 江苏卫视 | 6 | 4 | 0 | 0 | 2 |
| 东方卫视 | 6 | 6 | 0 | 0 | 2 |
| 北京卫视 | 5 | 2 | 0 | 0 | 3 |
| 广东卫视 | 6 | 3 | 0 | 0 | 2 |
| 山东卫视 | 5 | 5 | 0 | 0 | 3 |
| 安徽卫视 | 5 | 3 | 0 | 0 | 3 |
| 四川卫视 | 2 | 2 | 0 | 0 | 6 |
| 河南卫视 | 7 | 3 | 0 | 0 | 1 |
| 湖北卫视 | 6 | 3 | 0 | 0 | 2 |
| 江西卫视 | 5 | 5 | 0 | 0 | 3 |
| 辽宁卫视 | 6 | 5 | 0 | 0 | 2 |
| 黑龙江卫视 | 5 | 5 | 0 | 0 | 3 |
| 吉林卫视 | 7 | 3 | 0 | 0 | 1 |
| 河北卫视 | 4 | 4 | 0 | 0 | 4 |
| 山西卫视 | 5 | 1 | 0 | 0 | 3 |
| 陕西卫视 | 4 | 2 | 0 | 0 | 4 |
| 甘肃卫视 | 7 | 5 | 0 | 0 | 1 |
| 青海卫视 | 7 | 2 | 0 | 0 | 1 |
| 宁夏卫视 | 7 | 4 | 0 | 0 | 1 |
| 新疆卫视 | 6 | 3 | 1 | 0 | 1 |
| 云南卫视 | 4 | 2 | 0 | 0 | 4 |
| 贵州卫视 | 6 | 2 | 0 | 0 | 2 |
| 广西卫视 | 7 | 5 | 0 | 0 | 1 |
| 海南卫视 | 4 | 4 | 2 | 1 | 1 |
| 重庆卫视 | 4 | 4 | 0 | 0 | 4 |
| 天津卫视 | 5 | 4 | 1 | 0 | 2 |
| 深圳卫视 | 7 | 6 | 0 | 0 | 1 |
| 东南卫视 | 5 | 4 | 0 | 1 | 2 |
| 西藏卫视 | 7 | 5 | 0 | 0 | 1 |
| 内蒙古卫视 | 7 | 3 | 0 | 0 | 1 |

## 云端确认失效（待人工确认后移除）

- CCTV1：<urlopen error timed out>
- CCTV1：<urlopen error timed out>
- CCTV1：no EXTM3U
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：no EXTM3U
- CCTV3：no EXTM3U
- CCTV4：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV4：no EXTM3U
- CCTV5：<urlopen error timed out>
- CCTV5：no EXTM3U
- CCTV6：<urlopen error timed out>
- CCTV6：no EXTM3U
- CCTV7：<urlopen error timed out>
- CCTV7：no EXTM3U
- CCTV8：<urlopen error timed out>
- CCTV8：no EXTM3U
- CCTV9：no EXTM3U
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV10：no EXTM3U
- CCTV11：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV11：no EXTM3U
- CCTV12：<urlopen error timed out>
- CCTV12：no EXTM3U
- CCTV13：<urlopen error timed out>
- CCTV13：no EXTM3U
- CCTV14：<html>
<head><title>404 Not Found</title></head>
<body bgcolor="white">
<center><h1>404 Not Found</h1></center>
<hr>
- CCTV14：no EXTM3U
- CCTV15：no EXTM3U
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV5+：no EXTM3U
- 湖南卫视：no EXTM3U
- 浙江卫视：<urlopen error timed out>
- 浙江卫视：no EXTM3U
- 江苏卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 江苏卫视：no EXTM3U
- 东方卫视：<urlopen error timed out>
- 东方卫视：no EXTM3U
- 北京卫视：<urlopen error timed out>
- 北京卫视：timed out
- 北京卫视：no EXTM3U
- 广东卫视：<urlopen error timed out>
- 广东卫视：no EXTM3U
- 山东卫视：<urlopen error timed out>
- 山东卫视：<urlopen error timed out>
- 山东卫视：no EXTM3U
- 安徽卫视：<urlopen error timed out>
- 安徽卫视：<urlopen error timed out>
- 安徽卫视：no EXTM3U
- 四川卫视：<urlopen error [Errno 111] Connection refused>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：no EXTM3U
- 河南卫视：no EXTM3U
- 湖北卫视：<urlopen error timed out>
- 湖北卫视：no EXTM3U
- 江西卫视：<urlopen error timed out>
- 江西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 江西卫视：no EXTM3U
- 辽宁卫视：<urlopen error timed out>
- 辽宁卫视：no EXTM3U
- 黑龙江卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error timed out>
- 黑龙江卫视：no EXTM3U
- 吉林卫视：no EXTM3U
- 河北卫视：<urlopen error timed out>
- 河北卫视：<urlopen error timed out>
- 河北卫视：<urlopen error timed out>
- 河北卫视：no EXTM3U
- 山西卫视：<urlopen error timed out>
- 山西卫视：timed out
- 山西卫视：no EXTM3U
- 陕西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 陕西卫视：<urlopen error timed out>
- 陕西卫视：<urlopen error timed out>
- 陕西卫视：no EXTM3U
- 甘肃卫视：no EXTM3U
- 青海卫视：no EXTM3U
- 宁夏卫视：no EXTM3U
- 新疆卫视：no EXTM3U
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：no EXTM3U
- 贵州卫视：<urlopen error timed out>
- 贵州卫视：no EXTM3U
- 广西卫视：no EXTM3U
- 海南卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：no EXTM3U
- 天津卫视：<urlopen error [Errno 111] Connection refused>
- 天津卫视：no EXTM3U
- 深圳卫视：no EXTM3U
- 东南卫视：<urlopen error timed out>
- 东南卫视：<urlopen error timed out>
- 西藏卫视：no EXTM3U
- 内蒙古卫视：no EXTM3U
