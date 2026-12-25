# 门禁核验记录 · 阶段3-Eurostat缺勤时长行业 Manuscript_draft_v0.3

> 日期：2026-12-26 ｜ 对象：`Manuscript_draft_v0.3.md`（75,389 字符，505 行，10 表，5 图注，21 条文献含 3 条《中国安全科学学报》本刊自引，摘要 381 词，关键词 6 个）
> 性质：阶段 3 工作稿 v0.3 中间门禁。v0.3 只把公开 GitHub 仓库链接写入 Data availability 与 Code availability 并更正 v0.2 页脚，未改任何数据、表、图与统计结果，尚未投稿，未推飞书，未动投稿台账与投稿锁。

## 一、改动范围

- v0.2 到 v0.3 只改 4 行（1-based）：L1 版本头改为 DRAFT v0.3 并说明改动，L153 Data availability 写入公开仓库链接并说明仓库只含聚合统计，L155 Code availability 写入同一仓库链接并列出脚本范围，L505 页脚改为 v0.3 并更正 v0.2 页脚中图 4 与图 5 仍写旧对照的过期表述（v0.2 已于 2026-12-26 00:17 重绘图 4 与图 5）。
- 其余 501 行与 `Manuscript_draft_v0.2.md` 逐字节一致。行号不变，全部 34 个 STROBE 子项的行号映射继续有效。
- SHA-256：v0.2 `d774917f4be88bc0f8e170b89f13a2fbb43b751242392d918b6d07d12e5aa059`（未改），v0.3 `ecfd38a589fc2dba58a7c0ebe14b8f034f04f3dc432fe21c57dbea6040d72d10`。构建脚本 `_src/round013_absence_industry/stage3/build_manuscript_v03.py` 断言改动行集合等于 [1,153,155,505]、仓库链接出现 2 次且placeholder 措辞为 0，构建检查 `build_manuscript_v03_check.json`。

## 二、门禁结果

| 门禁与核验 | 命令与工具 | 结果 |
|---|---|---|
| 中文字数规范 | `_ops/scripts/writing_check.py Manuscript_draft_v0.3.md` | 通过，字数 62,597，引号 0，破折号 0，分号 0，省略号 0，AI 腔无（`writing_check_v0.3.txt`） |
| 机械检查（门 C 初检） | `submission-gate/scripts/gate_text.py Manuscript_draft_v0.3.md` | 可交付，FAIL 0 / WARN 0，口径清单 18 条（`gate_text_v0.3.txt`） |
| 写作门禁 | `writing-gate/writing-gate.py Manuscript_draft_v0.3.md` | PASS，AI 率 53.6 low，防御性命中 1 非阻断，AI 腔命中 0，无阻断项无警告项（`_writing_gate_v0.3.txt`） |
| 数字对账 | `check_numbers_v03.py` | 175 项检查 0 失败（`check_numbers_v03_result.json`、`check_numbers_v03_output.txt`）。在 v0.2 的 168 项基础上新增 7 项仓库链接断言：链接出现 2 次，L153 与 L155 各含链接，placeholder 措辞 0，L153 含 public repository，两行声明锚点在位，行数 505。摘要 381 词，21 条文献，10 表，3 条本刊自引 |
| STROBE 清单 v0.3 与核验 | `STROBE_checklist_v0.3.md`、`verify_strobe_v03.py` | 34 子项 Reported 33、Partial 0、Pending 0、N/A 1（6b），按非 N/A 计 100%，按全部计 97.1%（不低于 95%）。170 项断言 0 失败（`verify_strobe_v03_out.txt`）。核对稿件 505 行、75,389 字符、75,902 字节、摘要 381 词、6 关键词、10 表、5 图注、21 条文献与 3 条本刊自引、章节表图图注声明行号锚点、仓库链接在 L153 与 L155，Table S1 696 行与面板 1,342 行 |
| 清单文档门禁 | writing_check 与 gate_text 与 writing-gate 对 `STROBE_checklist_v0.3.md` | writing_check 通过，字数 9,675，标点 0。gate_text FAIL 0 / WARN 0。writing-gate PASS，AI 率 49.3 low，防御性 2 非阻断，AI 腔 0（`writing_check_strobe_v0.3.txt`、`gate_text_strobe_v0.3.txt`、`_writing_gate_strobe_v0.3.txt`） |
| 质量门禁 | `paper_quality_gate.py 论文流水线/阶段3-Eurostat缺勤时长行业` | PASS，创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，全部通过（`_paper_quality_gate_v0.3.txt`、`Quality_gate_report.md`） |

## 三、未完成项与下一步

- 公开仓库目前仍是 v0.2 快照（61 个文件），尚未同步 `Manuscript_draft_v0.3.md`、`STROBE_checklist_v0.3.md` 与这份记录。
- `分析计划.md` 仍在阶段 2 目录，尚未随投稿补充材料打包。
- 《中国安全科学学报》中文投稿稿与中国职业伤害统计联系尚未撰写。
- 门 B v0.2 复评尚未执行，按 2026-12-25 质量标准第八节须至少 2 家含 1 家新厂商且 P0 清零。
- 未改 `Manuscript_draft_v0.2.md`、`STROBE_checklist_v0.2.md`、表 1 至表 8 与 Figure 1 至 5 及源数据、阶段 1 与阶段 2 文件、文献、创新性评估、修订说明、在投稿件、投稿台账与 `_ops/submission-locks.json`，未推飞书。
