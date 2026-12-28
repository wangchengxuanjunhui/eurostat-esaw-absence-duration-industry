# 门 A 逐页目检记录（英文升级稿 v5，Injury Epidemiology 投稿校样，42 页）

- 日期：2026-12-28（退稿处理车道 R-01）
- 对象：`Manuscript_en_v5_InjuryEpidemiology_门A校样.pdf`（42 页，503,049 字节，SHA-256 `3b6f176523ad40ee38c05f6c89f32e7bc02744c8cefbb64e4bc547e807ce4a59`）
- 排版件：`Manuscript_en_v5_InjuryEpidemiology_门A校样.docx`（82,275 字节，SHA-256 `0d7e33736cba8f3bf3bdc03cfb2a3f75e15c9481795ac9b5a097cb1798f7b9b9`）
- 源稿：`Manuscript_en_v5_InjuryEpidemiology.md`（518 行，98,699 字符，99,438 字节 LF，SHA-256 `ebe2b0e4a4f938070c37a9d813b1c25dcd4fca30f918db4282762d126c35ac41`，构建前后未变）
- 构建脚本：`_src/round013_absence_industry/stage3/build_en_v5_proof.py`（由 v4 校样脚本派生，仅替换版次 v5），构建元数据 `build_en_v5_proof_meta.json`（stage3 目录）
- 渲染与核验：`python ~/.dsh/skills/submission-gate/scripts/render_pages.py <pdf> --dpi 110 --out _src/round013_absence_industry/gateA_en_v5`，生成 p001 至 p042 共 42 张 PNG，再按两页一版拼成 21 张对照版图（`plates/pair_01` 至 `pair_21`），全部用 `read_image` 看完。文本层与标记核查脚本 `_src/round013_absence_industry/stage3/inspect_v5_proof.py`、`inspect_v5_proof2.py`、`proof_v5_stats.py`
- 结论：**PASS（42 页逐页看完，无阻断项，无版式破损，无内容裁切）**

## 一、版式参数与结构核验

| 项目 | 实测 |
|---|---|
| 页面 | A4，正文 34 页纵向（第 1 至 34 页）与图注 1 页纵向（第 42 页），表格 7 页横向（第 35 至 41 页） |
| 字体与行距 | Times New Roman 正文 12 pt，双倍行距，左对齐，四边距 2.5 cm（横向表页上下 2.0 cm 左右 2.2 cm） |
| 行号与页码 | 连续行号实测 2 至 973 共 972 个连续编号全部命中、0 缺号（第 1 行 Word 未显示行号，跨段与横向节连续），页脚 Page 1 of 42 至 Page 42 of 42 逐页实测一致 |
| 表格 | 15 个表对象，行数 9/7/5/6/3/4/5/6/8/22/21/5/11/12/4，列数 3/2/8/9/11/10/8/5/3/8/8/7/2/3/4，共 755 个非空单元格，表头跨页重复且行不跨页，表内 7.5 至 9.0 pt |
| 公式 | 2 段 LaTeX 公式经 pandoc 转 Word 原生 OMML，文档 OMML 节点 6 个（第 7 页 Share21 真分式与求和号，第 11 页上下界两个真分式） |
| 文本层 | PDF 文本层 103,148 字符，无 Markdown 表格残留，无 LaTeX 残留，无空页，无稿首 Version 行与稿尾 Internal working version 行 |
| 图件 | 5 张主图按 Injury Epidemiology 体例以独立文件提交，正文第 42 页放 Figure 1 至 Figure 5 图注与源数据文件名 |

## 二、逐页观察（42 页全部看完）

| 页码 | 行号 | 内容 | 观察 |
|---|---|---|---|
| 1 | 2-27 | 题名、Running title、Authors、单位、通讯作者、ORCID、文章类型、Abstract 的 Background 与 Methods | 题名 14 pt 粗体居中三行，作者上标 1 与通讯星号正常，`*Corresponding author` 星号正常显示，16263597@cumt.edu.cn 完整，摘要标签粗体，无溢出 |
| 2 | 28-54 | Abstract 的 Results、Conclusions、Keywords，Background 起 | 关键词 6 个，摘要结构四标签齐全，extraterritorial organisations 与主规格口径一致，行距均匀 |
| 3 | 55-79 | Background 续，ESAW 框架与文献 [1] 至 [8] | 正文连续，引用方括号正常，无孤行 |
| 4 | 80-104 | Background 续，监测来源 [9] 至 [18] | 段落连贯，百分数与编号正常 |
| 5 | 105-129 | Background 续，严重度文献 [19] 至 [21] 与五个研究问题 (i) 至 (v) | 编号并列清楚，无压行 |
| 6 | 130-154 | Background 末句（leave-one-country-out 跨页续），Methods 起，Data source and indicators | 小节标题粗体独立成行，变量名 D_GE4、hsw_n2_04 正常 |
| 7 | 155-176 | 活动与时长维度、Share21 公式、覆盖率与残差定义、国家内两种对比 | OMML 真分式与求和号上下限正常，公式居中不压行 |
| 8 | 177-201 | Sample construction and definitions，0.90 阈值口径澄清（P2-C），行业横断面与统一规则 | 180 至 185 行的 prespecified choice 与 ESAW [2] 归因表述衔接清楚，无溢出 |
| 9 | 202-226 | 样本规则续，Analysis plan and outcomes 的 P1 至 P5 与 S1 至 S7 | 条文列表在正文段落内连续，无列表缩进错位，S4 行用 threshold checks 字样且不含 in place of 旧口径 |
| 10 | 227-251 | S7 至 S10、正向/负向判定与 BH 说明、Statistical analysis、bootstrap 与软件版本 | 统计量与方法描述完整，种子 20261225 与 20,000 次置换可读 |
| 11 | 252-275 | 组类说明、Partial identification bounds 标题与上下界两个 OMML 公式、Estimation of days lost 起 | 两个真分式上下排列居中，lower bound 与 upper bound 分别成行，无 LaTeX 残留 |
| 12 | 276-300 | 天数方案枚举、预设取值句、lower-bound 映射澄清（P2-B）、External benchmark 与 EU27_2020 | 282 至 284 行 prespecified mapping 与 31/91 天带下沿对照句完整，中点方案与日历天说明无错位 |
| 13 | 301-325 | EU27 一致性、独立验证 NSO Malta、Sensitivity and robustness analyses（P1-A 附加检查表述） | 315 至 317 行 on top of the 0.90 coverage rule 完整，九组敏感性列清，extreme countries 表述为 2014 年 LV 与 BG、2024 年 BG |
| 14 | 326-351 | Study size, bias and missing data、D_GE4 恒等与舍入差、STROBE 与 AI 使用披露、Results 起 | 伦理与 AI 披露段完整，extreme 国家值（LV 0.77%，12/1,564）与舍入差 2 与 3 counts 叙述无截断 |
| 15 | 352-376 | 样本覆盖、残差与旗标结果，样本国家集差异句，EU27 2014 与 2024 汇总差 | DE、HR、RO 仅 2024 入主样本与 HU、LV、UK 仅 2014 入主样本句完整，100.00% 未指明残差列举含 DE、HR、NO |
| 16 | 377-402 | 国家长期缺勤份额 2014 与 2024，部分识别界与池化界，主样本外宽界 | 区间与符号正常，最大宽度 LV 9.33 与 DK 7.02 表述完整，无折行断裂 |
| 17 | 403-425 | 主样本外宽界续，Changes between 2014 and 2024，主规格 +0.50 与敏感性 +1.34、TOTAL +1.35，损失天数变化 | 主规格 12 国与 15 国敏感性口径清楚，+85.60 与 +146.96 天数字与 Table 3 一致 |
| 18 | 426-451 | 行业层 2024 与 2014 格局，行业外对比最大正值列举（P2-D），负向列举与 BH q | 441 行正向列在 E +2.40 后含 S +1.96 与 O +1.19，负向句止于 P −0.20 (9/9)，数字无溢出 |
| 19 | 452-476 | 常规对比、2014 年 20 个可报告大类、部分识别界逐对方向 | 相关系数 0.9961 与 0.9850 叙述清楚，无孤行 |
| 20 | 477-501 | 部分识别界续，Estimated days lost per 100 recorded accidents 与损失天数结果 | 千分位数字与区间正常，2,733.26 至 4,292.78 天与长期段占比 82.89% 至 86.65% 表述无错位 |
| 21 | 502-525 | 损失天数行业层前五、方案一致性、算术中点敏感性，Sensitivity and robustness analyses 结果起 | 阈值 0.80 至 0.95 与未旗标主规格数值可读，Spearman 0.9690 至 0.9959 无压行 |
| 22 | 526-550 | TOTAL 与极端国家、旗标剔除、统一规则、U7 行业外对比结果，P1-A capping 结果句 | 544 至 547 行 Capping ... within the main sample (on top of the 0.90 coverage rule) did not change the sample 完整，U7 的 q 与方向变化数字可读 |
| 23 | 551-574 | 旧规则旗标剔除五类对照与旧规则到统一规则三类对照区分，External benchmark，EU27_2020 汇总 | 五类（A、D、E、J、P）与三类（E、J、P）及旧规则到统一规则中位数叙述清楚，EU27 2014 差 8,136/8,140 写明 |
| 24 | 575-599 | NSO Malta 三个比例与差值，Exploratory two-digit NACE results，19 个可报告大类正负变化 | NSO 三个比例 27.30%、27.59%、27.87% 与差值 −0.25、+0.04、+0.31pp 完整，两位数结果无截断 |
| 25 | 600-622 | 两位数结果末，Discussion 起，Principal findings | Discussion 标题层级清楚，段首缩进一致，结论强度为描述性口径 |
| 26 | 623-648 | Comparison with the literature，Injury Epidemiology 本刊文献 [9] 至 [11] | 文献对比段完整，inclusion 句引用 [5, 6]、[9]、[21] 与正文对应 |
| 27 | 649-673 | 文献比较续，Measurement and reporting implications | 长段无溢出，[3] 与 [2] 官方来源说明可读，Statistics Explained 服务中断记载完整 |
| 28 | 674-698 | 测量含义续，负担换算与 EU27 汇总差异，时间比较起 | 负号与区间正常，+3.72 与 −5.69 个百分点及覆盖率 0.6793 叙述一致 |
| 29 | 699-723 | 时间比较续，旧规则到统一规则对照（E、J、P）与统一样本内旗标剔除对照（A、H）区分，Implications for injury surveillance and prevention 起 | 两类对照参照样本不同写明，段落连贯，无孤行 |
| 30 | 724-748 | 监测与预防含义续，Limitations 起 | 局限段完整，日历天与 183 天截尾说明可读，无溢出 |
| 31 | 749-773 | Limitations 续，Conclusions 起 | 局限段数字与摘要一致，结论用 extraterritorial organisations，无溢出 |
| 32 | 774-801 | Conclusions 续，Declarations 前六项（含 Availability 的 docs/analysis_plan.md 路径 P2-E） | 8 个 BMC 子标题粗体独立成行，787 行 (docs/analysis_plan.md) 与仓库 URL 完整不溢出 |
| 33 | 802-834 | Acknowledgements、Authors' information、Abbreviations、Use of AI-assisted technologies、References [1] 至 [6] | 缩写表 9 条完整，文献 [3] 含 Updated 25 September 2026 与 accessed 25 December 2026，悬挂缩进整齐 |
| 34 | 835-875 | References [7] 至 [22] | 16 条文献完整，DOI 悬挂缩进整齐，无缺编号，页面下部留白为横向 Tables 节前正常分节留白 |
| 35 | 876-886 | Tables 标题，Table 1 的 Panel A 国家资格、Panel B 国家集合、Panel C 未指明时长份额与表注 | 横向页表内 8.5 至 9 pt，三面板与表注同页，Panel B 含 HR、RO 仅 2024 行，无单元格截断 |
| 36 | 887-899 | Table 2 的 Panel A 国家份额、Panel B 部分识别界、Panel C 国家内变化与表注 | 11 列表 Panel B 完整在页内，Panel C 行名含 main specification 与 sensitivity 标注，表注同页 |
| 37 | 900-911 | Table 3 的 Panel A 国家天数估计、Panel B 行业前五后五、Panel C 方案一致性与表注 | 904 行行名单位已为 days（P2-A），909 行表注含 prespecified mapping 说明（P2-B），三面板与表注同页，数字列对齐 |
| 38 | 912-919 | Table 4 的 2024 年 21 个 NACE 一级行业国家份额、行业外对照、常规对照、BH q 与天数估计与表注 | 21 行 8 列横向 7.5 pt 全部可读，表头重复，无分页截断，表注同页 |
| 39 | 920-926 | Table 5 的 2014 年 20 个可报告大类与表注 | 20 行 8 列同页完整，表注含 T 类脚注数字，无溢出 |
| 40 | 927-932 | Table 6 的 Panel A 阈值敏感性、Panel B 其他敏感性与稳健性（含 P1-A 新行名）、Panel C 外部基准前半 | Panel B 新行名 Unspecified-duration share cap 10%, 20%, 25% within the main sample (on top of the 0.90 coverage rule) 两行排入单元格且无裁切，结果列不变，Panel C 前半完整 |
| 41 | 933-954 | Table 6 的 Panel C 续（EU27_2020 余下与 NSO Malta 四行）与表注（P1-A 附加检查说明），Supplementary tables 的 S1 至 S9 列表（v5 指针） | Panel C 续页表头自动重复，表注 939 至 941 行含 within the main sample in addition to the 0.90 coverage rule, not in place of it 与 LV 9.33%/DK 7.02% 说明，953 行 S8 为 v5 稿 STROBE |
| 42 | 955-973 | Figure legends 的 Figure 1 至 Figure 5 | 五条图注各带源数据文件名（Figure1_source.csv 至 Figure5_source.csv），段完整，页面无内部溯源注释 |

## 三、v5 相对 v4 的版面变化核验

1. P2-C（0.90 阈值归因）在第 8 页第 180 至 185 行 Methods，改为 prespecified choice 与 ESAW 方法学只说明残差不可拆分，段落连贯无溢出。
2. P2-B（lower-bound 预设映射）在第 12 页第 282 至 284 行 Methods 与第 37 页第 909 行 Table 3 表注，两处均补写 M1-3 与 M3-6 取 32 与 92 天而非 31 与 91 天带下沿，无错位。
3. P1-A（未指明时长上限口径）在第 13 页第 315 至 317 行 Methods、第 22 页第 544 至 547 行 Results、第 40 页 Table 6 Panel B 行名（两行排入）与第 41 页第 939 至 941 行表注，四处统一为 main sample 内叠加于 0.90 覆盖规则之上的附加检查，旧措辞 in place of the coverage rule 全文 0 命中。
4. P2-D（Results 正负列举）在第 18 页第 441 行，正向含 S +1.96 与 O +1.19，负向止于 P −0.20 (9/9)，与 Table 4 数字未变。
5. P2-E（Data availability 路径）在第 32 页第 787 行，补 (docs/analysis_plan.md)，仓库 URL 完整。
6. P2-A（Table 3 Panel C 单位）在第 37 页第 904 行，行名单位 pp 改 days，数值 +85.60 与 +146.96 不变，另两行 long-term day share 的 pp 单位保留且语义正确。
7. 版次指针：第 41 页第 953 行 Supplementary Table S8 描述改为 v5 manuscript，S9 行保留，全文 STROBE checklist for the v4 manuscript 0 命中。
8. 页数维持 42 页，行号由 v4 的 2 至 967 变为 2 至 973 连续（多 6 行），文本层由 102,104 字符变为 103,148 字符（多 1,044 字符），未产生孤行、空页或跨页断裂。

## 四、非阻断观察

1. 第 1 页行号从 2 开始，为 Word 对文档首行不显示行号的行为，全篇 2 至 973 连续无跳号。
2. 第 34 页 References [7] 至 [22] 后留白约半页，是纵向正文节与横向表格节之间的分页结果，不影响阅读与投稿格式。
3. Table 6 Panel C 跨第 40 与第 41 页，第 41 页自动重复表头，属长表正常跨页。
4. 第 9 页第 223 行 Secondary outcome S4 仍用 unspecified-duration threshold checks (10%, 20% and 25%) 字样，不含 in place of the coverage rule 旧口径，与主文、Table 6 Panel B 行名与表注的 in-sample cap 说法不冲突，本轮不改源稿。
5. 第 5 至 6 页 Background 末句 leave-one-country-out 在连字符处跨页续行，属正常英文断词。

## 五、未改范围与下一步

未改 `Manuscript_en_v5_InjuryEpidemiology.md`、原始数据、阶段 2 结果、U1 至 U7 脚本与结果、Additional file 1 v5、STROBE v5、旧版 v1 至 v4 稿件、中文稿与 A 车道候选目录，未改投稿锁、投稿台账、PROGRESS.md、PENDING.md 与看板，未改公开仓库，未投稿未上锁。

下一步：同步公开仓库 v5（英文 v5 稿、Additional file 1 v5、STROBE v5、修订 v5 记录与门 A v5 记录等）并匿名无 token 回读核验，随后做门 B v5 定稿确认复评（至少 2 家且含 1 家 v4 未参与厂商），确认 P0 仍清零后做终检与投稿前检查记录更新，再投稿。
