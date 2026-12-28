# 门 A 逐页目检记录（英文升级稿 v4，Injury Epidemiology 投稿校样，42 页）

- 日期：2026-12-28（退稿处理车道 R-01）
- 对象：`Manuscript_en_v4_InjuryEpidemiology_门A校样.pdf`（42 页，501,151 字节，SHA-256 `949bab91890844c66519741efe001a3976c11d56f1b494c9314d7ee25f9b1e1c`）
- 排版件：`Manuscript_en_v4_InjuryEpidemiology_门A校样.docx`（81,925 字节，SHA-256 `9d4bf3d2d0c2d9f7a1915cd882079da7b3294e5c2c68ad834cdb0e7c28d54783`）
- 源稿：`Manuscript_en_v4_InjuryEpidemiology.md`（518 行，97,691 字符，SHA-256 `5f8fa4ef119ab4fe240365a35d954f484bce838673d7745eaa6349c1e8fc3587`，构建前后未变）
- 构建脚本：`_src/round013_absence_industry/stage3/build_en_v4_proof.py`，构建元数据 `build_en_v4_proof_meta.json`
- 渲染：`python ~/.dsh/skills/submission-gate/scripts/render_pages.py <pdf> --dpi 110 --out _src/round013_absence_industry/gateA_en_v4`，生成 p001 至 p042 共 42 张 PNG，再按两页一版拼成 21 张对照版图（`plates/pair_01` 至 `pair_21`），全部用 `read_image` 看完
- 结论：**PASS（42 页逐页看完，无阻断项，无版式破损，无内容裁切）**

## 一、版式参数与结构核验

| 项目 | 实测 |
|---|---|
| 页面 | A4，正文 34 页纵向（第 1 至 34 页）与图注 1 页纵向（第 42 页），表格 7 页横向（第 35 至 41 页） |
| 字体与行距 | Times New Roman 正文 12 pt，双倍行距，左对齐，四边距 2.5 cm（横向表页上下 2.0 cm 左右 2.2 cm） |
| 行号与页码 | 连续行号实测 2 至 967 共 966 个连续无跳号（第 1 行 Word 未显示行号，跨段与横向节连续），页脚 Page 1 of 42 至 Page 42 of 42 连续且逐页核对通过 |
| 表格 | 15 个表对象，行数 9/7/5/6/3/4/5/6/8/22/21/5/11/12/4，列数 3/2/8/9/11/10/8/5/3/8/8/7/2/3/4，共 755 个非空单元格，表头跨页重复且行不跨页，表内 7.5 至 9.0 pt |
| 公式 | 2 段 LaTeX 公式经 pandoc 转 Word 原生 OMML，文档 OMML 节点 6 个（第 7 页 Share21 真分式与求和号，第 11 页上下界两个真分式） |
| 文本层 | PDF 文本层 102,104 字符，无 Markdown 表格残留，无 LaTeX 残留，无空页，无稿首 Version 行与稿尾 Internal working version 行 |
| 图件 | 5 张主图按 Injury Epidemiology 体例以独立文件提交，正文第 42 页放 Figure 1 至 Figure 5 图注与源数据文件名 |

## 二、逐页观察（42 页全部看完）

| 页码 | 行号 | 内容 | 观察 |
|---|---|---|---|
| 1 | 2-27 | 题名、Running title、Authors、单位、通讯作者、ORCID、文章类型、Abstract 的 Background 与 Methods | 题名 14 pt 粗体居中三行，作者上标 1 与通讯星号正常，`*Corresponding author` 星号正常显示，16263597@cumt.edu.cn 完整，摘要标签粗体，无溢出 |
| 2 | 28-54 | Abstract 的 Results、Conclusions、Keywords，Background 起 | 关键词 6 个，摘要结构四标签齐全，extraterritorial organisations 与主规格口径一致，行距均匀 |
| 3 | 55-79 | Background 续，ESAW 框架与文献 [1] 至 [9] | 正文连续，引用方括号正常，无孤行 |
| 4 | 80-104 | Background 续，监测来源 [10] 至 [18] | 段落连贯，百分数与编号正常 |
| 5 | 105-129 | Background 续，严重度文献 [19] 至 [21] 与五个研究问题 (i) 至 (v) | 编号并列清楚，无压行 |
| 6 | 130-154 | Background 末，Methods 起，Data source and indicators | 小节标题粗体独立成行，变量名 D_GE4、hsw_n2_04 正常 |
| 7 | 155-176 | 七段定义，Share21 公式，覆盖率与残差定义，Sample construction 起 | OMML 真分式与求和号上下限正常，公式居中不压行 |
| 8 | 177-201 | 样本资格、阈值、行业横断面与 2014 至 2024 变化口径 | 0.90 阈值与统一规则段落完整，无溢出 |
| 9 | 202-226 | 主要与次要结局 P1 至 P5、S1 至 S10 | 条文列表在正文段落内连续，无列表缩进错位 |
| 10 | 227-251 | 统计分析与多重比较、bootstrap 与软件版本 | 统计量与方法描述完整，无压行 |
| 11 | 252-275 | Partial identification bounds 与上下界公式，Estimation of days lost 起 | 两个 OMML 真分式上下排列居中，lower bound 与 upper bound 分别成行，无 LaTeX 残留 |
| 12 | 276-300 | 天数方案枚举（含预设取值句）、External benchmark 与 NSO Malta 口径 | 中点方案日期与 NSO 分母口径完整，预设下界/中点取值句清楚，无错位 |
| 13 | 301-325 | Sensitivity and robustness、Study size, bias and missing data、STROBE 与 AI 使用披露，Results 起 | 九组敏感性列清，旗标国 BE、FR、NL 在统一变化样本与 2014 主样本两处口径可读，极端国家表述为 2014 年 LV 与 BG、2024 年 BG，无溢出 |
| 14 | 326-350 | 样本覆盖、残差与旗标结果，样本国家集差异句 | DE、HR、RO 仅 2024 入主样本与 HU、LV、UK 仅 2014 入主样本句完整，100.00% 未指明残差列举含 DE、HR、NO，无截断 |
| 15 | 351-375 | 覆盖与残差续，国家长期缺勤份额与部分识别界 | 区间与符号正常，最大宽度与下界上界叙述完整 |
| 16 | 376-400 | 份额续，Changes between 2014 and 2024 起 | 主规格未旗标 12 国 +0.50、敏感性 15 国 +1.34 与区间 p 值表述一致，无折行断裂 |
| 17 | 401-425 | 变化续，行业层 2024 与 2014 对比与行业外对照 | 行业排序与数值连续，表指针完整 |
| 18 | 426-450 | 行业外对照与常规对照、BH q 与 2014 结果 | 相关系数 0.9961 与 0.9850 叙述清楚，无孤行 |
| 19 | 451-474 | 2014 行业格局续，Estimated days lost 起 | 千分位数字与区间正常，无错位 |
| 20 | 475-499 | 损失天数与长期段占比，方案一致性 | 数字与段落对齐整齐，无压行 |
| 21 | 502-526 | 天数方案续，Sensitivity and robustness 起 | 阈值 0.80 至 0.95 与未旗标主规格数值可读，新增旗标敏感性叙述接到下页 |
| 22 | 524-548 | 旗标剔除敏感性结果续（Supplementary Table S9），统一规则与旧规则比较，External benchmark 起 | U7 新增结果完整，含 H 与 R 的 q 判定变化、J 与 P 方向变化、U +2.96，无溢出 |
| 23 | 549-573 | 旧规则旗标剔除五类对照与旧规则到统一规则三类对照区分，EU27_2020 汇总差与 NSO Malta 独立验证，Exploratory two-digit NACE 起 | 五类（A、D、E、J、P）与三类（E、J、P）及旧规则到统一规则中位数叙述清楚，EU27 2014 舍入差 1 count 与 2024 差 1 例均写明，NSO 三个比例与差值完整 |
| 24 | 574-598 | 两位数行业结果续，Discussion 起，Principal findings | Discussion 标题层级清楚，段首缩进一致 |
| 25 | 599-624 | Principal findings 续，Comparison with the literature 起 | 文献引用与对比段完整，梯度措辞指向行业外对比排序 |
| 26 | 625-649 | 文献比较续，Measurement and reporting implications 起 | 长段无溢出，数字与百分号正常 |
| 27 | 650-674 | 测量与报告含义续 | 无表格或公式跨页，段落完整，DE、HR、NO 列举一致 |
| 28 | 675-699 | 时间比较与监测预防含义起 | 负号与区间正常，无压行 |
| 29 | 700-724 | 旧规则到统一规则对照（E、J、P）与统一样本内旗标剔除对照（A、H）区分，监测与预防含义续，Limitations 起 | 两类对照参照样本不同写明，段落连贯，无孤行 |
| 30 | 725-749 | Limitations 续，Conclusions 起 | 局限段完整，数字与摘要一致，无溢出 |
| 31 | 750-772 | Conclusions 续，Declarations 前五项 | 8 个 BMC 子标题粗体独立成行，仓库链接完整换行不溢出，结论用 extraterritorial organisations |
| 32 | 773-801 | Declarations 的 Availability of data and materials、Competing interests、Funding、Authors' contributions、Acknowledgements、Authors' information | 仓库链接与补充文件指针完整，Contributions 五项角色清楚 |
| 33 | 802-837 | Abbreviations、Use of AI-assisted technologies、References [1] 至 [9] | 缩写表 9 条完整，文献 [3] 含 Updated 25 September 2026 与 accessed 25 December 2026，悬挂缩进整齐 |
| 34 | 838-871 | References [10] 至 [22] | 13 条文献完整，DOI 悬挂缩进整齐，无缺编号，页面大部留白为横向 Tables 节前正常分节留白 |
| 35 | 872-882 | Tables 标题，Table 1 的 Panel A 国家资格、Panel B 国家集合、Panel C 未指明时长份额与表注 | 横向页表内 8.5 至 9 pt，三面板与表注同页，表头重复，Panel B 含 HR、RO 仅 2024 行，无单元格截断 |
| 36 | 883-895 | Table 2 的 Panel A 国家份额、Panel B 部分识别界、Panel C 国家内变化与表注 | 11 列表 Panel B 完整在页内，Panel C 行名含 main specification 与 sensitivity 标注，表注同页 |
| 37 | 896-907 | Table 3 的 Panel A 国家天数估计、Panel B 行业前五后五、Panel C 方案一致性与表注 | 三面板与表注同页，数字列对齐，无溢出 |
| 38 | 908-915 | Table 4 的 2024 年 21 个 NACE 一级行业国家份额、行业外对照、常规对照、BH q 与天数估计与表注 | 21 行 8 列横向 7.5 pt 全部可读，表头重复，无分页截断，表注同页 |
| 39 | 916-922 | Table 5 的 2014 年 20 个可报告大类与表注 | 20 行 8 列同页完整，表注含 T 类脚注数字，无溢出 |
| 40 | 923-928 | Table 6 的 Panel A 阈值敏感性、Panel B 其他敏感性与稳健性、Panel C 外部基准前半 | Panel A 列名 All-common (sensitivity)、Unflagged (main) 与表注对应，Panel B 旗标剔除行含 U7 数值可读，Panel C 前半完整 |
| 41 | 929-948 | Table 6 的 Panel C 续（EU27_2020 余下行与 NSO Malta 四行）与表注，Supplementary tables 的 S1 至 S9 列表 | Panel C 续页表头自动重复，NSO Malta 小表完整，表注含 EU27 两年度舍入差、Panel A 未旗标剔除国数说明与 NSO 分母口径，S1 至 S9 九条项目符号完整 |
| 42 | 949-967 | Figure legends 的 Figure 1 至 Figure 5 | 五条图注各带源数据文件名，段完整，页面无内部溯源注释 |

## 三、v4 相对 v3 的版面变化核验

1. 通讯作者行转义修正：v3 校样第 1 页曾显示 `\*Corresponding author` 字面转义符，v4 校样构建脚本 `build_en_v4_proof.py` 的 `add_inline` 处理 `\*` 转义后 v4 校样第 1 页显示为 `*Corresponding author`，星号正常，源稿未改（源稿第 9 行为 Markdown 转义写法 `**\*Corresponding author:**`）。
2. P1-C 内容（旧规则旗标剔除五类对照 A、D、E、J、P 与旧规则到统一规则三类对照 E、J、P 分开叙述）分布在第 23 页 Results 段与第 29 页 Discussion 段，段落完整无错位。
3. P1-D 内容（sum7 = 0 列举统一为 2014 年 DE、HR、NO 与 2024 年 NO，EU27 语境加注 Among EU27 member states）分布在第 14 页 Methods 与 Results、第 15 页 Results、第 23 页 EU27 段、第 27 页 Discussion 与第 41 页 Table 6 Panel C 表注，列举一致无截断。
4. 采信 P2 项：预设天数方案取值句在第 12 页 Methods，样本国家集差异句在第 14 页 Results，未旗标剔除国数说明与 EU27 2024 舍入差在 Table 6 表注（第 41 页），extraterritorial organisations 统一出现于第 2 页摘要、第 18 页 Results 与第 31 页 Conclusions，版面均正常。
5. 全文 42 页、行号 2 至 967 连续，较 v3 的 2 至 950 多 17 行，为 P1-C/P1-D 与采信 P2 增补文字所致，未产生孤行、空页或跨页断裂。

## 四、非阻断观察

1. 第 1 页行号从 2 开始，为 Word 对文档首行不显示行号的行为，全篇 2 至 967 连续。
2. 第 34 页末两条文献后留白约三分之二页，是纵向正文节与横向表格节之间的分页结果，不影响阅读与投稿格式。
3. Table 6 Panel C 跨第 40 与第 41 页，第 41 页自动重复表头，属长表正常跨页。
4. 校样第 1 页通讯作者行的星号修正只涉及校样构建脚本，不改源稿文字、数字或顺序。

## 五、未改范围与下一步

未改 `Manuscript_en_v4_InjuryEpidemiology.md`、原始数据、阶段 2 结果、U1 至 U7 脚本与结果、Additional file 1 v4、STROBE v4、旧版 v1 至 v3 稿件、中文稿与 A 车道候选目录，未改投稿锁、投稿台账、PROGRESS.md、PENDING.md 与看板，未改公开仓库，未投稿未上锁。

下一步：公开仓库同步 v4（英文 v4 稿、Additional file 1 v4、STROBE v4、v4 校验脚本与结果、修订记录、门 A 与门 B 记录及 U7 相关材料）并匿名回读，清除 P0-S，随后门 B v4 最终确认复评（至少 2 家不同厂商且含 1 家 v3 未参与厂商），再更新终检与投稿前检查记录。
