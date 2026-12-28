# R-01 改投 Injury Epidemiology · 英文升级稿 v4 修订记录

> 日期：2026-12-28 ｜ 退稿处理车道 R-01 ｜ 目标刊：Injury Epidemiology（BMC / Springer Nature，e-ISSN 2197-1714）Research article
> 依据：门 B v3 确认复评记录 `对抗自审_en_v3_InjuryEpidemiology.md`（`质量标准.md` 第八节、第九节、第十三节，修订稿复评要求 P0 清零，P1 改完或写明理由）
> 上游：`Manuscript_en_v3_InjuryEpidemiology.md`（518 行，95,992 字符，SHA-256 `0f3c8ebc59cd4f319de8069c799b01e3d6a02072618e05d4c426147cb26f8ba1`，本轮未改）
> 产物：`Manuscript_en_v4_InjuryEpidemiology.md`（518 行，97,691 字符，98,430 字节 LF，摘要 345 词 / 含 4 个结构标签 349 tokens，SHA-256 `5f8fa4ef119ab4fe240365a35d954f484bce838673d7745eaa6349c1e8fc3587`）、`STROBE_checklist_v4.md`、`Additional_file_1_InjuryEpidemiology_v4.md`（S1 至 S9）、`verify_strobe_v4.py`、`check_numbers_en_v4.py`、`build_additional_file_v4.py`、`verify_additional_file_v4.py`
> 构建：`_src/round013_absence_industry/build_en_v4_revision.py`（50 项断言全部通过，`build_en_v4_revision_check.json`）

## 一、P1-C 裁决落实（旧规则旗标剔除对照与旧规则到统一规则对照区分）

- 核对依据：冻结面板 `absence_industry_panel.csv`、`results_stage2.json` 的 `flag_b_sensitivity` 与 `results_v02_addendum.json` 的 `unified_change`。旧规则下剔除 2014 年旗标国家 BE、FR、NL 的旗标剔除对照在 A、D、E、J、P 五个大类变号（旧规则全部国家与旧规则剔除旗标对照）。统一规则替换旧规则（剔除 AT、EL、RO、SI、SK 五国）的对照在 E、J、P 三个大类变号，旧规则到统一规则的中位依次为 +0.08 到 −0.53、+0.39 到 −2.87、+0.33 到 −0.48 个百分点。统一规则样本内再剔除旗标的对照在 A、H 两个大类变号。三类比较所指参照样本不同，数字本身全部未改。
- Results（L166）改写：在统一变化样本内剔除 2014 年旗标的对照改为明确写“剔除 2014 年旗标后中位变号五个大类（A、D、E、J、P）”并保留指向 Supplementary Table S5 的旧规则估计，随后新增一句写明“把旧规则换成统一规则的对照在 E、J、P 变号（旧规则到统一规则中位 +0.08 到 −0.53、+0.39 到 −2.87、+0.33 到 −0.48 个百分点），两项对照的参照样本不同”。
- Discussion（L200）改写：删除“靠近零的三个大类（E、J、P）变号”的含混措辞，改为写明 E、J、P 是旧规则到统一规则对照的变号大类并列出旧规则到统一规则中位，随后写明该对照不同于统一样本内旗标剔除对照（后者仅 A、H 变号）。
- 未新增或改动任何估计值，E、J、P 的旧规则到统一规则中位数均可在 `results_v02_addendum.json` 的 `unified_change` 与 `old_stats` 直接复核。

## 二、P1-D 裁决落实（sum7 = 0 国家年列举统一）

- 冻结面板 `absence_industry_panel.csv` 的 TOTAL 行核对：sum7 = 0 的国家年共四行，为 2014 年 DE、HR、NO 与 2024 年 NO，全部为 unspecified residual 100%。Qwen 原句前提把回归方向说反（称 DE 与 HR 为 2014、NO 为 2024 的“回归”），实际 NO 在 2014 年也为 sum7 = 0，故采纳其“表述不统一”而非其回归前提。
- 非 EU27 语境统一为“DE, HR and NO in 2014 and NO in 2024 had sum7 = 0 (fully unspecified residual)”：
  - Methods L112 极端国家列举：由“Germany in 2014 and Norway in 2024 (fully unspecified residual)”改为“Germany, Croatia and Norway in 2014 and Norway in 2024 (sum7 = 0, fully unspecified residual)”。
  - Results L124：全国家年最大 unspecified share 100.00% 的列举补 HR，由“maximum 100.00% in DE”改为“maximum 100.00% in DE, HR and NO”，低覆盖原因句由“100.00% in DE in 2014 and in NO in 2024”改为“100.00% in DE, HR and NO in 2014 and in NO in 2024”。
  - Results L132：由“DE in 2014 and NO in both years had sum7 = 0”改为“DE, HR and NO in 2014 and NO in 2024 had sum7 = 0 (fully unspecified residual)”。
  - Discussion L196：由“DE in 2014 and NO in 2024 would enter as zero shares”改为“DE, HR and NO in 2014 and NO in 2024 would enter as zero shares”。
- EU27 语境保留只列 EU 成员国并加注“Among EU27 member states”：Results L126、Results L170、Table 6 Panel C 表注 L493 三处同步加注，DE、HR 与旗标国 BE、EL、FR、NL 的列举未改。NO 非 EU27 成员国，不进入该语境。
- 数字未改，STROBE 12c、13b、14b 备注的 all-country maximum 100.00% 列举同步补 HR。

## 三、采信 P2 项落实

| 编号 | 问题 | v4 处理 |
|---|---|---|
| DeepSeek P2-1 | Methods 把 EL、NO 列入统一变化样本的旗标国 | L108 改为“BE, FR, NL within the unified change sample”。核对 U4 阈值 0.90 的统一变化样本 15 国只含 BE、FR、NL 三个 2014 旗标国，EL 与 NO 不在样本内 |
| DeepSeek P2-2 | 30 天月份标签与下界方案取值混读 | L98 把“One month was taken as 30 days”改为“for the band labels”，并新增一句写明预设方案值：下界 4、7、14、21、32、92、183 天，中点 5、10、17、26、61、137、183 天，对应 D4-6 至 D_GE183_PI，算术中点敏感性 25.5、60.5、135.5 天仍保留在下一句 |
| Kimi P2-a | Table 6 Panel C 表注只写 2014 年 EU27 行 1 例舍入差，未写 2024 年对称差额 | L493 表注在 2014 句后补 2024 年：七段加 UNK 残差 2,669,432 + 111,536 = 2,780,968 比 D_GE4 2,780,969 少 1 例，同为 rounding-order difference。核对 `upgrade_U3_external_benchmark.json` 的 2024 identity_diff = −1 |
| Kimi P2-b | Table 1 Panel B 显示 HR 与 RO 仅 2024 入主样本，样本流未说明 | L122 补一句：DE、HR、RO 在 2024 主样本但 2014 低于 0.90，HU、LV 与英国在 2014 主样本但不在 2024（英国 2024 无数据） |
| Qwen P2-1 | Table 6 Panel A 的 Unflagged change (main) 在 0.80 与 0.85 阈值下比含旗标样本少 4 国而非 3 国 | L493 表注补 Panel A 说明：该列按各阈值样本剔除当年 2014 旗标国，0.80 与 0.85 下为 4 国（BE、EL、FR、NL），0.90 与 0.95 下为 3 国（BE、FR、NL）。核对 U4 阈值变化样本：0.80 为 21 国 unflagged 17，0.85 为 18 与 14，0.90 为 15 与 12，0.95 为 14 与 11 |
| Qwen P2-5 | 摘要与结论写 international organisations，Results 与表 4、表 5 写 extraterritorial organisations | L23 摘要与 L212 结论统一为 extraterritorial organisations，全文不再出现 international organisations |

- 不采信项维持门 B v3 记录的裁决与理由：Qwen P2-3（0.15 为舍入级差异，不改）、Qwen P2-2（两位编码资格见 S7 表注）、Qwen P2-4（EU27 语境不列 NO 正确）、Seed P1-1 与 Ling P2-2（EU27 2014 差额不引入未证实的舍入归因）、Seed P1-2（小计数已在正文与 Limitations）、Seed P2-1（calendar days 已写明）、Ling P1-1（TOTAL denominator 口径清楚）、Ling P1-2（Table 6 Panel B 无 T 行）、Ling P2-1（中点方案数值与 D21-M1 取 26 天已写明）。
- P0-S（公开仓库 v3/v4 同步与匿名回读）尚未处理，仍为投稿前阻断项，本轮未改公开仓库，未改投稿锁与投稿台账，未改 A 车道，未改原始数据与旧稿，未投稿未上锁。

## 四、v4 校验结果

- 稿件构建与 STROBE：`build_en_v4_revision.py` 50 项断言通过。`verify_strobe_v4.py` 456 项检查通过（失败 0），STROBE 34 个子项 Reported 33、N/A 1、Partial 0、Pending 0，Reported 覆盖率 33/33 = 100%，33/34 = 97.1%，全部行锚点指向 v4 非空行。
- 数字对账：`check_numbers_en_v4.py` 439 项检查 0 失败，摘要 345 词 / 349 tokens，22 条 Vancouver 文献首次出现顺序 1 至 22，含 4 条本刊自引，6 表 5 图，Supplementary Table S1 至 S9 全部在正文引用，主表与 Table 6 行由 JSON 复算核对，v4 新增断言覆盖 P1-C、P1-D 与六项 P2。
- 补充文件：`build_additional_file_v4.py` 105 项断言通过，生成 `Additional_file_1_InjuryEpidemiology_v4.md`（436 行，57,755 字符，S1 至 S9 共 9 张表）。`verify_additional_file_v4.py` 400 项检查通过（S1 21 行、S2 15 行、S3 25 行、S4 3/21/21/21 行、S5 21/21 行、S6 41 行、S7 65 行、S8 34 行 STROBE、S9 21 行）。
- 写作检查：`writing_check.py` 对 v4 稿件、STROBE v4、Additional file v4 均通过（破折号 0、分号 0、AI 腔词无）。
- 门 C 机械检查：`gate_text.py` 对 v4 稿件、STROBE v4、Additional file v4 均为 FAIL 0 / WARN 0，结论可交付。
- 未改：v1、v2 与 v3 稿件、原始数据、阶段 2 原分析、A 车道文件、投稿锁与投稿台账、公开仓库。未投稿、未上锁。

## 五、下一步

1. 重渲染 v4 门 A 校样（docx 与 pdf）并逐页 read_image 目检。
2. 公开仓库同步 v4（英文 v4 稿、Additional file 1 v4、STROBE v4、v4 校验脚本与结果、修订记录、门 A 与门 B v3/v4 记录与 U7 相关材料），匿名无 token 回读一致，清除 P0-S。
3. 门 B v4 最终确认复评：至少 2 家不同厂商（含 1 家 v3 未参与厂商）确认 P0 清零且 P1-C、P1-D 与采信 P2 已改毕，并更新门 B v4 记录。
4. 更新终检与投稿前检查记录，随后按 Injury Epidemiology 投稿流程提交并在拿稿号后上锁、记投稿台账、同步看板与 PROGRESS。
