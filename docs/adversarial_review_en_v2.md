# 门 B 对抗自审记录（退稿处理车道 R-01 · 改投 Injury Epidemiology · 英文升级稿 v2 复评）

- 日期：2026-12-28
- 审稿对象：`Manuscript_en_v2_InjuryEpidemiology.md`（518 行，93,013 字符，94,236 字节，SHA-256 `6a64fc9146767fb853df58ace2bb65d367594c0995411e58ee3251af33f1d5bc`），Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article 英文投稿主稿 v2，由 v1 按门 B v1 待修项修订而成。
- 依据：`00_运行手册.md` 第六节与第十节、`质量标准.md` 第七、八、九、十三节（修订稿复评至少 2 家独立厂商，其中至少 1 家与原审不同厂商，确认 P0 清零，P1 改完或写明理由）。
- 前审记录：`对抗自审_en_v1_InjuryEpidemiology.md`（v1 门 B，五家厂商：DeepSeek deepseek-v4-pro、Moonshot Kimi-K2.6、ByteDance Seed-OSS-36B-Instruct、inclusionAI Ling-flash-2.0、Zhipu glm-4-flash，结论为 1 项 P0（P0-1）未清零、3 项 P1、4 项 P2）。
- 仓库同步与修订依据：`公开仓库同步_en_v2_2026-12-28.md`、`修订v2记录_en_2026-12-28.md`。

## 一、审查厂商与调用记录

1. **DeepSeek deepseek-v4-pro**（复评兼对抗角色，v1 已用厂商）：prompt 34,900 tokens，completion 24,097 tokens（reasoning 22,607），max_tokens 32,000，temperature 0.2，elapsed 345.3 秒，finish stop，requested_at 2026-12-28T12:27:07。原始回复 `gateB_en_v2_deepseek_raw.json`，文本 `gateB_en_v2_deepseek_text.txt`（6,252 字符）。Verdict = Minor revision，**No P0 remains**。
2. **Alibaba Qwen Qwen3.8-27B**（经 SiliconFlow，**新厂商**独立对抗角色，v1 未使用）：prompt 40,926 tokens，completion 32,205 tokens（reasoning 30,342），max_tokens 16,000，temperature 0.2，elapsed 1,515.4 秒，finish stop，requested_at 2026-12-28T12:27:07。原始回复 `gateB_en_v2_qwen_raw.json`，文本 `gateB_en_v2_qwen_text.txt`（7,494 字符）。Verdict = Minor revision，**No P0 remains**。
3. **Zhipu glm-4-flash**（v1 复核厂商）：两次尝试（12:27:07 与 12:41:44）均返回 HTTP 429「该模型当前访问量过大，请您稍后再试」，未取得回复，`gateB_en_v2_zhipu_raw.json` 如实记录错误。本轮完成复评的为 2 家，其中 Alibaba Qwen 为 v1 未使用的新厂商，满足复评至少 2 家且含至少 1 家新厂商的要求。

- 提示词 `gateB_en_v2_prompt_{deepseek,qwen,zhipu}.txt`（各约 118,000 字符，含 v2 全文、Injury Epidemiology scope 与指南硬项、v1 门 B 待修项 P0-1 与 P1-1 至 P2-4、v2 门禁证据、公开仓库匿名回读证据、四问与复评要求，通讯邮箱在提示词副本中脱敏，稿件文件未改）。
- 构建脚本 `_src/round013_absence_industry/build_gateB_en_v2_prompt.py`，调用脚本 `_src/round013_absence_industry/run_gateB_en_v2_all.py`（复用 `run_gateB_en_v1_vendor.py`），汇总脚本 `_src/round013_absence_industry/collect_gateB_en_v2_meta.py`，元数据 `gateB_en_v2_meta.json`。
- 新厂商确认：Qwen 属阿里巴巴，与 v1 的 DeepSeek、Moonshot、ByteDance、inclusionAI、Zhipu 均不同厂商。

## 二、P0 判定与裁决（P0-1 复核）

- 两家独立厂商在复核 P0-1 时均明确给出 **P0-1 FIXED**：Data availability 声明写明派生数据、分析脚本、结果文件、补充表与带日期的分析计划位于公开仓库 `https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry`（manuscript、docs、supplementary、results 文件夹），与 2026-12-28T04:19:04Z 更新后的仓库内容一致。
- 仓库证据：文件由 107 增至 139 个（新增 32 项、更新 5 项，上传 37 项 0 失败），匿名无 token 回读 git tree 139/139 blob SHA 一致、13 个关键文件经匿名 contents API 逐字节一致，missing 与 extra 均为空，模板残留 0，`docs/analysis_plan.md` 在 139 个 blob 清单中确实存在，VERDICT PASS（`_src/round013_absence_industry/verify_repo_env2_result.json`）。
- 裁决：**P0-1 已清零**。DeepSeek 与 Qwen 两家均判「No P0 remains」，其中 Qwen 为 v1 未参与的新厂商，满足 `质量标准.md` 第八节第 4 条修订稿复评要求。门 B v2 通过复核（P0 清零），但两家新提的 2 项 P1 与若干 P2 须按第三节、第四节裁决在 v3 修订或写明理由，再进入最终门禁。

## 三、v1 门 B 各项复核结果

| 编号 | v1 问题 | DeepSeek 复核 | Qwen 复核 | 裁决 |
|---|---|---|---|---|
| P0-1 | Data availability 与公开仓库不一致 | FIXED | FIXED | 已清零 |
| P1-1 | 题名国家数与 Methods 不一致 | FIXED | FIXED | 已改，题名 31 国 2014 与 30 国 2024 |
| P1-2 | days-lost 两方案 lie between 表述与 midpoint 标签 | FIXED | FIXED | 已改，保留数值 |
| P1-3 | 稿首 Version 行与稿尾 Internal working version 行 | FIXED | FIXED | 已删并重锚 |
| P2-1 | 行业外对照跨行业不独立与 BH 近似控制 | FIXED | FIXED | 已补 Methods 句 |
| P2-2 | 2014 与 2024 选择理由 | FIXED | FIXED | 已补 Data source 句 |
| P2-3 | EU27_2020 2014 行 1 例舍入差与 stable 措辞 | FIXED | FIXED | 已补表注并改 broadly similar |
| P2-4 | Results days-lost 需 calendar days 限定，阈值理由指 [2] | FIXED | FIXED | 已改 |

## 四、v2 复评新提问题逐条裁决

### （一）P1 项

1. **DeepSeek P1-4（采信为 P1-A，v3 必改或写明理由）**：2014 年行业层行业外对比是主要结局之一，其国家行包含 2014 年带断点旗标的 BE、FR、NL。稿件 Table 6 与 U4 只报告了剔除旗标后的国家中位 39.97%（n = 15）、统一规则行业层变化剔除旗标后的变号大类 A 与 H、以及传统全国对比排序 Spearman 0.9575，未报告 2014 年行业外对比剔除三国后的中位、bootstrap 置信区间与 BH q 判定。核对 `upgrade_U4_robustness.json` 的 `flag_b_sensitivity` 属实，该敏感性尚未计算。裁决：采信为 P1-A。v3 补算 2014 年行业层行业外对比剔除 BE、FR、NL 的补充表（含中位、bootstrap 置信区间与 BH q 是否变化）并在 Results 加一句结论，或若补算不可行须写明理由。
2. **Qwen P1-1（采信为 P1-B，v3 必改）**：Methods 第 71 行写 "Main change estimates excluded the 2014 break-flagged countries within the unified sample, and estimates retaining them are reported as sensitivity"，而第 75 行 P3 写成 "the 2014 to 2024 within-country paired change in share21 among the 15 common countries, with the exclusion of the three 2014 break-flagged countries reported as the main specification"，Results 第 136 行与摘要先报 15 国 +1.34 个百分点，再报剔除旗标后 12 国 +0.50 个百分点为敏感性。核对 2026-12-25 分析计划第 2 节写「主变化分析剔除 2014 年 b 旗标国家，含旗标结果作敏感性」，第 3.2 与 3.4 节又写共同国家配对后再剔除旗标重复，原计划本身在主要与敏感性口径上表述不一致。裁决：采信为 P1-B。v3 须统一 Methods、P3、Results 与摘要的主要口径与敏感性口径归属，明确哪一个是主规格、哪一个是敏感性，并如实说明与原计划表述的差异，不改任何数字。

### （二）P2 项

1. **DeepSeek P2-5（采信）**：Results 与 Supplementary Table S5 引用了「earlier sample rule that did not require country TOTAL coverage」，但 Methods 未定义该旧规则。v3 在 S5 表注或 Methods 补一句旧规则定义，或删去该对比。
2. **DeepSeek P2-6（采信）**：「excluding the two extreme countries LV and BG」对 2024 年不精确，2024 年主样本不含 LV，只剔除了 BG（n = 18 降至 17）。v3 改为按年份分别表述。
3. **DeepSeek P2-7（可选）**：建议在 Additional file 1 增补国家与行业的原始计数、覆盖比、残差与 share21 表，便于复核分母与阈值。v3 视成本决定是否新增 S9，采纳与否在修订记录写明。
4. **Qwen P2-1（不采信，属舍入误判）**：209/750 = 27.8667%，413/1499 = 27.5517%，差 0.3149655 个百分点，按稿件两位小数规则为 +0.31 个百分点，原稿正确，不改。
5. **Qwen P2-2（不采信，属误读）**：核对 v2 全文没有「NO in both years had sum7 = 0」的表述，第 126 行与第 493 行写 2014 年 DE 与 HR 七段全零，第 124 行与第 196 行写 2024 年 NO 的未指明份额最高 100.00%，第 302 行写 2024 年旗标为 0。原稿不矛盾，不改。
6. **Qwen P2-3（采信为措辞澄清）**：Table 6 表注 "NSO Malta reports cases of 4 days or more including the ≤3-day band excluded here" 易被读成自相矛盾。实际是 NSO 表列出全部事故（含 ≤3 天段），本研究比较的分母只取 4 天及以上各段之和（见 `upgrade_U3_external_benchmark.md`）。v3 改写为清楚表述。
7. **Qwen P2-4（采信）**：参考文献 [3] 年份为 2022，而正文写更新日期 2026-09-25、检索日期 2026-12-25。v3 在图书类条目补版本与 Accessed 2026 Dec 25。
8. **Qwen P2-5（采信）**：Methods 写 0.95 阈值「removes three to four countries」，Table 6 Panel A 显示 2014 年 18 降至 15（3 国），2024 年 18 降至 16（2 国）。v3 改为 two to three countries。
9. **Qwen P2-6（采信为措辞细化）**：摘要与讨论的 broadly similar sector gradient 对应行业外对比中位 Spearman 0.8361，而 share21 中位排序相关 0.6180。v3 在摘要或讨论写明该措辞依据的是行业外对比排序。
10. **Qwen P2-7（不采信，已核实存在）**：分析计划文件在公开仓库中存在，匿名读取 git tree 得 `docs/analysis_plan.md`，共 139 个 blob。无需改动，仅在修订记录说明。

## 五、四问回答摘要

1. **贡献一句话**：DeepSeek 认为稿件提供 Eurostat ESAW 缺勤时长数据的长期缺勤份额 share21 与同国同年行业外对比，配以覆盖规则、残差部分识别界与旗标处理，摘要、表格与正文自洽。Qwen 认为贡献是测量充分、口径协调的描述性监测分析（覆盖率、残差界、行业外对比、天数换算、外部基准），真实但规模适中，属监测描述而非因果或预测发现。
2. **相对最笨合理基准的增量**：两家均认可明显强于直接罗列 hsw_n2_04 计数或份额表，理由包括固定七段分母、覆盖规则、最坏情形部分识别界、避免自包含的行业外对比、天数换算与两类外部核对。
3. **结论是否超出证据**：两家均认可限定为描述性生态学分析，不写发生率、风险、因果或预防优先级。DeepSeek 未发现实质过度声称。Qwen 指出 broad sector pattern broadly similar 应绑定行业外对比排序相关 0.8361，并指出主要变化口径表述需统一（列为 P1-B）。
4. **目标刊是否接收**：两家均判 Injury Epidemiology 会送审且 scope 对口，摘要 342 词、6 关键词、Vancouver 编号并含 4 条本刊自引、BMC Declarations、STROBE 在 Additional file 1、Methods 含 LLM 披露，6 表 5 图均被引用。两家均预期审稿人要求补 2014 年旗标敏感性、统一主要变化口径并清理若干小表述。

## 六、结论与下一步

- **门 B v2 复评结论**：2 家独立厂商完成复评（DeepSeek deepseek-v4-pro，与 v1 同厂商用于复评，Alibaba Qwen3.8-27B，v1 未使用的新厂商用于独立对抗），两家均 **Verdict = Minor revision** 且 **No P0 remains**，P0-1 与 v1 的 P1-1 至 P1-3、P2-1 至 P2-4 均判 FIXED。Zhipu glm-4-flash 两次 429 未取得回复，如实记录。按 `质量标准.md` 第八节第 4 条与第十三节，P0 清零由至少 2 家含至少 1 家新厂商确认，**门 B v2 P0 清零成立**。
- 新提 2 项 P1 未清零为 P1-A（DeepSeek，2014 年行业外对比剔除旗标敏感性）与 P1-B（Qwen，主要变化口径表述不一致），另采信 6 项 P2（DeepSeek P2-5、P2-6 与 Qwen P2-3、P2-4、P2-5、P2-6），DeepSeek P2-7 为可选。按第十三节，P1 须改完或写明理由，下一步做 v3 小修订统一口径并补 2014 旗标敏感性，随后重跑数字对账、STROBE、Additional file 1 与门 C、writing-gate，重渲染门 A 校样，再向至少 2 家厂商（含 1 家新厂商或 DeepSeek 复核）确认 P0 仍清零后进入终检与投稿准备。
- 本轮未改稿件正文与数据、未改公开仓库、未改 A 车道、未改投稿锁与投稿台账、未投稿、未推飞书。
