# 门 A 逐页目检记录（英文升级稿 v3，Injury Epidemiology 投稿校样，42 页）

- 日期：2026-12-28（退稿处理车道 R-01）
- 对象：`Manuscript_en_v3_InjuryEpidemiology_门A校样.pdf`（42 页，499,081 字节，SHA-256 2d8e0a4851ed2bd004f68f1d765a5515431b817ed7cba89805558e3b1a016836）
- 排版件：`Manuscript_en_v3_InjuryEpidemiology_门A校样.docx`（81,485 字节，SHA-256 d55e6ac3696fd13711f2175be17463261267eebe3fa0f1d419f09b4982df6b93）
- 源稿：`Manuscript_en_v3_InjuryEpidemiology.md`（518 行，95,992 字符，SHA-256 0f3c8ebc59cd4f319de8069c799b01e3d6a02072618e05d4c426147cb26f8ba1，构建前后未变）
- 构建脚本：`_src/round013_absence_industry/stage3/build_en_v3_proof.py`，构建元数据 `build_en_v3_proof_meta.json`
- 渲染：`python ~/.dsh/skills/submission-gate/scripts/render_pages.py <pdf> --dpi 110 --out _src/round013_absence_industry/gateA_en_v3`，生成 p001 至 p042 共 42 张 PNG，再按两页一版拼成 21 张对照版图（plates/pair_01 至 pair_21），全部用 `read_image` 看完
- 结论：**PASS（42 页逐页看完，无阻断项，无版式破损，无内容裁切）**

## 一、版式参数与结构核验

| 项目 | 实测 |
|---|---|
| 页面 | A4，正文 34 页纵向（第 1 至 34 页）与图注 1 页纵向（第 42 页），表格 7 页横向（第 35 至 41 页） |
| 字体与行距 | Times New Roman 正文 12 pt，双倍行距，左对齐，四边距 2.5 cm（横向表页上下 2.0 cm 左右 2.2 cm） |
| 行号与页码 | 连续行号实测 2 至 950 共 949 个连续无跳号（第 1 行 Word 未显示行号，跨段与横向节连续），页脚 Page 1 of 42 至 Page 42 of 42 连续且逐页核对通过 |
| 表格 | 15 个表对象，行数 9/7/5/6/3/4/5/6/8/22/21/5/11/12/4，列数 3/2/8/9/11/10/8/5/3/8/8/7/2/3/4，共 755 个非空单元格，表头跨页重复且行不跨页，表内 7.5 至 9.0 pt |
| 公式 | 2 段 LaTeX 公式经 pandoc 转 Word 原生 OMML，文档 OMML 节点 6 个（第 7 页 Share21 真分式与求和号，第 11 页上下界两个真分式） |
| 文本层 | PDF 文本层 98,745 字符，无 Markdown 表格残留，无 LaTeX 残留，无空页，无稿首 Version 行与稿尾 Internal working version 行 |
| 图件 | 5 张主图按 Injury Epidemiology 体例以独立文件提交，正文第 42 页放 Figure 1 至 Figure 5 图注与源数据文件名 |

## 二、逐页观察（42 页全部看完）

| 页码 | 行号 | 内容 | 观察 |
|---|---|---|---|
| 1 | 2-27 | 题名、Running title、Authors、单位、通讯作者、ORCID、文章类型、Abstract 的 Background 与 Methods | 题名 14 pt 粗体居中三行，作者上标 1 与通讯星号正常，16263597@cumt.edu.cn 完整，摘要标签粗体，无溢出 |
| 2 | 28-55 | Abstract 的 Results、Conclusions、Keywords，Background 起 | 关键词 6 个，摘要结构四标签齐全，主要口径句与未旗标主规格表述一致，行距均匀 |
| 3 | 56-80 | Background 续，ESAW 框架与文献 [1] 至 [9] | 正文连续，引用方括号正常，无孤行 |
| 4 | 81-105 | Background 续，监测来源 [10] 至 [18] | 段落连贯，百分数与编号正常 |
| 5 | 106-130 | Background 续，严重度文献 [19] 至 [21] 与五个研究问题 (i) 至 (v) | 编号并列清楚，无压行 |
| 6 | 131-155 | Background 末，Methods 起，Data source and indicators | 小节标题粗体独立成行，变量名 D_GE4、hsw_n2_04 正常 |
| 7 | 156-179 | 七段定义，Share21 公式，覆盖率与残差定义，Sample construction 起 | OMML 真分式与求和号上下限正常，公式居中不压行 |
| 8 | 180-204 | 样本资格、阈值、行业横断面与 2014 至 2024 变化口径 | 0.90 阈值与统一规则段落完整，无溢出 |
| 9 | 205-228 | 主要与次要结局 P1 至 P5、S1 至 S10 | 条文列表在正文段落内连续，S5 与 S9 新表述可读，无列表缩进错位 |
| 10 | 229-252 | 统计分析与多重比较、bootstrap 与软件版本 | 统计量与方法描述完整，无压行 |
| 11 | 253-276 | Partial identification bounds 与上下界公式，Estimation of days lost 起 | 两个 OMML 真分式上下排列居中，lower bound 与 upper bound 分别成行，无 LaTeX 残留 |
| 12 | 277-301 | 天数方案枚举，External benchmark 与 NSO Malta 口径 | 中点方案日期与 NSO 分母口径完整，无错位 |
| 13 | 302-326 | Sensitivity and robustness、Study size, bias and missing data、STROBE 与 AI 使用披露，Results 起 | 九组敏感性列清，新增未旗标主规格与旗标剔除说明可读，无溢出 |
| 14 | 327-351 | 样本覆盖、残差与旗标结果 | 数字密集但行距均匀，无截断 |
| 15 | 352-376 | 覆盖与残差续，国家长期缺勤份额与部分识别界 | 区间与符号正常，最大宽度与下界上界叙述完整 |
| 16 | 377-401 | 份额续，Changes between 2014 and 2024 起 | 主规格未旗标 12 国 +0.50、敏感性 15 国 +1.34 与区间 p 值表述一致，无折行断裂 |
| 17 | 402-426 | 变化续，行业层 2024 与 2014 对比与行业外对照 | 行业排序与数值连续，表指针完整 |
| 18 | 427-451 | 行业外对照与常规对照、BH q 与 2014 结果 | 相关系数 0.9961 与 0.9850 叙述清楚，无孤行 |
| 19 | 452-476 | 2014 行业格局续，Estimated days lost 起 | 千分位数字与区间正常，无错位 |
| 20 | 477-501 | 损失天数与长期段占比，方案一致性 | 数字与段落对齐整齐，无压行 |
| 21 | 502-526 | 天数方案续，Sensitivity and robustness 起 | 阈值 0.80 至 0.95 与未旗标主规格数值可读，新增旗标敏感性叙述接到下页 |
| 22 | 527-551 | 旗标剔除敏感性结果续（Supplementary Table S9），统一规则与旧规则比较，External benchmark 起 | U7 新增结果完整，含 H 与 R 的 q 判定变化、J 与 P 方向变化、U 2.96，无溢出 |
| 23 | 552-576 | EU27_2020 汇总差与 NSO Malta 独立验证，Exploratory two-digit NACE 起 | EU27 2014 舍入差 1 count 叙述可读，NSO 三个比例与差值完整 |
| 24 | 577-601 | 两位数行业结果续，Discussion 起，Principal findings | Discussion 标题层级清楚，段首缩进一致 |
| 25 | 602-625 | Principal findings 续，Comparison with the literature 起 | 文献引用与对比段完整，梯度措辞指向行业外对比排序 |
| 26 | 626-650 | 文献比较续，Measurement and reporting implications 起 | 长段无溢出，数字与百分号正常 |
| 27 | 651-676 | 测量与报告含义续 | 无表格或公式跨页，段落完整 |
| 28 | 677-701 | 时间比较与监测预防含义起 | 负号与区间正常，无压行 |
| 29 | 702-726 | 监测与预防含义续，Limitations 起 | 段落连贯，无孤行 |
| 30 | 727-751 | Limitations 续，Conclusions 起 | 结论段完整，数字与摘要一致，无溢出 |
| 31 | 752-777 | Conclusions 续，Declarations 前五项 | 8 个 BMC 子标题粗体独立成行，仓库链接完整换行不溢出 |
| 32 | 778-809 | Declarations 的 Authors' contributions、Acknowledgements、Authors' information、Abbreviations、AI 使用披露、References [1] 至 [4] | 缩写表 9 条完整，文献 [3] 含 Updated 25 September 2026 与 accessed 25 December 2026 |
| 33 | 810-850 | References [5] 至 [20] | 20 条文献完整，DOI 悬挂缩进整齐，无缺编号 |
| 34 | 851-856 | References [21] 至 [22] | 末两条完整，页面大部留白，为横向 Tables 节前正常分节留白 |
| 35 | 857-867 | Tables 标题，Table 1 的 Panel A 国家资格、Panel B 国家集合、Panel C 未指明时长份额与表注 | 横向页表内 8.5 至 9 pt，三面板与表注同页，表头重复，无单元格截断 |
| 36 | 868-880 | Table 2 的 Panel A 国家份额、Panel B 部分识别界、Panel C 国家内变化与表注 | 11 列表 Panel B 完整在页内，Panel C 行名含 main specification 与 sensitivity 标注，表注同页 |
| 37 | 881-892 | Table 3 的 Panel A 国家天数估计、Panel B 行业前五后五、Panel C 方案一致性与表注 | 三面板与表注同页，数字列对齐，无溢出 |
| 38 | 893-900 | Table 4 的 2024 年 21 个 NACE 一级行业国家份额、行业外对照、常规对照、BH q 与天数估计与表注 | 21 行 8 列横向 7.5 pt 全部可读，表头重复，无分页截断，表注同页 |
| 39 | 901-907 | Table 5 的 2014 年 20 个可报告大类与表注 | 20 行 8 列同页完整，表注含 T 类脚注数字，无溢出 |
| 40 | 908-913 | Table 6 的 Panel A 阈值敏感性、Panel B 其他敏感性与稳健性、Panel C 外部基准前半 | Panel A 列名与 All-common (sensitivity)、Unflagged (main) 一致，Panel B 旗标剔除行补述可读 |
| 41 | 914-931 | Table 6 的 Panel C 续（EU27_2020 余下行与 NSO Malta 四行）与表注，Supplementary tables 的 S1 至 S9 列表 | Panel C 续页表头自动重复，NSO Malta 小表完整，表注含 EU27 舍入差与 NSO 分母口径，S1 至 S9 九条项目符号完整 |
| 42 | 932-950 | Figure legends 的 Figure 1 至 Figure 5 | 五条图注各带源数据文件名，段完整，页面无内部溯源注释 |

## 三、v3 相对 v1/v2 版面变化核验

1. 删去稿首 Version 行与稿尾 Internal working version 行后，第 1 页从题名开始，第 42 页止于 Figure 5 图注，正文未出现空行或残留斜体备注。
2. 摘要扩为 345 词后第 1 页与第 2 页衔接正常，无摘要跨页溢出或标签孤立。
3. 新增 U7 旗标敏感性内容分布在第 9 至 10 页（Methods）、第 13 页（敏感性清单）、第 21 至 22 页（Results 段）、第 40 页（Table 6 Panel B 行）与第 41 页（Supplementary S9 列表），无版面错位。
4. Page 34 仅排 References [21] 至 [22] 共 6 行，为 Tables 横向节前的分节留白，属正常版式，未发现空页或内容缺失。

## 四、非阻断观察

1. 第 1 页行号从 2 开始，为 Word 对文档首行不显示行号的行为，全篇 2 至 950 连续。
2. Page 34 末两条文献后留白约三分之二页，是纵向正文节与横向表格节之间的分页结果，不影响阅读与投稿格式。
3. Table 6 Panel C 跨第 40 与第 41 页，第 41 页自动重复表头，属长表正常跨页。

## 五、未改范围与下一步

未改 `Manuscript_en_v3_InjuryEpidemiology.md`、原始数据、阶段 2 结果、U1 至 U7 脚本与结果、Additional file 1 v3、STROBE v3、旧版 v1 与 v2 稿件、中文稿与 A 车道候选目录，未改投稿锁、投稿台账、PROGRESS.md、PENDING.md 与看板，未改公开仓库，未投稿未上锁。

下一步：门 B v3 确认复评（至少 2 家不同厂商且含 1 家 v2 复评未参与的厂商），确认 P0 仍清零并逐项核对 P1-A 与 P1-B 已改毕，随后公开仓库同步 v3 并匿名回读，再更新终检与投稿前检查记录。
