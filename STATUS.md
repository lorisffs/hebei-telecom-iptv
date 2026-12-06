# 源状态（云端复检）

- 复检日期：2026-12-06（Asia/Shanghai）
- 复检位置：云端境外出口。云端验活只证明源从境外出口活着，不保证河北电信家里晚高峰不卡；家里实测结果优先。
- 总计：51 个频道、405 条源；云端验活 283 条（其中 1920 宽及以上 225 条）、半验活 15 条、云端被拦（家里试）50 条、云端确认失效 57 条。
- 验活标准：播放列表和至少一个视频分片都真实返回，才算云端验活。分辨率优先取分片实测值，无实测时取播放列表声明值，sources.json 的 res_source 字段标明来源。
- 每台顺序：验活源按分辨率从高到低（1080p 在前），其后半验活与家里试后备。

## 每台云端验活数

| 频道 | 云端验活 | 其中1080p | 半验活 | 云端被拦（家里试） | 云端确认失效 |
| --- | ---: | ---: | ---: | ---: | ---: |
| CCTV1 | 5 | 5 | 0 | 1 | 2 |
| CCTV2 | 4 | 4 | 0 | 1 | 3 |
| CCTV3 | 7 | 7 | 0 | 1 | 0 |
| CCTV4 | 5 | 5 | 0 | 1 | 2 |
| CCTV5 | 6 | 6 | 0 | 1 | 1 |
| CCTV6 | 6 | 6 | 0 | 1 | 1 |
| CCTV7 | 6 | 6 | 0 | 1 | 1 |
| CCTV8 | 6 | 6 | 0 | 1 | 1 |
| CCTV9 | 6 | 6 | 1 | 1 | 0 |
| CCTV10 | 4 | 4 | 0 | 1 | 3 |
| CCTV11 | 5 | 5 | 0 | 1 | 2 |
| CCTV12 | 6 | 6 | 0 | 1 | 1 |
| CCTV13 | 6 | 6 | 0 | 1 | 1 |
| CCTV14 | 7 | 7 | 0 | 1 | 0 |
| CCTV15 | 7 | 7 | 0 | 1 | 0 |
| CCTV16 | 7 | 7 | 0 | 1 | 0 |
| CCTV17 | 5 | 5 | 0 | 0 | 3 |
| CCTV5+ | 6 | 6 | 1 | 1 | 0 |
| CCTV4K | 3 | 3 | 1 | 1 | 0 |
| 湖南卫视 | 6 | 5 | 1 | 1 | 0 |
| 浙江卫视 | 6 | 5 | 0 | 1 | 1 |
| 江苏卫视 | 5 | 3 | 1 | 1 | 1 |
| 东方卫视 | 5 | 5 | 1 | 1 | 1 |
| 北京卫视 | 6 | 2 | 0 | 1 | 1 |
| 广东卫视 | 5 | 2 | 1 | 1 | 1 |
| 山东卫视 | 5 | 5 | 0 | 1 | 2 |
| 安徽卫视 | 5 | 3 | 0 | 1 | 2 |
| 四川卫视 | 3 | 3 | 0 | 1 | 4 |
| 河南卫视 | 7 | 3 | 0 | 1 | 0 |
| 湖北卫视 | 6 | 3 | 0 | 1 | 1 |
| 江西卫视 | 5 | 5 | 0 | 1 | 2 |
| 辽宁卫视 | 6 | 5 | 0 | 1 | 1 |
| 黑龙江卫视 | 5 | 5 | 0 | 1 | 2 |
| 吉林卫视 | 7 | 3 | 0 | 1 | 0 |
| 河北卫视 | 3 | 3 | 0 | 1 | 4 |
| 山西卫视 | 6 | 1 | 0 | 1 | 1 |
| 陕西卫视 | 4 | 2 | 0 | 1 | 3 |
| 甘肃卫视 | 7 | 5 | 0 | 1 | 0 |
| 青海卫视 | 7 | 2 | 0 | 1 | 0 |
| 宁夏卫视 | 6 | 4 | 1 | 1 | 0 |
| 新疆卫视 | 5 | 4 | 2 | 1 | 0 |
| 云南卫视 | 4 | 2 | 0 | 1 | 3 |
| 贵州卫视 | 4 | 1 | 2 | 1 | 1 |
| 广西卫视 | 7 | 5 | 0 | 1 | 0 |
| 海南卫视 | 6 | 6 | 1 | 1 | 0 |
| 重庆卫视 | 4 | 4 | 0 | 1 | 3 |
| 天津卫视 | 6 | 5 | 1 | 1 | 0 |
| 深圳卫视 | 6 | 5 | 1 | 1 | 0 |
| 东南卫视 | 5 | 4 | 0 | 1 | 2 |
| 西藏卫视 | 7 | 5 | 0 | 1 | 0 |
| 内蒙古卫视 | 7 | 3 | 0 | 1 | 0 |

## 云端确认失效（待人工确认后移除）

- CCTV1：<urlopen error timed out>
- CCTV1：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV2：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV4：<urlopen error timed out>
- CCTV5：<urlopen error timed out>
- CCTV6：<urlopen error timed out>
- CCTV7：<urlopen error timed out>
- CCTV8：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV10：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV11：<urlopen error timed out>
- CCTV12：<urlopen error timed out>
- CCTV13：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- CCTV17：<urlopen error timed out>
- 浙江卫视：<urlopen error timed out>
- 江苏卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 东方卫视：<urlopen error timed out>
- 北京卫视：<urlopen error timed out>
- 广东卫视：<urlopen error timed out>
- 山东卫视：<urlopen error timed out>
- 山东卫视：<urlopen error timed out>
- 安徽卫视：<urlopen error timed out>
- 安徽卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 四川卫视：<urlopen error timed out>
- 湖北卫视：<urlopen error timed out>
- 江西卫视：<urlopen error timed out>
- 江西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 辽宁卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error timed out>
- 黑龙江卫视：<urlopen error timed out>
- 河北卫视：timed out
- 河北卫视：<urlopen error timed out>
- 河北卫视：<urlopen error timed out>
- 河北卫视：<urlopen error timed out>
- 山西卫视：<urlopen error timed out>
- 陕西卫视：'ascii' codec can't encode characters in position 17-20: ordinal not in range(128)
- 陕西卫视：<urlopen error timed out>
- 陕西卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 云南卫视：<urlopen error timed out>
- 贵州卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 重庆卫视：<urlopen error timed out>
- 东南卫视：<urlopen error timed out>
- 东南卫视：<urlopen error timed out>
