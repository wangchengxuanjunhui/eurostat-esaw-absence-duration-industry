# 修订 v5 记录（R-01 · Injury Epidemiology · 英文升级稿 v5 措辞微修）

- 日期：2026-12-28
- 依据：`对抗自审_en_v4_InjuryEpidemiology.md` 第六节（门 B v4 最终确认复评采信的 P1-A 与 P2-A 至 P2-E），`质量标准.md` 第七、八、九、十三节。
- 性质：仅措辞、表注、单位与路径层面的修正，**未改动任何数字、估计值、置信区间、p 值、结论或摘要**。
- 输入：`Manuscript_en_v4_InjuryEpidemiology.md`（518 行，97,691 字符，98,430 字节 LF，SHA-256 `5f8fa4ef119ab4fe240365a35d954f484bce838673d7745eaa6349c1e8fc3587`）。构建前后已校验 v4 原件 SHA-256 未变。

## 一、修订逐项对照

1. **P1-A（DeepSeek P1，采信）未指明时长上限口径**：`upgrade_U4_robustness.py` 第 400 至 408 行显示 10%、20%、25% 三项是在主样本内附加筛选（`elig_090 == 1` 且 `unspecified_share <= thr`），并非替代 0.90 覆盖规则。已改四处：
   - Methods L108：原 “unspecified-duration thresholds of 10%, 20% and 25% in place of the coverage rule” 改为 “an additional check capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule)”。
   - Results L164：原 “The unspecified-duration thresholds of 10%, 20% and 25% did not change the sample” 及后续说明改为 “Capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule) did not change the sample (18 countries each year, 21 sections in 2024, Spearman 1.0000) because the main-sample unspecified share was at most 9.33% in 2014 and 7.02% in 2024.”（数字不变）
   - Table 6 Panel B 行名：原 “Unspecified-duration thresholds 10%, 20%, 25%” 改为 “Unspecified-duration share cap 10%, 20%, 25% within the main sample (on top of the 0.90 coverage rule)”，结果列不变。
   - Table 6 表注：补写说明，三项上限是在主样本内叠加于 0.90 覆盖规则之上而非常规替代，主样本最大未指明份额为 2014 年 LV 9.33% 与 2024 年 DK 7.02%，因此没有主样本国家年被剔除。
2. **P2-A（DeepSeek P2-1，采信）Table 3 Panel C 单位**：行名 “Median change in days per 100 accidents, 15 common countries, pp” 改为 “..., days”（该量为天数，正文原已用 days，数值 +85.60 与 +146.96 不变）。
3. **P2-B（DeepSeek P2-2，采信为措辞澄清）lower-bound 预设映射**：Methods L98 在预设取值句后补 “The lower-bound scheme is a prespecified mapping rather than the lower endpoint of each band: for M1-3 and M3-6 it takes 32 and 92 days, above the 31-day and 91-day band lower edges.”。Table 3 表注同步补一句 “The lower-bound scheme is a prespecified mapping, not the lower endpoint of each band: M1-3 and M3-6 take 32 and 92 days rather than the 31-day and 91-day band lower edges.”。Additional file 1 的 Table S6 表注同步补同一说明。
4. **P2-C（DeepSeek P2-3，采信为措辞澄清）0.90 阈值归因**：Methods L67 将原句改为分句表述：0.90 为分析计划预先选择，ESAW 方法学 [2] 只说明未指明残差类别无法拆分为长段与短段，阈值本身不是该文献规定。保留 0.95 阈值句与 “removes two to three countries” 原表述。
5. **P2-D（Qwen P2-1，采信）Results L142 正负列举**：正向列在 E +2.40 后补 “S +1.96 and O +1.19”，负向句止于 “P −0.20 (9/9)”。按 `results_v02_addendum.json` 复核 21 个可报告大类为正向 12 个（A、B、E、F、H、J、K、L、O、R、S、T）与负向 9 个（C、D、G、I、M、N、P、Q、U），Table 4 数字未动。
6. **P2-E（Kimi P2-1，采信）Data availability 路径**：L228 在 “the dated analysis plan” 后补 “(docs/analysis_plan.md)”，仓库 167 blob 中已含该文件。
7. **版次指针同步**：稿件 L504 与 STROBE 表头、`Additional file 1` S8 标题改为 v5。`STROBE_checklist_v5.md` 行 12e、17 的未指明阈值措辞同步改为 “within the main sample (on top of the 0.90 coverage rule)” 与 “unspecified-duration share cap”。其余行号锚点未变（518 行未增删行）。

## 二、产物

- `Manuscript_en_v5_InjuryEpidemiology.md`：518 行，98,699 字符，99,438 字节 LF，SHA-256 `ebe2b0e4a4f938070c37a9d813b1c25dcd4fca30f918db4282762d126c35ac41`。摘要 345 词（含 4 标签 349 tokens，≤350），关键词 6 个，22 条 Vancouver 文献（含 4 条 Injury Epidemiology 本刊自引，首次出现顺序 1–22）。
- `STROBE_checklist_v5.md`：34 个子项，Reported 33、N/A 1、Partial 0、Pending 0，Reported 覆盖率 33/33 = 100%（非 N/A）、33/34 = 97.1%（全部）。
- `Additional_file_1_InjuryEpidemiology_v5.md`：58,015 字符、436 行，S1–S9 共 9 表（S8 为 STROBE v5，S6 表注含 P2-B 说明）。
- 脚本：`_src/round013_absence_industry/build_en_v5_revision.py`、`make_check_numbers_v5.py`、`make_additional_v5.py`。阶段 3 目录内 `verify_strobe_v5.py`、`check_numbers_en_v5.py`、`build_additional_file_v5.py`、`verify_additional_file_v5.py`。

## 三、核验结果（全部通过）

| 检查 | 结果 |
|---|---|
| build_en_v5_revision.py | 43 项断言，0 失败。v4 原件 SHA-256 构建前后未变，旧措辞已全部清除 |
| verify_strobe_v5.py | 461 项检查，0 失败，VERDICT PASS。Reported 33/33 = 100%，33/34 = 97.1% |
| check_numbers_en_v5.py | 465 项检查，0 失败。abstract_words=345，abstract_tokens=349 |
| build_additional_file_v5.py | 105 项断言，0 失败，VERDICT PASS。58,015 字符，436 行 |
| verify_additional_file_v5.py | 400 项检查，0 失败，VERDICT PASS。行数 {1:[21],2:[15],3:[25],4:[3,21,21,21],5:[21,21],6:[41],7:[65],8:[34,4],9:[21]} |
| writing_check（v5 稿 / STROBE / Additional file） | 全部“通过”（82,602 / 19,719 / 46,894 字符，破折号 0、分号 0、省略号 0、AI 腔词无） |
| gate_text（v5 稿 / Additional file） | 均“可交付（WARN 需人工判）（FAIL 0 / WARN 0）” |

- 本轮未改 v1 至 v4 稿件正文、原始数据、阶段 2 结果、A 车道候选、公开仓库、投稿锁与投稿台账。未投稿未上锁。
- 下一步：重渲染并逐页目检门 A v5 校样。同步公开仓库 v5 并匿名无 token 回读一致。按规则做至少 2 家含 1 家不同厂商的 v5 定稿确认（P0 仍清零），随后终检与投稿。
