# 门 B 对抗自审记录（退稿处理车道 R-01 · 改投 Injury Epidemiology · 英文升级稿 v5 定稿确认复评）

- 日期：2026-12-28
- 审稿对象：`Manuscript_en_v5_InjuryEpidemiology.md`（518 行，98,699 字符，99,438 字节 LF，SHA-256 `ebe2b0e4a4f938070c37a9d813b1c25dcd4fca30f918db4282762d126c35ac41`），Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article 英文投稿主稿 v5，由 v4 按门 B v4 的 P1-A 与 P2-A 至 P2-E 修订而成，仅措辞、单位与表注修正，数字未改。
- 依据：`00_运行手册.md` 第六节与第十节、`质量标准.md` 第七、八、九、十三节（门 B 不少于 3 家不同厂商独立作答，修订稿复评至少 2 家且含 1 家新厂商，确认 P0 清零，P1 改完或写明理由，P2 可选改进）。
- 前审记录：`对抗自审_en_v1_InjuryEpidemiology.md`（v1 门 B，五家厂商，1 项 P0 与 3 项 P1、4 项 P2）、`对抗自审_en_v2_InjuryEpidemiology.md`（v2 门 B 复评，DeepSeek 与 Alibaba Qwen 两家，No P0 remains，新提 P1-A 与 P1-B 及 6 项采信 P2）、`对抗自审_en_v3_InjuryEpidemiology.md`（v3 门 B 复评，五家厂商，判 P0-S 未清与 P1-C、P1-D 及 6 项采信 P2）与 `对抗自审_en_v4_InjuryEpidemiology.md`（v4 门 B 最终确认复评，四家厂商实质回复均判 No P0 remains，判 v3 各项 FIXED，新采信 P1-A 与 P2-A 至 P2-E 五项）。
- 修订与门禁依据：`修订v5记录_en_2026-12-28.md`、`门A_逐页目检记录_en_v5_2026-12-28.md`、`公开仓库同步_en_v5_2026-12-28.md`。

## 一、审查厂商与调用记录

本轮五家不同厂商全部给出实质回复，其中 inclusionAI Ling-flash-2.0 未参与 v4 复评（v4 实质回复厂商为 DeepSeek、Alibaba Qwen、Moonshot Kimi、Zhipu GLM 四家），满足并超过“至少 2 家含 1 家 v4 复评未参与厂商”的最终确认复评要求，也满足门 B 不少于 3 家不同厂商独立作答的要求。

1. **DeepSeek deepseek-v4-pro**（复评兼对抗角色，v1、v2、v3、v4 已用厂商）：prompt 38,153 tokens，completion 14,108 tokens（reasoning 12,466），max_tokens 32,000，temperature 0.2，elapsed 184.6 秒，finish stop，requested_at 2026-12-28T14:33:29。原始回复 `gateB_en_v5_deepseek_raw.json`，文本 `gateB_en_v5_deepseek_text.txt`（6,301 字符）。Verdict = Minor revision (before submission)，No P0 remains，无 P1，3 项 P2。
2. **Alibaba Qwen Qwen3.8-27B**（经 SiliconFlow，v2、v3、v4 复评厂商，验证兼对抗角色）：prompt 44,636 tokens，completion 26,037 tokens（reasoning 23,441），max_tokens 16,000，temperature 0.2，elapsed 1,528.6 秒，finish stop，requested_at 2026-12-28T14:33:29。原始回复 `gateB_en_v5_qwen_raw.json`，文本 `gateB_en_v5_qwen_text.txt`（10,069 字符）。Verdict = Accept，No P0 remains，无 P1，3 项 P2 舍入差质疑。
3. **Moonshot Kimi-K2.6**（经 SiliconFlow，v1、v3、v4 已用厂商，独立对抗角色）：prompt 38,088 tokens，completion 14,309 tokens（reasoning 12,880），max_tokens 16,000，temperature 0.2，elapsed 473.0 秒，finish stop，requested_at 2026-12-28T14:33:29。原始回复 `gateB_en_v5_kimi_raw.json`，文本 `gateB_en_v5_kimi_text.txt`（5,976 字符）。Verdict = Accept，No P0 remains，无 P1，无 P2。
4. **Zhipu glm-4-flash**（v1 与 v4 已用厂商，独立验证兼对抗角色）：prompt 38,719 tokens，completion 755 tokens，max_tokens 8,000，temperature 0.2，elapsed 225.7 秒，finish stop，requested_at 2026-12-28T14:33:29。原始回复 `gateB_en_v5_zhipu_raw.json`，文本 `gateB_en_v5_zhipu_text.txt`（3,494 字符）。Verdict = Accept，No P0 remains，无 P1，无 P2。
5. **inclusionAI Ling-flash-2.0**（经 SiliconFlow，仅在 v3 参与过，**未参与 v4 复评**，独立对抗兼验证角色）：prompt 44,754 tokens，completion 1,680 tokens，max_tokens 12,000，temperature 0.2，elapsed 41.1 秒，finish stop，requested_at 2026-12-28T14:33:29。原始回复 `gateB_en_v5_ling_raw.json`，文本 `gateB_en_v5_ling_text.txt`（6,672 字符）。Verdict = Major revision (before submission)，No P0 remains，1 项 P1（pooled share21 口径质疑）与 1 项 P2（BH 探索性），经逐条核对均不成立或不需改动，见第四节。

- 提示词 `gateB_en_v5_prompt_{deepseek,qwen,kimi,zhipu,ling}.txt`（各 128,968 至 129,432 字节，含 v5 全文、Injury Epidemiology scope 与指南硬项、v4 门 B 待修项 P1-A 与 P2-A 至 P2-E、v5 门禁证据、公开仓库 v5 同步与匿名回读状态、四问与复评要求，通讯邮箱在提示词副本中脱敏 1 处，稿件文件未改）。
- 构建脚本 `_src/round013_absence_industry/build_gateB_en_v5_prompt.py`，调用脚本 `_src/round013_absence_industry/run_gateB_en_v5_all.py`（复用 `run_gateB_en_v1_vendor.py`），汇总脚本 `_src/round013_absence_industry/collect_gateB_en_v5_meta.py`，元数据 `gateB_en_v5_meta.json`。
- 本轮重跑 `check_numbers_en_v5.py` 465 项检查 0 失败，摘要 345 词（含 4 个标签 349 tokens），v5 稿件 SHA-256 未变。

## 二、P0 判定与裁决

- 五家实质回复厂商 DeepSeek、Qwen、Kimi、Zhipu、Ling 全部明确判 **No P0 remains**。inclusionAI Ling-flash-2.0 未参与 v4 复评，构成 v4 未参与厂商。按 `质量标准.md` 第八节第 4 条与第九节第 4 条，修订稿复评至少 2 家且含 1 家新厂商确认 P0 清零，本轮 5 家含 1 家新厂商确认，**门 B v5 的 P0 清零成立**。
- **P1-A（v4 门 B 新采信）**：五家一致判 FIXED。Methods L108、Results L164、Table 6 Panel B 行名 L461 与 Table 6 表注 L493 均已改为“在主样本内叠加于 0.90 覆盖规则之上的未指明时长份额上限 10%、20%、25%”，并写明主样本最大未指明份额 2014 年 LV 9.33% 与 2024 年 DK 7.02%，样本不变，数字零改动。
- **P2-A 至 P2-E**：五家一致判 FIXED，分别对应 Table 3 Panel C 单位 days（L384）、lower-bound 预设映射说明（L98、L388 与 Additional file 1 S6 表注）、0.90 阈值归因（L67）、Results L142 正负列举（正向止于 O +1.19、负向止于 P −0.20）、Data availability 补 docs/analysis_plan.md（L228）。
- 五家均确认 v1 至 v3 已修复项（含 P0-S 公开仓库同步、P1-C、P1-D、六项采信 P2 与题名 31/30 国、无内部 Version 行、extraterritorial organisations 等）在 v5 仍有效，未发现 v5 引入新的数字矛盾、过度声称或算术错误。

## 三、v4 门 B 各项复核结果

| 编号 | v4 问题 | DeepSeek | Qwen | Kimi | Zhipu | Ling | 裁决 |
|---|---|---|---|---|---|---|---|
| P1-A | 未指明时长上限口径与 U4 计算不符 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认四处措辞已改，数字与样本不变 |
| P2-A | Table 3 Panel C 单位 pp 应为 days | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认 L384 已改 days，+85.60 与 +146.96 不变 |
| P2-B | lower-bound 预设映射 32/92 天需说明 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认 L98、L388 与 S6 表注已补说明 |
| P2-C | 0.90 阈值误归 ESAW 方法学 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认 L67 改为分析计划预设选择，ESAW [2] 仅说明残差不可拆分 |
| P2-D | Results L142 漏 S +1.96 且 O 错放负向句 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认正向含 S +1.96 与 O +1.19、负向止于 P −0.20，Table 4 未动 |
| P2-E | Data availability 缺分析计划路径 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认 L228 已补 docs/analysis_plan.md，仓库在树 |
| 版次 | v5 版次指针与 STROBE 重锚 | FIXED | FIXED | FIXED | FIXED | FIXED | 稿件 L504、STROBE 表头与 S8 标题均为 v5，461 项断言通过 |

- 算术抽检：五家复算的 EU27 份额与界（44.08%、41.92%、0.6793、0.9599、29.94%、62.01%、40.24%、44.25%）、两年度 ±1 例舍入差（3,031,649 对 3,031,648，2,780,968 对 2,780,969）、Malta 比例（27.30%、27.59%、27.87%、27.55%）、样本数（18+13=31、18+12=30、15 个共同、主规格 12 国）、逐对计数（163+135+38=336，194+141+17=352）、22 条文献含 4 条本刊自引、6 表 5 图均被引用、摘要 345 词与关键词 6 个均与稿件一致。DeepSeek、Qwen、Kimi、Ling 均称未发现新的数字矛盾或算术错误，Zhipu 判各项 FIXED。
- 核对 Ling 的复核描述：Ling 在 P2-D 的表述中把正负列举写成包含 I、Q、E、J、P 等错误名单，并称 section D 在两种对比中均为负值，与其 FIXED 结论所引文本不一致，属其阅读失误。实际 v5 L142 为正向 12 个（B、T、A、L、F、H、R、K、J、E、S、O）与负向 9 个（I、G、Q、C、N、M、D、U、P），与 Table 4 一致，裁决以稿件原文与 Table 4 为准。

## 四、v5 复评新提问题逐条裁决

### （一）Ling 所提 P1（不采信，核对依据见下）

1. **Ling P1（不采信）**：Ling 称“pooled share21（2014 年 42.64%，2024 年 41.86%）未说明是加权平均还是未加权平均，其分母未重述为全部主样本 sum7 之和（2014 年 11,622，2024 年 53,660）”。核对结果：①Methods L63 已明确写出 primary rest-of-industry contrast 为 “the sum of long4 in the other 20 sections divided by the sum of sum7 in the other 20 sections”，即按计数合并计算的加权份额。②Methods L94 与 Table 2 表注 L353 写明 pooled bounds computed from summed counts。③Ling 所引 11,622 与 53,660 是 Table 2 Panel B 的 “Residual total, n” 列（残差计数），不是 sum7 之和，Ling 把残差总数误读为主样本 sum7。④Results L132 与 Table 2 Panel B 列出 pooled 点估计与界（42.64% [42.43%, 42.94%]，41.86% [41.02%, 43.03%]）。故该 P1 建立在事实误读之上，不采信，稿件无需改动。

### （二）DeepSeek 与 Qwen 所提 P2（均为可选，不构成阻断，记录理由）

1. **DeepSeek P2-1（可选，不采信为必改）**：10% 的未指明时长份额上限在数学上等价于 coverage ≥ 0.90 的覆盖规则，稿件把它与 20%、25% 一并称为 additional check on top of the 0.90 coverage rule。核对 `upgrade_U4_robustness.py` 第 400 至 408 行：三项上限确实作为主样本内附加筛选实际运行（elig_090 == 1 且 unspecified_share <= thr），且主样本最大未指明份额为 9.33% 与 7.02%，三项均不剔除任何国家年。稿件陈述的是实际运行的检查口径，没有声称 10% 单独起作用。该措辞可进一步区分 10% 的等价性与 20%/25% 的附加性，但不影响任何数字、样本或结论，列为可选 P2，不在 v5 定稿改动，留待日后校样阶段酌情处理。
2. **DeepSeek P2-2（可选，不采信为必改）**：2014 年主行业截面（Table 5）包含 BE、FR、NL 三个旗标国，而国家层主变化口径排除了它们。核对稿件：Methods L108 写明旗标国剔除敏感性覆盖 2014 年 rest-of-industry contrast，Results L164 与 Supplementary Table S9 报告剔除后的全部 20 个可报告大类结果，Figure 2 与 Figure 3 图注标明旗标国。Table 5 表注确实未重复说明，但正文与方法已完整披露该敏感性，属于可选提示，不改稿。
3. **DeepSeek P2-3（可选，不采信为必改）**：摘要 EU27 句 “EU27 aggregates were 44.08% and 41.92%” 未注明 2014 年 EU27 覆盖率仅 0.6793。核对稿件：Results L170 明确写 2014 年 EU27 覆盖率 0.6793、残差份额 32.07%、宽界 29.94% 至 62.01%，并说明为 external reference。Table 6 表注 L493 也写明 “an external reference only and cannot replace the within-country paired comparison”。摘要在 345 词上限内不宜再加限定，属于可选提示，不改稿。
4. **Qwen P2-1（不采信，系两位小数展示值相减所致）**：Qwen 称 Malta 2024 年 1 至 6 月差值为 +0.32 而非 +0.31，因为 27.87 − 27.55 = 0.32。核对原始比例：209/750 = 27.8667%，413/1,499 = 27.5517%，未舍入差值 = 0.31496 个百分点，四舍五入为 +0.31，稿件 +0.31 正确。
5. **Qwen P2-2（不采信，系两位小数展示值相减所致）**：Qwen 称 2024 年界偏移应为 0.16 而非 0.15，因为 47.77 − 47.61 = 0.16。核对 `upgrade_U1_partial_bounds.json`：median_shift_down_pp = 0.14，median_shift_up_pp = 0.15，稿件 “at most 0.39 and 0.15 percentage points” 与未舍入结果一致，正确。
6. **Qwen P2-3（不采信，系两位小数展示值相减所致）**：Qwen 称 EU27 减 pooled share 的 2014 年差值应为 +1.44 而非 +1.43，因为 44.08 − 42.64 = 1.44。核对 `upgrade_U3_external_benchmark.json`：eu27_minus_main_pooled_pp = 1.4316，四舍五入为 +1.43，稿件正确。

### （三）Ling 所提 P2（不采信，已在正文）

1. **Ling P2（不采信，已在正文）**：Ling 建议强调 rest-of-industry contrast 的 BH 校正属探索性。核对 Methods L83：已写明 “Rest-of-industry contrasts within a country-year share the same remaining 20 sections and are therefore not independent across sections; the BH q values are an approximate multiplicity control under this dependence and are interpreted as exploratory”，Limitations L112 也写明阈值选择与生态学混杂等局限。无需另加。

## 五、四问回答摘要

1. **贡献一句话**：五家均认可稿件提供 Eurostat ESAW 长期缺勤份额的透明可复现描述性基准，覆盖 2014 年 31 国与 2024 年 30 国的行业构成、固定七段分母与覆盖规则、未指明残差部分识别界、行业外对比、两种方案天数换算、九组敏感性与 EU27 及 NSO Malta 外部基准。Qwen 指出贡献真实但适中，属描述性测量研究。
2. **相对最笨合理基准的增量**：五家均认为明显强于直接罗列 hsw_n2_04 计数或 share21 表。DeepSeek、Kimi、Qwen 认可 rest-of-industry contrast 作为主对比以及部分识别界、天数换算与外部基准的增量。Ling 也认可方法学超出简单汇总，同时指出 EU27 2014 年覆盖率 0.6793 与 Malta 单国半年窗口的局限，稿件已如实写明。
3. **结论是否超出证据**：五家均判不超证据。稿件明确限定为记录事故构成、不估计发生率或个体风险、不做因果推断、不排预防优先级，国家变化不显著（主规格 p = 0.4802、15 国敏感性 p = 0.6496），天数换算为确定性映射，界为最坏情形范围而非置信区间，两个横截面不当趋势，竞争性解释在 Limitations 写明。
4. **目标刊是否接收**：五家均判 Injury Epidemiology 的 Aims & Scope 与格式硬项达标（摘要 345 词四标签、关键词 6 个、22 条 Vancouver 文献含 4 条本刊自引、BMC Declarations 八项、STROBE 为 S8、Methods 含 LLM 披露、6 表 5 图均被引用、Data availability 与仓库 181 blob 匿名回读一致）。Verdict 分布为 Accept 三家（Qwen、Kimi、Zhipu）、Minor revision (before submission) 一家（DeepSeek，无 P1 且仅 3 项可选 P2）、Major revision (before submission) 一家（Ling，其唯一 P1 经核对为误读，见第四节）。

## 六、结论与下一步

- **门 B v5 定稿确认复评结论**：五家不同厂商实质回复（DeepSeek、Alibaba Qwen、Moonshot Kimi、Zhipu GLM、inclusionAI Ling），其中 Ling 未参与 v4 复评，满足“至少 2 家含 1 家 v4 复评未参与厂商”及门 B 不少于 3 家不同厂商的要求。五家全部明确判 No P0 remains，v4 的 P1-A 与 P2-A 至 P2-E 五家一致判 FIXED。按 `质量标准.md` 第八节第 4 条与第九节第 4 条，**门 B v5 的 P0 清零成立**。新提问题中无成立且必须修改的 P1，P2 均为可选或已由正文覆盖，不改变任何数字、样本与结论。
- **下一步**：①做投稿前终检（paper_quality_gate、writing-gate、gate_text、数字对账、STROBE、Additional file、公开仓库一致性复核，以及投稿前检查记录、投稿信与投稿包的最终版本核对）。②按 Injury Epidemiology 投稿系统流程提交。③拿到稿号后立即上锁 `_ops/submission-locks.json`、记 `投稿台账.md`、追加 `PROGRESS.md`（以“退稿处理车道”开头）、同步看板 T-0086 与公开仓库投稿状态。
- 本轮未改 v5 稿件正文、原始数据、阶段 2 结果、旧版 v1 至 v4 稿、A 车道候选、投稿锁与投稿台账、公开仓库，未投稿未上锁。
