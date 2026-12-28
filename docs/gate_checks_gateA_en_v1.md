# 门 A 逐页目检记录（英文升级稿 v1，Injury Epidemiology 投稿校样，40 页）

- 日期：2026-12-28（退稿处理车道 R-01）
- 对象：`Manuscript_en_v1_InjuryEpidemiology_门A校样.pdf`（40 页，565,957 字节，SHA-256 29d76858ef3f4f258965e8331de46c86af9ce0fa2c7571f47d9acfd2960c75d1）
- 排版件：`Manuscript_en_v1_InjuryEpidemiology_门A校样.docx`（80,920 字节，SHA-256 30837a914e016080ffd889310d7b414af78cae150e6f84cad97b1be8364987b9）
- 源稿：`Manuscript_en_v1_InjuryEpidemiology.md`（524 行，SHA-256 44003f546273bb110a5c3bfc25a3762cda6735980fb990cd3f5113dc4ede7c1e，构建前后未变）
- 构建脚本：`_src/round013_absence_industry/stage3/build_en_v1_proof.py`，构建元数据 `build_en_v1_proof_meta.json`
- 渲染：`python ~/.dsh/skills/submission-gate/scripts/render_pages.py <pdf> --dpi 110 --out _src/round013_absence_industry/gateA_en_v1_v2`，生成 p001 至 p040 共 40 张 PNG，再将全部 40 页按两页一版拼成 20 张对照版图（plates/pair_01 至 pair_20），全部用 `read_image` 看完
- 结论：**PASS（40 页逐页看完，无阻断项，无版式破损，无内容裁切）**

## 一、版式参数与结构核验

| 项目 | 实测 |
|---|---|
| 页面 | A4，正文 33 页纵向（第 1 至 32 页与第 40 页），表格 7 页横向（第 33 至 39 页） |
| 字体与行距 | Times New Roman 正文 12 pt，双倍行距，左对齐，四边距 2.5 cm（横向表页上下 2.0 cm 左右 2.2 cm） |
| 行号与页码 | 连续行号实测 2 至 925 共 924 个连续无跳号（第 1 行 Word 未显示行号），页脚 Page 1 of 40 至 Page 40 of 40 连续 |
| 表格 | 15 个表对象，行数 9/7/5/6/3/4/5/6/8/22/21/5/11/12/4，列数 3/2/8/9/11/10/8/5/3/8/8/7/2/3/4，共 755 个非空单元格，表头跨页重复且行不跨页，表内 7.5 至 9.0 pt |
| 公式 | 2 段 LaTeX 公式经 pandoc 转 Word 原生 OMML，文档 OMML 节点 6 个（第 7 页 Share21 真分式与求和号，第 10 页上下界两个真分式） |
| 文本层 | PDF 文本层 97,137 字符，无 Markdown 语法残留，无 LaTeX 残留，无空页 |
| 图件 | 5 张主图按 Injury Epidemiology 体例以独立文件提交，正文第 40 页只放 Figure 1 至 Figure 5 图注与源数据文件名，图注与源 CSV 沿用已核验的 v0.4 图组 |

## 二、逐页观察（40 页全部看完）

| 页码 | 行号 | 内容 | 观察 |
|---|---|---|---|
| 1 | 2-30 | 首部 Version 说明、题名、Running title、Authors、单位、通讯作者、ORCID、文章类型、Abstract 的 Background 与 Methods | 题名 14 pt 粗体居中三行，作者与通讯信息完整，16263597@cumt.edu.cn 完整，摘要标签粗体，无溢出 |
| 2 | 31-58 | Abstract 的 Results、Conclusions、Keywords，Background 起 | 关键词 6 个，摘要段落连续，行距均匀，行末百分比数字 42.43% 微溢出右边距约 10 pt 但在页面内 |
| 3 | 59-83 | Background 续，ESAW 框架与文献 [1] 至 [9] | 正文连续，引用方括号正常，无孤行 |
| 4 | 84-108 | Background 续，监测来源 [10] 至 [18] | 18.5% 行末微溢出同前，非裁切 |
| 5 | 109-133 | Background 续，严重度文献 [19] 至 [21] 与五个研究问题 (i) 至 (v) | 编号并列清楚，无压行 |
| 6 | 134-158 | Background 末，Methods 起，Data source and indicators | 小节标题粗体独立成行，代码式变量名 D_GE4、hsw_n2_04 正常 |
| 7 | 159-182 | 七段与四段定义，Share21 公式，覆盖率与残差定义 | OMML 真分式与求和号上下限正常，公式居中不压行，变量名完整 |
| 8 | 183-207 | Sample construction and definitions，Analysis plan and outcomes 起 | 规则与样本定义段落清楚，无公式溢出 |
| 9 | 208-232 | Analysis plan 的 P1 至 P5 与 S1 至 S10，Statistical analysis 起 | 条文列表在正文段落内连续，无列表缩进错位 |
| 10 | 233-256 | Statistical analysis 续，Partial identification bounds 起与上下界公式 | 两个 OMML 真分式上下排列居中，lower bound 与 upper bound 分别成行，无 LaTeX 残留 |
| 11 | 257-281 | 部分识别界说明，Estimation of days lost 与 External benchmark 起 | 天数方案枚举完整，无错位 |
| 12 | 282-305 | External benchmark 续，Sensitivity and robustness analyses | 九组敏感性列清，无溢出 |
| 13 | 306-331 | Study size, bias and missing data，STROBE 与 AI 使用披露，Results 起 | 披露句与 STROBE 指针完整，Results 标题层级清楚 |
| 14 | 332-356 | Results 的 Sample coverage 续与 National long-term absence share 起 | 数字密集但行距均匀，54.46% 行末微溢出同前 |
| 15 | 357-381 | 国家份额续，部分识别界描述 | 40.36% 行末微溢出同前，区间与符号正常 |
| 16 | 382-406 | Changes between 2014 and 2024，Sector-level composition 起 | 配对变化区间与 p 值连续，无折行断裂 |
| 17 | 407-431 | 行业层构成续，2024 与 2014 行业对比 | 95% 行末微溢出同前，表格指针（Table 4、Table 6 Panel B）完整 |
| 18 | 432-454 | 2014 行业格局，界方向，Estimated days lost 起 | 长段落连续，无孤行 |
| 19 | 455-480 | 损失天数结果续，Sensitivity and robustness 起 | 千分位数字与区间正常，无错位 |
| 20 | 481-505 | 天数方案一致性与敏感性续 | 数字与段落对齐整齐，无压行 |
| 21 | 506-530 | 敏感性续，External benchmark 起 | 全部显著性叙述与表指针完整 |
| 22 | 531-555 | 外部基准与独立验证续，Exploratory two-digit NACE 起 | 网址以外文字无溢出，EU27_2020 与 NSO Malta 数字正常 |
| 23 | 556-579 | 两位数行业续，Discussion 起，Principal findings | Discussion 标题层级清楚，段首缩进一致 |
| 24 | 580-604 | Principal findings 续，Comparison with the literature 起 | 文献引用与对比段完整 |
| 25 | 605-629 | 文献比较续，Measurement and reporting implications 起 | 长段无溢出，数字与百分号正常 |
| 26 | 630-654 | 测量与报告含义续 | 无表格或公式跨页，段落完整 |
| 27 | 655-679 | 时间比较续，Implications for injury surveillance and prevention | 负号与区间正常，无压行 |
| 28 | 680-704 | 监测与预防含义续，Limitations 起 | 段落连贯，无孤行 |
| 29 | 705-728 | Limitations 续，Conclusions 起 | 结论段完整，数字与摘要一致，无溢出 |
| 30 | 729-757 | Declarations：Ethics、Consent、Availability of data and materials（含仓库链接与 NSO Malta 链接）、Competing interests、Funding、Authors' contributions、Acknowledgements、Authors' information | 8 个 BMC 子标题粗体独立成行，两处网址完整换行不溢出，仓库地址逐字符可读 |
| 31 | 758-793 | Abbreviations、Use of AI-assisted technologies、References 起 [1] 至 [9] | 缩写表 9 条完整，参考文献 10.5 pt 悬挂缩进，DOI 完整 |
| 32 | 794-827 | References [10] 至 [22] | 22 条文献全部完整，含 4 条 Injury Epidemiology 本刊自引，悬挂缩进整齐，无缺编号 |
| 33 | 828-838 | Tables 标题，Table 1 的 Panel A 国家资格、Panel B 国家集合、Panel C 未指明时长份额与表注 | 横向页表内 8.5 至 9 pt，三面板与表注同页，表头重复，无单元格截断 |
| 34 | 839-850 | Table 2 的 Panel A 国家份额、Panel B 部分识别界、Panel C 国家内变化与表注 | 11 列表 Panel B 完整在页内，表头换行正常，表注紧随表下同页 |
| 35 | 851-861 | Table 3 的 Panel A 国家天数估计、Panel B 行业前五后五、Panel C 方案一致性与表注 | 三面板与表注同页，数字列对齐，无溢出 |
| 36 | 862-869 | Table 4 的 2024 年 21 个 NACE 一级行业国家份额、行业外对照、常规对照、BH q 与天数估计与表注 | 21 行 8 列横向 7.5 pt 全部可读，表头重复，无分页截断，表注同页 |
| 37 | 870-876 | Table 5 的 2014 年 20 个可报告大类比与表注 | 20 行 8 列同页完整，表注含 T 类脚注数字，无溢出 |
| 38 | 877-882 | Table 6 的 Panel A 阈值敏感性、Panel B 其他敏感性与稳健性、Panel C 外部基准前半 | 表头跨页重复设置生效，Panel B 12 行完整，Panel C 起于本页页尾 |
| 39 | 883-898 | Table 6 的 Panel C 续（EU27_2020 余下行与 NSO Malta 四行）与表注，Supplementary tables (Additional file 1) 的 S1 至 S8 列表 | Panel C 续页表头自动重复， Malta 小表完整，表注同页，S1 至 S8 八条项目符号完整 |
| 40 | 899-925 | Figure legends 的 Figure 1 至 Figure 5 与文末内部溯源注释 | 五条图注各带源数据文件名，图注段完整，文末内部注释为 8.5 pt 斜体 |

## 三、首版校样发现并已修复的版式问题

首版纵向表格校样（38 页，SHA-256 aa1ca9dd…）同样 38 页逐页看完，发现 4 处版式问题并改脚本重建：

1. Table 1 题头与表头单独落在第 32 页页底，表体在第 33 页，表头与表体分离。已改为每个主表起新页，表 1 完整落在第 33 页。
2. Table 2 表注孤立在第 34 页页首，与第 33 页的表体分离。横向版面后 Table 2 三面板与表注同落第 34 页。
3. Table 5 在第 35 页页底仅排 1 行数据后断页，Table 6 Panel B 在第 36 页页底仅排 1 行后断页。已改为每表新页，Table 5 与 Table 6 Panel B 各自完整成页。
4. 纵向 6.5 pt 表格偏小且正文两端对齐时行末数字微溢。已把 Tables 段改为横向页（A4 横向，表内 7.5 至 9.0 pt，总宽 25.3 cm）并将正文改左对齐，重新渲染逐页复看。

## 四、非阻断观察（不阻断投稿，正式上传前处理）

1. 第 1 页顶部 `Version: v1 … prepared 2026-12-28 under the rejection-handling lane (R-01) … This version replaces Manuscript_draft_v0.4.md` 与第 40 页文末 `Internal working version v1 …` 属内部溯源备注，正式投稿版应移除或迁移至 Cover Letter 与补充说明。注意 `verify_strobe_v1.py` 目前把 STROBE 锚点定在第 1 行与第 524 行，删除或改动首尾行后须同步重锚 STROBE 清单并复跑 446 项断言。
2. Table 6 Panel C 跨第 38 与第 39 页，页 39 自动重复表头，属长表正常跨页。若要强制单页，可在 Panel C 前加分页。
3. 正文 5 处行末百分比或句点（42.43%、18.5%、54.46%、40.36%、95%）因 Word 不对数字断行，右缘超出正文右边界约 2 至 10 pt，仍在页面物理边缘 61 pt 以内，未裁切，横向表页第 33 页 D_GE4. 超出 1.8 pt，同属标点悬挂。
4. 第 1 页行号从 2 开始（Word 对首段首行的行号显示行为），全篇 2 至 925 连续，不影响行号定位。

## 五、未改范围与下一步

未改 `Manuscript_en_v1_InjuryEpidemiology.md`、原始数据、阶段 2 结果、U1 至 U6 文件、Additional file 1、旧版 v0.4、中文稿与 A 车道候选目录，未改投稿锁、投稿台账、PROGRESS.md、PENDING.md 与看板，未投稿未上锁。

下一步：门 B 不少于 3 家不同厂商独立对抗审稿（含对抗角色与复核角色）并逐条裁决，修订后复评 P0 清零，随后门 C 机械检查、writing-gate、paper_quality_gate、公开仓库同步匿名回读与投稿前检查记录更新。
