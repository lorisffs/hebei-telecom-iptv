# 源状态（云端复检）

- 复检日期：2026-12-12（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、305 条源；云端验活 262 条（其中 1920 宽及以上 166 条）、半验活 16 条、云端被拦（家里试）3 条、云端确认失效 24 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 7 | 7 | 0 | 0 | 0 |
| CCTV2 | 7 | 3 | 0 | 0 | 1 |
| CCTV3 | 6 | 6 | 0 | 0 | 1 |
| CCTV4 | 3 | 3 | 2 | 0 | 0 |
| CCTV5 | 5 | 5 | 0 | 0 | 1 |
| CCTV6 | 4 | 4 | 0 | 0 | 0 |
| CCTV7 | 4 | 4 | 0 | 0 | 1 |
| CCTV8 | 4 | 4 | 0 | 0 | 0 |
| CCTV9 | 6 | 6 | 0 | 0 | 2 |
| CCTV10 | 3 | 3 | 0 | 0 | 1 |
| CCTV11 | 6 | 6 | 1 | 0 | 0 |
| CCTV12 | 5 | 5 | 1 | 0 | 0 |
| CCTV13 | 4 | 4 | 0 | 0 | 0 |
| CCTV14 | 8 | 3 | 0 | 0 | 0 |
| CCTV15 | 6 | 6 | 1 | 0 | 1 |
| CCTV16 | 2 | 1 | 0 | 1 | 0 |
| CCTV17 | 4 | 4 | 0 | 0 | 0 |
| CCTV5+ | 6 | 6 | 0 | 0 | 1 |
| CCTV4K | 3 | 3 | 0 | 1 | 0 |
| 湖南卫视 | 5 | 5 | 0 | 0 | 0 |
| 浙江卫视 | 8 | 7 | 0 | 0 | 0 |
| 江苏卫视 | 6 | 5 | 0 | 0 | 0 |
| 东方卫视 | 6 | 6 | 1 | 0 | 0 |
| 北京卫视 | 2 | 0 | 1 | 0 | 1 |
| 广东卫视 | 7 | 4 | 0 | 0 | 0 |
| 山东卫视 | 3 | 3 | 1 | 0 | 1 |
| 安徽卫视 | 8 | 2 | 0 | 0 | 0 |
| 四川卫视 | 7 | 2 | 1 | 0 | 0 |
| 河南卫视 | 6 | 3 | 2 | 0 | 0 |
| 湖北卫视 | 8 | 1 | 0 | 0 | 0 |
| 江西卫视 | 2 | 2 | 0 | 0 | 2 |
| 辽宁卫视 | 6 | 6 | 0 | 0 | 0 |
| 黑龙江卫视 | 6 | 0 | 0 | 0 | 1 |
| 吉林卫视 | 5 | 2 | 1 | 0 | 0 |
| 河北卫视 | 8 | 2 | 0 | 0 | 0 |
| 山西卫视 | 3 | 1 | 1 | 0 | 0 |
| 陕西卫视 | 4 | 2 | 0 | 0 | 0 |
| 甘肃卫视 | 4 | 2 | 0 | 0 | 2 |
| 青海卫视 | 5 | 1 | 0 | 0 | 1 |
| 宁夏卫视 | 5 | 2 | 0 | 0 | 1 |
| 新疆卫视 | 5 | 2 | 0 | 0 | 0 |
| 云南卫视 | 6 | 1 | 0 | 0 | 2 |
| 贵州卫视 | 8 | 2 | 0 | 0 | 0 |
| 广西卫视 | 3 | 1 | 2 | 0 | 0 |
| 海南卫视 | 3 | 3 | 0 | 1 | 0 |
| 重庆卫视 | 3 | 3 | 0 | 0 | 1 |
| 天津卫视 | 3 | 2 | 1 | 0 | 2 |
| 深圳卫视 | 5 | 4 | 0 | 0 | 0 |
| 东南卫视 | 7 | 1 | 0 | 0 | 1 |
| 西藏卫视 | 5 | 3 | 0 | 0 | 0 |
| 内蒙古卫视 | 7 | 3 | 0 | 0 | 0 |

## 云端确认失效（待人工确认后移除）

- CCTV2：timed out
- CCTV3：<urlopen error [Errno 111] Connection refused>
- CCTV5：<urlopen error timed out>
- CCTV7：<urlopen error [Errno 111] Connection refused>
- CCTV9：<urlopen error timed out>
- CCTV9：<urlopen error [Errno 111] Connection refused>
- CCTV10：<urlopen error [Errno 111] Connection refused>
- CCTV15：timed out
- CCTV5+：<urlopen error timed out>
- 北京卫视：timed out
- 山东卫视：timed out
- 江西卫视：<urlopen error [Errno 111] Connection refused>
- 江西卫视：timed out
- 黑龙江卫视：<urlopen error [Errno 111] Connection refused>
- 甘肃卫视：timed out
- 甘肃卫视：timed out
- 青海卫视：timed out
- 宁夏卫视：timed out
- 云南卫视：timed out
- 云南卫视：timed out
- 重庆卫视：<urlopen error [Errno 111] Connection refused>
- 天津卫视：<urlopen error timed out>
- 天津卫视：<urlopen error [Errno 111] Connection refused>
- 东南卫视：<urlopen error [Errno 111] Connection refused>
