# AI使用记录（Manuscript_en_v7_InjuryEpidemiology.md）

- 稿件：欧洲 31 国（2014 年）与 30 国（2024 年）21 个 NACE 一级行业非致死职业事故长期缺勤构成与差异，描述性生态学分析
- 目标刊：Injury Epidemiology（Research article）
- 记录日期：2026-12-31
- 对应当前稿：Manuscript_en_v7_InjuryEpidemiology.md（518 行、98,655 字符、99,391 字节、SHA-256 86c6819bfcad3e45d82bda48d0e6070985aa091b1d533818bda541270242af5b）

| 用途 | 工具或模型与版本 | 输入与产出 | 人工核验方式与结果 | 是否用于稿件 |
|---|---|---|---|---|
| 文献检索与阅读 | paper_search、paper_get、cite_verify、retraction_check（Crossref、OpenAlex、Europe PMC、PubMed） | 22 条参考文献的题录、DOI、卷期页与撤稿状态，4 条 Injury Epidemiology 本刊自引 Lundstrom 2023、Thern 2025、Al-Hajj 2025、Purola 2022 | 逐条经 cite_verify 与 retraction_check 核验，4 条本刊自引全部通过，未发现编造条目，记录在本刊自引检索与核验.md | 是，作为 L262 至 L283 参考文献 |
| 代码与统计 | AI 辅助撰写分析代码草稿，Python 3.14.7，脚本 upgrade_U1 至 U7、check_numbers_en_v7.py 等 | 面板复算、部分识别界、天数换算、bootstrap、敏感性分析与数字对账脚本 | check_numbers_en_v7.py 468 项断言 0 失败，verify_strobe_v7.py 463 项断言 0 失败，verify_additional_file_v6.py 418 项断言 0 失败，门 C FAIL 0 与 WARN 0，记录在作者可复核脚本中 | 是，脚本与结果文件在公开仓库 |
| 图表 | Python 绘图脚本（figures 目录），600 dpi TIFF 与 PNG，Figure 1 至 Figure 5 源 CSV | 样本流程与完整性图、国家份额图、国家变化图、行业份额图、行业对比图 | 图数据与冻结结果文件逐项复算，600 dpi 检查，门 A v7 校样 42 页逐页目检通过（行号 1 至 972，15 个表对象，6 个 OMML 节点），记录在 门A_逐页目检记录_en_v7_2026-12-31.md | 是 |
| 文字润色与翻译 | AI 辅助语言编辑与英文改写，具体模型不作唯一归因，输出由作者与独立模型复核 | 中英文稿与投稿信的语言编辑、摘要与正文可读性整理 | 稿件在 Methods L114 与 Declarations L256 披露 AI 辅助用于语言编辑与部分分析代码草稿，所有估计经作者核验并由作者承担责任。writing_check 通过，gate_text FAIL 0 与 WARN 0，writing-gate 主稿 AI 率 62.1 low 判 PASS_WITH_WARN 非阻断，防御性命中 2 非阻断 | 是，已在稿件披露 |
| 独立对抗审稿 | DeepSeek deepseek-v4-pro、Moonshot Kimi-K2.6、Zhipu GLM-5.3、Alibaba Qwen3.6-35B-A3B、inclusionAI Ling-flash-2.0、ByteDance Seed-OSS-36B-Instruct 等不同厂商模型 | v1 至 v6 六轮门 B 对抗与复核，原始回复与元数据存 gateB_en_v1_meta.json 至 gateB_en_v6_meta.json。v7 只改作者字段，沿用 v6 五家一致 No P0 remains 结论，记录在 投稿前检查记录_InjuryEpidemiology_v7_2026-12-31.md 第四节 | 每轮 3 至 5 家不同厂商独立作答，v6 定稿确认五家一致 No P0 remains，P1 与 P2 逐条裁决，记录在 对抗自审_en_v6_InjuryEpidemiology.md。模型输出只作审稿意见，不替作者改写数据与结论 | 仅作审改意见，不进稿 |
| 署名更正与文档生成 | AI 助手按 2026-12-30 用户令（四）编辑 Manuscript_en_v7、STROBE v7、Cover Letter v7、填报信息表、投稿前检查记录与公开仓库同步文件 | 作者身份、通讯作者、利益冲突、贡献与 AI 责任句共 6 行改动，其余科学内容不变 | build_en_v7_authorship.py 42 项断言 0 失败，verify_strobe_v7.py 463 项断言 0 失败，check_numbers_en_v7.py 468 项断言 0 失败，check_correspondence_email.py PASS，paper_quality_gate PASS 100/100，作者姓名与通讯作者字段逐行核对 | 是，作者身份字段 |

## 披露声明

- 目标刊要求与声明原文：Injury Epidemiology 按 BMC 的生成式 AI 使用要求，在稿件中披露 AI 辅助技术使用及其责任归属。本稿在 Methods（L114）与 Declarations 的 Use of AI-assisted technologies（L256）两处写明：An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- 投稿前复核：2026-12-28 检索快照与 2026-12-31 版本更新均未对目标刊最新 Guide for Authors 的 AI 条款作替代性改写，正式提交前按门户最新指南复核披露措辞。
- 数据、文献与审稿意见：所有文献经注册库核验，数字经脚本对账，不编造数据、DOI 或审稿意见。

## 责任

- 作者已逐段阅读并核对：2026-12-31 11:00 作者在飞书群回复「全权授权给你，我看没什么问题，SCI的话，一作和通讯都是我自己就行，中文的话先不投」，确认按 `作者核验清单_T-0177_2026-12-31.md` R-01 的 A1 至 A12 项核验无异议。作者身份 Chengxuan Wang 单一作者兼通讯作者，通讯邮箱 16263597@cumt.edu.cn。
- 作者对全部估计与结论承担最终责任。AI 助手只承担文献核验、代码草稿、文字润色、审稿组织与文档编辑。
