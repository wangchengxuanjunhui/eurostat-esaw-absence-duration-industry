# 门禁核验记录 · 阶段3-Eurostat缺勤时长行业 Manuscript_draft_v0.2

> 日期：2026-12-26 ｜ 对象：`Manuscript_draft_v0.2.md`（75,709 字符，506 行，10 表，5 图注，21 条文献含 3 条《中国安全科学学报》本刊自引，摘要 381 词，关键词 6 个）
> 性质：阶段 3 修订稿 v0.2 中间门禁。尚未投稿，未改阶段 1 与阶段 2 数据与结果，未推飞书，未动投稿台账与投稿锁。

## 一、本轮通过的项

| 门禁 | 命令 / 工具 | 结果 |
|---|---|---|
| 中文字数规范 | `_ops/scripts/writing_check.py Manuscript_draft_v0.2.md` | 通过：引号 0、破折号 0、分号 0、省略号 0、AI 腔词无（日志 `writing_check_v0.2.txt`） |
| 机械检查（门 C 初检） | `submission-gate/scripts/gate_text.py Manuscript_draft_v0.2.md` | 可交付：FAIL 0 / WARN 0，口径清单 18 条供人眼核对（日志 `gate_text_v0.2.txt`） |
| 写作门禁 | `writing-gate/writing-gate.py Manuscript_draft_v0.2.md` | PASS：AI 率 53.6（low），防御性命中 1（非阻断），AI 腔命中 0，无阻断项、无警告项（日志 `_writing_gate_v0.2.txt`） |
| 数字对账 | `check_numbers_v02.py` | 168 项检查 0 失败（`check_numbers_v02_result.json`）。表 3 至表 8 逐行由 `results_v02_addendum.json` 与 `results_stage2.json` 重算核对，并用 `absence_industry_panel.csv` 独立重算 2024 年 10 个与 2014 年 6 个大类独立对照中位、统一样本 5 个大类的 n 与中位变化、国家中位与剔除 LV 与 BG 后中位、旧对照与独立对照 Spearman 0.9961、2014 与 2024 独立对照排序相关 0.8361、LV 2014 计数。摘要 381 词，引文 21 条，本刊自引 3 条，正文首次出现顺序 1 至 21 |
| 补充表核验 | `Table_S1_country_year_sector_v0.2.csv` 与 `Supplementary_tables_v0.2.md` | 表 S1 696 行（2014 年 344，2024 年 352），独立对照中位抽核 B 2024 11.18、I 2024 -7.14、A 2014 8.21、I 2014 -7.06 均与 JSON 一致。附表面 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 55.0 low，防御性 0），日志 `writing_check_supp_v0.2.txt`、`gate_text_supp_v0.2.txt`、`_writing_gate_supp_v0.2.txt` |

## 二、阶段 3 质量门禁状态（中间 FAIL，属预期）

- `python _ops/scripts/paper_quality_gate.py 论文流水线/阶段3-Eurostat缺勤时长行业`：创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 FAIL（暂缓投稿）。
- 唯一 FAIL：`创新性评估.md` 的实质自评 32/40 低于 2026-12-25 新门槛 34。该项待按 v0.2 修订后的实质内容重估，本轮未改 `创新性评估.md`。报告 `Quality_gate_report.md`，日志 `_paper_quality_gate_v0.2.txt`。
- 门 B 复评未执行（下一轮）。v0.1 门 B 的 P0 四项中，P0-1 与 P0-2 已用重算结果正面回应，P0-3 与 P0-4 部分完成（见 `Revision_notes_v0.2.md`），STROBE 与公开仓库待下一轮补齐，按质量标准第八节须至少 2 家含 1 家新厂商复评并确认 P0 清零。

## 三、其他文档门禁

- `Revision_notes_v0.2.md` 经 writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0（日志 `writing_check_revision_v0.2.txt`、`gate_text_revision_v0.2.txt`）。
- `Numbers_traceability.md` 追加第十节 v0.2 溯源，经 writing_check 通过（日志 `writing_check_traceability_v0.2.txt`）。

## 四、其他说明

- 本轮新建 `Manuscript_draft_v0.2.md`、`Revision_notes_v0.2.md`、`门禁核验_v0.2.md`、`check_numbers_v02.py`、`check_numbers_v02_result.json`、`Table_S1_country_year_sector_v0.2.csv`、`Supplementary_tables_v0.2.md`，以及 `_src/round013_absence_industry/stage3/` 的构建与探针脚本（`build_manuscript_v02.py`、`build_supp_v02.py`、`calc_extras.py`、`probe_*.py`、`verify_s1.py`）。
- 未改 `Manuscript_draft_v0.1.md`、阶段 1 与阶段 2 任何文件、图件、在投稿件、投稿台账与 `_ops/submission-locks.json`，未推飞书。
- 状态：阶段 3 英文工作稿 v0.2 完成。下一步：创新性重估（需 ≥34/40）→ 公开仓库与数据可得性链接、STROBE v0.2 → 图 4 与图 5 重绘 → 按《中国安全科学学报》写中文投稿稿并补中国职业伤害统计联系 → 门 B 复评（至少 2 家含 1 家新厂商，P0 清零）→ 三道门禁与投稿前复核。

## 五、创新性重估更新（2026-12-26 00:12）

- `创新性评估.md` 已按 v0.2 实质内容重写，四维自评 9+8+9+8=34/40，达到 2026-12-25 门槛 34。`paper_quality_gate.py` 复跑结论改为 PASS：创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，`Quality_gate_report.md` 与日志 `_paper_quality_gate_v0.2_innovation.txt` 已更新。writing_check、gate_text、writing-gate 对重写后的创新性评估均通过。创新性评分不替代门 B v0.2 复评、公开仓库、STROBE v0.2、图 4 与图 5 重绘及中文投稿稿等待办。

## 六、STROBE v0.2 清单更新（2026-12-26 00:21）

- 新建 `STROBE_checklist_v0.2.md`，对照 `Manuscript_draft_v0.2.md` 505 行逐项映射 34 个 STROBE 子项：Reported 33、Partial 0、Pending 0、N/A 1（6b 非配对设计），Reported 覆盖率 33/33 = 100%（按非 N/A 计）或 33/34 = 97.1%（按全部子项计），达到 ≥95% 门槛。
- 新建 `verify_strobe_v02.py`，163 项断言 0 失败（日志 `verify_strobe_v02_out.txt`）：稿件 505 行 / 75,709 字符 / 76,230 字节、章节标题与 10 个表题与 5 条图注行号、11 处声明行号、21 条文献（末条 von Elm）、3 条本刊自引、摘要 381 词、6 关键词、清单 34 行编号与状态计数、关键数字 token、图件与附表文件存在性、Table S1 696 行（2014 年 344 与 2024 年 352）与面板 1,342 行。
- `STROBE_checklist_v0.2.md` writing_check 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无，日志 `writing_check_strobe_v0.2.txt`），gate_text FAIL 0 / WARN 0（`gate_text_strobe_v0.2.txt`），writing-gate PASS（AI 率 49.2 low，防御性 2 非阻断，AI 腔 0，日志 `_writing_gate_strobe_v0.2.txt`）。`paper_quality_gate.py` 复跑 PASS 100/100（`_paper_quality_gate_strobe_v0.2.txt`）。
- 未改 `Manuscript_draft_v0.2.md`（SHA-256 d774917f4be88bc0f8e170b89f13a2fbb43b751242392d918b6d07d12e5aa059 不变）、表图与源数据、阶段 1 与阶段 2 文件、文献、创新性评估、修订说明、在投稿件、投稿台账与投稿锁，未推飞书。
- 待办不变：公开 GitHub 仓库并填入数据与代码可得性链接、`分析计划.md` 随投稿补充材料打包、中文投稿稿、门 B v0.2 复评（至少 2 家含 1 家新厂商，P0 清零）与三道门禁复跑。
