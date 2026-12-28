# 门 B 对抗自审记录（退稿处理车道 R-01 · 改投 Injury Epidemiology · 英文升级稿 v1）

- 日期：2026-12-28
- 审稿对象：`Manuscript_en_v1_InjuryEpidemiology.md`（524 行，93,044 字符，94,291 字节，SHA-256 `44003f546273bb110a5c3bfc25a3762cda6735980fb990cd3f5113dc4ede7c1e`），Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article 英文投稿主稿，2026-12-28 按退稿处理车道 R-01 改投升级而成。
- 依据：`00_运行手册.md` 第六节与第十节、`质量标准.md` 第七、八、九、十三节（门 B 对抗审稿不少于 3 家不同厂商独立作答，含对抗角色与复核角色，分歧逐条裁决，修订稿至少 2 家且含 1 家与原审不同厂商确认 P0 清零，P0 未清零不得投稿）。
- 前审记录：`对抗自审_v01.md`（2026-12-25，英文 v0.1，三家厂商，P0 四项与 P1 八项）与 `对抗自审_zh_v3.md`（2026-12-26，中文 v3，三家厂商，P0 清零，P1 两项）。本轮为改投 Injury Epidemiology 后 v1 的首次门 B 审查，须逐项核对前审 P0 与 P1 是否在 v1 解决。

## 一、审查厂商与调用记录

1. 对抗角色兼复评 deepseek-v4-pro（DeepSeek）：prompt 34,119 tokens，completion 15,446 tokens（reasoning 13,904），max_tokens 32,000，temperature 0.2，elapsed 287.8 秒，finish stop。原始回复 `gateB_en_v1_deepseek_raw.json`（6,900 字符），文本 `gateB_en_v1_deepseek_text.txt`。Verdict = Minor revision，No P0 remains。
2. 独立对抗角色 Moonshot Kimi-K2.6（经 SiliconFlow）：prompt 34,133 tokens，completion 16,698 tokens（reasoning 15,036），max_tokens 16,000，temperature 0.2，elapsed 607.1 秒，finish stop。原始回复 `gateB_en_v1_kimi_raw.json`（7,612 字符），文本 `gateB_en_v1_kimi_text.txt`。Verdict = Minor revision，保留 P0 一项（P0-1，数据可得性声明与仓库未同步不一致）。
3. 复核角色 ByteDance Seed-OSS-36B-Instruct（经 SiliconFlow）：prompt 40,276 tokens，completion 2,833 tokens（reasoning 1,160），max_tokens 12,000，temperature 0.2，elapsed 73.6 秒，finish stop。原始回复 `gateB_en_v1_seed_raw.json`（7,019 字符），文本 `gateB_en_v1_seed_text.txt`。Verdict = Accept，No P0 remains。
4. 独立对抗角色 inclusionAI Ling-flash-2.0（经 SiliconFlow）：prompt 40,123 tokens，completion 2,474 tokens，max_tokens 12,000，temperature 0.2，elapsed 44.3 秒，finish stop。原始回复 `gateB_en_v1_ling_raw.json`（9,833 字符），文本 `gateB_en_v1_ling_text.txt`。Verdict = Major revision，无 P0。
5. 独立第三方兼复核角色 Zhipu glm-4-flash：prompt 34,645 tokens，completion 879 tokens，max_tokens 8,000，temperature 0.2，elapsed 187.6 秒，finish stop。原始回复 `gateB_en_v1_zhipu_raw.json`（4,363 字符），文本 `gateB_en_v1_zhipu_text.txt`。Verdict = Accept，No P0 remains。注：该厂商前两次调用（11:53 与 11:55）返回 HTTP 429「该模型当前访问量过大，请您稍后再试」，第三次（12:03）成功，两次失败尝试如实记录。

- 提示词 `gateB_en_v1_prompt_{deepseek,kimi,seed,ling,zhipu}.txt`（各约 115,000 字符，含 v1 全文、Injury Epidemiology aims 与指南硬项、前审 P0 与 P1 项清单、研究摘要与门禁证据、四问与复评要求，通讯邮箱在提示词副本中脱敏，稿件文件未改）。
- 构建脚本 `_src/round013_absence_industry/build_gateB_en_v1_prompt.py`，调用脚本 `_src/round013_absence_industry/run_gateB_en_v1_vendor.py` 与 `run_gateB_en_v1_all.py`，汇总脚本 `collect_gateB_en_v1_meta.py`，元数据 `gateB_en_v1_meta.json`。五家分属 DeepSeek、Moonshot、ByteDance、inclusionAI、Zhipu 五个不同模型厂商。

## 二、P0 判定与裁决

- 五家中有四家明确「No P0 remains」（deepseek-v4-pro、Seed-OSS-36B-Instruct、Ling-flash-2.0、glm-4-flash），Moonshot Kimi-K2.6 提出 1 项 P0：Declarations 的 Availability of data and materials 写明 "Derived data, analysis scripts, result files, supplementary tables and the dated analysis plan are available in the public repository https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry (manuscript, docs, supplementary and results folders)"，而 `公开仓库同步_zh_v5.md` 与 `verify_repo_zhv5_result.json`（2026-12-27）显示仓库当前为 v0.4 与中文 v5 快照共 107 个 blob，本轮 v1 的 U1 至 U5 升级脚本与结果 JSON、英文 v1 稿、英文 Additional file 1（S1 至 S8）、英文 STROBE v1、门 A 与门 B 记录以及 check_numbers_en_v1 尚未上传，公开仓库同步 v1 仍是下一步待办。
- 裁决：采信为 **P0-1（投稿前必须修）**。理由：数据可得性声明声称 v1 派生数据与脚本在公开仓库可查，而仓库尚未包含 v1 升级材料，原样投稿构成不准确声明，违反 BMC 数据可得性要求与 `质量标准.md` 第九节第 5 条（公开仓库匿名回读一致）。修复路径：把 v1 全套材料同步到公开仓库并做匿名回读（tree blob SHA 全量对账与 contents 抽读），按仓库实际内容核对 Declarations 措辞，随后进入 v2 复评确认 P0 清零。
- 本轮门 B 结论：**存在 1 项 P0（P0-1）未清零，不得投稿**。按质量标准第八节，v2 修订稿须由至少 2 家独立厂商复评，其中至少 1 家未参与本轮的新厂商，确认 P0 清零后方可继续后续门禁。

## 三、分歧逐条裁决

1. **P0-1 数据可得性声明与公开仓库状态不一致（Kimi 提出）**。核对 Declarations 原文与仓库回读记录属实。裁决：采信为 P0-1，见第二节。
2. **题名国家数（deepseek P1-1，Kimi P1，Ling P2-4 误判 FIXED）**。v1 题名写 "across 21 economic sectors in 30 European countries, 2014 and 2024"，而 Methods 写明 2014 年含 31 国（含英国）、2024 年 30 国，摘要与结论也写 31 European countries in 2014 and 30 in 2024，Table 1 Panel A 同。裁决：采信为 **P1-1 必改**，题名改为 31 European countries in 2014 and 30 in 2024 或 up to 31 European countries。Ling 的 FIXED 判断与稿件不符，不采信。
3. **days-lost 方案表述与 midpoint 标签（deepseek P1-2）**。核对 Methods 句 "the unobserved individual durations lie between the two schemes" 与 Table 3 表注 "the true total lies between the schemes" 属实。下限方案取各段下限（4、7、14、21、32、92、183 天），预设中点方案在第 4 至 6 段取 26、61、137 天，与按 30 天月换算的算术中点 25.5、60.5、135.5 略有四舍五入差，稿件已报告算术中点敏感性（比值 0.9932 与 0.9933，长期段天数占比中位差 −0.11 个百分点），且开放段在两方案都取 183 天下限。裁决：采信为 **P1-2 必改**，把 lie between 改为两方案给出确定性敏感性范围并非严格上下界，把 midpoint scheme 说明为预设近似中点，写明开放段取下限故两方案对开放段保守，不改变数值。
4. **行业外对照跨行业非独立与 BH 校正（deepseek P2-1）**。核对 21 个行业的行业外对照共享同国同年其余 20 个行业合计，彼此不独立，稿件以 Wilcoxon 加 BH 为主检验并标注探索性，未说明依赖结构。裁决：采信为 **P2-1 可选改进**，在 Methods 或 Limitations 加一句 BH 在负依赖下为近似控制，结果按探索性解释。
5. **2014 与 2024 两年选择理由（deepseek P2-2，Kimi P2）**。核对 Methods 仅写 "The years 2014 and 2024 were analysed"，未写理由。裁决：采信为 **P2-2 可选改进**，加一句 2024 为最新可得年、2014 为十年前对照。
6. **EU27_2020 2014 行 1 例舍入差（deepseek P2-3）**。核对 Table 6 Panel C：2,059,348 加 972,301 等于 3,031,649，对 D_GE4 3,031,648 差 1 例，属舍入量级。裁决：采信为 **P2-3 可选改进**，表注补一句该 1 例差为舍入量级。稿件已就成员国加总差 +8,136 与 −8,140 在 Results 与 Limitations 写明未在数据文件中解释，见第 12 条。
7. **stable sector gradient 措辞（Seed P1 建议）**。核对摘要与 Principal findings 用 stable，2014 对 2024 行业外对照中位 Spearman 0.8361，属中高相关。裁决：**P2 可选措辞**，可把摘要 stable 改 broadly similar，不构成阻断。
8. **Seed P1-2 称结论未提高度检验无显著变化**。核对 Conclusions 已写 "under a unified sample rule no sector change passed multiplicity adjustment"，Discussion Principal findings 同。裁决：不采信，属模型误读。
9. **Seed P1-3 称 Results 未说明 calendar days**。核对 Methods 已写 "ESAW records calendar days of absence" 与 "no 5/7 working-day conversion or monetary valuation was applied"，Table 3 表注也写明 Calendar days。裁决：部分采信为 **P2-4 可选**，在 Results days-lost 段首句加 calendar days 限定即可，不阻断。
10. **Seed P1-1 覆盖阈值需引文献支持**。核对 Methods 第 69 行已有 0.90 阈值理由，Table 6 Panel A 有四阈值敏感性，Background 与 Methods 已引 ESAW 方法学 [2]。裁决：不采信为必改，可顺带指向 [2]（P2 可选）。
11. **Ling P1 称极端国家留在主结果使中位偏斜**。核对 Results 已写 "Excluding the two extreme countries LV and BG gave medians of 40.36% in 2014 (n = 16) and 46.99% in 2024 (n = 17), so the national medians did not depend on these two values"，Table 6 Panel B 列剔除敏感性。裁决：不采信，属误读，主样本维持原规则。
12. **Ling P1 称残差界窄只因 12/18 国零残差未强调**。核对 Results 已写 "In each year, 12 of the 18 main-sample countries had zero residual, so their bounds equalled the point estimate"，并列出 CZ、SE、LV 2024 等主样本外宽界例。裁决：不采信，属误读。
13. **Ling P1 称 EU27 2014 差 8,136 与 −8,140 未标为未解释异常**。核对 Results 写 "a difference that the JSON file does not explain"，Limitations 写 "could not be fully reconciled ... not documented in the data file"。裁决：不采信，已写明。deepseek 的 1 例差另列 P2-3。
14. **Ling P1 称 0.90 阈值缺理由与非预注册**。核对 Methods 第 69 行有阈值理由与四阈值敏感性，第 77 行写 dated internal analysis plan 且 not registered in a public registry，Ling 自己也承认非期刊要求。裁决：不采信为 P1。
15. **Ling 称 Table 4 Panel B 的 85.05% 只对中点方案成立**。核对 2024 年下限方案长期段天数占比中位 85.05%、中点方案 86.65%（Table 3 Panel A 与 Results 第 154 行），稿件并无 Table 4 Panel B 的该数字。裁决：不采信，属误读与虚构表位。
16. **Ling P2 开放段 183 天与断点旗标排除理由**。核对 Methods 与 Results 均已写明开放段在两方案取下限 183 天、2014 年 BE、FR、NL 三国在全部行业与严重度单元格带 b 旗标。裁决：不采信，已写明。
17. **Zhipu P1 泛化建议（偏倚与局限讨论不足、监测与预防含义讨论不足）及其 P0-1 表述**。核对稿件有 Methods 的 Study size, bias and missing data 小节、Discussion 的 Limitations 段共九类偏倚与局限、Implications for injury surveillance and prevention 整节。Zhipu 还把 rest-of-industry contrast 误说成 conventional contrast 为主对照。裁决：不采信，属模型泛化误读。
18. **Kimi P1 内部工作备注遗留（稿首 Version 行与稿尾 Internal working version 行）**。核对 L1 与 L524 确为内部溯源备注，L524 列内部文件路径。裁决：采信为 **P1-3 必改**，v2 删除稿首 Version 行与稿尾内部备注，迁入内部文档，删除行 1 后重锚 STROBE 行号并重跑 verify_strobe 与数字对账。此条与门 A 记下的非阻断提醒一致。

## 四、四问回答摘要

1. 贡献一句话：五家均认为稿件提供 2014 年 31 国与 2024 年 30 国、21 个 NACE 一级行业非致死职业事故长期缺勤份额（share21）的协调口径描述，并配以覆盖率规则、残差部分识别界、每百起事故损失天数换算、同国同年行业外对照、EU27 外部基准与马耳他独立验证，贡献由表 1 至表 6 与图 1 至图 5 支撑。
2. 相对最笨合理基准的增量：五家均认可明显强于直接罗列 hsw_n2_04 计数或份额表。deepseek 指出原始份额表在 S1 至 S7 而非主表。Ling 指出未量化行业外对照相对常规对照的增量，稿件已报两者 Spearman 0.9961 与中位绝对差 0.16 个百分点。
3. 结论是否超出证据：五家均认可稿件限定为描述性生态学分析，不作发生率、个体风险、因果或预防优先级推断。deepseek 指出 days-lost 的 lie between 表述过强（列为 P1-2）。Seed 建议 stable 改 broadly similar（列为 P2）。
4. 目标刊是否接收：五家均认为主题与 Injury Epidemiology aims 的 magnitude、distribution、outcomes 与 workplace 环境对得上，期刊硬项基本符合（摘要 341 至 343 词不超过 350，结构为 Background、Methods、Results、Conclusions，关键词 6 个，22 条 Vancouver 文献含 4 条本刊自引，BMC Declarations，STROBE 在 S8，Methods 有 LLM 使用披露）。审稿人会要求公开仓库同步 v1、修正题名国家数与删除内部备注。

## 五、待修项（按优先级）

- **P0-1** 公开仓库同步 v1 全套材料（英文 v1 稿、英文 Additional file 1 的 S1 至 S8、STROBE v1、upgrade_U1 至 U5 脚本与结果 JSON、check_numbers_en_v1.py 与结果、门 A 与门 B 记录等），匿名回读一致，并按仓库实际内容核对 Declarations 措辞。v2 复评确认清零。
- **P1-1** 题名国家数改为 31 European countries in 2014 and 30 in 2024 或 up to 31 European countries。
- **P1-2** days-lost 方案表述与 midpoint 标签修正：删去 lie between 两处表述，写明两方案为确定性敏感性范围且对开放段均保守，midpoint 为预设近似中点（算术中点 25.5、60.5、135.5 与算术中点敏感性已报）。
- **P1-3** 删除稿首 Version 注释行与稿尾 Internal working version 行，迁入内部文档，重锚 STROBE 行号并重跑 verify_strobe 与数字对账。
- **P2-1** Methods 或 Limitations 补一句行业外对照跨行业不独立、BH 按近似控制与探索性解释。
- **P2-2** 补一句 2014 与 2024 的选择理由。
- **P2-3** Table 6 表注补 EU27_2020 2014 行 1 例舍入差，可选把 stable 改 broadly similar。
- **P2-4** Results days-lost 段加 calendar days 限定，可选在阈值理由处指向 [2]。

## 六、结论与下一步

- 门 B 首轮（v1）：五家不同厂商独立作答（DeepSeek、Moonshot、ByteDance、inclusionAI、Zhipu），含对抗角色与复核角色，分歧已逐条裁决。结论为 1 项 P0 未清零，P1 三项，P2 四项。按 `质量标准.md` 第八、九、十三节，门 B 未过，不得投稿。
- 下一步：按 P0-1 与 P1-1 至 P1-3 修订 v2，同步采纳 P2 表述，重跑 check_numbers_en_v1、verify_strobe、gate_text 门 C、writing-gate、paper_quality_gate 与门 A 校样，随后做 Gate B v2 复评（至少 2 家独立厂商，含至少 1 家未参与本轮的新厂商）确认 P0 清零。
- 本轮未改稿件正文与数据、未改 U1 至 U5 结果、未改公开仓库、未改 A 车道、未改投稿锁与投稿台账、未投稿、未推飞书。
