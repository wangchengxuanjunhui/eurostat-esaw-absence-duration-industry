# 门 B 对抗自审记录（退稿处理车道 R-01 · 改投 Injury Epidemiology · 英文升级稿 v3 确认复评）

- 日期：2026-12-28
- 审稿对象：`Manuscript_en_v3_InjuryEpidemiology.md`（518 行，95,992 字符，96,719 字节，SHA-256 `0f3c8ebc59cd4f319de8069c799b01e3d6a02072618e05d4c426147cb26f8ba1`），Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article 英文投稿主稿 v3，由 v2 按门 B v2 复评待修项修订而成。
- 依据：`00_运行手册.md` 第六节与第十节、`质量标准.md` 第七、八、九、十三节（修订稿复评至少 2 家独立厂商，其中至少 1 家与原审不同厂商，确认 P0 清零，P1 改完或写明理由）。
- 前审记录：`对抗自审_en_v1_InjuryEpidemiology.md`（v1 门 B，五家厂商，1 项 P0 与 3 项 P1、4 项 P2）与 `对抗自审_en_v2_InjuryEpidemiology.md`（v2 门 B 复评，DeepSeek 与 Alibaba Qwen 两家，No P0 remains，新提 P1-A 与 P1-B 及 6 项采信 P2）。
- 修订与门禁依据：`修订v3记录_en_2026-12-28.md`、`门A_逐页目检记录_en_v3_2026-12-28.md`。

## 一、审查厂商与调用记录

本轮五家不同厂商全部回复，其中 Moonshot、ByteDance、inclusionAI 三家未参与 v2 复评，满足并超过“至少 2 家含 1 家 v2 未参与厂商”的复评要求。

1. **DeepSeek deepseek-v4-pro**（复评兼对抗角色，v1 与 v2 已用厂商）：prompt 36,954 tokens，completion 16,659 tokens（reasoning 15,118），max_tokens 32,000，temperature 0.2，elapsed 233.5 秒，finish stop，requested_at 2026-12-28T13:16:48。原始回复 `gateB_en_v3_deepseek_raw.json`，文本 `gateB_en_v3_deepseek_text.txt`（6,004 字符）。Verdict = Minor revision，No P0 remains。
2. **Alibaba Qwen Qwen3.8-27B**（经 SiliconFlow，v2 复评厂商，验证兼对抗角色）：prompt 43,427 tokens，completion 33,659 tokens（reasoning 30,521），max_tokens 16,000，temperature 0.2，elapsed 1,609.8 秒，finish stop，requested_at 2026-12-28T13:16:48。原始回复 `gateB_en_v3_qwen_raw.json`，文本 `gateB_en_v3_qwen_text.txt`（10,300 字符）。Verdict = Minor revision，No P0 remains。
3. **Moonshot Kimi-K2.6**（经 SiliconFlow，v2 未参与厂商，独立对抗角色）：prompt 36,896 tokens，completion 15,186 tokens（reasoning 13,393），max_tokens 16,000，temperature 0.2，elapsed 534.1 秒，finish stop，requested_at 2026-12-28T13:16:48。原始回复 `gateB_en_v3_kimi_raw.json`，文本 `gateB_en_v3_kimi_text.txt`（6,803 字符）。Verdict = Major revision，1 项 P0（v3 公开仓库同步尚未完成）。
4. **ByteDance Seed-OSS-36B-Instruct**（经 SiliconFlow，v2 未参与厂商，验证角色）：prompt 43,552 tokens，completion 3,260 tokens（reasoning 1,732），max_tokens 12,000，temperature 0.2，elapsed 83.6 秒，finish stop，requested_at 2026-12-28T13:16:48。原始回复 `gateB_en_v3_seed_raw.json`，文本 `gateB_en_v3_seed_text.txt`（5,393 字符）。Verdict = Accept，No P0 remains。
5. **inclusionAI Ling-flash-2.0**（经 SiliconFlow，v2 未参与厂商，边界兼验证角色）：prompt 43,317 tokens，completion 2,905 tokens，max_tokens 12,000，temperature 0.2，elapsed 55.9 秒，finish stop，requested_at 2026-12-28T13:16:48。原始回复 `gateB_en_v3_ling_raw.json`，文本 `gateB_en_v3_ling_text.txt`（9,377 字符）。Verdict = Major revision，Problems 一节判 No P0 remains，但其 Verification 中题为 P0-1 的条目经逐项核对不成立，见第四节。

- 提示词 `gateB_en_v3_prompt_{deepseek,qwen,kimi,seed,ling}.txt`（各约 124,000 字符，含 v3 全文、Injury Epidemiology scope 与指南硬项、v2 门 B 待修项 P1-A 与 P1-B 及采信 P2、U7 新增结果、v3 门禁证据、公开仓库最新状态、四问与复评要求，通讯邮箱在提示词副本中脱敏 1 处，稿件文件未改）。
- 构建脚本 `_src/round013_absence_industry/build_gateB_en_v3_prompt.py`，调用脚本 `_src/round013_absence_industry/run_gateB_en_v3_all.py`（复用 `run_gateB_en_v1_vendor.py`），汇总脚本 `_src/round013_absence_industry/collect_gateB_en_v3_meta.py`，元数据 `gateB_en_v3_meta.json`，厂商可用性预检 `_src/round013_absence_industry/probe_vendors_v3.py`。

## 二、P0 判定与裁决

- **P0-S（Moonshot Kimi 提出，Alibaba Qwen 列为 P1-1，DeepSeek 列为 P2-3）**：v3 稿的 Data availability 声明写明派生数据、分析脚本、结果文件、补充表与带日期分析计划位于公开仓库 `https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry`，但本轮复审时仓库仍为 v2 同步后的 139 个 blob（2026-12-28T04:19:04Z 匿名回读核验 139/139 一致，13 个关键文件逐字节一致），尚未写入 v3 材料（v3 稿、Additional file 1 v3、STROBE v3、U7 脚本与结果、v3 修订记录、门 A v3 记录与本记录）。Kimi 判其为 P0（投稿前必须使声明为真），Qwen 判为 P1-1（同源，投稿前须完成同步与匿名回读）。
- 裁决：**采信为投稿前阻断项 P0-S**。该问题属于外部可验证动作而非稿件数据缺陷，但在公开仓库完成 v3 材料同步并经匿名无 token 回读一致之前，P0 未清零，按 `质量标准.md` 第八节与第九节不得投稿。修复路径为：v4 小修订定稿后同步公开仓库（含 v4 稿、Additional file 1、STROBE、U7 与 v4 校验脚本结果、修订与门 A/B 记录），匿名回读核验，更新 Data availability 相关记录，再向至少 2 家厂商确认 P0 清零。
- 其余四家对稿件正文与数据本身均判 No P0 remains（DeepSeek、Qwen、Seed、Ling）。Ling 在 Verification 中把“分析计划位置未在 Declarations 写明”标为 P0-1，经核对不成立：Data availability 声明已写明 “the dated analysis plan” 位于公开仓库，Methods L75 写明分析计划作为补充材料提供，仓库 139 个 blob 含 `docs/analysis_plan.md`，故该条不采信。
- 结论：稿件内容层面五家均未发现数据或算术类 P0，但 P0-S（公开仓库 v3 同步与回读核验）未完成，**门 B v3 的 P0 清零尚未成立，本轮不得投稿**。

## 三、v2 门 B 各项复核结果

| 编号 | v2 问题 | DeepSeek | Qwen | Kimi | Seed | Ling | 裁决 |
|---|---|---|---|---|---|---|---|
| P1-A | 2014 年行业外对比未报剔除旗标 BE、FR、NL 后的敏感性 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认已改毕，数字与 S9 及 Table 6 Panel B 一致 |
| P1-B | 主变化口径与敏感性口径不一致 | FIXED | FIXED | FIXED | FIXED | FIXED | 五家一致确认主规格 n=12（+0.50，CI −2.80 至 1.58，p=0.4802）与敏感性 n=15（+1.34，CI −2.43 至 3.33，p=0.6496）在摘要、Methods、Results、Discussion、Conclusions 与表 2、表 6 一致，数字未改 |
| P2-5 | 旧样本规则未定义 | FIXED | FIXED | FIXED | FIXED | FIXED | Methods L71 已定义并指向 Supplementary Table S5 |
| P2-6 | 极端国家剔除未按年份表述 | FIXED | FIXED | FIXED | FIXED | FIXED | 2014 年剔 LV 与 BG（n=16），2024 年仅剔 BG（n=17），各处一致 |
| Qwen P2-3 | NSO Malta 表注易误读 | FIXED | FIXED | FIXED | FIXED | FIXED | Table 6 表注写明分母为 4 天及以上四段之和并剔除 ≤3 天组 |
| Qwen P2-4 | 文献 [3] 版本与访问日期 | FIXED | FIXED | FIXED | FIXED | FIXED | L264 已补 Updated 25 September 2026 与 accessed 25 December 2026 |
| Qwen P2-5 | 0.95 阈值剔除国家数 | FIXED | FIXED | FIXED | FIXED | FIXED | L67 已改为 two to three countries（2014 年 3 国，2024 年 2 国） |
| Qwen P2-6 | 梯度措辞须指行业外对比排序 | FIXED | FIXED | FIXED | FIXED | FIXED | 摘要 L25 与 Discussion L186 明确指行业外对比排序 Spearman 0.8361，L192 说明非 share21 排序 0.6180 |

- v1 已确认修复的 P0-1、P1-1 至 P1-3、P2-1 至 P2-4 在 v3 仍有效：题名 31 国（2014）与 30 国（2024）一致，days-lost 表述为确定性敏感性范围并保留 calendar days 限定，稿首 Version 行与稿尾内部备注已删，数据可得性声明仍在（但 P0-S 的仓库 v3 同步待办）。Qwen P2-1（0.31 个百分点舍入误判）、P2-2（对 v2 原文的误读）与 P2-7（仓库文件存在）三项不采信结论维持。需更正的旧裁决：v2 记录称“v2 全文没有 NO in both years had sum7 = 0 的表述”经查不成立，v2 原文确有该句，v3 仍保留，实际数据需按第四节 P1-D 统一表述。

## 四、v3 复评新提问题逐条裁决

### （一）P1 级

1. **P1-C（DeepSeek P1-1 与 Qwen P1-3，采信，v4 措辞澄清，不改数字）**：Results L166 写“旧样本规则下（不要求国家 TOTAL 覆盖）剔除 2014 年旗标后中位数变号五个大类 A、D、E、J、P”，Discussion L200 写“剔除五国（AT、EL、RO、SI、SK）后中位变化在靠近零的三个大类 E、J、P 变号”，两处数字不同且未说明比较对象不同。核对 `results_stage2.json`、`results_v02_addendum.json` 与 `upgrade_U4_robustness.json`：旧规则下旗标剔除对照为 5 个大类（A、D、E、J、P），统一规则替换旧规则（剔除五国）对照为 3 个大类（E、J、P，旧新中位依次为 +0.08→−0.53、+0.39→−2.87、+0.33→−0.48），两者均属实但所指比较不同。裁决：采信为 P1-C，v4 在 Results 与 Discussion 写明各自比较对象（旗标剔除对照与旧规则到统一规则对照），不改任何数字。DeepSeek 另称 E、J、P 为“near-zero subset”并非完全相同对照，按上述核对处理。
2. **P1-D（Qwen P1-2，采信存在表述不统一，但 Qwen 的具体前提经面板核对部分不成立，v4 按冻结面板统一表述）**：Qwen 指 Results L132“DE in 2014 and NO in both years had sum7 = 0”与 Methods L112 及 Results L126 的列举不一致，并称其前提为 DE 与 HR 2014 年、NO 2024 年。核对冻结面板 `absence_industry_panel.csv` 的 TOTAL 行：sum7 = 0 的国家年实为 2014 年 DE、HR、NO 与 2024 年 NO 共四行，故“NO in both years”在数据上成立，Qwen 称其为回归不成立。真正缺陷是各处列举不完整且不一致：L132 漏 HR 2014，L112 与 L196 仅举 DE 2014 与 NO 2024，L126 与 L170、L493 在 EU27 语境中只列 EU 成员国 DE、HR 与旗标 BE、EL、FR、NL（NO 非 EU27 成员国，属语境正确）。裁决：采信为 P1-D 表述不统一，v4 将非 EU27 语境统一为“DE and HR and NO in 2014, and NO in 2024 had sum7 = 0（fully unspecified residual）”，EU27 语境保留只列 EU27 成员国并加注“among EU27 member states”，不改任何数字。

### （二）采信的 P2 级

1. **DeepSeek P2-1（采信，措辞更正）**：Methods L108 写“BE, EL, FR, NL, NO within the unified change sample”，核对 `upgrade_U4_robustness.json` 的统一变化样本为 15 个共同主样本国家，其中 2014 年旗标国家仅 BE、FR、NL，EL 与 NO 不在该样本内。v4 改为 BE、FR、NL。
2. **DeepSeek P2-2（采信，措辞澄清，不改数字）**：Methods 写“One month was taken as 30 days (D21-M1 about 21 to 30 days, M1-3 about 31 to 90 days, M3-6 about 91 to 180 days)”，但下界方案取 21、32、92、183 天。v4 增补一句说明下界与中点取值为预先固定的方案值（4、7、14、21、32、92、183 与 5、10、17、26、61、137、183），算术中点敏感性为 25.5、60.5、135.5 天，避免“区间边界”与“方案取值”混读。
3. **Kimi P2-a（采信，表注补齐）**：Table 6 Panel C 表注只写了 2014 年 EU27_2020 行七段加残差比 D_GE4 多 1 例（2,059,348 + 972,301 = 3,031,649 对 3,031,648），2024 年 2,669,432 + 111,536 = 2,780,968 比 D_GE4（2,780,969）少 1 例未提。v4 补对称表注。
4. **Kimi P2-b（采信，可选补注）**：Table 1 Panel B 显示 HR 与 RO 在 2024 年进入主样本而 2014 年未进入，样本流叙述可补一句说明面板国别并非完全稳定，供读者跟踪。
5. **Qwen P2-1（采信，表注定义澄清）**：Table 6 Panel A 的 Unflagged change (main) 在 0.80 与 0.85 阈值下 n 为 17 与 14，较含旗标样本 21 与 18 少 4 国而非 3 国。核对 `upgrade_U4_robustness.json` 阈值敏感性：0.80 与 0.85 下 EL 进入共同样本且 EL 为 2014 年旗标国，被排除的旗标国为 BE、EL、FR、NL 四国，0.90 与 0.95 下为 BE、FR、NL 三国。v4 在 Table 6 表注说明该列按各阈值样本剔除当年 2014 旗标国家，故 0.80 与 0.85 下为 4 国。
6. **Qwen P2-5（采信，术语统一）**：摘要、结论写 international organisations，Results 与表 4、表 5 写 extraterritorial organisations（NACE 标签）。v4 统一为 extraterritorial organisations。

### （三）不采信或无需改动

1. **Qwen P2-3（不采信，舍入表述）**：稿件写“shifts of at most 0.39 and 0.15 percentage points”。按冻结面板未舍入值复算，2024 年 share21 中位 0.476139，上界中位 0.477671，差 0.1532 个百分点，0.15 正确，显示两位小数相减得 0.16 属舍入级差异，不改。
2. **Qwen P2-2（不采信，规则已在补充表）**：L 大类 n=16 与 L68 n=12 差异源于两位编码资格包含 code D_GE4 ≥20 条件，Supplementary Table S7 表注已写明“country-year in the 2024 main sample, code coverage ratio at least 0.90, code D_GE4 at least 20, and at least 10 countries”，不是同一资格下的矛盾，主文可选加一句指向 S7 表注。
3. **Qwen P2-4（不采信，EU27 语境正确）**：EU27 语境句子写 BE、EL、FR、NL 为旗标国不列 NO，因 NO 非 EU27 成员国，L124 另句已列全部五国旗标（BE、EL、FR、NL、NO）。
4. **Seed P1-1（不采信）**：EU27_2020 2014 年七段合计与成员国合计差 8,136、残差差 −8,140，稿件 L170 已如实写明 JSON 文件未解释该差异，Seed 建议加“rounding”归因无数据文件支持，不引入未经证实的解释。
5. **Seed P1-2（不采信，已在文中）**：U 类小计数已在 Results L124（2024 年中位 D_GE4 低于 20 的仅 U 类，4.0，11 国中 9 国低于 20、7 国低于 10）、Table 6 Panel B 小计数行与 Limitations 写明。
6. **Seed P2-1（不采信，已在文中）**：Methods 写明 ESAW 记录 calendar days、不做 5/7 工作日换算，Limitations 写明 calendar days rather than working days or monetary costs。
7. **Ling P1-1（不采信）**：Ling 称 TOTAL 分母 +1.35 与主变化 +0.50 混淆，实际 Table 6 Panel B 该行明确标为 TOTAL denominator，主文 L136 先写主规格 +0.50，再写敏感性 +1.34，再写 TOTAL denominator +1.35，口径清楚。可选在 Table 6 行名补 sensitivity 字样，不属缺陷。
8. **Ling P1-2（不采信）**：Ling 称 Table 6 Panel B 列 T n=12 与 S9 的 n=6 无解释，核对 Table 6 Panel B 并无 T 行，n=12 是 Table 4 的 2024 年 T 类主截面结果，Supplementary Table S9 明确标注“T (not reportable)”，表注写明“section T has n = 6 and is outside the multiplicity family”。稿内一致，不属缺陷。
9. **Ling P2-1（不采信，已在文中）**：稿件已列中点方案 5、10、17、26、61、137、183 天与算术中点 25.5、60.5、135.5 天，D21-M1 取 26 天已写明。
10. **Ling P2-2（不采信）**：Ling 建议把 EU27 2014 差异解释为 rounding variance（0.26%），该差值在 JSON 文件中无说明，稿件如实写未解释即可，改写成舍入归因属编造解释。

## 五、四问回答摘要

1. **贡献一句话**：五家均认可稿件提供 Eurostat ESAW 缺勤时长数据可复现的描述性基准，含覆盖规则、未指明残差部分识别界、行业外对比、损失天数换算、断点旗标处理与两类外部基准，摘要、正文与表格自洽。Qwen 指出贡献真实但规模适中（公开表的高质量再分析），若 P1 关闭可接受 Q2 期刊。Seed 判 Accept。
2. **相对最笨合理基准的增量**：五家一致认为明显强于直接罗列 hsw_n2_04 计数或份额表，增量包括固定七段分母与覆盖规则、最坏情形部分识别界、避免自包含的行业外对比、天数换算、九类敏感性与 EU27 与马耳他外部核对。
3. **结论是否超出证据**：DeepSeek、Qwen、Kimi、Ling 均判不超证据，描述性生态学定位、不写发生率、风险、因果或预防优先排序，竞争性解释在 Limitations 写明。Seed 提一处轻微表述（把行业梯度与严重伤害类型相联系），但属与既有文献一致的讨论而非因果声称。DeepSeek 与 Qwen 指出的是措辞不一致（P1-C 与 P1-D），非结论越界。
4. **目标刊是否接收**：五家均判 Injury Epidemiology 会送审且 scope 对口，格式硬项达标（摘要 345 词、6 关键词、22 条 Vancouver 文献含 4 条本刊自引、BMC Declarations 八项、STROBE 为 S8、Methods 含 LLM 披露、6 表 5 图均引用）。Kimi 与 Qwen 均把公开仓库 v3 同步列为投稿前必办（P0-S）。DeepSeek、Qwen、Kimi 另提若干措辞与表注小修。

## 六、结论与下一步

- **门 B v3 确认复评结论**：五家不同厂商全部回复（DeepSeek、Alibaba Qwen、Moonshot Kimi、ByteDance Seed、inclusionAI Ling，其中后三家为 v2 未参与厂商）。稿件内容层面 DeepSeek、Qwen、Seed、Ling 四家均判 No P0 remains，v2 的 P1-A、P1-B 与六项采信 P2 五家一致判 FIXED。Moonshot Kimi 提 1 项 P0（P0-S，v3 材料尚未同步公开仓库），Alibaba Qwen 与 DeepSeek 同源提示，经裁决采信为投稿前阻断项。按 `质量标准.md` 第八节与第九节，**门 B v3 P0 清零尚未成立，不得投稿**。
- 新采信 P1 两项：P1-C（旧规则旗标剔除五类与旧规则到统一规则三类两种比较未写明，v4 措辞澄清）与 P1-D（sum7 = 0 国家年列举不一致，v4 按冻结面板统一为 2014 年 DE、HR、NO 与 2024 年 NO，EU27 语境加注）。采信 P2 六项（DeepSeek P2-1、P2-2，Kimi P2-a、P2-b，Qwen P2-1、P2-5），不采信项与理由见第四节。
- **下一步**：①v4 小修订落实 P1-C、P1-D 与采信 P2 的措辞与表注修正，不改任何数字。②重跑 check_numbers_en_v4、verify_strobe_v4、build/verify Additional file v4、writing_check 与 gate_text，重渲染并逐页目检门 A v4 校样。③同步公开仓库（v4 稿、Additional file 1 v4、STROBE v4、U7 与 v4 脚本结果、修订与门 A/B 记录）并匿名无 token 回读核验，清除 P0-S。④向至少 2 家厂商（含 1 家 v3 未参与厂商）做最终确认复评，确认 P0 清零且 P1 已改毕。⑤更新终检与投稿前检查记录，再按 Injury Epidemiology 流程投稿并拿稿号后上锁、记投稿台账、同步看板与 PROGRESS。
- 本轮未改 v3 稿件正文、原始数据、阶段 2 结果、旧版 v1 与 v2 稿、A 车道候选、投稿锁与投稿台账、公开仓库，未投稿未上锁。
