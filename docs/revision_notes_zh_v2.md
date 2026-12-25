# 中文投稿稿 v2 修订与核验记录

- 日期：2026-12-26
- 稿件：`Manuscript_zh_v2.md`（373 行，34,577 字符，非空白 31,616 字符，58,863 字节，SHA-256 da0d88dd8e3ed0e153105b20cb4a90d03e2d32510a570732356d9636cf76377f）
- 前稿：`Manuscript_zh_v1.md`（SHA-256 c16e49f74b0de385f713e8ee6ff605601428959c644073873c0fa90858b0ef24，未改）
- 依据：`对抗自审_zh_v1.md` 复评记录（三家厂商，无新增 P0，P1 四项与 P2 两项）
- 构建脚本：`_src/round013_absence_industry/stage3/build_manuscript_zh_v2.py`，改动行号 1、15、21、63、75、91、99、105、119、125、131、133、135、141、305，其余行逐字节一致，总行数仍为 373

## 一、P1 修订

1. 摘要行业名单与表 3 统一。中文摘要 2024 年前五改为采矿 59.30%、农林渔 54.73%、房地产 54.16%、文体娱乐 52.91% 与建筑 50.51%，后五改为住宿餐饮 38.53%、卫生与社会工作 42.43%、国际组织 42.50%（n=11）、批发零售 43.66% 与制造 44.65%，与表 3 全部 21 个行业按 share21 中位数排序一致。英文摘要同步补齐后五中的国际组织（n=11）并列出前五。3.4 节补 U 国际组织小计数说明（n=11，D_GE4 中位 4.0，IQR 0.00% 至 80.36%，11 国中 9 国低于 20、7 国低于 10），表 3 脚注同步说明。结论段前五改为采矿、农林渔与房地产，后五前三位改为住宿餐饮、卫生与社会工作与国际组织（42.50%，n=11）。
2. 2.2 节五国限定。改为相对于不要求国家 TOTAL 覆盖率的早期行业变化估计，统一规则额外剔除两年中至少一年国家 TOTAL 覆盖率低于 0.90 的五国（AT、EL、RO、SI 与 SK），并写明这五国并非全部国家 TOTAL 覆盖率不达标国家（横断面主样本 2014 年与 2024 年分别排除 13 国与 12 国，见表 1）。3.5 与 4 讨论对应句同步改为相对旧样本额外剔除五国的措辞。
3. 3.2、3.6 与 4 讨论的极端国家剔除法按年写明。2014 年剔除拉脱维亚与保加利亚后国家中位 40.36%（n=16），2024 年主样本已不含拉脱维亚（覆盖率不达标，见表 1），剔除保加利亚后国家中位 46.99%（n=17）。对应 results_v02_addendum.json 的 outlier_sensitivity.national：2014 年 excluded_present 为 LV 与 BG，2024 年为 BG。
4. 讨论措辞降调。4 讨论开头「行业总体格局在两年间稳定」改为「大体相似」，摘要结论「跨年一致」改为「两年大体相似」。「长期缺勤份额持续高于其余行业合计的行业」改为「2014 与 2024 两年行业外对照 bootstrap 95% 置信区间均为不含 0 正值的行业（本研究中农林渔、采矿、建筑与运输）」，与 2014 年 A、B、F、H 与 2024 年 A、B、F、H、J、L、R、S 的交集一致。2024 年对照方向句改为 8 个行业 CI 为不含 0 正值、3 个行业 CI 为不含 0 负值，与 results 一致。

## 二、P2 修订与同步发现

1. 效应量概括。2.4 节写明效应量以行业外对照百分点差（附 bootstrap 95% CI）表述，并以跨行业绝对差中位数概括典型幅度。3.4 节报告行业外对照中位数的绝对值中位：2024 年 3.39 个百分点（21 个行业），2014 年 3.03 个百分点（20 个可报告行业），由 results_v02_addendum.json 逐行业复算。
2. 中国统计映射示例。4 讨论第 6 段补可操作模板：按国民经济行业门类汇总工伤保险停工留薪期核定记录，以 6 个月为界分为长期与短期两组，计算各门类长期占比，以同一年度其余门类合计为行业外对照，并单列未核定或时长缺失记录比例。2026 年文献 4 篇均已在 References_verified.md 逐条核对并带 DOI，本次未改文献表。
3. 复核发现并修正的数据一致性笔误。3.4 节 2014 年最低五行业原列 I 33.86%、G 37.35%、Q 39.04%、E 40.00% 与 C 41.58%，遗漏 D 电力、燃气、蒸汽与空调供应 35.53%（n=17）。v2 改为 I 33.86%（n=18）、D 35.53%（n=17）、G 37.35%（n=18）、Q 39.04%（n=18）与 E 40.00%（n=18），与表 4 及 results_stage2.json 一致。

## 三、英文工作稿 v0.4

- `Manuscript_draft_v0.4.md`（505 行，75,501 字符，76,014 字节，SHA-256 d510316971c50f4c3cf28c9eb398809db5e8043ad8906ddd3ecfc79fa4a17d9a），仅改 L1 版本头、L367 表 5 脚注与 L505 页脚，其余 502 行与 v0.3 逐字节一致。
- L367 脚注 `Section n = 14 to 18 for the 20 reportable sections` 更正为 `Section n = 12 to 18 for the 20 reportable sections (U 12, O 14, B 15, F 16, remaining 17 to 18)`，与表 5 及中文稿表 4 一致。v0.3 与 STROBE_checklist_v0.3.md 保留为历史版本，未改。
- 门禁：writing_check 通过（62,675 字，标点 0），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 53.6 low，防御性 1 非阻断，AI 腔 0），日志 `writing_check_manuscript_v04.txt`、`gate_text_manuscript_v04.txt`、`_writing_gate_manuscript_v04.txt`。

## 四、STROBE 中文清单 v2

- 新建 `STROBE_checklist_zh_v2.md`（11,458 字符），同步稿件身份、摘要统计（623 个非空白字符含汉字 350 个，英文摘要 339 词）、1b 摘要行业名单、6a 五国限定、12e 分年极端国家、18 两年 CI 交集与 20 结论口径，34 个展开子项仍为 Reported 33、Partial 0、Pending 0、N/A 1（6b），Reported 覆盖率 33/33 = 100% 与 33/34 = 97.1%。行号锚点与稿件 373 行一致。
- 门禁：writing_check 通过（10,169 字，引号 0、破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 45.7 low，防御性 1 非阻断，AI 腔 0），日志 `writing_check_strobe_zh_v2.txt`、`gate_text_strobe_zh_v2.txt`、`_writing_gate_strobe_zh_v2.txt`。

## 五、门禁与核验结果

- `check_numbers_zh_v2.py`：241 项检查 0 失败（表 2 至表 5 逐格复算，摘要前五与后五按表 3 JSON 排序断言，2014 年前五与后五按表 4 JSON 排序断言，U 小计数，效应量 3.39 与 3.03，两年 CI 交集，2.2 五国限定，3.2 与 3.6 与 4 分年极端国家，旧过度表述 0 处），日志 `check_numbers_zh_v2_output.txt`。
- `verify_strobe_zh_v2.py`：144 项断言 0 失败（PASS 144/144），日志 `verify_strobe_zh_v2_out.txt`。
- `writing_check.py`：通过（31,616 字，引号 2，破折号 0，分号 0，省略号 0，AI 腔无），日志 `writing_check_manuscript_zh_v2.txt`。
- `gate_text.py`：FAIL 0 / WARN 0，可交付（WARN 需人工判），日志 `gate_text_manuscript_zh_v2.txt`。
- `writing-gate.py`：PASS（AI 率 49.3 low，防御性命中 1 非阻断，AI 腔 0，无阻断无警告），日志 `_writing_gate_manuscript_zh_v2.txt`。
- `paper_quality_gate.py`：PASS，创新性 40/40、学术性 30/30、论文质量 30/30、总分 100/100，日志 `_paper_quality_gate_zh_v2.txt`。

## 六、未改项与下一步

- 未改 `Manuscript_zh_v1.md`、`Manuscript_draft_v0.3.md` 与 v0.1 与 v0.2、`STROBE_checklist_zh_v1.md`、表 1 至表 5 数值、主图图件与源数据、补充材料、阶段 1 与阶段 2 任何文件、创新性评估、目标刊推荐、公开仓库、在投稿件、投稿台账与投稿锁，未推飞书。
- 下一步：按《中国安全科学学报》须知排版（含英文题名、7 至 8 页 A4、三线表、图件嵌入与图注中英文对照），门 A 逐页目检、门 C 与提交前复核，公开仓库同步中文 v2、STROBE 中文 v2 与英文 v0.4。
