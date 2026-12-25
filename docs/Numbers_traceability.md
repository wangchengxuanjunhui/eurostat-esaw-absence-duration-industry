# 数字对账与来源追踪 · 阶段3-Eurostat缺勤时长行业 Manuscript_draft_v0.1

> 日期：2026-12-25 ｜ 稿件：Manuscript_draft_v0.1.md（64,845 字符，471 行，10 表，5 图注，21 条文献，3 条本刊自引，摘要 338 词）
> 主数据与结果：`阶段2-Eurostat缺勤时长行业/results_stage2.json`（193 KB，158 项分析断言 0 失败）与 `absence_industry_panel.csv`（1,342 行 × 30 列）｜ 数值回查脚本：`阶段3-Eurostat缺勤时长行业/check_numbers_v01.py`（186 项检查 0 失败，结果 `check_numbers_v01_result.json`）
> 图件核验：`figures/verify_figures.py`（230 项检查 0 失败，`figures/verify_figures.json`）

## 一、口径与舍入规则

- 份额为 `results_stage2.json` 中的比例（0 至 1）乘 100 后保留 2 位小数。百分点差（contrast、change，单位 pp）保留 2 位小数并带符号（正数为 +，负数为 -）。负号用 ASCII "-"，正区间用 "–"，含负界限的区间用 "to"。
- p 值保留 4 位小数，低于 0.00005 记 "<0.0001"。BH q 值取 JSON 字段 `q_wilcoxon_bh` 与 `q_perm_median_bh`，在 2024 年 21 个可报告大类、2014 年 20 个可报告大类内分别计算。
- bootstrap 为国家整群重抽样 2,000 次（seed=20261225）的 95% 百分位区间。置换 20,000 次（均值与中位两种统计量）。Wilcoxon 为带并列校正的正态近似双侧检验，符号检验为精确二项双侧检验。
- 主分母为七个缺勤时段合计 `sum7`，主样本为国家 TOTAL 覆盖比 `sum7 / D_GE4` 不低于 0.90。TOTAL 分母含致死事故与其他事故，只作敏感性，不可与 sum7 互换。2014 年残差类别为 NSP，2024 年为 UNK，合并为未指明缺勤时长。

## 二、表 1 来源（样本流与报告完整度）

| 表 1 位置 | 稿件数字 | JSON 路径 |
|---|---|---|
| Panel A 国家数与达标数 | 2014 年 31 国，主样本 18，低于 0.90 为 13。2024 年 30 国，主样本 18，低于 0.90 为 12 | `national.2014.n_countries/n_eligible/low_lt_090` 与 `national.2024.*` |
| Panel A 阈值国家数 | 0.80：23/23，0.85：23/20，0.90：18/18，0.95：15/16 | `threshold_sensitivity.{080,085,090,095}.{2014,2024}.national.n_eligible` |
| Panel A 可报告大类 | 20（2014）与 21（2024） | `threshold_sensitivity.090.{2014,2024}.sections.n_reportable` |
| Panel A 旗标格 | 5,165 格（BE、EL、FR、NL、NO），2024 年 0 | 阶段 1 检查 `stage1_absence_industry_check.json` 状态计数（b=5165，p=3）与数据字典 |
| Panel B 国家名单 | 2014 达标 18 国、低 13 国。2024 达标 18 国、低 12 国。共同 15 国。2014 旗标在册 BE、FR、NL | `national.{2014,2024}.eligible/low_lt_090`、`national_change.common`、`national.2014.flag_b_eligible` |
| Panel C 主样本未指明份额 | 2014 中位 0.00%，Q3 1.30%，最大 9.33%（LV），>10% 为 0。2024 中位 0.00%，Q3 0.52%，最大 7.02%（DK），>10% 为 0 | `national.{2014,2024}.unspecified.among_eligible` 的 median/q3/max/max_country/gt_10 |
| Panel C 全国家年未指明份额 | 2014 中位 6.21%，Q3 17.96%，最大 100.00%（DE）。2024 中位 0.84%，Q3 19.42%，最大 100.00%（NO） | `national.{2014,2024}.unspecified.among_all_countries` |
| 注：残差行数、D_GE4 中位 | NSP 1,903 行，UNK 1,404 行。D_GE4 中位 59,872（2014）与 57,978（2024） | `national.{2014,2024}.dge4_median`，残差非零行来自阶段 1 简报与数据字典 |

## 三、表 2、表 2B 与正文 3.2 节来源

- 表 2 各行取自 `national.{2014,2024}.share21`、`share21_unflagged`、`share21_total_denom` 的 n/median/q1/q3/mean/ci95/min/max，TOTAL 分母 rows 的 min/max 在 JSON 中无字段，表内以 — 表示。
- 正文 3.2 节数值：2014 中位 40.36%（IQR 33.11–46.85，CI 33.32–46.80，均值 41.20，最低 LV 0.77，最高 BG 78.72），剔除旗标 15 国中位 39.97%（31.92–46.80，CI 30.93–46.90），2024 中位 47.61%（36.95–53.11，CI 37.89–51.98，均值 45.54，最低 IE 23.80，最高 BG 76.01），TOTAL 分母 40.05% 与 47.42%。2024 年例子 DE 27.12、MT 27.55、RO 63.02、IE 23.80 来自表 2B。
- 表 2B 与表 3B 的逐国值由 `absence_industry_panel.csv` 的 TOTAL 行 `share21` 乘 100 得到，`check_numbers_v01.py` 用面板独立重算 2014 与 2024 中位、Q1、Q3 与共同 15 国变化中位，与 JSON 与正文一致。

## 四、表 3、表 3B 与正文 3.3 节来源

- 表 3 各行取自 `national_change.all`、`unflagged`、`total_denom`：n/median/q1/q3/ci95/n_above/n_below/n_equal/wilcoxon.p_two_sided/permutation.p_two_sided/permutation_median.p_two_sided/sign_test.p_two_sided/min/max。
- 关键值：共同 15 国 +1.34 pp（Q1 -2.57，Q3 2.81，CI -2.43 to 3.33，9/6/0，Wilcoxon p=0.6496，置换均值 p=0.6577，置换中位 p=0.5775，符号 p=0.6072，范围 PL -7.45 至 BE +7.46）。剔除 BE、FR、NL 后 12 国 +0.50（-2.76 至 1.58，CI -2.80 to 1.58，6/6/0，p=0.4802，置换 0.5473 与 1.0000，符号 1.0000，范围 PL -7.45 至 ES +6.24）。TOTAL 分母 15 国 +1.35（CI -1.67 to 3.47，9/6/0，p=0.5701，PL -7.44 至 BE +7.46）。
- 表 3B 逐国 2014、2024 与变化来自面板，独立重算 15 国变化中位为 +1.34、9 升 6 降，剔除旗标 12 国中位 +0.50、6 升 6 降。

## 五、表 4、表 5 与正文 3.4 节来源

- 表 4 与表 5 每行取自 `sections[section].{2024,2014}` 的 `n_eligible`、`share21`（median/q1/q3）与 `contrast`（median/ci95/n_above/n_below/q_wilcoxon_bh/q_perm_median_bh）。2014 年 T 行不进表，在表注给出：`sections.T.2014`（n=8，share21 57.88%，IQR 47.75–64.81，contrast +15.72，CI 4.55–22.11，7/1）。
- 正文 3.4 节 2024 数值：中位前列 B 59.30%、A 54.73%、L 54.16%、R 52.91%、F 50.51%，后列 I 38.53%、Q 42.43%、G 43.66%、C 44.65%、N 45.52%。contrast 正向前列 B +11.10（CI 5.88–26.91，14/3）、T +7.27（n=12，CI -5.93–17.60，7/5）、A +6.59（2.80–10.88，14/4）、L +6.16（3.03–7.92，15/1）、F +5.06（3.13–7.13，18/0）、H +4.80（2.32–6.13，15/2）、R +4.67（1.83–10.31，14/3）、J +3.21（1.07–6.07，14/3）、S +1.94（0.29–6.67，13/4）。负向 I -6.81（-10.58 至 -4.19，1/17）、G -3.92（-4.82 至 -1.60，2/16）、Q -2.58（-5.60 至 -0.75，5/13）、C -1.82、N -1.47、M -1.15、P -0.21、U -0.23（n=11，CI -27.55–28.01，5/6）。其余正向 D +0.21、E +2.27、K +4.38、O +1.37。CI 不跨 0 的正向 8 个（A、B、F、H、J、L、R、S）与负向 3 个（G、I、Q）。Wilcoxon BH q<0.05 的 8 个：B 0.0169、F 0.0029、G 0.0078、H 0.0078、I 0.0029、L 0.0078、Q 0.0251、R 0.0169。置换中位 BH q<0.05 的 4 个：F 0.0154、G 0.0154、I 0.0154、L 0.0194，B、H、Q、R 的置换 q 为 0.0646、0.0646、0.0550、0.0646，A 的 Wilcoxon q 为 0.0650。
- 正文 3.4 节 2014 数值：中位前列 B 51.80%、A 51.73%、U 48.81%、H 48.02%、R 45.90%，后列 I 33.86%、G 37.35%、Q 39.04%、E 40.00%、C 41.58%。contrast 前列 B +7.96、A +7.73、U +6.86、F +4.79、R +4.66，负向 I -6.58、G -3.37、D -3.00、C -2.51、O -2.49、N -1.91。CI 正向 4 个（A、B、F、H）、负向 4 个（C、G、I、N）。BH q<0.05 6 个：A 0.0082、B 0.0080、F 0.0044、G 0.0329、H 0.0329、I 0.0044。Spearman 0.8241（contrast，20 个共同可报告大类）与 0.6180（share21 中位）。

## 六、表 6 与正文 3.5 节来源（行业层 2014 至 2024 变化）

- 全部取自 `sections[section].change.all` 与 `.change.unflagged` 的 n/median/q1/q3/ci95/n_above/n_below/n_equal/wilcoxon.p_two_sided/q_wilcoxon_bh 与 `median_sign_flip_unflagged`。
- 正文数值：K +3.82（n=17，11 升 6 降）、N +2.79（n=15，CI 0.24–4.87，12/3，p=0.0199，BH q=0.3777）、R +2.39、S +2.36、M +2.12、D +2.07，C +1.67，B 与 F 均 +1.56。U -7.50（n=9，2 升 6 降 1 平）、L -0.85（n=16）。无大类 BH q<0.05。剔除旗标后变号 5 个：A +0.26→-1.99、D +2.07→-0.30、E +0.08→-0.67、J +0.39→-3.30、P +0.33→-3.42，N 保持 +3.01（n=12，10/2，p=0.0414），B 保持 +1.56（n=13，7/6）。

## 七、表 7、表 8 与正文 3.6 节来源

| 分析 | JSON 路径 | 稿件数值 |
|---|---|---|
| 覆盖率阈值 0.80/0.85/0.90/0.95 | `threshold_sensitivity.{080,085,090,095}`（national、sections、change_national） | 2014 国家数 23/23/18/15，中位 44.33/44.33/40.36/40.75，2024 国家数 23/20/18/16，中位 47.64/47.61/47.61/48.25，可报告大类 20–21，Spearman 2014 0.9835–1.0000，2024 0.9100–1.0000，变化中位 +1.21/+1.38/+1.34/+1.28，未旗标 -1.66/+0.50/+0.50/-0.22 |
| TOTAL 分母 | `denominator_total_sensitivity.national` 与 `.sections`，`national_change.total_denom` | 2014 中位 40.05%，2024 中位 47.42%。变化 +1.35（CI -1.67 to 3.47，9/6，p=0.5701）。排序相关 0.9925/0.9883。2024 前五 B +11.00、T +6.72、L +6.06、A +5.34、R +4.72，后五 I -6.79、G -3.72、Q -2.07、C -1.68、N -1.17 |
| 未指明阈值 10/20/25% | `unspecified_sensitivity.national` 与 `.section_2024` | 两年均 18 国，中位 40.36 与 47.61，2024 年 21 个大类，排序相关 1.0000 |
| 2014 b 旗标剔除 | `flag_b_sensitivity.cross_2014` 与 `.sign_flip_sections` | 2014 中位 39.97%（n=15），排序相关 0.9575，前五 U +9.85（n=10）、B +7.96（13）、A +7.88（14）、R +4.77、F +4.62，后五 I -7.58、G -3.48、D -3.00、Q -2.96、O -2.95。变号大类 A、D、E、J、P |
| 小计数与两位 NACE | `small_counts.sections_2024`、`twod_exploratory_2024` | U 中位 D_GE4 4.0（9/11 不足 20，7/11 不足 10）。两位 65/90 可报告，中位范围 31.11%–56.05%，前五 A02 56.05%、F42 55.42%、L68 54.16%、A01 53.78%、R93 53.62%，后五 N78 38.55%、I56 36.92%、Q88 36.82%、M75 32.21%、H51 31.11% |
| CZ 分母示例 | 面板 CZ 2014 TOTAL 行：long4 10,131，sum7 18,953，D_GE4 42,306，NSP 23,353 | long4/sum7 = 53.45%，long4/D_GE4 = 23.95%，未指明份额 55.20% |
| 未指明极端国家 | 面板 TOTAL 行 `unspecified_share` | CZ 2014 55.20%，CZ 2024 54.46%，LV 2024 51.51%，DE 2014 100.00%，NO 2024 100.00% |
| EU27_2020 汇总 | 阶段 1 缓存 `hsw_n2_04_NR_all_2014.json` 与 `_2024.json` 原始 JSON-stat 重算（不读简报文本） | D_GE4 3,031,648 与 2,780,969，七段合计 2,059,348 与 2,669,432，覆盖比 0.6793 与 0.9599，share21 44.08% 与 41.92% |

## 八、图件来源与核验

- `figures/make_figures.py` 只读 `results_stage2.json` 与 `absence_industry_panel.csv` 生成 5 组 PNG（300 dpi）与 TIF（600 dpi）及 5 个源数据 CSV。
- `figures/verify_figures.py` 核对 5 组图文件存在与大小、源 CSV 与 JSON/面板逐项一致、图注引用文件名与稿件一致，共 230 项检查 0 失败，结果 `figures/verify_figures.json`。
- 5 张 PNG 已逐张目检并修正：图 2 去除拥挤国名标签并只标旗标与极值国，图 3 国名与数值标签间距，图 4 改为非共享 x 轴并修正布局与国数标签，图 1 补 B 面板图例。

## 九、对账结果

- `check_numbers_v01.py`：186 项检查，0 失败（`check_numbers_v01_result.json`，输出 `check_numbers_v01_output.txt`）。覆盖结构（摘要 338 词、6 关键词、10 表、5 图注、21 条文献、3 条本刊自引、21 条文献正文首次出现顺序严格递增）、表 1 至表 8 全部行与正文关键锚点，并用 `absence_industry_panel.csv` 独立重算国家中位/四分位、共同 15 国变化中位与升降数、未旗标 12 国中位与升降数、7 个 2024 大类与 4 个 2014 大类的 contrast 中位、CZ 2014 三个比例与 5 个未指明份额极值，用阶段 1 缓存原始 JSON 独立重算 EU27 汇总。
- 与阶段 2 的 `结果.md` 数值逐项一致，本轮未修改阶段 1 与阶段 2 任何文件。
- 残留核对：稿件不含草稿残留数字或上一轮专有数字（如 41.81、+44.75），也无未完成标记。作者块、声明与公开仓库链接为方括号待办标记，投稿前替换。

## 十、v0.2 溯源（2026-12-26）

> 稿件：`Manuscript_draft_v0.2.md`（75,709 字符，506 行，10 表，5 图注，21 条文献，3 条本刊自引，摘要 381 词）｜ 新增数据源：`阶段2-Eurostat缺勤时长行业/results_v02_addendum.json`（断言 1098 项 0 失败）｜ 对账脚本：`check_numbers_v02.py`（168 项检查 0 失败，结果 `check_numbers_v02_result.json`）

- 表 4 与表 5 每行：share21 来自 `results_stage2.json` 的 `sections[section].{2024,2014}.share21`，独立对照来自 `results_v02_addendum.json` 的 `rest_contrast.{2024,2014}.section.rest`（median/ci95/n_above/n_below/q_wilcoxon_bh），旧对照中位与 CI 来自同结构的 `.old`。
- 正文 3.4 节 2024 独立对照：B +11.18（CI 5.93 至 27.15，14/3）、T +7.32、A +6.85、L +6.21、F +6.13、H +5.21、R +4.78、K +4.44、J +3.39、E +2.40，负向 I -7.14（CI -11.01 至 -4.30，1/17）、G -4.40、Q -2.93、C -2.14、N -1.63、M -1.10、D -0.24、U -0.23、P -0.20、O +1.19。CI 不跨 0 正向 8 个（A、B、F、H、J、L、R、S）与负向 3 个（G、I、Q）。Wilcoxon BH q<0.05 8 个：B 0.0169、F 0.0029、G 0.0078、H 0.0073、I 0.0029、L 0.0073、Q 0.0221、R 0.0169。A、J、S 的 q 为 0.0581、0.1950、0.2153。旧对照与独立对照 Spearman 0.9961，中位绝对差 0.16，最大 1.07，仅 D 变号。
- 正文 3.4 节 2014 独立对照：A +8.21（15/2）、B +7.96（14/1）、U +7.01（7/5）、F +5.52（16/0）、R +4.73（12/5），负向 I -7.06（1/17）、C -3.91（4/13）、G -3.75（3/15）、D -3.10（6/11）、O -2.95（5/9）。CI 不跨 0 正向 A、B、F、H 与负向 C、G、I、N。Wilcoxon BH q<0.05 7 个：A 0.0073、B 0.0073、F 0.0044、G 0.0329、H 0.0329、I 0.0044、N 0.0481。旧对照排序 Spearman 0.9850，中位绝对差 0.23。T 的独立对照 +15.87（CI 4.56 至 22.29，7/1）。2014 与 2024 独立对照中位排序 Spearman 0.8361，share21 中位排序相关 0.6180。
- 表 6 统一样本：全部取自 `unified_change[section].all` 与 `.unflagged` 与 `.old_stats` 与 `sign_flip_vs_old`。剔除国家 `_summary.all_dropped_countries` 为 AT、EL、RO、SI、SK。可报告大类 19 个（A 至 S），T 与 U 为 n=8。K +4.77（CI 0.54 至 11.56，p=0.2805）、D +3.08、N +2.89（CI 0.42 至 6.37，p=0.0303）、B +2.35、S +2.00 居前，J -2.87、L -0.85、E -0.53、P -0.48 为负。bootstrap CI 只有 K 与 N 不跨 0，BH q 最小 N 0.5762，其余 0.9250。旧规则下 E、J、P 变号，旧规则 N 的 q 为 0.3777。剔除旗标后 N 为 +3.22（n=11，9/2）。
- 表 7：国家数与中位、可报告大类数、变化中位取自 `threshold_sensitivity.{080,085,090,095}`，独立对照排序相关取自 `threshold_sensitivity_rest.{080,085,090,095}.{2014,2024}.spearman_vs_090_rest`（0.80 至 0.90 为 1.0000，0.95 为 0.9805 与 0.9412）。
- 表 8 Panel F：独立对照与旧对照 Spearman 取 `rest_contrast._summary.spearman_old_vs_rest_median`（0.9850 与 0.9961），中位与最大绝对差取 `median_abs_delta_pp` 与 `max_abs_delta_pp`（0.23/1.40 与 0.16/1.07），其余 20 大类捕获比例取 `capture_ratio_median` 与 `capture_ratio_min`（0.9999/0.9546 与 0.9954/0.9272），剔除 LV 与 BG 后国家中位取 `outlier_sensitivity.national.{2014,2024}.excl_LV_BG`（40.36% n=16 与 46.99% n=17），排序相关取 `outlier_sensitivity.{2014,2024}._summary.spearman_vs_primary_rest`（0.9895 与 0.9753）。Panel G 取 `unified_change._summary` 与各节 `all`。
- 正文 2.5 与 3.2 的 LV 2014 数值（0.77%，12 例长期缺勤除以 1,564 例有时长记录）经 `absence_industry_panel.csv` 的 LV 2014 TOTAL 行独立重算，sum7 1,564，long4 12，share21 0.77%。
- 表 3 改为 v0.2 单主检验版式，三行取自 `national_change.{all,unflagged,total_denom}` 的 n/median/q1/q3/ci95/n_above/n_below/n_equal/wilcoxon.p_two_sided/min/max。置换与符号检验数值移入 `Supplementary_tables_v0.2.md` 表 S2。
- 表 S1：`Table_S1_country_year_sector_v0.2.csv` 696 行（2014 年 344，2024 年 352），由 `absence_industry_panel.csv` 中 `elig_090=1` 的行业行生成，独立对照列由同国年其余 20 大类的 long4 与 sum7 重算，抽核 B 2024 11.18、I 2024 -7.14、A 2014 8.21、I 2014 -7.06 与 JSON 一致。
- 未改 `Manuscript_draft_v0.1.md` 与阶段 1 与阶段 2 任何文件，图件未改（图 5 仍为旧对照，待重绘）。
