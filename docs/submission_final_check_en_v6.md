# 定稿终检记录（英文升级稿 v6 · 退稿处理车道 R-01 · Injury Epidemiology）

- 日期：2026-12-28
- 依据：`对抗自审_en_v6_InjuryEpidemiology.md`（五家不同厂商全部判 No P0 remains，门 B v6 的 P0 清零成立）与 `质量标准.md` 第九节、第十三节。
- 完成内容：以 v6 三件重建投稿包 `投稿包_InjuryEpidemiology_v6`，修正投稿信两处 v5 遗留表述，重跑全部定稿终检，复核在投锁与投稿台账，复测投稿门户。

## 一、定稿文件（SHA-256）

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| Manuscript_en_v6_InjuryEpidemiology.md | 99,464 | 8457dd67509b243329986f09a8d7bfdfe2a8f1aac1aff8ccbf845b9def46fa1e |
| STROBE_checklist_v6.md | 23,516 | aa132fa5b411b4b2309e31941b3d3a31403afc4b8576f6ce3c36bab4930c9bd5 |
| Additional_file_1_InjuryEpidemiology_v6.md | 57,884 | 3e96dc74e91b29babfb4c350fa97be44f8e17fc0887380fea5802e7b22da9829 |
| Cover_Letter_InjuryEpidemiology_2026-12-28.md | 7,023 | 502ec5cd87a1a3f3269e6bcd7a0b2fc6446535955b01f86fc4ce12071186faae |

稿件结构：摘要 345 词（四标签，含标签 349 tokens），关键词 6 个，主表 6 张，主图 5 张，Vancouver 文献 22 条（含 4 条 Injury Epidemiology 本刊自引），正文（Background 至 Conclusions）9,852 词。

## 二、终检结果（日志 `终检v6_*.txt`，汇总 `final_check_summary_v6.json`）

- 数字对账 `check_numbers_en_v6.py`：468 项检查 0 失败（摘要 345 词、349 tokens，6 表 5 图 22 文献）。
- STROBE `verify_strobe_v6.py`：463 项检查 0 失败，清单 34 行中 Reported 33、N/A 1，Reported 覆盖率 100.0%（非 N/A）/ 97.1%（全部），行锚点 100 处全部命中，VERDICT PASS。
- Additional file 1 `verify_additional_file_v6.py`：418 项检查 0 失败，VERDICT PASS。
- `paper_quality_gate.py`：PASS，总分 100/100（创新性 40/40、学术性 30/30、论文质量 30/30）。
- 门 C `gate_text.py`：主稿、STROBE、Additional file 1、投稿信四件均 FAIL 0 / WARN 0。
- `writing_check.py`：四件均通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无）。
- `writing-gate.py`：主稿 AI 率 62.1（low）、STROBE 61.9（low）、Additional file 1 62.3（low），三件均 PASS_WITH_WARN（防御性命中 2 为局限陈述，AI 腔命中 0，无阻断）。投稿信 AI 率 15.9（low），PASS，无警告。
- 投稿包一致性 `verify_submission_package_v6.py`：62 项检查 0 失败。主稿 434/434 句与 747/747 个表格单元格在 DOCX 可查，15 个表对象、行号开启、2 个公式块（3 行公式）对应 6 个 OMML 节点、无原始 LaTeX 残留。Additional file 1 74/74 句与 2,591/2,591 个单元格可查，14 张表、S1 至 S9 与 STROBE 齐全。投稿信 23 段全部在 DOCX。Figure 1 至 5 TIFF 均为 600 dpi 且哈希与清单一致。
- DOCX 卫生：三件 DOCX 均无批注、修订痕迹、高亮与 altChunk。主稿 15 个表对象与连续行号设置正常。模板残留 0。

## 三、投稿信修正（v5 遗留表述）

- 方法段分析计划句由 “The dated analysis plan (25 December 2026) is included as supplementary material.” 改为 “The dated analysis plan (25 December 2026) is available in the public repository (docs/analysis_plan.md).”，与 v6 主稿三处指向及公开仓库一致。
- 字数句由 9,848 words 更正为 9,852 words（按 v6 主稿 Background 至 Conclusions 逐词统计）。
- 修正后投稿信全文 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 15.9）。

## 四、投稿包 `投稿包_InjuryEpidemiology_v6`（8 项，UPLOAD_MANIFEST.json 已 8/8 哈希复算）

| 顺序 | 项目 | 文件 | 类型 | 字节 | SHA-256 |
|---:|---|---|---|---:|---|
| 1 | Cover Letter | Cover_Letter_InjuryEpidemiology_2026-12-28.docx | DOCX | 39,507 | 1e151d19e3b46b44b1f009c5dd403bab57949428997c8ef05377fc6fc81b35a2 |
| 2 | Manuscript | Manuscript_en_v6_InjuryEpidemiology.docx | DOCX | 82,348 | 7ed29480117cc30ee551e77c5c6078f9516475e76e3aa06689c1466c5f42b0fb |
| 3 | Additional file 1 | Additional_file_1_InjuryEpidemiology_v6.docx | DOCX | 83,080 | 09d4a748c9bbb7cbdc817f6f64e854234a70d5d7de0a1811ee329bb42149cd6d |
| 4 | Figure 1 | Figures/Figure1.tif | TIFF 600 dpi | 543,198 | d8899f0ee97d0e3f1dd1de2c27b8f7251ae70eace27fd74baa92e2b7298e7f93 |
| 5 | Figure 2 | Figures/Figure2.tif | TIFF 600 dpi | 669,148 | adb6e5b277d29404a7cace5b11d241d1b529a9d07d009380abb56d56c18426fe |
| 6 | Figure 3 | Figures/Figure3.tif | TIFF 600 dpi | 419,288 | a71547cca12bb2ca0630841cd041ef5b298541bca6c403326f2f261a90f7d295 |
| 7 | Figure 4 | Figures/Figure4.tif | TIFF 600 dpi | 1,186,958 | 436c0ad3af769e145ed02754f3ba19bae2c770a0db6da22928ac733509e4184b |
| 8 | Figure 5 | Figures/Figure5.tif | TIFF 600 dpi | 855,300 | ed8e8231f0b6856f05fb71aae67b79317cbb1237071f8d23355c1e5f343fda5b |

- 构建脚本 `论文流水线/_src/round013_absence_industry/em_sub_20261228/build_submission_package_v6.py`（复用 `build_en_v6_proof` 的段落与表格样式，源稿只读）。
- 校验脚本 `verify_submission_package_v6.py`，结果 `verify_submission_package_v6_result.json`。
- 检查 PDF 存放在 `em_sub_20261228`：主稿 42 页 15,050 词，Additional file 1 14 页 8,064 词，投稿信 3 页 999 词。
- Figures 目录另备 Figure1 至 Figure5 PNG（600 dpi），非清单项。TIFF 与 v5 包逐字节一致。

## 五、在投锁与投稿台账复核

- `_ops/submission-locks.json` 共 71 条：Injury Epidemiology 0 命中。本稿原中文投稿《安全与环境学报》AH262152 锁已 released。
- `投稿台账.md`：无 Injury Epidemiology 条目。唯一字符串命中为另一刊系统元数据里的分类号 690 Injury Epidemiology，不属本刊投稿记录。

## 六、投稿门户复测

- 2026-12-28 16:42 至 16:45 对 `https://submission.nature.com/new-submission/40621/3` 发 HEAD 请求（浏览器 UA），返回 HTTP 503 服务器不可用，属 Springer Nature 投稿后端外部服务故障，尚未恢复。未投稿、未上锁，按不无限重试原则不再多路径空转。
- 门户恢复后按 `投稿系统填报信息表_InjuryEpidemiology_v6_2026-12-28.md` 用以学校邮箱注册并已验证的 Springer Nature 账号登录，按表填报并上传 `投稿包_InjuryEpidemiology_v6` 8 项，拿稿号立即上锁、记投稿台账、追加 `PROGRESS.md`（以「退稿处理车道」开头）、同步看板 T-0086，并在任务池将 R-01 标 [x]。

## 七、未改项

未改 v1 至 v6 稿件正文与原始数据，未改 A 车道候选，未改投稿锁与投稿台账，未投稿未上锁。
