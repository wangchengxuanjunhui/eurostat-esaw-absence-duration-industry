# 定稿终检记录 · 英文 v5（退稿处理车道 R-01 · Injury Epidemiology）

- 日期：2026-12-28
- 稿件：`Manuscript_en_v5_InjuryEpidemiology.md`（518 行，98,699 字符，99,438 字节，SHA-256 `ebe2b0e4a4f938070c37a9d813b1c25dcd4fca30f918db4282762d126c35ac41`）
- 配套：`STROBE_checklist_v5.md`（23,492 字节，SHA-256 `fe40b2f18da542136f067edc53f8a4473c3cf27755667f0f50d871eb72993340`）、`Additional_file_1_InjuryEpidemiology_v5.md`（58,375 字节，SHA-256 `5d556844188c1b2ed2665e100538e8fa71135eb119d1fc06b592855c9e0c3008`）、`Cover_Letter_InjuryEpidemiology_2026-12-28.md`（6,999 字节，SHA-256 `85ac588299f8667f3b981b2f8fb71c4d4dbf8155186b33d46612f8a3fea6b014`）
- 依据：`质量标准.md` 第六、七、八、九、十三节，`00_运行手册.md`，Injury Epidemiology 指南硬项对照记录（2026-12-28 版），`目标刊推荐_SCI改投_2026-12-28.md`，`对抗自审_en_v5_InjuryEpidemiology.md`，作者 2026-12-28 10:58 条件确认。
- 检查脚本与日志：`_src/round013_absence_industry/run_final_checks_v5.py`，汇总 `_src/round013_absence_industry/final_check_summary_v5.json`，各门日志在本目录 `终检_*.txt`。

## 一、门禁复跑结果（2026-12-28 15:07 至 15:09）

| 门禁 | 脚本 | 结果 | 日志 |
|---|---|---|---|
| 数字对账 | `check_numbers_en_v5.py` | 465 项检查 0 失败，摘要 345 词（含 4 标签 349 tokens），6 表 5 图 22 文献（4 条本刊自引） | `终检_check_numbers_en_v5.txt` |
| STROBE 锚点 | `verify_strobe_v5.py` | 461 项断言 0 失败，34 子项中 Reported 33、N/A 1，Reported 覆盖 100.0%（非 N/A）与 97.1%（全部），VERDICT PASS | `终检_verify_strobe_v5.txt` |
| Additional file 1 | `verify_additional_file_v5.py` | 400 项断言 0 失败，S1 至 S9 表行 21/15/25/(3+21×3)/21×2/41/65/(34+4)/21，VERDICT PASS | `终检_verify_additional_file_v5.txt` |
| paper_quality_gate | `_ops/scripts/paper_quality_gate.py` | PASS，创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100 | `终检_paper_quality_gate.txt` |
| 门 C | `gate_text.py`（稿件、STROBE、Additional file、投稿信） | 四件均 FAIL 0 / WARN 0，可交付 | `终检_gate_text_*.txt` |
| writing_check | `_ops/scripts/writing_check.py`（四件） | 全部通过，破折号 0、分号 0、省略号 0、AI 腔词无（字数 82,602 / 19,719 / 46,894 / 5,984） | `终检_writing_check_*.txt` |
| writing-gate | `writing-gate.py`（四件） | 稿件 62.1（low）、STROBE 61.9（low）、Additional file 62.2（low）均为 PASS_WITH_WARN，无阻断项，防御性命中 2 为局限陈述、AI 腔 0，投稿信 PASS 15.9（low） | `终检_writing_gate_*.txt` |
| 门 A | `门A_逐页目检记录_en_v5_2026-12-28.md` | 42 页校样 p001 至 p042 逐页 read_image 看完，PASS，无阻断项无版式破损 | 已有记录 |
| 门 B | `对抗自审_en_v5_InjuryEpidemiology.md` | 五家不同厂商全部实质回复并判 No P0 remains（DeepSeek、Alibaba Qwen、Moonshot Kimi、Zhipu、inclusionAI Ling，Ling 未参与 v4 复评），P0 清零成立 | 已有记录 |

- writing-gate 说明：AI 率 62.1（low 风险档）高于 60 警告阈值但低于 75 失败阈值，退出码 0（PASS_WITH_WARN），与前期中文 v4/v5 记录同口径处理，不构成阻断，也不改数字、引用与内容。

## 二、投稿硬项与作者材料复核

- 格式硬项：摘要 345 词不超过 350，四标签 Background、Methods、Results、Conclusions。关键词 6 个（3 至 10）。Vancouver 编号文献 22 条，含 4 条 Injury Epidemiology 本刊自引（不少于 3 条，均经 cite_verify 核验）。Declarations 八项子标题齐备。Methods 与 Declarations 均含 LLM 使用披露。STROBE 清单为 Additional file 1 的 Supplementary Table S8（Reported 97.1%）。主表 6 张、主图 5 张（600 dpi TIFF、PNG 与 source CSV 位于 `figures/`）。Data availability 含仓库 URL 与 docs/analysis_plan.md。
- 正文篇幅：Background 至 Conclusions 正文 9,848 词（不含表、图注与文献），落在 BMC Research article 建议区间。
- 署名：Chengxuan Wang 第一作者（ORCID 0009-0002-9609-2968），Weihua Yang 通讯作者且只挂通讯，通讯邮箱 16263597@cumt.edu.cn，单位 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China。
- 费用：作者 2026-12-28 10:58 条件确认 Injury Epidemiology（APC USD 2,390 约 ¥15,963，录用后凭发票付款），三条件（首决中位 11 天、JCR Q2 与中科院医学 3 区与 IF 2.2、二手录用率 35 至 45%）已核对，见 `作者决定_20261228_条件确认InjuryEpidemiology.md`。
- 在投锁与台账：2026-12-28 15:05 读 `_ops/submission-locks.json`，Injury Epidemiology、long-term absence 与缺勤时长行业 0 命中。`投稿台账.md` 仅 AH262152 退稿一条（10:11 已解锁），Injury Epidemiology 无投稿记录。可投。
- 官网可达性：2026-12-28 15:06 直连 injepijournal.biomedcentral.com、link.springer.com/journal/40621/submission-guidelines 与 submission.springernature.com/new-submission/40621/3 均返回 HTTP 503 Backend is unhealthy，read_page 同样 503。投稿指南硬项沿用 2026-12-28 检索快照的对照结果，投稿门户暂不可达，属外部临时阻塞。

## 三、投稿包清单（已就绪）

| 上传项 | 文件 | 说明 |
|---|---|---|
| 主稿 | `Manuscript_en_v5_InjuryEpidemiology.md` 与 `Manuscript_en_v5_InjuryEpidemiology_门A校样.docx` 与 `.pdf` | 518 行，摘要 345 词，6 表 5 图，22 条文献，Declarations 齐备 |
| Additional file 1 | `Additional_file_1_InjuryEpidemiology_v5.md` | S1 至 S9 补充表与 STROBE 清单 v5 |
| 投稿信 | `Cover_Letter_InjuryEpidemiology_2026-12-28.md` | 含 scope 原文对应、贡献、声明、数据可得性与字数 |
| 图件 | `figures/Figure1` 至 `Figure5`（.tif 600 dpi、.png、source.csv） | 每图单独上传 |
| 声明 | 主稿 Declarations 与 Methods LLM 披露 | Ethics Not applicable，Consent not applicable，no competing interests，no funding，Authors' contributions |

## 四、公开仓库同步（v5 门 B 记录、终检记录与投稿信）

- 同步记录 `公开仓库同步_en_v6_2026-12-28.md`：新增 3 项（docs/adversarial_review_en_v5.md、docs/submission_final_check_en_v5.md、docs/cover_letter_injury_epidemiology.md），更新 3 项（README.md、docs/README_documents.md 与 docs/quality_gate_report.md），仓库由 181 增至 184 blob。verify_repo_env6 匿名 API 回读 184/184 一致。记录文字定稿后匿名 API 触发未认证限流，改用匿名 codeload zip 下载核验（verify_repo_env6_codeload.py，184/184 逐字节一致，VERDICT PASS）。

## 五、结论与下一步

- 结论：定稿终检通过，稿件与配套材料处于可提交状态。唯一外部阻塞为 BMC 与 Springer Nature 站点 503，投稿门户暂不可达（已记 PENDING.md），待站点恢复后按 Injury Epidemiology 官方系统提交。
- 下一步：① 重试投稿系统可达性并逐项复核官网指南硬项并留存页面。② 主稿与 Additional file 1 转为投稿上传格式（docx 或系统可接受格式）并核对。③ 打开投稿系统填写题名、摘要、关键词、作者与单位、声明、文件上传并提交。④ 拿稿号立即上锁、记投稿台账、追加 PROGRESS.md 一行（以退稿处理车道开头）、同步看板 T-0086 与公开仓库投稿状态、在任务池标 [x]。
- 未改项：未改 v1 至 v4 稿与原始数据、未改 A 车道候选、未投稿、未上锁、未改投稿台账与看板。
