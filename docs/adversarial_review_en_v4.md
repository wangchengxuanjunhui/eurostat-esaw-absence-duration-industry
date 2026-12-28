# 门 B 对抗自审记录（退稿处理车道 R-01 · 改投 Injury Epidemiology · 英文升级稿 v4 最终确认复评）

- 日期：2026-12-28
- 审稿对象：`Manuscript_en_v4_InjuryEpidemiology.md`（518 行，97,691 字符，98,430 字节 LF，SHA-256 `5f8fa4ef119ab4fe240365a35d954f484bce838673d7745eaa6349c1e8fc3587`），Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article 英文投稿主稿 v4，由 v3 按门 B v3 的 P1-C、P1-D 与六项采信 P2 修订而成，数字未改。
- 依据：`00_运行手册.md` 第六节与第十节、`质量标准.md` 第七、八、九、十三节（修订稿复评至少 2 家独立厂商，其中至少 1 家与原审不同厂商，确认 P0 清零，P1 改完或写明理由）。
- 前审记录：`对抗自审_en_v1_InjuryEpidemiology.md`（v1 门 B，五家厂商，1 项 P0 与 3 项 P1、4 项 P2）、`对抗自审_en_v2_InjuryEpidemiology.md`（v2 门 B 复评，DeepSeek 与 Alibaba Qwen 两家，No P0 remains，新提 P1-A 与 P1-B 及 6 项采信 P2）与 `对抗自审_en_v3_InjuryEpidemiology.md`（v3 门 B 复评，五家厂商，判 P0-S 未清与 P1-C、P1-D 及 6 项采信 P2）。
- 修订与门禁依据：`修订v4记录_en_2026-12-28.md`、`门A_逐页目检记录_en_v4_2026-12-28.md`、`公开仓库同步_en_v4_2026-12-28.md`。

## 一、审查厂商与调用记录

本轮四家不同厂商全部给出实质回复，其中 Zhipu glm-4-flash 未参与 v2 与 v3 复评，满足并超过“至少 2 家含 1 家 v3 未参与厂商”的最终确认复评要求。ByteDance Seed-OSS-36B-Instruct 两次调用均返回空文本（finish stop，completion 1,464 与 1,191 tokens，content 0 字符），无实质审稿意见，如实记录且不计入统计。

1. **DeepSeek deepseek-v4-pro**（复评兼对抗角色，v1、v2、v3 已用厂商）：prompt 38,379 tokens，completion 27,059 tokens（reasoning 25,130），max_tokens 32,000，temperature 0.2，elapsed 615.1 秒，finish stop，requested_at 2026-12-28T14:04:19。原始回复 `gateB_en_v4_deepseek_raw.json`，文本 `gateB_en_v4_deepseek_text.txt`（7,565 字符）。Verdict = Minor revision (before submission)，No P0 remains，1 项 P1（P1-A）与 3 项 P2。
2. **Alibaba Qwen Qwen3.8-27B**（经 SiliconFlow，v2、v3 复评厂商，验证兼对抗角色）：prompt 44,836 tokens，completion 22,893 tokens（reasoning 20,529），max_tokens 16,000，temperature 0.2，elapsed 753.0 秒，finish stop，requested_at 2026-12-28T14:04:19。原始回复 `gateB_en_v4_qwen_raw.json`，文本 `gateB_en_v4_qwen_text.txt`（8,406 字符）。Verdict = Accept，No P0 remains，P1 无，2 项 P2。
3. **Moonshot Kimi-K2.6**（经 SiliconFlow，v1、v3 已用厂商，独立对抗角色，v3 曾提 P0-S）：prompt 38,224 tokens，completion 21,937 tokens（reasoning 20,609），max_tokens 16,000，temperature 0.2，elapsed 721.0 秒，finish stop，requested_at 2026-12-28T14:04:19。原始回复 `gateB_en_v4_kimi_raw.json`，文本 `gateB_en_v4_kimi_text.txt`（5,265 字符）。Verdict = Minor revision (before submission)，No P0 remains，P1 无，3 项 P2。
4. **Zhipu glm-4-flash**（v1 已用厂商，v2 与 v3 均未参与，独立对抗兼验证角色）：prompt 38,826 tokens，completion 767 tokens，max_tokens 8,000，temperature 0.2，elapsed 143.6 秒，finish stop，requested_at 2026-12-28T14:04:19。原始回复 `gateB_en_v4_zhipu_raw.json`，文本 `gateB_en_v4_zhipu_text.txt`（3,732 字符）。Verdict = Accept，No P0 remains，2 条一般性 P1 建议与 1 条 P2 建议。
5. **ByteDance Seed-OSS-36B-Instruct**（经 SiliconFlow，v1、v3 已用厂商，验证角色）：首次调用 elapsed 42.8 秒，completion 1,464 tokens，content 0 字符，重试调用 elapsed 36.1 秒，completion 1,191 tokens，content 0 字符，finish stop，重试后仍为空文本，记为无回复，不计入统计。

- 提示词 `gateB_en_v4_prompt_{deepseek,qwen,kimi,zhipu,seed}.txt`（各约 128,400 至 128,900 字符，含 v4 全文、Injury Epidemiology scope 与指南硬项、v3 门 B 待修项 P0-S、P1-C、P1-D 与六项采信 P2、v4 门禁证据、公开仓库 v4 同步与匿名回读状态、四问与复评要求，通讯邮箱在提示词副本中脱敏 1 处，稿件文件未改）。
- 构建脚本 `_src/round013_absence_industry/build_gateB_en_v4_prompt.py`，调用脚本 `_src/round013_absence_industry/run_gateB_en_v4_all.py`（复用 `run_gateB_en_v1_vendor.py`），汇总脚本 `_src/round013_absence_industry/collect_gateB_en_v4_meta.py`，元数据 `gateB_en_v4_meta.json`，厂商可用性预检 `_src/round013_absence_industry/probe_vendors_v3.py`（本轮六家均预检连通）。
- 本轮重跑 `check_numbers_en_v4.py` 439 项检查 0 失败，摘要 345 词（含 4 个标签 349 tokens），v4 稿件 SHA-256 未变。

## 二、P0 判定与裁决

- 四家实质回复厂商 DeepSeek、Qwen、Kimi、Zhipu 均明确判 **No P0 remains**。Zhipu glm-4-flash 未参与 v2 与 v3 复评，构成 v3 未参与厂商。按 `质量标准.md` 第八节第 4 条与第九节第 4 条，修订稿复评至少 2 家且含 1 家新厂商确认 P0 清零，本轮 4 家含 1 家新厂商确认，**门 B v4 的 P0 清零成立**。
- **P0-S（v3 门 B 的公开仓库阻断项）**：四家一致判 FIXED。Data availability 声明 L226 至 L228 写明仓库 URL 与 manuscript、docs、supplementary、results 四个文件夹及带日期分析计划，与仓库 167 blob、匿名无 token 回读 167/167 blob SHA 一致、19 个关键文件 contents API 逐字节一致、VERDICT PASS 相符，声明未写入仓库中不存在的内容。
- Seed 两次空回复无实质意见，四家均明确 No P0 remains，判定不受影响。

## 三、v3 门 B 各项复核结果

| 编号 | v3 问题 | DeepSeek | Qwen | Kimi | Zhipu | 裁决 |
|---|---|---|---|---|---|---|
| P0-S | v3 材料未同步公开仓库 | FIXED | FIXED | FIXED | FIXED | 四家一致确认已同步至 167 blob 并匿名回读一致 |
| P1-C | 旧规则旗标剔除与旧规则到统一规则两类比较未区分 | FIXED | FIXED | FIXED | FIXED | 四家一致确认 Results L166 与 Discussion L200 已区分，三类比较数字一致 |
| P1-D | sum7 = 0 国家年列举不一致 | FIXED | FIXED | FIXED | FIXED | 四家一致确认非 EU27 语境统一为 2014 年 DE、HR、NO 与 2024 年 NO，EU27 语境加注并保留 EU 成员国，未改数字 |
| DeepSeek P2-1 | 统一变化样本旗标国误列 EL、NO | FIXED | FIXED | FIXED | FIXED | Methods L108 已改为 BE、FR、NL |
| DeepSeek P2-2 | 30 天月份标签与预设天数取值混读 | FIXED | FIXED | FIXED | FIXED | L98 已标 for the band labels 并写明预设下界与中点取值，算术中点敏感性保留 |
| Kimi P2-a | Table 6 Panel C 表注缺 2024 年对称舍入差 | FIXED | FIXED | FIXED | FIXED | L493 已补 2,669,432 + 111,536 = 2,780,968 比 2,780,969 少 1 例 |
| Kimi P2-b | 样本国家集年度差异未说明 | FIXED | FIXED | FIXED | FIXED | L122 已补 DE、HR、RO 仅 2024 与 HU、LV、UK 仅 2014 的说明 |
| Qwen P2-1 | Table 6 Panel A 未旗标列剔除国数未说明 | FIXED | FIXED | FIXED | FIXED | L493 已说明 0.80 与 0.85 下 4 国、0.90 与 0.95 下 3 国 |
| Qwen P2-5 | international 与 extraterritorial organisations 混用 | FIXED | FIXED | FIXED | FIXED | 摘要 L23 与结论 L212 统一为 extraterritorial organisations，全文无 international organisations |

- v1 与 v2 已确认修复的 P0-1、P1-1 至 P1-3、P2-1 至 P2-4 与 v2 的 P1-A、P1-B、DeepSeek P2-5、P2-6、Qwen P2-3、P2-4、P2-5、P2-6 在 v4 仍有效：四家均确认题名 31 国（2014）与 30 国（2024）一致、days-lost 表述与 calendar days 限定保留、无稿首 Version 行与稿尾内部备注、U7 旗标敏感性仍在、主变化与敏感性标注一致。
- 算术抽检：四家复算的 EU27 份额与界（44.08%、41.92%、0.6793、0.9599、29.94%、62.01%、40.24%、44.25%）、两年度 ±1 例舍入差（3,031,649 对 3,031,648，2,780,968 对 2,780,969）、Malta 比例（27.30%、27.59%、27.87%、27.55%）、样本数（18+13=31、18+12=30、15 个共同、主规格 12 国）、逐对计数（163+135+38=336，194+141+17=352）均与稿件一致。四家均称未发现新的数字矛盾或算术错误，v4 未改任何数字。

## 四、v4 复评新提问题逐条裁决

### （一）P1 级

1. **P1-A（DeepSeek P1，采信，v5 措辞修正，不改数字）**：Methods L108 把 unspecified-duration thresholds of 10%, 20% and 25% 写成 “in place of the coverage rule”，DeepSeek 指出 coverage = sum7/D_GE4，20% 残差阈值等价于 coverage ≥0.80，与 Results L164 和 Table 6 Panel B 的 “did not change the sample (18 countries each year)” 及 Table 6 Panel A 的 0.80 阈值 23 国并列时构成表观矛盾。核对 `upgrade_U4_robustness.py` 第 400 至 408 行与 `upgrade_U4_robustness.json` 的 `residual_threshold_sensitivity`：三项阈值均在主样本内附加筛选（elig_090 == 1 且 unspecified_share <= thr），并非替代 0.90 覆盖规则，因此结果 n = 18、中位 share21 40.36% 与 47.61% 不变，原因是主样本最大未指明份额为 2014 年 LV 9.33% 与 2024 年 DK 7.02%。真正的缺陷是 Methods 与 Results 的口径描述与计算不符。裁决：采信为 P1-A，v5 把 Methods L108、Results L164、Table 6 Panel B 行名与表注改为“在主样本内附加未指明时长份额上限 10%、20%、25% 的检查”，明确它叠加在 0.90 覆盖规则之上，数字与结果不变。

### （二）采信的 P2 级（v5 一并落实）

1. **P2-A（DeepSeek P2-1，采信）**：Table 3 Panel C 行 “Median change in days per 100 accidents, 15 common countries, pp” 单位为 pp，但该量是天数而非百分点，正文 L152 用 days 正确。v5 把该行单位改为 days。
2. **P2-B（DeepSeek P2-2，采信为措辞澄清）**：lower-bound 方案对 M1-3 与 M3-6 取 32 与 92 天，高于稿件自身区间标签的下缘 31 与 91 天，与 “conservative lower-bound” 字面存在出入。核对 L98 已写明预设值提前固定（4、7、14、21、32、92、183 天）。v5 在 Methods L98 与 Table 3 表注补一句说明 lower-bound 方案是预设映射，M1-3 与 M3-6 取 32 与 92 天而非区间端点，不改数字。
3. **P2-C（DeepSeek P2-3，采信为措辞澄清）**：“as reflected in the ESAW methodology [2]” 把 0.90 阈值归到 ESAW 方法学文献，超出该文献支持范围。v5 改写为 0.90 阈值是分析计划预设选择，ESAW 方法学文献 [2] 仅用于说明未指明残差类别无法拆分为长段与短段。
4. **P2-D（Qwen P2-1，采信）**：Results L142 把 O 类 +1.19 列入 “Negative median contrasts” 句，且未列 S 类 +1.96。核对 Table 4：O 为 +1.19、S 为 +1.96，二者均为正，21 个可报告大类为正 12 个（B、T、A、L、F、H、R、K、J、E、S、O）与负 9 个（I、G、Q、C、N、M、D、U、P），L142 句只列 20 个并把 O 错放负向句，紧随其后句的 8 个正向零外区间含 S 与 3 个负向不含 O 可互为佐证。裁决：采信为 P2-D，v5 改正 L142 列举（S 与 O 归入正向余列，负向句止于 P），Table 4 数字不动。
5. **P2-E（Kimi P2-1，采信为可选改进）**：Data availability 声明补写分析计划路径 docs/analysis_plan.md 便于定位，仓库已含该文件，v5 补入。

### （三）不采信或无需改动

1. **Qwen P2-2（不采信，舍入可接受）**：摘要 0.84 为 0.8361 的两位小数舍入，正文与表格用 0.8361，不改。
2. **Kimi P2-2（不采信，已在文中）**：U 类小计数已在 Results L124（2024 年中位 D_GE4 仅 U 类 4.0，11 国中 9 国低于 20、7 国低于 10）、L142（U 类 CI −27.57 至 28.01，n = 11）与 Limitations 写明，Table 4 表注写明最小 n = 10，不另加脚注。
3. **Kimi P2-3（不采信，已在文中）**：阈值选择的不确定性已在 Limitations L112（the choice of coverage threshold and denominator）、Results 阈值段与 Table 6 Panel A 阈值敏感性及排序相关写明，不另加句。
4. **Zhipu 两条 P1 与一条 P2（不采信，无具体可核对缺陷）**：Zhipu 未给出具体文本或数字矛盾，仅建议进一步讨论天数换算局限与预防政策含义。稿件 L98 已写明确定性映射、预设方案与不含发生率及经济成本，Limitations L112 写明 band-to-days 假设，Discussion 已有 measurement and reporting implications 与 monitoring and prevention implications 两节，无需另行改动。
5. **Seed 空回复（如实记录）**：两次调用 content 均为 0 字符，无审稿意见可裁决，既不作正向也不作负向意见计入。

## 五、四问回答摘要

1. **贡献一句话**：四家均认可稿件提供 Eurostat ESAW 长期缺勤份额的透明可复现描述性基准，含固定七段分母与覆盖规则、未指明残差部分识别界、行业外对比、天数换算、九组敏感性与 EU27 及 NSO Malta 外部基准。Qwen 指出贡献为单表高质量描述性生态学分析，规模适中但真实。DeepSeek 认为贡献恰当地限定在记录事故构成上。
2. **相对最笨合理基准的增量**：四家一致认为明显强于直接罗列 hsw_n2_04 计数或 share21 表。DeepSeek 认可 within-country-year rest-of-industry contrast 作为主对比并说明常规对比因共享分子分母而降为次级。Kimi 认为增量是测量严谨性与协调化，而非新数据。Qwen 认可九组敏感性与两个外部基准，指出整体仍是单表生态学分析。
3. **结论是否超出证据**：四家均判不超证据。Qwen 指出国家变化 p = 0.4802、0.6496、0.5701 全不显著，行业变化无 BH q 低于 0.05（最小 0.5762），天数方案标为确定性映射，界为最坏情形范围而非置信区间。Kimi 认可稿件把结果定位为记录事故构成、不写发生率或风险、不做趋势声称，竞争性解释完整，两个横截面不当趋势。DeepSeek 指出稿件未越界，唯 P1-A 属口径描述矛盾但不推翻主结论。Zhipu 认可结论在证据内。
4. **目标刊是否接收**：四家均判 Injury Epidemiology scope 对口且格式硬项达标（摘要 345 词四标签、6 个关键词、22 条 Vancouver 文献含 4 条本刊自引、BMC Declarations 八项、STROBE 为 S8、Methods 含 LLM 披露、6 表 5 图均被引用）。Qwen 与 Zhipu 判 Accept，Kimi 与 DeepSeek 判 Minor revision（DeepSeek 仅因 P1-A，Kimi 无 P1 且仅 3 项 P2）。

## 六、结论与下一步

- **门 B v4 最终确认复评结论**：四家不同厂商实质回复（DeepSeek、Alibaba Qwen、Moonshot Kimi、Zhipu GLM），其中 Zhipu glm-4-flash 未参与 v2 与 v3 复评，另 Seed 两次空回复如实记录。四家均明确判 No P0 remains，v3 的 P0-S、P1-C、P1-D 与六项采信 P2 四家一致判 FIXED。按 `质量标准.md` 第八节第 4 条与第九节第 4 条，**门 B v4 的 P0 清零成立**。
- 新采信 P1-A 一项（未指明时长阈值口径与 U4 计算不符）与 P2-A 至 P2-E 五项，均为文字、表注或单位层面的修正，不涉及数字与结论。按 `质量标准.md` 第九节第 4 条，P1 未改完须写明理由，本轮的 P1-A 为 v4 确认轮新发现，理由即为交付前必须在 v5 措辞修正中改正，且不改变任何数字或结论。
- **下一步**：①v5 措辞微修落实 P1-A 与 P2-A 至 P2-E（Methods L108、Results L164、Table 6 Panel B、Methods L98 与 Table 3 表注、Methods L67、Results L142、Data availability 路径），不改任何数字。②重跑 check_numbers_en_v5、verify_strobe_v5、build 与 verify Additional file v5、writing_check、gate_text，重渲染并逐页目检门 A v5 校样。③同步公开仓库 v5 并匿名无 token 回读一致。④按规则做至少 2 家含 1 家不同厂商的 v5 定稿确认 P0 仍清零，随后更新终检与投稿前检查记录，按 Injury Epidemiology 流程投稿并在拿稿号后立即上锁、记投稿台账、追加 PROGRESS.md 与同步看板 T-0086。
- 本轮未改 v4 稿件正文、原始数据、阶段 2 结果、旧版 v1 至 v3 稿、A 车道候选、投稿锁与投稿台账、公开仓库，未投稿未上锁。
