# 源状态（云端复检）

- 复检日期：2026-12-23（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、305 条源；云端验活 218 条（其中 1920 宽及以上 137 条）、半验活 12 条、云端被拦（家里试）3 条、云端确认失效 72 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 5 | 5 | 1 | 0 | 1 |
| CCTV2 | 6 | 3 | 0 | 0 | 2 |
| CCTV3 | 5 | 5 | 1 | 0 | 1 |
| CCTV4 | 5 | 5 | 0 | 0 | 0 |
| CCTV5 | 2 | 2 | 0 | 0 | 4 |
| CCTV6 | 2 | 2 | 0 | 0 | 2 |
| CCTV7 | 2 | 2 | 0 | 0 | 3 |
| CCTV8 | 2 | 2 | 0 | 0 | 2 |
| CCTV9 | 5 | 5 | 0 | 0 | 3 |
| CCTV10 | 3 | 3 | 0 | 0 | 1 |
| CCTV11 | 5 | 5 | 0 | 0 | 2 |
| CCTV12 | 4 | 4 | 0 | 0 | 2 |
| CCTV13 | 2 | 2 | 0 | 0 | 2 |
| CCTV14 | 5 | 2 | 0 | 0 | 3 |
| CCTV15 | 6 | 6 | 0 | 0 | 2 |
| CCTV16 | 1 | 0 | 1 | 1 | 0 |
| CCTV17 | 3 | 3 | 0 | 0 | 1 |
| CCTV5+ | 5 | 5 | 0 | 0 | 2 |
| CCTV4K | 3 | 3 | 0 | 1 | 0 |
| 湖南卫视 | 5 | 5 | 0 | 0 | 0 |
| 浙江卫视 | 7 | 6 | 0 | 0 | 1 |
| 江苏卫视 | 5 | 4 | 1 | 0 | 0 |
| 东方卫视 | 6 | 6 | 1 | 0 | 0 |
| 北京卫视 | 4 | 2 | 0 | 0 | 0 |
| 广东卫视 | 7 | 4 | 0 | 0 | 0 |
| 山东卫视 | 5 | 5 | 0 | 0 | 0 |
| 安徽卫视 | 5 | 2 | 0 | 0 | 3 |
| 四川卫视 | 6 | 2 | 0 | 0 | 2 |
| 河南卫视 | 8 | 5 | 0 | 0 | 0 |
| 湖北卫视 | 5 | 0 | 0 | 0 | 3 |
| 江西卫视 | 1 | 1 | 1 | 0 | 2 |
| 辽宁卫视 | 4 | 4 | 0 | 0 | 2 |
| 黑龙江卫视 | 5 | 0 | 1 | 0 | 1 |
| 吉林卫视 | 4 | 1 | 1 | 0 | 1 |
| 河北卫视 | 6 | 2 | 2 | 0 | 0 |
| 山西卫视 | 4 | 1 | 0 | 0 | 0 |
| 陕西卫视 | 3 | 1 | 0 | 0 | 1 |
| 甘肃卫视 | 6 | 4 | 0 | 0 | 0 |
| 青海卫视 | 5 | 1 | 1 | 0 | 0 |
| 宁夏卫视 | 4 | 1 | 0 | 0 | 2 |
| 新疆卫视 | 3 | 0 | 0 | 0 | 2 |
| 云南卫视 | 7 | 0 | 0 | 0 | 1 |
| 贵州卫视 | 4 | 1 | 0 | 0 | 4 |
| 广西卫视 | 3 | 1 | 0 | 0 | 2 |
| 海南卫视 | 3 | 3 | 0 | 1 | 0 |
| 重庆卫视 | 2 | 2 | 1 | 0 | 1 |
| 天津卫视 | 4 | 3 | 0 | 0 | 2 |
| 深圳卫视 | 4 | 3 | 0 | 0 | 1 |
| 东南卫视 | 6 | 1 | 0 | 0 | 2 |
| 西藏卫视 | 2 | 1 | 0 | 0 | 3 |
| 内蒙古卫视 | 4 | 1 | 0 | 0 | 3 |

## 云端确认失效（待人工确认后移除）

- CCTV1：timed out
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV3：<urlopen error timed out>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV5：<urlopen error timed out>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV5：<urlopen error [Errno 111] Connection refused>
- CCTV6：<urlopen error [Errno 111] Connection refused>
- CCTV6：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV7：<urlopen error timed out>
- CCTV8：<urlopen error timed out>
- CCTV8：timed out
- CCTV9：<urlopen error [Errno 111] Connection refused>
- CCTV9：<urlopen error timed out>
- CCTV9：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV11：<urlopen error [Errno 111] Connection refused>
- CCTV11：<urlopen error [Errno 111] Connection refused>
- CCTV12：<urlopen error [Errno 111] Connection refused>
- CCTV12：<urlopen error [Errno 111] Connection refused>
- CCTV13：<urlopen error [Errno 111] Connection refused>
- CCTV13：<urlopen error [Errno 111] Connection refused>
- CCTV14：<urlopen error [Errno 111] Connection refused>
- CCTV14：timed out
- CCTV14：timed out
- CCTV15：<urlopen error [Errno 111] Connection refused>
- CCTV15：<urlopen error [Errno 111] Connection refused>
- CCTV17：<urlopen error [Errno 111] Connection refused>
- CCTV5+：<urlopen error timed out>
- CCTV5+：timed out
- 浙江卫视：<urlopen error timed out>
- 安徽卫视：timed out
- 安徽卫视：timed out
- 安徽卫视：timed out
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 江西卫视：<urlopen error timed out>
- 江西卫视：<urlopen error timed out>
- 辽宁卫视：<urlopen error timed out>
- 辽宁卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error timed out>
- 吉林卫视：<urlopen error timed out>
- 陕西卫视：<urlopen error [Errno 111] Connection refused>
- 宁夏卫视：<urlopen error [Errno 111] Connection refused>
- 宁夏卫视：<urlopen error [Errno 111] Connection refused>
- 新疆卫视：<urlopen error [Errno 111] Connection refused>
- 新疆卫视：<urlopen error [Errno 111] Connection refused>
- 云南卫视：<urlopen error timed out>
- 贵州卫视：<urlopen error timed out>
- 贵州卫视：timed out
- 贵州卫视：timed out
- 贵州卫视：timed out
- 广西卫视：<urlopen error [Errno 111] Connection refused>
- 广西卫视：<urlopen error [Errno 111] Connection refused>
- 重庆卫视：<urlopen error timed out>
- 天津卫视：<urlopen error timed out>
- 天津卫视：<urlopen error timed out>
- 深圳卫视：<urlopen error [Errno 111] Connection refused>
- 东南卫视：<urlopen error timed out>
- 东南卫视：timed out
- 西藏卫视：<urlopen error [Errno 111] Connection refused>
- 西藏卫视：<urlopen error [Errno 111] Connection refused>
- 西藏卫视：timed out
- 内蒙古卫视：<urlopen error [Errno 111] Connection refused>
- 内蒙古卫视：<urlopen error [Errno 111] Connection refused>
- 内蒙古卫视：<urlopen error timed out>
