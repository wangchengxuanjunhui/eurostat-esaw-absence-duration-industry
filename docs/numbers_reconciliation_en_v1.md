# 英文升级稿 v1 数字对账记录（2026-12-28）

> 稿件：`Manuscript_en_v1_InjuryEpidemiology.md`（R-01 改投 Injury Epidemiology 英文投稿主稿）
> 脚本：`check_numbers_en_v1.py`；结果：`check_numbers_en_v1_result.json`；运行输出：`check_numbers_en_v1_output.txt`
> 结论：**351 项检查，0 失败**；摘要 341 词（含 4 个标签 345 tokens，≤350）；22 条 Vancouver 文献按首次出现顺序 1–22 全部引用；6 张主表、5 张主图、Supplementary Table S1–S8 均有引用。

## 一、核对来源

1. `阶段2-Eurostat缺勤时长行业/results_stage2.json`（国家/行业 share21、配对变化、阈值敏感性、未指明残差、描述性统计）。
2. `阶段2-Eurostat缺勤时长行业/results_v02_addendum.json`（行业外对照 rest、常规对照 old、统一变化样本）。
3. `upgrade_U1_partial_bounds.json`（国家/行业/对照部分识别界、界宽、主样本外国家）。
4. `upgrade_U2_burden_conversion.json`（每百起事故估算损失天数、长期段天数占比、方案一致性、算术中点敏感性、行业表）。
5. `upgrade_U3_external_benchmark.json`（EU27_2020 汇总、成员国加总核对、NSO Malta 独立验证）。
6. `upgrade_U4_robustness.json`（阈值/分母/残差阈值/旗标/极端国家/留一法/小计数/界并入/天数并入）。
7. `阶段1-Eurostat缺勤时长行业/_cache/hsw_n2_04_NR_all_2014.json` 与 `_2024.json`（原始 JSON-stat：非零残差行数、2014 旗标 b 单元格数、D_GE4 = sum7 + residual 恒等式、中点方案长期段天数占比逐国复算）。

## 二、独立复算的关键锚点

- 2014 年残差 NSP 非零行 1,903；2024 年 UNK 非零行 1,404；2014 年 b 旗标单元格 5,165（BE、EL、FR、NL、NO），2024 年 0 个。
- 恒等式 D_GE4 − (sum7 + residual_n)：国家 TOTAL 行最大绝对差 2（SE 2014），行业行最大绝对差 3（SE 2014 行业 H）；2024 年分别为 1 与 2。
- 2014 DE 与 HR 七段计数全为 0 且 D_GE4 全部落在 NSP；LV 2014 sum7 = 1,564、long4 = 12、share21 = 0.77%。
- 中点方案 15 个共同国家长期段天数占比变化中位数按原始数据全精度复算为 **1.1034 个百分点 → 1.10**（9 升 6 降），稿件 Table 3 Panel C 及 Results 的 +1.10 正确；U4 JSON 的 1.11 系用四舍五入后的逐国值计算，U2 JSON 的 1.1 为两位小数显示值，本记录以全精度复算结果为准。
- 2014 与 2024 行业外对照中位 Spearman 0.8361、share21 中位 Spearman 0.6180、行业外与常规对照 Spearman 2014 年 0.9850 / 2024 年 0.9961 均由 JSON 独立复算一致。
- 其余主表逐行由 JSON 生成精确字符串比对：Table 1（Panel A/B/C）、Table 2（Panel A/B/C）、Table 3（Panel A/B/C）、Table 4（21 行）、Table 5（20 行）、Table 6（Panel A/B/C 含 Malta 三行）。
- 正文各处排序、区间、p 值、样本量、界与天数叙述均逐条与 JSON 比对；摘要中所有数字均在正文出现。

## 三、本轮发现并修正的稿件问题（均为文字/排序与 JSON 不一致）

| 编号 | 位置 | 原稿 | 修正后 | 依据 |
|---|---|---|---|---|
| 1 | Abstract 最低三位行业 | accommodation and food service 38.53%, health and social work 42.43% and wholesale and retail trade 43.66% | … and international organisations 42.50% | R.sections 2024：I 38.53 < Q 42.43 < U 42.50 < G 43.66 |
| 2 | Results 2024 最低五行业 | I, Q, G, C, N | I, Q, U 42.50% (n = 11), G, C | R.sections 2024，N 45.52% 为第 6 低 |
| 3 | Results 2014 最低五行业 | I, G, Q, E, C | I, D 35.53% (n = 17), G, Q, E | R.sections 2014，D 35.53% 低于 C 41.58% |
| 4 | Conclusions 行业举例 | construction 50.51% / wholesale and retail trade 43.66% | real estate 54.16% / international organisations 42.50% | 与摘要及 R.sections 前三位、后三位一致 |
| 5 | Results 界宽表述 | the six countries with width greater than zero had a median width of 0 | across the 18 main-sample countries the median width was 0 (Q1–Q3 0 to 1.30 in 2014 and 0 to 0.52 in 2024) | U1 width_median = 0、q3 = 1.30 / 0.52（18 国含 12 个 0） |
| 6 | Methods STROBE 句 | the completed checklist is provided as Additional file 1 | … as Supplementary Table S8 in Additional file 1 | Additional file 1 的 S8 为 STROBE 清单，补全可溯源指针 |

修正后 `check_numbers_en_v1.py` 重跑 351 项 0 失败；稿件 524 行、93,568 字符；摘要 341 词（≤350）、关键词 6 个、22 条文献、6 表 5 图、Declarations 10 个子标题齐全；无 TODO/FIXME 残留。未改原始数据、未改 v0.4/中文旧稿、未改 A 车道、未投稿未上锁。

## 四、下一步

门 A 逐页渲染目检（英文稿转 PDF 后逐页看）→ 门 B ≥3 家不同厂商独立对抗审稿并复评 P0 清零（含本轮修订）→ 门 C 机械检查、writing-gate、paper_quality_gate → 公开仓库同步与匿名回读 → 投稿前检查记录更新 → 按 Injury Epidemiology 系统投稿并上锁记账。
