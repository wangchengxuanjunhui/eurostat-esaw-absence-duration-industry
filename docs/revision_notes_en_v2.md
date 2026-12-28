# 英文升级稿 v2 修订记录（退稿处理车道 R-01 · Injury Epidemiology）

- 日期：2026-12-28
- 依据：`对抗自审_en_v1_InjuryEpidemiology.md` 第五节待修项（P0-1、P1-1 至 P1-3、P2-1 至 P2-4）与 `质量标准.md` 第六、八、九、十三节
- v2 主稿：`Manuscript_en_v2_InjuryEpidemiology.md`（518 行，93,013 字符，93,718 字节 LF，磁盘 CRLF 原始 SHA-256 `6a64fc9146767fb853df58ace2bb65d367594c0995411e58ee3251af33f1d5bc`），由 `_src/round013_absence_industry/build_en_v2_revision.py` 从 v1 构建，278 项断言全部通过
- v1 原件保持不变（磁盘原始 SHA-256 `44003f546273bb110a5c3bfc25a3762cda6735980fb990cd3f5113dc4ede7c1e`，524 行）

## 一、逐项修订对照（门 B v1 待修项）

| 编号 | 要求 | v2 处理位置 | 处理内容 | 状态 |
|---|---|---|---|---|
| P1-1 | 题名国家数与 Methods 不一致 | L1 题名 | 改为 `across 21 economic sectors in 31 European countries in 2014 and 30 in 2024`，与 Methods、摘要、Table 1 一致 | 已改 |
| P1-2 | days-lost 两方案表述过强，midpoint 标签需说明 | L98 Methods，L388 Table 3 表注 | 删去 `lie between` 与 `true total lies between the schemes` 两处表述，写明两方案给出确定性敏感性范围而非严格上下界，midpoint 为预设近似中点（算术中点 25.5、60.5、135.5 天及敏感性已报），两方案对开放段均保守，数值不变 | 已改 |
| P1-3 | 稿首 Version 行与稿尾 Internal working version 行属内部备注 | 原 L1、L522 至 L524 删除 | 两条内部备注迁入本记录，v2 不再保留内部路径与版本注释，行号重锚后正文 518 行 | 已改 |
| P2-1 | 行业外对照跨行业不独立与 BH 近似控制需说明 | L83 Statistical analysis | 补一句同国同年各行业外对照共享其余 20 个行业、彼此不独立，BH q 在该依赖下为近似多重性控制并按探索性解释 | 已改 |
| P2-2 | 2014 与 2024 选择理由 | L53 Data source and indicators | 补写 2024 为检索时最新可得年、2014 为十年前对照 | 已改 |
| P2-3 | EU27_2020 2014 行 1 例舍入差与 stable 措辞 | L495 Table 6 表注，L25 摘要 Conclusions，L186 Discussion | 表注补七段合计加 NSP 比 D_GE4 多 1 例（2,059,348 + 972,301 = 3,031,649 对 3,031,648）为舍入量级，摘要与讨论 stable 改 broadly similar | 已改 |
| P2-4 | Results days-lost 段 calendar days 限定与阈值引 [2] | L152 Results，L67 Methods | Results 首句写明 estimated days lost in calendar days，Methods 0.90 阈值理由处补 ESAW 方法学 [2] 指向 | 已改 |
| P0-1 | Declarations 数据可得性与公开仓库不一致 | 公开仓库（待下轮） | v2 全套材料已就绪，下一轮同步公开仓库并匿名回读，随后 Gate B v2 复评确认 P0 清零 | 待办 |

## 二、同步更新产物与核验结果

- STROBE v2：`STROBE_checklist_v2.md` 由 `verify_strobe_v2.py` 核验 442 项断言 0 失败，Reported 33/33 = 100%（33/34 = 97.1%），34 个子项行齐全，全部 L 锚点按 v2 重锚（移行后整体减 2，标题块 L1 至 L13），摘要 342 词（含 4 个结构标签 346 tokens，≤350），6 关键词，6 主表，5 图注，22 条 Vancouver 文献，含 4 条 Injury Epidemiology 本刊自引。
- 数字对账 v2：`check_numbers_en_v2.py` 共 366 项检查 0 失败（v1 原有 351 项全部保留并新增 15 项 v2 修订检查），原始 JSON 独立复算口径不变，表 1 至表 6 数值未改，摘要数字在正文全部有对应。
- Additional file 1 v2：`Additional_file_1_InjuryEpidemiology_v2.md`（408 行，53,431 字符，S1 至 S8 齐全，内嵌 STROBE v2），`build_additional_file_v2.py` 89 项断言全过，`verify_additional_file_v2.py` 368 项断言全过。
- 门禁：`Manuscript_en_v2_InjuryEpidemiology.md`、`STROBE_checklist_v2.md` 与 `Additional_file_1_InjuryEpidemiology_v2.md` 三件 writing_check 全部通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text 三件均 FAIL 0 / WARN 0。日志 `writing_check_manuscript_en_v2.txt`、`writing_check_strobe_v2.txt`、`writing_check_additional_v2.txt`、`gate_text_manuscript_en_v2.txt`、`gate_text_strobe_v2.txt`、`gate_text_additional_v2.txt`。
- 构建脚本与检查结果：`_src/round013_absence_industry/build_en_v2_revision.py` 与 `build_en_v2_revision_check.json`，`verify_strobe_v2.json`，`check_numbers_en_v2_result.json`，`build_additional_file_v2_check.json`，`verify_additional_file_v2.json`。

## 三、未改动与下一步

- 未改原始数据、阶段 1 与阶段 2 文件、U1 至 U5 结果 JSON 与脚本、v1 稿、中文旧稿与图件、A 车道候选、公开仓库、投稿锁与投稿台账，未投稿。
- 下一步：同步公开仓库并匿名回读（P0-1），随后做 Gate B v2 复评（至少 2 家独立厂商，含至少 1 家未参与 v1 的新厂商）确认 P0 清零，再重渲染门 A 校样与 final 门禁。
