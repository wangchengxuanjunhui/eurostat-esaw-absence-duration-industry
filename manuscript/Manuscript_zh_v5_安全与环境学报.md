> 中文投稿稿 v5（《安全与环境学报》）

# 欧洲21个行业职业事故长期缺勤构成与差异

**作者：** 王呈瑄，杨卫华

**单位：** 中国矿业大学 安全工程学院，江苏 徐州 221116

**通信作者：** 杨卫华，E-mail：16263597@cumt.edu.cn，ORCID：0000-0002-2849-2786，电话：18807095192

**作者简介：** 王呈瑄，男，江苏徐州人，研究方向为职业安全统计，E-mail：16263597@cumt.edu.cn。杨卫华，博士，副教授，研究方向为职业安全与健康，E-mail：weihua.yang@cumt.edu.cn。

**中图分类号：** X928　　**文献标志码：** A

## 摘要

【目的】描述欧洲国家非致死职业事故长期缺勤的行业构成与差异。【方法】基于欧盟统计局ESAW表hsw_n2_04，以缺勤21天及以上四段合计占七段合计的比例定义长期缺勤份额，主样本覆盖率≥0.90，采用国家整群bootstrap、Wilcoxon检验与BH校正，比较21个NACE一级行业与同国同年其余行业（行业外对照）。【结果】长期缺勤份额中位2014年40.36%、2024年47.61%，15国配对变化中位+1.34个百分点。2024年采矿59.30%、农林渔54.73%、房地产54.16%最高，住宿餐饮38.53%、卫生与社会工作42.43%、国际组织42.50%最低，行业外对照95% CI在8个行业为正向、3个为负向。2014与2024年均为正值的行业为农林渔、采矿、建筑与运输，两年变化未获统计支持。【结论】长期缺勤份额呈两年大体相似的行业梯度，报告应说明分母、覆盖规则与未指明残差。

**关键词：** 安全工程，职业事故，缺勤时长，长期缺勤，行业构成，欧洲工作事故统计

## Abstract

**Purpose:** Days lost after non-fatal occupational accidents describe the recovery burden of recorded injuries, and cross-country evidence on how absences are distributed across sectors is limited. This study describes the long-term absence composition of recorded non-fatal occupational accidents across 21 economic sectors in 31 European countries in 2014 and 30 in 2024. **Methods:** Eurostat ESAW table hsw_n2_04 was analysed. The long-term absence share (share21) was the four absence bands of 21 days or more divided by the sum of all seven bands. Country-years with coverage ratio (seven-band sum divided by D_GE4) of at least 0.90 entered the main sample (18 countries each year). Sector shares were compared with the pooled share of the remaining 20 sections in the same country-year (rest-of-industry contrast), with the conventional national-share contrast reported alongside. Uncertainty used country bootstrap 95% confidence intervals, Wilcoxon signed-rank tests and Benjamini-Hochberg correction. **Results:** The national median share21 was 40.36% in 2014 and 47.61% in 2024. The paired change among the 15 common countries was +1.34 percentage points (95% CI −2.43 to 3.33) and +0.50 points (n = 12) after excluding 2014 break-flagged countries. In 2024 all 21 sectors were reportable (n = 11 to 18). The highest median values were mining (59.30%), agriculture (54.73%) and real estate (54.16%), and the lowest were accommodation and food service (38.53%), health and social work (42.43%) and international organisations (42.50%, n = 11). Rest-of-industry contrast bootstrap 95% confidence intervals excluded zero for positive contrasts in eight sectors and negative in three. **Conclusions:** Long-term absence share followed a largely similar sector gradient in 2014 and 2024, higher in agriculture, mining, construction and transport with positive rest-of-industry contrasts in both years, and lower in accommodation and food service, health and social work and international organisations, while changes between the two years were not statistically supported. Reporting such composition should state the denominator, coverage rule, unspecified-residual treatment and break-flag handling.

**Keywords:** Safety engineering; Occupational accidents; Days lost; Long-term absence; Industry composition; Eurostat ESAW

## 1 引言

职业伤害构成工作相关疾病与死亡负担的重要部分。2019年工作相关原因导致约290万例死亡，其中职业伤害约32万例[1]。非致死职业事故中，缺勤时长是记录事故严重程度的主要维度。欧洲在《欧洲工作事故统计》（ESAW）框架下按七个时段记录缺勤时长[2]，Eurostat表hsw_n2_04提供按活动与缺勤时长分的工作事故年度计数[3]。长期缺勤伴随更长康复期与收入损失，其在记录事故中的构成可刻画康复负担的行业分布。

关于职业伤害后缺勤时长的研究多为单国或单行业分析。2026年，Marić等比较波斯尼亚和黑塞哥维那单中心样本中职业与非职业伤害的病假时长，发现职业伤害病假更长（均值91.1天对78.4天）[4]。2014年，Emegwa等在瑞典县级登记中报告两周以上病假与跌倒伤害相关[5]。2023年，Herrera-Pérez等系统比较西班牙电接触所致病假在三类产业间的平均时长，第一产业最长[6]。2026年，de las Heras等分析西班牙卫生与社会照护工作者的通勤事故，报告平均病假44.15天[7]。2025年，Rochford与Lê分析美国带薪病假政策与各行业劳动者福祉的关系[8]。这些研究提供机制线索与量级参考，但缺少协调口径下的跨国行业比较。

事故统计的记录与编码质量直接影响跨行业比较。2015年，Molinero-Ruiz等系统评估ESAW变量编码的可靠性与有效性，为识别跨国事故统计的测量误差建立了分析框架[9]。2021年，Kreshpaj等发现非稳定就业者的非致死伤害漏报更常见[10]。2026年，Isik基于46国面板数据分析致死性职业伤害的跨国决定因素[11]。记录事故构成依赖报告、编码与覆盖率。

在严重度结构方面，1992年，Salminen等对致死与非致死职业事故的致因异同进行系统比较，为后续严重度差异分析奠定了基础[12]。2015年，Bellamy等分析重大危险、致死与非致死事故的结局与原因关系[13]。国内事故统计多按行业类别、事故类型与严重程度刻画事故构成：2024年，李显等引入频数统计与相关性检验分析1353份船舶修造事故报告，发现事故类别与直接经济损失及实际损失工时相关[14]。2023年，王云刚等统计2011—2020年全国较大及以上煤矿事故，发现瓦斯、水、顶板与火为主要类型[15]。2026年，李鑫等构建机械伤害事故贝叶斯网络模型，发现不同伤害类型的致因机制差异明显[16]。这些研究为行业与类型构成统计提供范例，但尚未使用协调的多国缺勤时长表。

综上，现有文献缺少协调口径下跨行业长期缺勤构成的多国比较，也缺少不含行业自身的同国对照。本文使用Eurostat ESAW表hsw_n2_04，描述2014年31国与2024年30国记录的非致死职业事故长期缺勤份额，比较21个NACE一级行业及同国同年行业外对照，估计2014至2024年变化，并作覆盖率阈值、分母、未指明残差、断序列旗标与极端国家敏感性分析。相较Eurostat的hsw_n2_04原始表与Statistics Explained欧盟概览，本文增加统一覆盖率规则、同国同年行业外对照以及未指明残差和断序列旗标的显式处理。研究为描述性生态学分析，不估计发生率或因果效应，报告遵循STROBE声明[17]。

## 2 数据与方法

### 2.1 数据来源与指标

分析使用Eurostat表hsw_n2_04（DOI：10.2908/HSW_N2_04，更新日期2026-09-25）[3]，定义与记录规则遵循ESAW汇总方法学[2]。数据于2026-12-25从Eurostat API获取，覆盖31国，年份为2014与2024（2014年含英国，2024年无英国）。活动维度含21个NACE Rev. 2一级大类（A至U）与合计TOTAL。缺勤时长维度含TOTAL、D_GE4、七个时段、FAT与年度残差类别NSP（2014年）与UNK（2024年）。七个时段为D4-6、D7-13、D14-20、D21-M1、M1-3、M3-6与D_GE183_PI（永久丧失工作能力或183天及以上）。长期缺勤份额按式(1)计算：

$$
\text{Share}_{21} = \frac{N_{D21\text{-}M1} + N_{M1\text{-}3} + N_{M3\text{-}6} + N_{D\_GE183\_PI}}{\sum_{b=1}^{7} N_b}
$$

式中N_b为第b个时段事故数，分子为四个长期时段（21天及以上）合计。覆盖率cov＝sum7/D_GE4，未指明时长份额为residual_n/D_GE4。行业外对照为行业share21减同国同年其余20个一级行业合并share21，常规对照为行业share21减同国同年全国share21（非独立，仅并列参照）。敏感性分母为官方上报合计share21_total＝long4/TOTAL。

### 2.2 样本构建与定义

国年有效指D_GE4存在且sum7大于0。国年覆盖率不低于0.90进入国家主样本：覆盖率低于0.90时，官方D_GE4中超过十分之一为未指明时长残差，无法拆入长期与短期时段。0.80、0.85与0.95作敏感性。行业横断面入选需国年属主样本、行业sum7大于0且行业覆盖率不低于0.90，可报告行业指至少10国入选。2024年21个一级大类全部可报告（n=11至18），2014年20个可报告，T（住户作为雇主）n=8，不入主报告与多重校正。行业层2014至2024年变化要求两年国家TOTAL覆盖率与行业覆盖率均不低于0.90，统一规则额外剔除两年中至少一年国家TOTAL覆盖率低于0.90的五国（AT、EL、RO、SI与SK）。该规则下T与U的n=8。2014年断序列旗标出现在BE、EL、FR、NL与NO的全部行业与严重度单元，其中BE、FR与NL属2014年主样本，2024年无旗标，主变化估计剔除2014年旗标国家。

### 2.3 统计分析与报告

份额与对照以国家间中位数、四分位数（Q1与Q3）与贡献国家数n汇总，四分位数按inclusive方法计算。95%置信区间用按国家有放回重采样的非参数bootstrap（2,000次，种子20261225）。国内配对变化用双侧Wilcoxon符号秩检验（含结校正正态近似），行业层对照对0用同一检验并在可报告行业内作Benjamini–Hochberg（BH）校正，符号翻转置换检验（20,000次）与精确符号检验作次要检查报告于补充材料。效应量以行业外对照的百分点差（附bootstrap 95% CI）表述。分析计划（2026-12-25，未公开注册）界定主要结局为国家share21（2014与2024年）、15国配对变化、2024年行业share21与行业外对照及2014年20个可报告行业横断面。缺失值未插补。分析在Python 3.14.7（NumPy、pandas、SciPy）完成。

### 2.4 偏倚与缺失

潜在偏倚包括各国记录与编码差异、未指明时长残差、2014年五国断序列旗标、2024年缺英国、U与T等行业小计数、覆盖率阈值与分母选择，以及就业结构、补偿与病假制度造成的生态学混杂。极端国家单独检查：拉脱维亚2014年（0.77%，1,564起已知时长记录事故中12起长期缺勤）、保加利亚（2014年78.72%与2024年76.01%）、捷克（两年未指明残差均高于50%）、德国2014年与挪威2024年（未指明残差全部）。

## 3 结果

### 3.1 样本与报告完整性

表1汇总样本流与报告完整性。2014年31国中18国、2024年30国中18国进入国家主样本，两年共同15国。0.80、0.85与0.95阈值下入选国家数2014年为23、23与15，2024年为23、20与16。主样本未指明时长份额中位均为0.00%（最大9.33%与7.02%），无国家超过10%。全部国年中位2014年6.21%、2024年0.84%。低覆盖主要由残差造成。2014年断序列旗标见于BE、EL、FR、NL与NO的5,165个单元，2024年无。2024年行业D_GE4计数中位低于20的仅U（4.0，11国中9国低于20且7国低于10）。

### 3.2 国家层面份额与配对变化

2014年（n=18）share21中位40.36%（IQR 33.11%至46.85%，bootstrap 95% CI 33.32%至46.80%），最低拉脱维亚0.77%、最高保加利亚78.72%，剔除三个2014年旗标国家（n=15）后中位39.97%。2024年（n=18）中位47.61%（IQR 36.95%至53.11%，CI 37.89%至51.98%），最低爱尔兰23.80%、最高保加利亚76.01%。TOTAL分母下中位40.05%与47.42%。极端国家剔除按年区分：2014年剔除拉脱维亚与保加利亚后中位40.36%（n=16），2024年主样本不含拉脱维亚、剔除保加利亚后中位46.99%（n=17）。15国配对变化中位+1.34个百分点（IQR −2.57至2.81，CI −2.43至3.33，9升6降，p=0.6496），范围波兰−7.45至比利时+7.46个百分点。剔除旗标国家（n=12）后中位+0.50个百分点（CI −2.80至1.58，6升6降，p=0.4802）。TOTAL分母下中位+1.35个百分点（CI −1.67至3.47，p=0.5701）。置换与精确符号检验均不显著。国家值见补充表S1与图1。

### 3.3 行业构成与行业外对照

表2与图2给出2024年行业结果。21个行业全部可报告，多数n=16至18（T为12，U为11）。share21中位最高为B采矿与采石59.30%、A农林渔54.73%与L房地产54.16%，最低为I住宿餐饮38.53%、Q卫生与社会工作42.43%与U国际组织42.50%（n=11，D_GE4中位4.0，11国中9国低于20与7国低于10），其余行业见表2。行业外对照中位绝对值的中位2024年3.39个百分点，2014年3.03个百分点。2024年正值最大为B +11.18（95% CI 5.93至27.15，14正3负）、T +7.32（n=12）、A +6.85（CI 3.03至10.92）与F +6.13（CI 3.96至8.20，18正0负）。负向中位最大为I −7.14（CI −11.01至−4.30）、G −4.40与Q −2.93。bootstrap 95% CI在8个行业（A、B、F、H、J、L、R与S）为不含0正值，3个行业（G、I与Q）为不含0负值，其余10个含0。跨21个行业BH校正后8个行业Wilcoxon q小于0.05：B、F、G、H、I、L、Q与R，A、J与S的区间不含0而q未达0.05。常规对照与行业外对照排序相关0.9961，中位差绝对值0.16个百分点，仅D变号（补充表S3）。

### 3.4 2014年格局与两年比较

2014年（完整数据见2026-12-26版补充表S4与表2注）20个行业可报告，T（n=8）仅脚注报告。share21中位最高为B 51.80%、A 51.73%与U 48.81%，最低为I 33.86%、D 35.53%与G 37.35%。行业外对照最大正值为A +8.21、B +7.96与F +5.52，最大负值为I −7.06、C −3.91与G −3.75。CI不含0正值4个（A +8.21，95% CI 5.15至14.76，B +7.96，4.21至15.49，F +5.52，3.64至7.40，H +3.70，0.12至5.56），负值4个（C、G、I与N），BH q小于0.05为7个行业（A、B、F、G、H、I与N），常规对照排序相关0.9850。2014与2024年行业外对照中位数Spearman相关0.8361（20个共同可报告行业），share21中位数的相关0.6180。两年行业外对照CI均为不含0正值的行业为农林渔、采矿、建筑与运输。

### 3.5 行业层变化与敏感性

2026-12-26版补充表S5给出统一规则下行业层探索性配对变化。该规则剔除五国（AT、EL、RO、SI与SK），19个行业可报告，每行业共同国家数13至15。最大正向中位变化为K +4.77（n=15，11升4降，CI 0.54至11.56，p=0.2805）、D +3.08、N +2.89（n=14，CI 0.42至6.37，p=0.0303）、B +2.35与S +2.00，负向为J −2.87、L −0.85、E −0.53与P −0.48。bootstrap 95% CI仅K与N不含0，全部行业BH q不低于0.05（最小N为0.5762）。相对不要求国家TOTAL覆盖率的旧规则，统一规则剔除五国后E、J与P的中位变化变号。补充表S4汇总敏感性分析：0.80至0.95阈值下国家share21中位2014年为40.36%至44.33%，2024年为47.61%至48.25%，行业外对照排序相关在0.80至0.90时为1.0000，0.95时为0.9805（2014年）与0.9412（2024年），TOTAL分母下为0.9925与0.9883，极端国家敏感性为0.9895与0.9753。10%、20%与25%未指明阈值不改变样本。EU27_2020汇总与两位NACE探索性分析见补充表S4。

## 4 讨论

本研究基于Eurostat ESAW数据覆盖2014年31国与2024年30国，发现非致死职业事故长期缺勤份额在国家与行业间存在差异，行业格局两年大体相似。2024年国家中位47.61%（2014年40.36%）。2024年8个行业的行业外对照bootstrap 95% CI为不含0正值，3个行业为不含0负值。15国配对变化+1.34个百分点未获统计支持（p=0.6496），剔除旗标国家后+0.50个百分点，统一规则下无行业变化通过多重校正。

行业梯度是主要描述性发现。行业外对照在同一国家内比较一个行业与其余全部行业的合并构成，不与该行业自身份额机械绑定，常规全国对照仅作次要参照。采矿与采石、农林渔、建筑与运输份额更高，与该类行业严重伤害类型与物理性危险贡献较大一致[5-6]。住宿餐饮、批发零售、制造与卫生社会工作的份额更低。设计不能分离机制，行业差异可能反映伤害类型与受伤部位构成、年龄与就业结构、补偿规则及记录差异。2023年，王云刚等报告的国内较大及以上煤矿事故以瓦斯、水、顶板与火为主[15]，与本文采矿业长期缺勤份额最高方向一致，但口径不同，不直接比较。2026年，李鑫等发现机械伤害事故的致因机制差异明显[16]，本文不含伤害类型变量。因此把对照作为描述性构成差异报告，不作因果与预防优先级推断。

本研究扩展了职业伤害后缺勤时长的少量文献。已有研究考察单国平均病假时长[4,6,7]、县级登记决定因素[5]与带薪病假政策[8]。2024年，李显等对1353份船舶修造事故报告的分析显示事故类别与实际损失工时相关[14]。本研究增加含独立同国同年对照的协调跨国行业比较，并显示行业排序两年相似。跨国事故文献[11]与ESAW编码质量文献[9-10]提供测量提示，而非行业与时长比较基准。

报告完整性是测量结果的一部分。未指明时长残差在主样本中较小，但在部分国年占主导（2014年德国与2024年挪威均为100%，捷克2014年55.20%与2024年54.46%）。若long4直接除以D_GE4而不分离残差，捷克2014年份额会为23.95%，七段合计下为53.45%。0.90阈值与显式残差报告避免了这类错误：0.80至0.95阈值下行业外对照排序在0.80至0.90时Spearman为1.0000，0.95时为0.9805至0.9412。

时间比较不支持趋势主张。15国中位变化+1.34个百分点的bootstrap CI为−2.43至3.33，全部检验不显著。各阈值下中位变化（剔除旗标国家后−1.66至+0.50个百分点）确认时间信号不稳定。统一规则下无行业BH q小于0.05。2024年缺少英国，分析比较两个横断面而非年度序列。

缺勤时长构成补充了事故计数与发生率之外的信息，可在明确分母与覆盖规则下与计数一起跟踪。两年行业外对照CI均为不含0正值的行业（农林渔、采矿、建筑与运输）可为检视严重事故特征提供背景线索，份额较低并不表明行业安全。报告完整性指标应伴随缺勤时长构成的使用。据人力资源和社会保障部2024年度统计公报，年末全国参加工伤保险人数30398万人[18]。中国工伤统计以《工伤保险条例》为依据[19]，工伤认定、劳动能力鉴定与停工留薪期分别记录伤害认定、伤残等级与缺勤时长，生产安全事故统计按行业与事故类型汇总起数与死亡人数。与ESAW相比，数据单元、行业分类与缺勤口径不同，数值不能直接移植。可迁移的是统计实践：说明分母，区分未报告与真实零，设定不含该行业自身的对照，并报告覆盖率、未指明份额与断序列旗标。可操作用例为：按国民经济行业门类汇总工伤保险停工留薪期核定记录，以6个月为界分为长期与短期（本地操作示例，不等同于ESAW的21天阈值），计算各门类长期占比并以同年度其余门类合计为行业外对照，单列未核定或缺失比例。

本研究存在局限。作为公开汇总统计的生态学分析，它不能估计个体风险、暴露或因果效应。时长时段只适用于非致死事故，未指明残差因年而异。2014年五国带断序列旗标，2024年缺少英国，主变化样本仅15国（剔除旗标后12国），统一规则下每行业13至15国。0.90阈值每年排除12至13国，行业估计基于11至18国，小样本下bootstrap区间与秩检验不精确。U的D_GE4中位为4.0，两位NACE分析为探索性，分析计划未公开注册。

## 5 结论

2014年31个与2024年30个欧洲国家记录的非致死职业事故中，缺勤21天及以上的事故份额存在国家与行业差异。2024年国家中位为47.61%，采矿（59.30%）、农林渔（54.73%）与房地产（54.16%）居前，住宿餐饮（38.53%）、卫生与社会工作（42.43%）与国际组织居后。行业外对照bootstrap 95% CI在8个行业为不含0正值，在3个行业为不含0负值，排序两年相似。2014至2024年，剔除旗标国家后国家层面无统计支持的变化，统一规则下无行业变化通过多重校正。报告缺勤时长构成应说明分母、覆盖规则、未指明残差与断序列旗标处理。

## 声明

**伦理声明：** 不适用（公开汇总统计，无个体数据）。

**数据与代码可用性：** Eurostat ESAW表hsw_n2_04（DOI：10.2908/HSW_N2_04）公开获取。衍生数据、脚本与结果见 https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry 。

**利益冲突声明与基金项目：** 无。

**作者贡献：** 王呈瑄负责研究构思、数据分析、方法学、可视化与原稿撰写。杨卫华负责研究设计与论文修改。

**AI使用声明：** 使用生成式人工智能工具辅助语言编辑与部分代码起草，全部估计经作者核对验证。

**报告规范：** 按STROBE横断面研究声明报告[17]，完整清单见补充材料。

## 参考文献

[1] TAKALA J, HÄMÄLÄINEN P, SAUNI R, et al. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019[J]. Scandinavian Journal of Work, Environment & Health, 2023, 50(2): 73-82. DOI:10.5271/sjweh.4132.

[2] EUROPEAN COMMISSION, EUROSTAT. European Statistics on Accidents at Work (ESAW): summary methodology[R]. Luxembourg: Publications Office of the European Union, 2013. DOI:10.2785/40882.

[3] EUROSTAT. Accidents at work by days lost and NACE Rev. 2 activity (hsw_n2_04)[DB/OL]. (2022)[2026-12-25]. https://doi.org/10.2908/HSW_N2_04.

[4] MARIĆ N P, KOPRENA J, BULAT P. Occupational injuries entail longer sick leave than non-occupational ones: evidence from a developing country and possible implications[J]. Archives of Industrial Hygiene and Toxicology, 2026, 77(3): 213-219. DOI:10.2478/aiht-2026-77-4165.

[5] EMEGWA L O. Determinants of sick leave duration following occupational injuries among workers in the county of Gävleborg, Sweden[J]. Occupational Medicine & Health Affairs, 2014, 2(4): 1000176. DOI:10.4172/2329-6879.1000176.

[6] HERRERA-PÉREZ V, SUÁREZ-CEBADOR M, SALGUERO-CAPARRÓS F, et al. Analysis of the average duration of sick leave due to electrical contact in the primary, secondary and tertiary sectors in Spain (2013–2019)[J]. Heliyon, 2023, 9(4): e14750. DOI:10.1016/j.heliyon.2023.e14750.

[7] DE LAS HERAS J M, FONTANEDA I, SIERRA-MEDINA M J, et al. Commuting accidents and sickness absence among health and social care workers in Spain: the role of age and accident characteristics[J]. Healthcare, 2026, 14(21): 3709. DOI:10.3390/healthcare14213709.

[8] ROCHFORD H I, LÊ A B. Impact of earned sick leave policy on worker wellbeing across industries[J]. Safety and Health at Work, 2025, 16(2): 164-171. DOI:10.1016/j.shaw.2025.01.007.

[9] MOLINERO-RUIZ E, PITARQUE S, FONDEVILA-MCDONALD Y, et al. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies[J]. Safety Science, 2015, 79: 72-79. DOI:10.1016/j.ssci.2015.05.005.

[10] KRESHPAJ B, BODIN T, WEGMAN D H, et al. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden[J]. Occupational and Environmental Medicine, 2021, 79(1): 3-9. DOI:10.1136/oemed-2021-107856.

[11] ISIK V. Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024[J]. Safety and Health at Work, 2026, 17(4): 521-529. DOI:10.1016/j.shaw.2026.08.006.

[12] SALMINEN S, SAARI J, SAARELA K L, et al. Fatal and non-fatal occupational accidents: identical versus differential causation[J]. Safety Science, 1992, 15(2): 109-118. DOI:10.1016/0925-7535(92)90011-N.

[13] BELLAMY L J. Exploring the relationship between major hazard, fatal and non-fatal accidents through outcomes and causes[J]. Safety Science, 2015, 71: 93-103. DOI:10.1016/j.ssci.2014.02.009.

[14] 李显, 焦宇, 史旦达, 等. 基于频数统计和相关性检验的船舶修造事故特征分析[J]. 安全与环境学报, 2024, 24(10): 3959-3972. DOI:10.13637/j.issn.1009-6094.2024.0477.
LI Xian, JIAO Yu, SHI Danda, et al. Feature analysis of accidents in ship repair and building enterprises based on frequency statistics and correlation testing[J]. Journal of Safety and Environment, 2024, 24(10): 3959-3972. DOI:10.13637/j.issn.1009-6094.2024.0477.

[15] 王云刚, 崔春阳, 张飞燕, 等. 2011—2020年我国较大及以上煤矿事故统计分析及研究[J]. 安全与环境学报, 2023, 23(9): 3269-3276. DOI:10.13637/j.issn.1009-6094.2022.0963.
WANG Yungang, CUI Chunyang, ZHANG Feiyan, et al. Statistical analysis and research on major and above coal mine accidents in China from 2011 to 2020[J]. Journal of Safety and Environment, 2023, 23(9): 3269-3276. DOI:10.13637/j.issn.1009-6094.2022.0963.

[16] 李鑫, 王乐瑶, 未宗帅, 等. 数据驱动的机械伤害事故致因机理差异化研究[J]. 安全与环境学报, 2026, 26(6): 2380-2388. DOI:10.13637/j.issn.1009-6094.2025.1225.
LI Xin, WANG Leyao, WEI Zongshuai, et al. A data-driven differentiated analysis of mechanical injury causation[J]. Journal of Safety and Environment, 2026, 26(6): 2380-2388. DOI:10.13637/j.issn.1009-6094.2025.1225.

[17] VON ELM E, ALTMAN D G, EGGER M, et al. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.

[18] 中华人民共和国人力资源和社会保障部. 2024年度人力资源和社会保障事业发展统计公报[R/OL]. (2025-06-13)[2026-12-26]. https://www.mohrss.gov.cn/SYrlzyhshbzb/zwgk/szrs/tjgb/202506/t20250616_543689.html.

[19] 中华人民共和国国务院. 工伤保险条例（2010年修订）[Z/OL]. (2010-12-24)[2026-12-26]. https://www.gov.cn/flfg/2010-12/24/content_1772226.htm.

## 表

### 表1 国家样本、覆盖率与长期缺勤份额（2014年与2024年）

| 项目 | 2014年 | 2024年 |
|---|---|---|
| 有数据的国家数 | 31 | 30 |
| 主样本（覆盖率≥0.90）国家数 | 18 | 18 |
| 覆盖率低于0.90的国家数 | 13 | 12 |
| 阈值0.80/0.85/0.95入选国家数 | 23/23/15 | 23/20/16 |
| 可报告NACE一级行业数（n≥10） | 20 | 21 |
| 主样本未指明时长份额中位数（最大值） | 0.00%（9.33%） | 0.00%（7.02%） |
| 国家D_GE4计数中位数 | 59,872 | 57,978 |

Panel B 国家层面share21与国内配对变化

| 组别 | n | share21中位数/% | IQR/% | bootstrap 95% CI/% | 升/降 | Wilcoxon p |
|---|---|---|---|---|---|---|
| 2014年主样本 | 18 | 40.36 | 33.11至46.85 | 33.32至46.80 | — | — |
| 2014年剔除断序列旗标国家 | 15 | 39.97 | 31.92至46.80 | 30.93至46.90 | — | — |
| 2024年主样本 | 18 | 47.61 | 36.95至53.11 | 37.89至51.98 | — | — |
| 全部共同国家变化/百分点 | 15 | +1.34 | −2.57至2.81 | −2.43至3.33 | 9/6 | 0.6496 |
| 剔除旗标国家变化/百分点 | 12 | +0.50 | −2.76至1.58 | −2.80至1.58 | 6/6 | 0.4802 |
| TOTAL分母变化/百分点 | 15 | +1.35 | −2.06至2.66 | −1.67至3.47 | 9/6 | 0.5701 |

注：share21＝四个长期时段合计除以七个记录缺勤时段合计（sum7）。覆盖率＝sum7/D_GE4。未指明份额＝残差类别（2014年NSP、2024年UNK）除以D_GE4。bootstrap为2,000次按国家重采样（种子20261225），四分位数为inclusive方法。2014年主样本中BE、FR与NL带断序列旗标。2014年最低拉脱维亚0.77%、最高保加利亚78.72%，2024年最低爱尔兰23.80%、最高保加利亚76.01%。TOTAL分母下国家中位2014年40.05%、2024年47.42%。极端国家剔除按年区分：2014年剔除拉脱维亚与保加利亚后40.36%（n=16），2024年主样本不含拉脱维亚、剔除保加利亚后46.99%（n=17）。2014年两极端值分居中位两侧，剔除后16国中位40.3588%，取两位小数仍为40.36%。

### 表2 2024年21个NACE一级行业的长期缺勤份额与行业外对照

| 行业（NACE一级大类） | n | share21中位数（IQR）/% | 行业外对照中位数（95% CI）/百分点 | 正/负 | BH q |
|---|---|---|---|---|---|
| A 农林渔 | 18 | 54.73（41.73至60.14） | +6.85（3.03至10.92） | 14/4 | 0.0581 |
| B 采矿与采石 | 17 | 59.30（46.28至75.68） | +11.18（5.93至27.15） | 14/3 | 0.0169 |
| C 制造 | 18 | 44.65（32.90至52.04） | −2.14（−4.35至1.88） | 6/12 | 0.4646 |
| D 电力、燃气、蒸汽与空调供应 | 17 | 47.00（33.33至57.70） | −0.24（−5.00至8.06） | 8/9 | 0.7648 |
| E 供水、污水、废物管理与修复 | 18 | 50.16（30.84至53.87） | +2.40（−2.72至3.15） | 12/6 | 0.8298 |
| F 建筑 | 18 | 50.51（38.17至60.65） | +6.13（3.96至8.20） | 18/0 | 0.0029 |
| G 批发零售 | 18 | 43.66（36.22至48.68） | −4.40（−5.34至−1.81） | 2/16 | 0.0078 |
| H 运输与仓储 | 17 | 48.23（45.19至57.39） | +5.21（2.58至6.84） | 16/1 | 0.0073 |
| I 住宿与餐饮 | 18 | 38.53（32.80至43.26） | −7.14（−11.01至−4.30） | 1/17 | 0.0029 |
| J 信息与通信 | 17 | 50.00（41.97至64.00） | +3.39（1.13至6.19） | 14/3 | 0.1950 |
| K 金融与保险 | 17 | 47.37（38.40至58.30） | +4.44（−3.56至10.83） | 10/7 | 0.4646 |
| L 房地产 | 16 | 54.16（44.32至56.58） | +6.21（3.12至8.07） | 15/1 | 0.0073 |
| M 专业、科学与技术 | 17 | 46.95（40.87至51.04） | −1.10（−2.95至3.54） | 8/9 | 0.9906 |
| N 行政与支持服务 | 17 | 45.52（35.74至51.48） | −1.63（−3.95至0.87） | 5/12 | 0.2169 |
| O 公共管理与国防 | 16 | 47.66（36.32至56.12） | +1.19（−3.00至5.67） | 8/8 | 0.6157 |
| P 教育 | 18 | 49.08（35.24至53.12） | −0.20（−3.01至2.68） | 9/9 | 0.9906 |
| Q 卫生与社会工作 | 18 | 42.43（31.48至51.31） | −2.93（−6.47至−1.06） | 4/14 | 0.0221 |
| R 文体娱乐 | 17 | 52.91（48.71至61.00） | +4.78（1.92至10.57） | 14/3 | 0.0169 |
| S 其他服务 | 17 | 49.77（39.30至54.93） | +1.96（0.35至6.90） | 13/4 | 0.2153 |
| T 住户活动 | 12 | 48.11（38.78至57.01） | +7.32（−5.88至17.63） | 7/5 | 0.4395 |
| U 国际组织 | 11 | 42.50（0.00至80.36） | −0.23（−27.57至28.01） | 5/6 | 1.0000 |

注：n为国家TOTAL覆盖率与行业覆盖率均不低于0.90的国家数。行业外对照＝行业share21减同国同年其余20个一级行业合并share21。bootstrap 95% CI为2,000次国家重采样（种子20261225），BH q为跨21个可报告行业的Wilcoxon q值。U国际组织n=11、D_GE4中位4.0，11国中9国低于20且7国低于10。2014年20个可报告行业完整结果见补充表S4，T（n=8）行业外对照+15.87（95% CI 4.56至22.29）。常规对照与行业外对照排序见补充表S3。

## 图注

**图1** 2014年与2024年国家主样本长期缺勤份额（share21）。配对线连接15个共同国家，2014年断序列旗标国家以不同标记表示。

**Figure 1** National long-term absence share (share21) in the 2014 and 2024 main samples. Source data: Figure2_source.csv.

**图2** 2024年行业层面长期缺勤份额（share21）。Panel A为21个NACE一级行业跨国家的中位数与四分位间距，Panel B为各行业入选国家数。

**Figure 2** Sector-level long-term absence share (share21) in 2024. Source data: Figure4_source.csv.

**图3** 行业层面同国同年行业外对照（2024年及与2014年的比较）。Panel A为21个行业2024年行业外对照中位数与bootstrap 95%置信区间，Panel B为20个共同可报告行业2014年与2024年行业外对照中位数散点与45度线。

**Figure 3** Sector-level within-country-year rest-of-industry contrast in 2024 and its 2014 comparison. Source data: Figure5_source.csv.

## 补充材料

- 补充表S1至S3：国家值、次要检验与对照比较
- 补充表S4：2014年行业完整结果及敏感性分析
- 补充表S5：统一规则行业层配对变化
- 补充表S6与S7：纳入清单与带日期分析计划
- 补充图S1与S2：国家配对变化与样本覆盖
