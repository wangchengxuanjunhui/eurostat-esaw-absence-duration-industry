# 作者署名更正记录 · Injury Epidemiology v7（R-01 · 2026-12-31）

- 触发：2026-12-30 用户令（四）英文 SCI(E) 投稿一律 Chengxuan Wang 单一作者兼通讯作者，不挂杨卫华，以及任务池 2026-12-31 00:30 核查补记（R-01 改投 Injury Epidemiology 的 v6 投稿包仍为旧署名 Chengxuan Wang¹, Weihua Yang¹*、通讯 Weihua Yang）。
- 范围：主稿 Master、Title Page 标题块（主稿 L1 至 L13）、STROBE 清单、Cover Letter、投稿系统填报信息表、投稿前检查记录、投稿包与 UPLOAD_MANIFEST、公开仓库，以及阶段 3 新版手册文件。
- 原则：v7 只改作者身份与相关责任表述六行，科学内容、数字、表、图、参考文献与结论与 v6 完全一致，v6 文件保持不动作为历史版本。

## 一、六行改动（v6 到 v7）

| 行号 | v6 原文 | v7 改为 |
|---|---|---|
| L5 | **Authors:** Chengxuan Wang¹, Weihua Yang¹* | **Author:** Chengxuan Wang¹* |
| L9 | **\*Corresponding author:** Weihua Yang, School of Safety Engineering... Email: 16263597@cumt.edu.cn | **\*Corresponding author:** Chengxuan Wang, School of Safety Engineering... Email: 16263597@cumt.edu.cn |
| L114 | verified by the authors, who take responsibility for the content | verified by the author, who takes responsibility for the content |
| L232 | The authors declare that they have no competing interests. | The author declares that they have no competing interests. |
| L240 | Chengxuan Wang: ... Writing – review and editing. Weihua Yang: Supervision, Writing – review and editing. Both authors read and approved the final manuscript. | Chengxuan Wang: ... Writing – review and editing. The author read and approved the final manuscript. |
| L256 | verified by the authors, who take responsibility for the content | verified by the author, who takes responsibility for the content |

Authors' contributions 与 Authors' information 标题沿用 BMC 固定子标题不变。改动行号经脚本断言为 [5, 9, 114, 232, 240, 256]，其余 512 行逐行一致。

## 二、产物与哈希

- `Manuscript_en_v7_InjuryEpidemiology.md`：518 行、98,655 字符、99,391 字节、SHA-256 86c6819bfcad3e45d82bda48d0e6070985aa091b1d533818bda541270242af5b，v6 原文未改（SHA-256 8457dd67509b243329986f09a8d7bfdfe2a8f1aac1aff8ccbf845b9def46fa1e）。
- `STROBE_checklist_v7.md`：53 行、23,516 字节、SHA-256 9b4334f5d9a843f7…，Reported 33、N/A 1，适用覆盖率 100.0%，全部覆盖率 97.1%。
- `Cover_Letter_InjuryEpidemiology_v7_2026-12-31.md`：40 行、6,902 字节、SHA-256 0f0c8f3e6b6931bc…，单作者，通讯署名 Chengxuan Wang。
- `Additional_file_1_InjuryEpidemiology_v6.md` 内容与作者身份无关，沿用 v6，投稿包内复制为 `Additional_file_1_InjuryEpidemiology_v7.docx`，内容一致。
- 阶段 3 目录新建 `论证链自检.md`（52 行、8,640 字节、SHA-256 eafcb288…）与 `AI使用记录.md`（26 行、4,899 字节、SHA-256 c469e6be…）。
- 投稿包：`投稿包_InjuryEpidemiology_v7`，8 项加 `UPLOAD_MANIFEST.json`，`verify_submission_package_v7.py` 72 项检查 0 失败。
- 构建脚本：`_src/round013_absence_industry/build_en_v7_authorship.py`（42 项断言 0 失败）、`build_cover_letter_v7_IE.py`、`build_readme_v14.py`、`make_submission_form_sheet_v7.py`、`stage3/build_en_v7_proof.py`、`_src/round013_absence_industry/em_sub_20261228/build_submission_package_v7.py` 与 `verify_submission_package_v7.py`、`sync_repo_env10.py`。

## 三、门禁与核验

- build_en_v7_authorship.py 42 项断言 0 失败。
- check_numbers_en_v7.py 468 项断言 0 失败，摘要 345 词与 349 tokens。
- verify_strobe_v7.py 463 项断言 0 失败。
- verify_additional_file_v6.py 418 项断言 0 失败。
- 门 A v7 校样 42 页，逐页目检 PASS，记录见 `门A_逐页目检记录_en_v7_2026-12-31.md`。
- 门 B v6 定稿确认五家不同厂商 No P0 remains，v7 只改作者身份六行，科学内容与 v6 一致，结论沿用。
- 门 C `gate_text.py` v7 主稿、STROBE v7、Cover Letter v7 均 FAIL 0 与 WARN 0，Additional file 仍 FAIL 0 与 WARN 0。
- writing_check v7 主稿、STROBE v7、Cover Letter v7、两件新版手册文件均通过。
- writing-gate 主稿 62.1、STROBE 61.9 为 PASS_WITH_WARN 非阻断，Cover Letter PASS。
- check_correspondence_email.py PASS，paper_quality_gate.py PASS 100/100。
- 三件 DOCX 文字层 Weihua 0 命中，主稿与 Cover Letter 核心作者属性为 Chengxuan Wang。

## 四、后续与状态

- 投稿入口 submission.nature.com/new-submission/40621/3 最近复测为 HTTP 503 外部服务故障，尚未恢复，未投稿未上锁。
- 门户恢复后按 `投稿系统填报信息表_InjuryEpidemiology_v7_2026-12-31.md` 填报单一作者与通讯作者 Chengxuan Wang、通讯邮箱 16263597@cumt.edu.cn，上传 `投稿包_InjuryEpidemiology_v7` 8 项，拿稿号后立即上锁并记台账与看板。
- 公开仓库同步记录见 `公开仓库同步_作者署名更正_v7_2026-12-31.md`。
