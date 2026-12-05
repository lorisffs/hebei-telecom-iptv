# 源状态（云端复检）

- 复检日期：2026-12-05（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、405 条源；云端验活 314 条（其中 1920 宽及以上 254 条）、半验活 15 条、云端被拦（家里试）50 条、云端确认失效 26 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 4 | 4 | 1 | 1 | 2 |
| CCTV2 | 6 | 6 | 0 | 1 | 1 |
| CCTV3 | 6 | 6 | 1 | 1 | 0 |
| CCTV4 | 5 | 5 | 0 | 1 | 2 |
| CCTV5 | 6 | 6 | 1 | 1 | 0 |
| CCTV6 | 7 | 7 | 0 | 1 | 0 |
| CCTV7 | 7 | 7 | 0 | 1 | 0 |
| CCTV8 | 7 | 7 | 0 | 1 | 0 |
| CCTV9 | 7 | 7 | 0 | 1 | 0 |
| CCTV10 | 5 | 5 | 0 | 1 | 2 |
| CCTV11 | 5 | 5 | 0 | 1 | 2 |
| CCTV12 | 6 | 6 | 0 | 1 | 1 |
| CCTV13 | 7 | 7 | 0 | 1 | 0 |
| CCTV14 | 7 | 7 | 0 | 1 | 0 |
| CCTV15 | 7 | 7 | 0 | 1 | 0 |
| CCTV16 | 5 | 5 | 1 | 1 | 1 |
| CCTV17 | 6 | 6 | 0 | 0 | 2 |
| CCTV5+ | 7 | 7 | 0 | 1 | 0 |
| CCTV4K | 3 | 3 | 0 | 1 | 1 |
| 湖南卫视 | 7 | 6 | 0 | 1 | 0 |
| 浙江卫视 | 7 | 6 | 0 | 1 | 0 |
| 江苏卫视 | 6 | 4 | 0 | 1 | 1 |
| 东方卫视 | 6 | 6 | 1 | 1 | 0 |
| 北京卫视 | 7 | 3 | 0 | 1 | 0 |
| 广东卫视 | 6 | 3 | 0 | 1 | 1 |
| 山东卫视 | 6 | 6 | 0 | 1 | 1 |
| 安徽卫视 | 5 | 4 | 2 | 1 | 0 |
| 四川卫视 | 6 | 6 | 0 | 1 | 1 |
| 河南卫视 | 7 | 3 | 0 | 1 | 0 |
| 湖北卫视 | 6 | 4 | 1 | 1 | 0 |
| 江西卫视 | 6 | 6 | 0 | 1 | 1 |
| 辽宁卫视 | 7 | 6 | 0 | 1 | 0 |
| 黑龙江卫视 | 6 | 6 | 0 | 1 | 1 |
| 吉林卫视 | 7 | 3 | 0 | 1 | 0 |
| 河北卫视 | 6 | 6 | 0 | 1 | 1 |
| 山西卫视 | 7 | 1 | 0 | 1 | 0 |
| 陕西卫视 | 5 | 2 | 1 | 1 | 1 |
| 甘肃卫视 | 6 | 4 | 1 | 1 | 0 |
| 青海卫视 | 7 | 2 | 0 | 1 | 0 |
| 宁夏卫视 | 7 | 4 | 0 | 1 | 0 |
| 新疆卫视 | 5 | 3 | 2 | 1 | 0 |
| 云南卫视 | 5 | 2 | 0 | 1 | 2 |
| 贵州卫视 | 7 | 3 | 0 | 1 | 0 |
| 广西卫视 | 7 | 5 | 0 | 1 | 0 |
| 海南卫视 | 6 | 6 | 1 | 1 | 0 |
| 重庆卫视 | 7 | 7 | 0 | 1 | 0 |
| 天津卫视 | 6 | 5 | 1 | 1 | 0 |
| 深圳卫视 | 7 | 6 | 0 | 1 | 0 |
| 东南卫视 | 6 | 5 | 0 | 1 | 1 |
| 西藏卫视 | 6 | 5 | 0 | 1 | 1 |
| 内蒙古卫视 | 6 | 3 | 1 | 1 | 0 |

## 云端确认失效（待人工确认后移除）

- CCTV1：{"timestamp":"2026-12-05T09:53:58.327+0800","status":404,"error":"Not Found","message":"Not Found","path":"/tsfile/live/
- CCTV1：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV12：<urlopen error timed out>
- CCTV16：{"timestamp":"2026-12-05T09:54:31.104+0800","status":404,"error":"Not Found","message":"Not Found","path":"/tsfile/live/
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV4K：The read operation timed out
- 江苏卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 广东卫视：<urlopen error timed out>
- 山东卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 江西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 黑龙江卫视：<urlopen error timed out>
- 河北卫视：<urlopen error timed out>
- 陕西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 东南卫视：<urlopen error timed out>
- 西藏卫视：{"timestamp":"2026-12-05T09:55:45.973+0800","status":404,"error":"Not Found","message":"Not Found","path":"/tsfile/live/
