# R-01 改投 Injury Epidemiology · 英文升级稿 v3 修订记录

> 日期：2026-12-28 ｜ 退稿处理车道 R-01 ｜ 目标刊：Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article
> 依据：门 B v2 复评记录 `对抗自审_en_v2_InjuryEpidemiology.md`（`质量标准.md` 第八节、第九节、第十三节，修订稿复评至少 2 家含至少 1 家新厂商确认 P0 清零，P1 改完或写明理由）
> 上游：`Manuscript_en_v2_InjuryEpidemiology.md`（518 行，93,013 字符，SHA-256 `6a64fc9146767fb853df58ace2bb65d367594c0995411e58ee3251af33f1d5bc`，本轮未改）
> 产物：`Manuscript_en_v3_InjuryEpidemiology.md`（518 行，95,992 字符，96,719 字节 LF，摘要 345 词 / 含 4 个结构标签 349 tokens，SHA-256 `0f3c8ebc59cd4f319de8069c799b01e3d6a02072618e05d4c426147cb26f8ba1`）、`STROBE_checklist_v3.md`、`Additional_file_1_InjuryEpidemiology_v3.md`（S1 至 S9）、`verify_strobe_v3.py`、`check_numbers_en_v3.py`、`build_additional_file_v3.py`、`verify_additional_file_v3.py`
> 构建：`_src/round013_absence_industry/build_en_v3_revision.py`（66 项断言全部通过，`build_en_v3_revision_check.json`）

## 一、P1-A 裁决落实（DeepSeek P1-4，2014 年行业外对比剔除旗标）

- 新增分析 `upgrade_U7_flag_rest_sensitivity.py`，结果 `upgrade_U7_flag_rest_sensitivity.json`（59 项断言全部通过，失败 0），说明 `upgrade_U7_flag_rest_sensitivity.md`。
- 只读冻结面板 `阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv`，2014 年主样本规则 `elig_090 == 1`，行业外对照为行业 `share21` 减同国同年其余 20 个一级行业合并 `share21`。主分析 21 个大类的 n、中位、bootstrap 95% 置信区间、Wilcoxon p 与 BH q 与 `results_v02_addendum.json` 逐项一致。
- 剔除 2014 年断序列旗标国家 BE、FR、NL 后，20 个可报告大类仍全部达到 n 不少于 10（n 范围 10 至 15，集合不变），T 类 n 由 8 降至 6 仍不入主报告与 BH 校正。
- 20 个可报告大类中位的中位由 +0.94 个百分点变为 +0.85 个百分点，大类中位排序 Spearman 为 0.9820。剔除后前三为 U +9.97（n=10）、A +8.28（n=14）、B +7.96（n=13），后三为 I −7.88（n=15）、C −4.07（n=14）、G −3.85（n=15）。
- 剔除后 bootstrap 95% 置信区间不跨 0 的大类：正向 A、B、F、H、R 共 5 个，负向 C、G、I、N 共 4 个。
- 剔除后 BH q 小于 0.05 的大类 7 个：A 0.0098、B 0.0149、F 0.0098、G 0.0356、I 0.0098、N 0.0209、R 0.0306。与主分析相比 q 判定变化两处：H 由 0.0329 升至 0.0549 退出显著，R 由 0.0542 降至 0.0306 转为显著。
- 中位方向变化的大类为 J（+0.35 变为 −0.06）与 P（−0.11 变为 +1.33），均接近 0。中位变化绝对值最大为 U（+2.96 个百分点）。
- v3 正文并入：Results 敏感性段（L164）补一段完整结论并指向 Supplementary Table S9，Methods 二级结局 S5（L77）与敏感性汇总（L108）同步补述，Table 6 Panel B 旗标行补一句摘要，Supplementary 列表（L504）增列 S9，主表 6 不变。

## 二、P1-B 裁决落实（Qwen P1-1，主要口径与敏感性口径统一）

- 裁决采用 2026-12-25 带日期分析计划第 2 节的原定口径：主变化规格剔除 2014 年断序列旗标国家 BE、FR、NL（n = 12，中位 +0.50 个百分点，6 上升、6 下降，bootstrap 95% CI −2.80 至 1.58，Wilcoxon p = 0.4802），敏感性分析保留全部 15 个共同达标国家（中位 +1.34 个百分点，9 上升、6 下降，CI −2.43 至 3.33，p = 0.6496）。全部数字与 v2 完全一致，未改动任何估计值。
- 原计划表述差异已如实写入 Methods（L71）：计划第 2 节定主变化分析剔除旗标国家，第 3.2 与 3.4 节又把共同国家配对后再剔除旗标重复列为步骤，原计划内部主要与敏感性措辞不一致。v3 明确以计划第 2 节为准，把剔除旗标估计标为主规格，把含旗标 15 国估计标为敏感性。
- 统一位置：摘要 Results（L23）、Methods 变化段（L71）与 P3（L75）、Results 变化段（L136）、Discussion 主结果段（L186）与时间比较段（L200）、Limitations（L208）、Conclusions（L212）、Table 2 Panel C（主规格行在前并标注 main specification，15 国行标注 sensitivity）、Table 2 表注（L353）、Table 6 Panel A 表头（L449）、Table 3 Panel C 对应的 15 国 days-lost 换算句标为 sensitivity sample（L136）、摘要与 Discussion 的梯度措辞同步调整。
- 敏感性检查：Table 6 Panel A 阈值行数值与表述不变，仅列名改为 All-common change (sensitivity) 与 Unflagged change (main)。

## 三、采信 P2 项落实

| 编号 | 问题 | v3 处理 |
|---|---|---|
| DeepSeek P2-5 | 旧样本规则未定义 | Methods L71 补定义：旧规则只要求两年行业覆盖不低于 0.90，不要求国家 TOTAL 覆盖达标，仅作 Supplementary Table S5 对比 |
| DeepSeek P2-6 | 极端国家剔除对 2024 年不精确 | 2024 年主样本不含 LV，只剔除 BG（n 由 18 降至 17），2014 年剔除 LV 与 BG（n = 16）。L108、L130、L164、Table 6 Panel B 行名均按年份分别表述 |
| DeepSeek P2-7 | 可选新增 S9 原始计数表 | v3 不采纳。S9 已用于 P1-A 旗标敏感性，原始计数、覆盖比、残差与 share21 已可由公开仓库 results 与图源 CSV 复核，留待审稿人提出再补 |
| Qwen P2-3 | NSO Malta 表述易误读 | Table 6 表注（L493）改写：NSO 表含 ≤3 天分组，本比较分母只取 4 至 6、7 至 13、14 至 20 与 ≥21 天四段之和，剔除 ≤3 天组以对齐 ESAW D_GE4 口径 |
| Qwen P2-4 | 文献 [3] 版本与访问日期 | L264 补 Updated 25 September 2026 与 accessed 25 December 2026 |
| Qwen P2-5 | 阈值 0.95 剔除国家数 | L67 由 three to four countries 改为 two to three countries（2014 年 18 降至 15 为 3 国，2024 年 18 降至 16 为 2 国） |
| Qwen P2-6 | broad sector gradient 措辞依据 | 摘要 L25、Discussion L186 改为明确指向行业外对比排序，L192 补一句说明该措辞依据行业外对比排序 Spearman 0.8361，而非 share21 中位排序 Spearman 0.6180（L146 原已并列报告两个相关） |

- Qwen P2-1 舍入误判、P2-2 误读、P2-7 仓库文件存在三项按门 B v2 记录不采信，不改。
- DeepSeek P2-7 为可选，记录不采纳理由如上。

## 四、v3 校验结果

- 稿件构建与 STROBE：`build_en_v3_revision.py` 66 项断言通过。`verify_strobe_v3.py` 448 项检查通过（失败 0），STROBE 34 个子项 Reported 33、N/A 1、Partial 0、Pending 0，Reported 覆盖率 33/33 = 100%，33/34 = 97.1%，全部行锚点指向 v3 非空行。
- 数字对账：`check_numbers_en_v3.py` 402 项检查 0 失败（摘要 345 词 / 349 tokens，22 条 Vancouver 文献首次出现顺序 1 至 22，含 4 条本刊自引，6 表 5 图，Supplementary Table S1 至 S9 全部在正文引用，全部主表与表 6 行由 JSON 复算核对）。
- 补充文件：`build_additional_file_v3.py` 105 项断言通过，生成 `Additional_file_1_InjuryEpidemiology_v3.md`（436 行，57,725 字符，S1 至 S9 共 9 张表）。`verify_additional_file_v3.py` 400 项检查通过（S1 21 行、S2 15 行、S3 25 行、S4 3/21/21/21 行、S5 21/21 行、S6 41 行、S7 65 行、S8 34 行 STROBE、S9 21 行）。
- 写作检查：`writing_check.py` 对 v3 稿件、STROBE v3、Additional file v3、U7 说明与修订记录均通过（破折号 0、分号 0、AI 腔词无）。
- 门 C 机械检查：`gate_text.py` 对 v3 稿件、STROBE v3、Additional file v3、U7 说明均为 FAIL 0 / WARN 0，结论可交付。
- 未改：v1 与 v2 稿件、原始数据、阶段 2 原分析、A 车道文件、投稿锁与投稿台账、公开仓库。未投稿、未上锁。

## 五、下一步

1. 重渲染 v3 门 A 校样（docx 与 pdf）并逐页 read_image 目检。
2. 门 B v3 确认复评：至少 2 家不同厂商（含 1 家新厂商或未参与 v2 复评的厂商）确认 P0 仍清零，并逐项核对 P1-A 与 P1-B 已改毕。
3. 公开仓库同步 v3（英文 v3 稿、Additional file v3、STROBE v3、U7 脚本与结果、v3 修订记录、门 A 与门 B v3 记录），匿名无 token 回读一致。
4. 终检与投稿前检查记录更新，随后按 Injury Epidemiology 投稿流程提交并在拿稿号后上锁、记投稿台账、同步看板与 PROGRESS。
