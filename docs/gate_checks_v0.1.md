# 门禁核验记录 · 阶段3-Eurostat缺勤时长行业 Manuscript_draft_v0.1

> 日期：2026-12-25 ｜ 对象：`Manuscript_draft_v0.1.md`（64,845 字符，471 行，10 表，5 图注，21 条文献含 3 条《中国安全科学学报》本刊自引，摘要 338 词，关键词 6 个）
> 性质：阶段 3 初稿 v0.1 中间门禁。尚未投稿，未改阶段 1 与阶段 2 数据与结果，未推飞书，未动投稿台账与投稿锁。

## 一、已通过项

| 门禁 | 命令 / 工具 | 结果 |
|---|---|---|
| 中文字数规范 | `_ops/scripts/writing_check.py Manuscript_draft_v0.1.md` | 通过：引号 0、破折号 0、分号 0、省略号 0、AI 腔词无（日志 `writing_check_v0.1.txt`） |
| 机械检查（门 C 初检） | `submission-gate/scripts/gate_text.py Manuscript_draft_v0.1.md` | 可交付：FAIL 0 / WARN 0，口径清单 15 条供人眼核对（日志 `gate_text_v0.1.txt`） |
| 写作门禁 | `writing-gate/writing-gate.py Manuscript_draft_v0.1.md` | PASS：AI 率 54.2（low），防御性命中 1（非阻断），AI 腔命中 0，无阻断项、无警告项（日志 `_writing_gate_v0.1.txt`） |
| 数字对账 | `check_numbers_v01.py` | 186 项检查 0 失败。`abstract_words=338 references=21 self_citations=3`。表 1 至表 8 逐行由 `results_stage2.json` 重算核对，并用 `absence_industry_panel.csv` 独立重算国家中位、变化中位与升降数、11 个大类 contrast 中位、CZ 2014 三个比例与 5 个未指明份额极值，用阶段 1 缓存原始 JSON 独立重算 EU27 汇总（`check_numbers_v01_result.json`、`check_numbers_v01_output.txt`） |
| 图件核验 | `figures/verify_figures.py` | 230 项检查 0 失败（`figures/verify_figures.json`）。5 组 PNG（300 dpi）与 TIF（600 dpi）、5 个源数据 CSV 与 `figure_sources.json`、`figure_captions.md`。5 张 PNG 已逐张目检并修正图 1 图例、图 2 拥挤标签、图 3 标签间距、图 4 共享轴导致布局溢出与国数标签 |
| 文献核验 | `reference_verify`（21 条）＋ `paper_cite`/Crossref ＋ `mcp__cnki__get_paper_detail` | 21 条全部核实：18 条 DOI 注册库 VERIFIED，0 CHECK，0 NOT FOUND，3 条中文文献由 CNKI 记录 VERIFIED。《中国安全科学学报》本刊自引 3 条（李敏等 2024、张圣柱等 2026、万里与肖琦 2026），满足 2 至 3 条。详见 `References_verified.md` |
| 创新性评估 | `创新性评估.md` | 四要素齐备（研究空白、贡献一句话、最接近 3 篇、最笨合理基准对照），实质自评：创新性 32/40，达到 32 门槛 |
| scope 对照 | `目标刊推荐.md` | 首选《中国安全科学学报》按 Aims & Scope 与 2026-05-19 投稿须知逐条对照（主题、研究类型、数据类型、方法、地域），备选《安全与环境学报》与英文保底 IAOEH、JOMT，避开 44 篇在投锁定刊 |

## 二、阶段 3 质量门禁（中间状态）

- `python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat缺勤时长行业`：
  - 创新性 40/40。学术性 30/30。论文质量 22/30。总分 92/100。结论 FAIL（暂缓投稿）。
  - 唯一 FAIL：缺门 B 对抗审稿报告（下一轮执行）。
  - 报告落盘 `Quality_gate_report.md`，日志 `_paper_quality_gate_v0.1.txt`。
- 按 `质量标准.md` 与 `00_运行手册.md`，该 FAIL 在 v0.1 阶段属预期中间状态。未达到 PASS 前不投稿、不降格改投。下一轮按计划执行门 B 对抗自审（`deepseek-v4-pro` 主审 + 不同厂商二厂商），目标把质量门禁提到 100/100，再按《中国安全科学学报》投稿须知改写中文投稿稿、做 STROBE 清单、公开仓库同步、排版、门 A 逐页目检、门 C 机械检查与投稿前复核。

## 三、其他文档门禁

- `创新性评估.md`、`目标刊推荐.md`、`本刊自引检索与核验.md`、`Numbers_traceability.md`、`References_verified.md`、`figures/figure_captions.md` 六份文档均 writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 均 FAIL 0 / WARN 0（日志 `writing_check_innovation.txt`、`writing_check_journal.txt`、`writing_check_selfcite.txt`、`writing_check_traceability.txt`、`writing_check_references.txt`、`writing_check_figcaptions.txt` 与对应 `gate_text_*.txt`）。

## 四、其他说明

- 本轮只新建 `阶段3-Eurostat缺勤时长行业/`（稿件、创新性评估、目标刊推荐、本刊自引检索与核验、References_verified、Numbers_traceability、check_numbers_v01.py、门禁核验_v0.1.md、Quality_gate_report.md 与 figures/）与 `_src/round013_absence_industry/stage3/` 的构建脚本（build_manuscript_v01.py、print_sections.py、print_country.py、calc_eu27.py）。未修改阶段 1 与阶段 2 任何文件，未改在投稿件、投稿台账、`_ops/submission-locks.json`，未推飞书。
- 目标刊《中国安全科学学报》的投稿须知（2026-05-19 修订版，检索页 2026-12-25 读取）已记入 `目标刊推荐.md`：篇幅 A4 7–8 页，题名 ≤20 汉字，5–8 个中英文关键词，400 字左右中文摘要，约 300 实词英文摘要，4 要素，10 条以上参考文献，GB/T 7714-2015 顺序编码制，图表中英文名称与物理量单位。后续中文投稿稿按此压缩主表与主图，并把本刊自引 3 条按 GB/T 7714 重新编排（中文文献配英文题录）。
- 稿件 Table 1 至表 8 与 Figure 1 至图 5 的题注与 `figures/figure_captions.md` 一致。稿件中的作者块、声明与公开仓库链接为方括号待办标记，投稿前替换。
- 状态：阶段 3 英文工作稿 v0.1 完成。下一步：门 B 对抗自审 v0.1（二厂商）→ 按意见出 v0.2 → 中文投稿稿 → STROBE 清单 → 公开仓库 → 排版 → 门 A 逐页目检 → 门 C → 投稿前复核与投稿。

## 五、门 B 完成后复跑（2026-12-25 23:33）

- 门 B 对抗自审 v0.1 完成（按 2026-12-25 质量标准第八节三家不同厂商）：`对抗自审_v01.md`，对抗角色 deepseek-v4-pro 主审判 Major revision（对《中国安全科学学报》接近拒稿边缘），第三方 siliconflow Qwen/Qwen3.6-27B 判 Reject (before submission)，复核角色 zhipu glm-4-flash 判 Major revision 并以复核提示词核对数字与引用（其 1 项 P0 不成立，已在分歧裁决中说明）。主审 P0 四项为行业对照非独立、横断面与变化样本规则不一致、可复现性未达投稿要求、中文期刊适配，另有 P1 八项与 P2 五项，六项跨厂商分歧已逐条裁决。报告 `writing_check` 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）与 `gate_text` FAIL 0 / WARN 0，日志 `writing_check_gateB_v0.1.txt`、`gate_text_gateB_v0.1.txt`。
- 三家不同厂商与角色分工：对抗角色 deepseek-v4-pro（四问与 P0/P1/P2），第三方独立厂商 siliconflow Qwen/Qwen3.6-27B（四问与 P0/P1/P2，elapsed 127.8 秒），复核角色 zhipu glm-4-flash（独立四问加复核提示词核对数字、对账与引用）。原始文件 `gateB_raw_reply.txt`、`gateB_second_vendor_raw.json`、`gateB_third_vendor_raw.json`、`gateB_verify_raw.json`，日志 `gateB_third_vendor_stdout.txt`、`gateB_verify_stdout.txt`。尝试 siliconflow Kimi-K2.6 与 Qwen/Qwen3.8-27B 各一次超时，如实记为渠道失败。
- `python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat缺勤时长行业` 复跑：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，门 B 报告项已满足，原缺门 B 的 FAIL 消除。按 2026-12-25 23:31 更新后的脚本阈值（创新性实质自评须 ≥34/40、总分须 ≥90），现判 FAIL，唯一 FAIL 为创新性实质自评 32/40 < 34。报告 `Quality_gate_report.md`，日志 `_paper_quality_gate_v0.1_after_gateB.txt`。
- 结论：v0.1 不满足投稿门禁。门 B 有 P0 四项未清零，且创新性自评低于新门槛。下一轮出 v0.2 正面回应 P0 与 P1 各项（重算不含本行业的独立对照并重跑全部推断、统一横断面与变化样本规则、补齐代码与数据可得性），并据修订后的实质内容重估创新性自评（若仍低于 34/40 则按 `质量标准.md` 补强研究或换题，不降格改投）。
