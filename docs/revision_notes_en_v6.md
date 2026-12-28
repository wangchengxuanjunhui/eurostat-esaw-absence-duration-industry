# 英文升级稿 v6 措辞修订记录（R-01 · Injury Epidemiology · 2026-12-28）

- 触发：投稿门户（submission.nature.com/new-submission/40621/3）HEAD 复测仍 HTTP 503，外部服务故障未缓解，本轮按 15:37《投稿前投稿包卫生复核》三项建议清理文字与打包一致性问题，不改任何数字、估计、表格数值、图与结论。
- 改动范围（措辞与版次标签）：主稿 v6、STROBE v6、Additional file 1 v6 与对应构建/核验脚本，v1 至 v5 稿件、原始数据、公开仓库、投稿锁与投稿台账均未改。

## 一、三项处理

1. **H2 分析计划表述一致化**：主稿 Methods L75 与 Limitations L208 原写 plan "provided as supplementary material"，但 Additional file 1 只有 Supplementary Table S1 至 S9、不含分析计划正文，两处统一改为 "available in the public repository (docs/analysis_plan.md)"，与 Data availability L228 一致，STROBE 第 12c 行同步改为 available in the public repository (docs/analysis_plan.md) but not publicly registered。docs/analysis_plan.md 计数主稿 3 次（L75、L208、L228）。
2. **H3 Supplementary Table S8 标签去内部版次**：主稿 L504 与 Additional file 1 S8 标题统一为 "STROBE checklist (Additional file 1)"，去掉 "for the v5 manuscript"。
3. **H1 Additional file 1 前置信息面向读者清理**：题名改为 "Additional file 1. Supplementary tables (Injury Epidemiology submission)"，删去内部流程与版本说明（English v5、Gate B v4 wording revision、rejection-handling lane R-01、supersedes Manuscript_en_v4、本地相对路径、build/verify 脚本名），来源改为公开仓库文件与 Eurostat ESAW 统计的读者向说明，S7 表注删去 stage-1 cache / stage-2 rule 内部措辞，S8 内嵌 STROBE 元数据删去 Manuscript_en_ 文件名、行数字节数、verify_strobe 脚本名与 gate checks 措辞（锚点保留行号说法 "line-numbered main text"）。内部标记扫描 0 命中。

## 二、产物与核验

- `Manuscript_en_v6_InjuryEpidemiology.md`：518 行、98,725 字符、99,464 字节（LF）、SHA-256 `8457dd67509b243329986f09a8d7bfdfe2a8f1aac1aff8ccbf845b9def46fa1e`，摘要 345 词 / 349 tokens、关键词 6、22 条文献含 4 条 Injury Epidemiology 本刊自引、6 主表 5 图不变。
- `STROBE_checklist_v6.md`：53 行，34 子项 Reported 33、N/A 1，Reported 33/33 = 100%（非 N/A）、33/34 = 97.1%（全部）。
- `Additional_file_1_InjuryEpidemiology_v6.md`：435 行、57,588 字符，S1 至 S9 全部保留（21/15/25、3+21+21+21、21+21、41、65、34、21 行）。
- 构建脚本 `build_en_v6_revision.py` 29 项断言 0 失败，`build_additional_file_v6.py` 110 项 0 失败，`verify_strobe_v6.py` 463 项 0 失败（PASS），`verify_additional_file_v6.py` 418 项 0 失败（PASS，含内部标记 17 类负向检查），`check_numbers_en_v6.py` 468 项 0 失败（FAIL 0，摘要 345/349）。
- writing_check 三件均"通过"，gate_text（门 C）三件均 FAIL 0 / WARN 0（见 v6_writing_check_*.txt、v6_gate_text_*.txt）。
- 说明：Additional file 1 表格数值由原冻结数据重新生成并逐项断言，与 v5 完全一致（仅表头/表注/元数据文字变化）。

## 三、未完成（下一步）

- 门 A v6 校样重建与逐页目检（p001 至新页数）。
- 门 B v6 定稿确认复评（至少 2 家不同厂商，含 1 家 v5 未参与厂商）确认 P0 清零。
- 公开仓库同步 v6（新稿、STROBE v6、Additional v6、脚本与结果）并匿名回读，重建投稿包 投稿包_InjuryEpidemiology_v5 → 以 v6 三件重建 DOCX、更新 UPLOAD_MANIFEST.json 哈希与 投稿系统填报信息表，重跑 paper_quality_gate 与 writing-gate。
- 投稿门户状态：2026-12-28 15:39 与 15:42 HEAD 复测 submission.nature.com/new-submission/40621/3 仍 HTTP 503，未投稿未上锁，待门户恢复后提交并立即上锁、记投稿台账、追加 PROGRESS、同步看板 T-0086 与任务池标 [x]。

- 未改 A 车道在办候选与文件，未改投稿锁与投稿台账。
