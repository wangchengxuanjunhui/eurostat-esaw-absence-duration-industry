# The long-term absence component of non-fatal occupational injury burden across 21 economic sectors in 31 European countries in 2014 and 30 in 2024: a descriptive ecological analysis

**Running title:** LONG-TERM ABSENCE IN EUROPEAN SECTORS

**Authors:** Chengxuan Wang¹, Weihua Yang¹*

¹ School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**\*Corresponding author:** Weihua Yang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Email: 16263597@cumt.edu.cn

**ORCID:** Chengxuan Wang: 0009-0002-9609-2968

**Article type:** Research article

---

## Abstract

**Background:** Days lost after non-fatal occupational injuries describe the recovery burden of recorded injuries, yet cross-country evidence on how long absences are distributed across sectors is limited. We describe the long-term absence share across 21 economic sectors in European countries in 2014 and 2024.

**Methods:** Eurostat ESAW table hsw_n2_04 was analysed. The long-term absence share (share21) was accidents with at least 21 days of absence divided by the sum of the seven absence bands (sum7). Country-years with coverage (sum7 divided by D_GE4) of at least 0.90 formed the main sample (18 countries each year). Sector shares were compared with the pooled share of the other 20 sections in the same country-year (rest-of-industry contrast). Partial identification bounds were derived for the unspecified-duration residual, and days lost were estimated per 100 recorded accidents under lower-bound and midpoint band assumptions. Uncertainty used bootstrap intervals, Wilcoxon signed-rank tests and Benjamini–Hochberg correction; EU27 aggregates and a Maltese national release provided external benchmarks.

**Results:** The national median share21 was 40.36% in 2014 and 47.61% in 2024, with pooled partial identification bounds of 42.64% (42.43–42.94%) and 41.86% (41.02–43.03%). The primary paired change excluding three 2014 break-flagged countries (n = 12) was +0.50 points (95% CI −2.80 to 1.58) and the sensitivity 15-country change was +1.34 points (95% CI −2.43 to 3.33). In 2024, median share21 was highest in mining 59.30%, agriculture 54.73% and real estate 54.16%, and lowest in accommodation and food service 38.53%, health and social work 42.43% and extraterritorial organisations 42.50%; bootstrap intervals of the rest-of-industry contrast excluded zero for eight positive and three negative sections. Estimated days lost per 100 accidents had a median of 2,733 to 3,839 days in 2014 and 2,920 to 4,293 in 2024; long-term bands were 85.05% to 86.65% of estimated days in 2024. EU27 aggregates were 44.08% and 41.92%, and the Maltese release gave 27.30% to 27.87% against ESAW 27.55%.

**Conclusions:** The rest-of-industry sector gradient was broadly similar (Spearman 0.84) without a statistically supported national change. Days-lost composition, reported with its denominator, coverage rule, residual bounds and break-flag treatment, adds an outcome-based severity measure to occupational injury surveillance.

**Keywords:** Occupational accidents; Days lost; Long-term absence; Industry; Eurostat; Europe

---

## Background

Occupational injuries remain a major component of the work-related burden of disease and death. Global estimates for 2019 attributed 2.9 million deaths to work-related causes, including 0.32 million deaths from occupational injuries [1]. For non-fatal accidents, the duration of absence from work is the main severity dimension recorded in national and European accident statistics, and the number of working days lost is used to assess the seriousness of an accident and its economic consequences [2], while a long absence carries extended rehabilitation, reduced earnings and a prolonged return-to-work process. The composition of recorded days lost, that is, the share of recorded non-fatal accidents that lead to long rather than short absences, describes how the recovery burden is distributed within the recorded non-fatal injury population.

European accident statistics are compiled under the European Statistics on Accidents at Work (ESAW) framework, which covers non-fatal accidents with more than three calendar days of absence and fatal accidents and records the duration of absence in seven bands, together with activity, injury and circumstance variables [2]. Eurostat publishes table hsw_n2_04, "Accidents at work by days lost and NACE Rev. 2 activity", covering 31 countries and 21 one-digit NACE sectors for 2014 and 2024 [3]. The seven bands are D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI (permanent incapacity or 183 days or more). The four long bands (21 days or more) describe the upper part of the duration distribution of recorded non-fatal accidents. The official D_GE4 total includes an unspecified-duration residual (named NSP in 2014 and UNK in 2024), which is small in most countries but dominant in some, so a share of days lost should state its denominator explicitly [3].

Published evidence on how long absences are distributed across sectors and countries is sparse. Marić et al. [4] compared occupational and non-occupational injuries in a single-centre sample from Bosnia and Herzegovina and found that occupational injuries entailed longer sick leave (mean 91.1 versus 78.4 days). Emegwa [5] examined a county register in Sweden and reported that sick leave longer than two weeks was more likely after fall injuries and in some employment groups, while injured workers in health and manufacturing had shorter durations. Herrera-Pérez et al. [6] analysed the average duration of sick leave due to electrical contact in Spain from 2013 to 2019 across the primary, secondary and tertiary sectors and found the longest duration in the primary sector. De las Heras et al. [7] studied commuting accidents among Spanish health and social care workers and reported a mean sickness absence of 44.15 days, with age, traffic involvement and injury site associated with duration. Rochford and Lê [8] analysed earned sick leave policies in the United States and reported rates, not duration composition. A register-based study of work-related burn injuries in Finland covered 11,623 cases from 2011 to 2015, found kitchen and bakery work as the most common occupation in the register, and reported that the majority of patients returned to work, while the most severe cases treated at the national burn centre were older patients in industry and transport [9]. These studies are single-country, single-sector or single-centre analyses and do not provide a harmonised cross-country, sector-level comparison of the long-absence share of recorded days lost.

Surveillance sources differ in the population they record. In the United States, a nationally representative sample of emergency-department-treated occupational injuries estimated an average rate of 176.2 injuries per 10,000 full-time equivalents from 2012 to 2019 and an 18.5% decline over the period [10]. In Sweden, nationwide registers for 2003 to 2020 showed a higher reported incidence of occupational injuries due to accidents among immigrant workers than among native-born workers, and trends after 2010 varied by region of birth and time since immigration [11]. These studies show that the recorded occupational injury population and its observed trend depend on the surveillance source, the composition of the workforce and the outcome series used [10, 11], which reinforces the need to state reporting completeness when comparing composition across countries. Reporting and coding quality are also documented: the reliability and validity of ESAW coding have been analysed [12], Eurostat and national agricultural accident statistics differ substantially [13], under-reporting of non-fatal injuries is more common among precarious workers [14], and the added value of ESAW variables has been illustrated in the mining and quarrying sector [15]. A separate literature has examined cross-country variation in European occupational accident counts and rates and national social, cultural and labour-market conditions [16, 17], as well as cross-national determinants of fatal injury rates [18]. These studies supply rates, trends and measurement caveats rather than a sector-by-duration benchmark, so any comparison of days-lost composition across countries or over time has to separate true zeros from non-reporting and to account for break-in-series flags.

Severity structure has been studied mainly by comparing fatal and non-fatal accidents with respect to causation [19] and with respect to outcomes and causes in major-hazard events [20]. Compensation claim series add an outcome-based view: among Canadian firefighters, 29,499 accepted fatality and time-loss injury claims from 2007 to 2021 included 27,990 time-loss injuries, and mental health-related claims increased by 231.2% [21]. These studies show how composition across industry categories and outcome types serves injury monitoring and prevention, but none uses a harmonised multi-country duration table.

The present study describes the long-term absence share of recorded non-fatal occupational accidents in 31 European countries in 2014 and 30 in 2024 using Eurostat ESAW table hsw_n2_04, and adds three measurement components relevant to injury burden: worst-case partial identification bounds for the unspecified-duration residual, conversion of count composition into estimated days lost per 100 recorded accidents, and comparison with an EU-wide aggregate and an independent national statistical release. It asked: (i) how large the national long-term absence share is, how widely it varies between countries, and how wide its partial identification bounds are in 2014 and 2024; (ii) how large the share is in each of the 21 NACE one-digit sectors and how the sector share compares with the remaining 20 sections of the same country-year (rest-of-industry contrast) and with the same country-year's national share (conventional contrast); (iii) how many days lost per 100 recorded accidents the duration bands imply and what fraction of estimated days falls in the long-term bands; (iv) how the national share and the sector shares changed between 2014 and 2024 under a uniform eligibility rule requiring country TOTAL coverage of at least 0.90 in both years; and (v) how sensitive the results are to the coverage threshold, the denominator, the unspecified-duration residual, the 2014 break-in-series flags, extreme country values, small sector counts, leave-one-country-out deletion and an EU-wide aggregate benchmark, and how the ESAW-based share21 compares with an independent national source. The analysis is descriptive and ecological. It does not estimate incidence, individual risk or causal effects, and it does not rank sectors for prevention priority.

A data check before analysis showed that D_GE4 equals the seven-band sum plus an unspecified residual, that the residual category is named NSP in 2014 and UNK in 2024, that low-coverage countries are mostly low because of the unspecified residual rather than missing data, and that the 2014 data carry break-in-series flags in five countries while 2024 has none (see Methods and Results). The main analysis therefore uses the seven-band sum as the primary denominator, reports the unspecified residual separately and turns it into partial identification bounds, restricts the main sample to a coverage ratio of at least 0.90, treats the official D_GE4 total as a sensitivity denominator only, and defines the primary sector contrast against the remaining 20 sections so that the comparison does not contain the section itself.

---

## Methods

### Data source and indicators

The analysis used published aggregate statistics from Eurostat table hsw_n2_04, "Accidents at work by days lost and NACE Rev. 2 activity" (DOI 10.2908/HSW_N2_04), updated on September 25, 2026 [3]. Definitions and recording rules follow the ESAW summary methodology [2]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 25, 2026 for 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK). Counts refer to unit NR. The years 2014 and 2024 were analysed because 2024 was the latest year available at retrieval and 2014 provided a ten-year-earlier comparison. The 2014 file contains 31 countries including the United Kingdom; the 2024 file contains 30 countries and no rows for the United Kingdom.

The activity dimension covers the 21 NACE Rev. 2 one-digit sections A to U, the aggregate TOTAL and 90 two-digit codes, of which the two-digit codes were used only in an exploratory supplement. The duration dimension contains TOTAL, D_GE4, the seven duration bands, FAT, and the year-specific residual categories NSP (2014) and UNK (2024). The duration bands apply to non-fatal accidents only; fatal accidents have no duration and FAT was used only as background context.

For each country-year and sector, the seven-band sum (sum7) was the sum of D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI, the four-band long-term sum (long4) was the sum of D21-M1, M1-3, M3-6 and D_GE183_PI, and the long-term absence share was:

$$
\text{Share}_{21} = \frac{N_{D21\text{-}M1} + N_{M1\text{-}3} + N_{M3\text{-}6} + N_{D\_GE183\_PI}}{\sum_{b=1}^{7} N_b}
$$

The coverage ratio was cov = sum7 / D_GE4. The unspecified-duration share was residual_n / D_GE4, where residual_n is NSP in 2014 and UNK in 2024. Two within-country-year sector contrasts were defined. The primary rest-of-industry contrast was the section share21 minus the share21 of the remaining 20 one-digit sections pooled within the same country-year, that is, the sum of long4 in the other 20 sections divided by the sum of sum7 in the other 20 sections. The conventional contrast was the section share21 minus the same country-year national share21; it shares the section's own numerator and denominator and is therefore not an independent comparator, so it is reported alongside as a secondary reference only. The sensitivity denominator used the official reported total: share21_total = long4 / TOTAL, where TOTAL contains fatal accidents and other accidents and is not interchangeable with sum7. Shares are proportions of recorded accidents and are not incidence rates or individual risks.

### Sample construction and definitions

A country-year was valid when D_GE4 was present and sum7 was greater than zero. A country-year entered the national main sample when it was valid and its coverage ratio was at least 0.90 (compared at four decimal places). The 0.90 threshold was a prespecified choice recorded in the analysis plan before analysis: where the coverage ratio is below 0.90, more than one tenth of the official D_GE4 total is an unspecified-duration residual. The ESAW methodology [2] documents that this residual category cannot be split into long and short duration bands; the 0.90 threshold itself is an analysis-plan choice rather than a value prescribed by that source. A stricter threshold of 0.95 removes two to three countries and leaves the sector ordering nearly unchanged (Results and Table 6). Coverage thresholds of 0.80, 0.85 and 0.95 were examined as sensitivity analyses.

For the sector cross-section, a country-year-sector row was eligible when the country-year was in the national main sample (country coverage ≥ 0.90), the sector sum7 was greater than zero and the sector coverage ratio was at least 0.90. A sector was reportable when at least 10 countries were eligible. In 2024 all 21 one-digit sections were reportable (n = 11 to 18). In 2014, 20 sections were reportable; section T (households as employers) had n = 8 and was excluded from the main sector reporting and from multiplicity correction, with its estimates reported in a footnote only.

For the sector-level 2014 to 2024 change, a country entered the paired sample for a section only when the country-year was in the national main sample in both years (country TOTAL coverage at least 0.90 in 2014 and in 2024) and the section coverage ratio was at least 0.90 in both years. This unified rule is the same as the cross-sectional rule and excludes five countries with country TOTAL coverage below 0.90 in at least one year (AT, EL, RO, SI and SK). Sections T and U had n = 8 under this rule and were not reportable. The earlier sample rule, shown only as a comparison in Supplementary Table S5, required section coverage of at least 0.90 in both years but did not require country TOTAL coverage of at least 0.90. The 2014 break-in-series flag was present in five countries (BE, EL, FR, NL and NO) in all sector and severity cells, of which BE, FR and NL are in the 2014 national main sample; no flag was present in 2024. The primary change specification, as designated in the dated analysis plan, excluded the 2014 break-flagged countries within the unified sample; because the plan's outcome section also described the common-country comparison before the flag-excluded repeat, the labels are stated explicitly here: the flag-excluded estimate is the main specification and the 15-country estimate including the flagged countries is a sensitivity analysis.

### Analysis plan and outcomes

Outcomes were written in a dated internal analysis plan (December 25, 2026) before the analysis; the plan was not registered in a public registry and is available in the public repository (docs/analysis_plan.md). The primary outcomes were: P1, the 2024 national share21 in the 18-country main sample; P2, the 2014 national share21 in the 18-country main sample; P3, the 2014 to 2024 within-country paired change in share21, with the main specification excluding the three 2014 break-flagged countries (n = 12) and the 15-country estimate including them reported as a sensitivity analysis; P4, the 2024 share21 medians and within-country rest-of-industry contrasts for the 21 NACE sections; and P5, the 2014 sector cross-section for the 20 reportable sections.

Secondary and exploratory outcomes were: S1, the sector-level 2014 to 2024 paired change (exploratory because the main change outcome was national); S2, coverage-threshold sensitivity (0.80, 0.85 and 0.95); S3, the TOTAL denominator sensitivity; S4, unspecified-duration threshold checks (10%, 20% and 25%); S5, exclusion of the 2014 break-flagged countries at the national, sector-change and 2014 rest-of-industry contrast levels (the last in Supplementary Table S9); S6, small-count diagnostics and sensitivity to extreme country values; S7, two-digit NACE codes as an exploratory supplement; S8, partial identification bounds for the unspecified-duration residual at the national, sector-row and sector-contrast levels; S9, conversion of duration bands into estimated days lost per 100 recorded accidents under lower-bound and midpoint assumptions; and S10, comparison with the EU27_2020 official aggregate and with an independent national statistical release.

A contrast was described when its direction was consistent and its bootstrap 95% confidence interval excluded zero; otherwise estimates were reported descriptively. The Wilcoxon signed-rank test with Benjamini–Hochberg (BH) correction within reportable sections was the primary paired test in the main text. Sign-flip permutation tests on the mean and median and the exact sign test were run as secondary checks and are reported in Supplementary Table S4. Significance was assessed against these outcomes and the q values.

### Statistical analysis

Shares and contrasts were summarised across countries by the median, quartiles (Q1 and Q3) and the number of contributing countries (n). Quartiles were computed with the inclusive method of the statistics module (statistics.quantiles, method = "inclusive"). Percentile 95% confidence intervals (CIs) for medians and paired statistics were obtained by a nonparametric bootstrap that resampled countries with replacement (2,000 replicates, seed 20261225). Paired changes (2024 minus 2014 within a country) were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), two-sided. Section-level contrasts were tested with the same test against zero, with BH q values computed across the reportable sections. Rest-of-industry contrasts within a country-year share the same remaining 20 sections and are therefore not independent across sections; the BH q values are an approximate multiplicity control under this dependence and are interpreted as exploratory. Sign-flip permutation tests (20,000 permutations) on the mean and median and the exact sign test were secondary checks reported in Supplementary Table S4. Spearman rank correlations compared contrast medians across specifications and between 2014 and 2024. With 11 to 18 contributing countries, percentile bootstrap intervals and rank tests rest on few clusters and are reported as exploratory summaries. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### Partial identification bounds for unspecified duration

The unspecified-duration residual is known only as a count, not as a distribution across duration bands. For each country-year or country-year-sector row with sum7 + residual_n > 0, the following worst-case bounds were computed:

$$
\text{lower bound} = \frac{\text{long4}}{\text{sum7} + \text{residual\_n}}, \qquad
\text{upper bound} = \frac{\text{long4} + \text{residual\_n}}{\text{sum7} + \text{residual\_n}}
$$

The lower bound assigns all residual cases to the short-term bands and the upper bound assigns all residual cases to the long-term bands; the width equals residual_n / (sum7 + residual_n). The point estimate share21 lies inside the interval for every row. The bounds were summarised for national main-sample rows, for eligible sector rows and for the rest-of-industry contrast: for each eligible section-country pair, the lower bound of the rest-of-industry contrast was the section lower bound minus the upper bound of the pooled remaining sections, and the upper bound was the section upper bound minus the lower bound of the pooled remaining sections. Pooled bounds were computed from summed long4, sum7 and residual counts. Rows with sum7 + residual_n = 0 have no defined share and are reported as undefined. These intervals are partial identification bounds under worst-case allocation, not confidence intervals.

### Estimation of days lost from duration bands

To translate the count composition into a burden scale, each of the seven duration-band counts was multiplied by a days value and summed. Two prespecified schemes were used: a conservative lower-bound scheme with 4, 7, 14, 21, 32, 92 and 183 days for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI, and a midpoint scheme with 5, 10, 17, 26, 61, 137 and 183 days. One month was taken as 30 days for the band labels (D21-M1 about 21 to 30 days, M1-3 about 31 to 90 days, M3-6 about 91 to 180 days). The preset values were fixed in advance: 4, 7, 14, 21, 32, 92 and 183 days for the lower-bound scheme and 5, 10, 17, 26, 61, 137 and 183 days for the midpoint scheme, for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI. The lower-bound scheme is a prespecified mapping rather than the lower endpoint of each band: for M1-3 and M3-6 it takes 32 and 92 days, above the 31-day and 91-day band lower edges. The open-ended band D_GE183_PI was set to its lower threshold of 183 days in both schemes, so both schemes are conservative for that band. ESAW records calendar days of absence; no 5/7 working-day conversion or monetary valuation was applied. Estimates were expressed as estimated days lost per 100 seven-band recorded accidents and as the long-term bands' share of estimated total days, by country and by sector. A sensitivity analysis replaced the preset midpoints with arithmetic midpoints of 25.5, 60.5 and 135.5 days for the three month-based bands. The conversion is a deterministic mapping of interval counts; the two schemes provide a deterministic sensitivity range rather than strict bounds on unobserved individual durations, the midpoint scheme is a prespecified approximation to the arithmetic midpoints of 25.5, 60.5 and 135.5 days (sensitivity reported in Results and Table 3), both schemes are conservative for the open-ended band, and the results describe recorded accident burden rather than incidence or economic cost.

### External benchmark and independent validation

External benchmark A was the Eurostat EU27_2020 aggregate (nace_r2 = TOTAL) in the same hsw_n2_04 table, recomputed from the raw JSON. It is population-weighted and mixes countries with different reporting completeness, so it is an aggregate reference rather than a country-level observation. Its coverage ratio, share21 and partial identification bounds were computed with the same definitions. Member-state sums were compared with the EU27_2020 row across all duration items to check internal consistency.

Independent validation B used a national statistical release, "Accidents at Work: January–June 2024" published by the National Statistics Office (NSO) of Malta in April 2025. Table 2 of the release (pp. 3 to 5) reports non-fatal occupational accident counts by days of absence (≤3 days, 4–6, 7–13, 14–20, ≥21 and total) for calendar year 2023, January to June 2023 and January to June 2024. Because the release includes cases below the ESAW threshold, the comparison denominator was the sum of bands of 4 days or more and the numerator was the ≥21 days band. The three resulting proportions were compared with the ESAW MT 2024 value of share21. This comparison is descriptive, at the level of one country's total; no equivalence test was performed, and sector rows were not compared because the half-year window and small counts make sector-level comparisons unstable.

### Sensitivity and robustness analyses

Nine groups of sensitivity analyses were run on the frozen panel: coverage thresholds of 0.80, 0.85, 0.90 and 0.95; the TOTAL denominator in place of sum7; an additional check capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule); exclusion of the 2014 break-flagged countries (BE, FR, NL within the 2014 main sample, including the 2014 rest-of-industry contrast; BE, FR, NL within the unified change sample); exclusion of the extreme countries LV and BG in 2014 and BG in 2024 (LV was not in the 2024 main sample); leave-one-country-out deletion of each main-sample country in turn; small-count diagnostics (section median D_GE4 below 20 and eligible rows with D_GE4 below 20 or below 10); partial identification bounds integrated into national, sector and contrast results; and the two days conversion schemes plus arithmetic midpoints. The exploratory two-digit NACE analysis for 2024 (65 of 90 codes reportable) is reported in Supplementary Table S7 and is not part of the main conclusions.

### Study size, bias and missing data

All country-years and country-year-sectors meeting the stated rules were included; no a priori sample size or power calculation was performed. Missing values were not imputed. Potential sources of bias include differences between national reporting systems in recording and coding; the unspecified-duration residual (NSP in 2014, UNK in 2024), which is much larger in some countries; break-in-series flags in five countries in 2014; the absence of the United Kingdom in 2024; small sector counts in sections U, T, B, K and L; the choice of coverage threshold and denominator; the band-to-days assumptions; and ecological confounding by employment structure, compensation and sick-leave systems and reporting practice. Extreme country values were examined separately: Latvia in 2014 (0.77%, 12 long-absence accidents among 1,564 recorded accidents with known duration), Bulgaria (78.72% in 2014 and 76.01% in 2024), Czechia (unspecified residual above 50% in both years), Germany, Croatia and Norway in 2014 and Norway in 2024 (sum7 = 0, fully unspecified residual). In the frozen panel, the identity D_GE4 = sum7 + residual_n held within a maximum absolute difference of 2 counts for country TOTAL rows and 3 counts for one sector row (Sweden 2014, section H), which is disclosure-rounding magnitude; the original counts were not altered.

The study is reported in line with the STROBE statement for observational cross-sectional studies [22]; the completed checklist is provided as Supplementary Table S8 in Additional file 1. An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the authors, who take responsibility for the content.

---

## Results

### Sample coverage, reporting completeness and flags

Table 1 and Figure 1 summarise the sample flow and reporting completeness. In 2014, 31 countries had data and 18 entered the national main sample (coverage ratio at least 0.90); 13 were below 0.90. In 2024, 30 countries had data (no United Kingdom) and 18 entered the main sample; 12 were below 0.90. Fifteen countries were in the main sample in both years. The country sets differed between years: DE, HR and RO were in the 2024 main sample but below 0.90 in 2014, whereas HU, LV and the United Kingdom were in the 2014 main sample but not in 2024 (the United Kingdom had no 2024 data). Under thresholds of 0.80, 0.85, 0.90 and 0.95, the numbers of eligible countries were 23, 23, 18 and 15 in 2014 and 23, 20, 18 and 16 in 2024. At the 0.90 threshold the number of reportable sections was 20 in 2014 and 21 in 2024.

The unspecified-duration share was low in the main samples. In 2014 its median was 0.00% (Q3 1.30%; maximum 9.33% in LV), and in 2024 its median was 0.00% (Q3 0.52%; maximum 7.02% in DK); no main-sample country exceeded 10%. Across all country-years, the unspecified share had a median of 6.21% (Q3 17.96%; maximum 100.00% in DE, HR and NO) in 2014 and 0.84% (Q3 19.42%; maximum 100.00% in NO) in 2024. Low coverage was driven by the unspecified residual rather than missing data: the share was 55.20% in CZ in 2014 and 54.46% in CZ in 2024, 51.51% in LV in 2024, and 100.00% in DE, HR and NO in 2014 and in NO in 2024. The residual category had 1,903 non-zero rows (NSP) in 2014 and 1,404 non-zero rows (UNK) in 2024. A break-in-series flag was present in 2014 in 5,165 cells for BE, EL, FR, NL and NO; no flag was present in 2024. In 2014, section T had only n = 8 and was not reportable. Median national D_GE4 counts were 59,872 in 2014 and 57,978 in 2024. In 2024 the median section D_GE4 count was below 20 only in section U (median 4.0; 9 of 11 countries below 20 and 7 below 10).

The EU27_2020 aggregate had a coverage ratio of 0.6793 in 2014 and 0.9599 in 2024, with 2014 member-state sums deviating from the aggregate (Results, external benchmark). Among EU27 member states, in 2014 the TOTAL rows for DE and HR had zero counts in all seven duration bands, with D_GE4 entirely in the residual category; BE, EL, FR and NL carried the break-in-series flag.

### National long-term absence share in 2014 and 2024

Table 2 and Figure 2 show the national long-term absence share and its partial identification bounds. In 2014 (n = 18), the median share21 was 40.36% (IQR 33.11% to 46.85%; bootstrap 95% CI 33.32% to 46.80%; mean 41.20%); the lowest country value was 0.77% in LV and the highest 78.72% in BG. Excluding the three 2014 break-flagged countries (n = 15), the median was 39.97% (IQR 31.92% to 46.80%; CI 30.93% to 46.90%). In 2024 (n = 18), the median share21 was 47.61% (IQR 36.95% to 53.11%; CI 37.89% to 51.98%; mean 45.54%); the lowest value was 23.80% in IE and the highest 76.01% in BG. Under the TOTAL denominator, the median was 40.05% in 2014 and 47.42% in 2024. Country values ranged widely in both years (Supplementary Table S1): for example, in 2024 the values were 23.80% in IE, 27.12% in DE and 27.55% in MT at the lower end and 63.02% in RO and 76.01% in BG at the upper end. Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) gave medians of 40.36% in 2014 and 46.99% in 2024, so the national medians did not depend on these values; the 2014 LV value of 0.77% rests on 12 long-absence accidents among 1,564 recorded accidents with known duration.

The partial identification bounds were narrow at the median. In each year, 12 of the 18 main-sample countries had zero residual, so their bounds equalled the point estimate; across the 18 main-sample countries the median width was 0 (Q1–Q3 0 to 1.30 in 2014 and 0 to 0.52 in 2024), and the maximum width was 9.33 percentage points in LV in 2014 and 7.02 percentage points in DK in 2024. The median of the lower bounds was 40.09% in 2014 and 47.48% in 2024, and the median of the upper bounds was 40.75% and 47.77%, shifts of at most 0.39 and 0.15 percentage points from the point medians (Table 2, Panel B). The pooled share21 was 42.64% in 2014 with bounds of 42.43% to 42.94% (residual total 11,622), and 41.86% in 2024 with bounds of 41.02% to 43.03% (residual total 53,660). For countries outside the main sample the bounds were wide (Supplementary Table S3): for example, CZ had a point estimate of 53.45% and bounds of 23.95% to 79.15% in 2014 and 48.09% with bounds of 21.90% to 76.36% in 2024, SE had 53.99% (25.35% to 78.40%) in 2014, LV in 2024 had 0.72% (0.35% to 51.86%), and DE, HR and NO in 2014 and NO in 2024 had sum7 = 0 (fully unspecified residual) with bounds of 0 to 1.

### Changes between 2014 and 2024

Table 2 (Panel C), Supplementary Table S2 and Figure 3 show the within-country paired change. Under the main specification, which excluded the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change in share21 was +0.50 percentage points (IQR −2.76 to 1.58; bootstrap 95% CI −2.80 to 1.58); 6 countries increased and 6 decreased (Wilcoxon p = 0.4802), with a range from −7.45 points in PL to +6.24 points in ES. In the sensitivity analysis retaining all 15 common countries, the median change was +1.34 points (IQR −2.57 to 2.81; CI −2.43 to 3.33); 9 countries increased and 6 decreased (Wilcoxon p = 0.6496), with a range from −7.45 points in PL to +7.46 points in BE. Under the TOTAL denominator (n = 15), the median change was +1.35 points (IQR −2.06 to 2.66; CI −1.67 to 3.47; 9 increased and 6 decreased; p = 0.5701). Leave-one-country-out deletion gave median changes from +1.28 (excluding BE) to +1.45 (excluding BG) points, with the full-sample value of +1.34. The secondary sign-flip permutation and exact sign tests were non-significant under all three specifications (Supplementary Table S4). In the days-lost conversion for the 15 common countries (sensitivity sample), the median change in the long-term share of estimated days was +1.12 percentage points under the lower-bound scheme and +1.10 points under the midpoint scheme (9 up, 6 down for both), and the median change in estimated days per 100 recorded accidents was +85.60 days (Q1 −137.81, Q3 448.11) and +146.96 days (Q1 −245.29, Q3 554.88), respectively.

### Sector-level composition in 2024 and 2014

Table 4 and Figure 4 show the 2024 sector-level results. All 21 sections were reportable, with n = 16 to 18 for most sections (T n = 12; U n = 11). The highest median share21 values were in B mining and quarrying 59.30% (n = 17; IQR 46.28% to 75.68%), A agriculture, forestry and fishing 54.73% (n = 18), L real estate activities 54.16% (n = 16), R arts, entertainment and recreation 52.91% (n = 17) and F construction 50.51% (n = 18). The lowest median values were in I accommodation and food service activities 38.53% (n = 18), Q human health and social work activities 42.43% (n = 18), U extraterritorial organisations 42.50% (n = 11), G wholesale and retail trade 43.66% (n = 18) and C manufacturing 44.65% (n = 18).

The primary rest-of-industry contrast (section share21 minus the pooled share21 of the other 20 sections in the same country-year) had its largest positive median values in B +11.18 percentage points (95% CI 5.93 to 27.15; 14 positive, 3 negative), T +7.32 (n = 12; CI −5.88 to 17.63; 7 positive, 5 negative), A +6.85 (CI 3.03 to 10.92; 14 positive, 4 negative), L +6.21 (CI 3.12 to 8.07; 15 positive, 1 negative) and F +6.13 (CI 3.96 to 8.20; 18 positive, 0 negative), followed by H +5.21 (CI 2.58 to 6.84; 16/1), R +4.78 (CI 1.92 to 10.57; 14/3), K +4.44 (CI −3.56 to 10.83), J +3.39 (CI 1.13 to 6.19; 14/3), E +2.40, S +1.96 and O +1.19. Negative median contrasts were found in I −7.14 (CI −11.01 to −4.30; 1 positive, 17 negative), G −4.40 (CI −5.34 to −1.81; 2/16), Q −2.93 (CI −6.47 to −1.06; 4/14), C −2.14 (CI −4.35 to 1.88; 6/12), N −1.63 (CI −3.95 to 0.87; 5/12), M −1.10 (CI −2.95 to 3.54; 8/9), D −0.24 (CI −5.00 to 8.06; 8/9), U −0.23 (n = 11; CI −27.57 to 28.01; 5/6) and P −0.20 (9/9). The bootstrap 95% CI excluded zero for positive contrasts in 8 sections (A, B, F, H, J, L, R and S) and for negative contrasts in 3 sections (G, I and Q); the intervals contained zero in the other 10 sections. After BH correction across the 21 sections, the Wilcoxon q was below 0.05 for 8 sections: B (0.0169), F (0.0029), G (0.0078), H (0.0073), I (0.0029), L (0.0073), Q (0.0221) and R (0.0169). For A, J and S the bootstrap interval excluded zero while the BH q did not (A 0.0581; J 0.1950; S 0.2153).

The conventional contrast against the same country-year national share gave a closely similar ordering: the Spearman correlation between the two contrast medians was 0.9961, the median absolute difference was 0.16 percentage points (maximum 1.07), and only section D changed sign (conventional +0.21, rest-of-industry −0.24, both close to zero) (Table 4; Table 6 Panel B). Figure 5 shows the 2024 rest-of-industry contrast with its bootstrap confidence intervals and its comparison with 2014.

In 2014 (Table 5), 20 sections were reportable; T (n = 8) is reported in a footnote only. The highest median share21 values were B 51.80% (n = 15), A 51.73% (n = 17), U 48.81% (n = 12), H 48.02% (n = 17) and R 45.90% (n = 17); the lowest were I 33.86% (n = 18), D 35.53% (n = 17), G 37.35% (n = 18), Q 39.04% (n = 18) and E 40.00% (n = 18). Under the rest-of-industry contrast, the largest positive medians were A +8.21 (n = 17; 15 positive, 2 negative), B +7.96 (n = 15; 14/1), U +7.01 (n = 12; 7/5), F +5.52 (n = 16; 16/0) and R +4.73 (n = 17; 12/5), and the largest negative medians were I −7.06 (n = 18; 1/17), C −3.91 (17; 4/13), G −3.75 (18; 3/15), D −3.10 (17; 6/11) and O −2.95 (14; 5/9). The bootstrap CI excluded zero for positive contrasts in 4 sections (A, B, F and H) and for negative contrasts in 4 sections (C, G, I and N). The Wilcoxon BH q was below 0.05 for 7 sections: A (0.0073), B (0.0073), F (0.0044), G (0.0329), H (0.0329), I (0.0044) and N (0.0481). The conventional contrast ranked the sections in almost the same order (Spearman 0.9850; median absolute difference 0.23 points) and no section changed sign. Section T had a rest-of-industry contrast of +15.87 points (CI 4.56 to 22.29; 7 positive, 1 negative). The Spearman correlation between the 2014 and 2024 rest-of-industry contrast medians was 0.8361 across the 20 common reportable sections, and the correlation between the share21 medians was 0.6180.

Under partial identification bounds, the direction of the rest-of-industry contrast was determined for most section-country pairs: among 336 pairs in 2014, 163 were strictly positive, 135 strictly negative and 38 crossed zero (11.3%); among 352 pairs in 2024, 194 were strictly positive, 141 strictly negative and 17 crossed zero (4.8%). The point estimate lay inside its bounds in every pair, and at the section level the median contrast bound was strictly positive or strictly negative for 17 of 20 reportable sections in 2014 and 18 of 21 in 2024; the three sections whose bound crossed zero were J, M and P in 2014 and M, O and P in 2024.

### Estimated days lost per 100 recorded accidents

Table 3 translates the band counts into estimated days lost in calendar days. In the main samples, the median estimated days lost per 100 seven-band recorded accidents was 2,733.26 (IQR 2,104.71 to 3,054.98) under the lower-bound scheme and 3,839.40 (3,004.14 to 4,411.35) under the midpoint scheme in 2014, and 2,919.52 (2,316.39 to 3,780.90) and 4,292.78 (3,360.37 to 5,268.07) in 2024. Expressed per 100 D_GE4 accidents, the corresponding medians were 2,634.06 to 3,697.96 days in 2014 and 2,919.24 to 4,292.35 days in 2024. Because the long-term bands carry far more days per accident than the short-term bands, the long-term bands accounted for a median of 82.89% (IQR 75.98% to 86.12%) of estimated days under the lower-bound scheme and 84.19% (78.06% to 86.51%) under the midpoint scheme in 2014, and 85.05% (79.94% to 90.51%) and 86.65% (81.98% to 89.71%) in 2024. The pooled estimates were 2,801.48 to 3,852.15 days per 100 accidents and 83.52% to 84.38% of days in the long-term bands in 2014, and 2,908.16 to 3,967.05 days and 84.64% to 85.30% in 2024. Compared with the count-based median share21 (40.36% in 2014 and 47.61% in 2024), the midpoint long-term share of estimated days was 43.84 and 39.03 percentage points higher.

At sector level in 2024, the highest median estimated days per 100 recorded accidents under the midpoint scheme were in B mining and quarrying 5,225.96 (n = 17), T households as employers 5,117.94 (n = 12), D electricity, gas, steam and air conditioning 4,858.76 (n = 17), F construction 4,781.19 (n = 18) and R arts, entertainment and recreation 4,780.61 (n = 17), and the lowest in I accommodation and food service 3,472.12 (n = 18), U extraterritorial organisations 3,825.00 (n = 11), G wholesale and retail trade 3,957.18 (n = 18), Q human health and social work 3,982.76 (n = 18) and C manufacturing 4,092.70 (n = 18). The long-term share of estimated days was highest in B 93.15%, T 90.58%, A 89.74%, J 89.74% and R 89.33%, and lowest in I 81.44%, G 85.03%, Q 85.39%, C 85.63% and M 85.93%. In 2014 the highest midpoint days per 100 accidents were in U 4,654.32 (n = 12), B 4,592.38 (n = 15), A 4,379.34 (n = 17), H 4,379.29 (n = 17) and F 4,203.65 (n = 16), and the lowest in I 3,071.92 (n = 18), G 3,298.26 (n = 18), P 3,446.67 (n = 17), Q 3,461.03 (n = 18) and M 3,527.00 (n = 18).

The two days schemes agreed closely: the median ratio of midpoint to lower-bound days per 100 accidents was 1.419 (range 1.154 to 1.560) in 2014 and 1.427 (1.174 to 1.538) in 2024, the Spearman correlation was 0.9690 and 0.9856 at national level and 0.9008 and 0.9532 across sector medians, and the correlation for the long-term day share was 0.9835 and 0.9959. Using arithmetic midpoints changed days per 100 accidents by a median ratio of 0.9932 in 2014 and 0.9933 in 2024, and changed the median long-term day share by −0.11 percentage points in both years.

### Sensitivity and robustness analyses

Table 6 summarises the sensitivity analyses. Across coverage thresholds of 0.80, 0.85, 0.90 and 0.95, the median national share21 was 44.33%, 44.33%, 40.36% and 40.75% in 2014 and 47.64%, 47.61%, 47.61% and 48.25% in 2024; the number of reportable sections was 20 to 21. The Spearman correlation between the rest-of-industry contrast medians under each threshold and the 0.90 main analysis was 0.9865, 0.9895, 1.0000 and 0.9805 in 2014 and 0.9714, 0.9701, 1.0000 and 0.9403 in 2024. The all-common (sensitivity) median national change was +1.21, +1.38, +1.34 and +1.28 points under the four thresholds, and the unflagged (main specification) median change was −1.66, +0.50, +0.50 and −0.22 points.

Under the TOTAL denominator, the national median was 40.05% in 2014 and 47.42% in 2024, the median change among 15 common countries was +1.35 points (CI −1.67 to 3.47; 9 increased, 6 decreased; p = 0.5701), and the sector conventional contrast ranking correlation with the main analysis was 0.9925 in 2014 and 0.9883 in 2024.

Excluding the extreme countries LV and BG in 2014 (n = 16) and BG in 2024 (n = 17; LV was not in the 2024 main sample) changed the national medians to 40.36% in 2014 and 46.99% in 2024, and left the rest-of-industry contrast ordering correlated at 0.9895 in 2014 and 0.9753 in 2024 with the main analysis. Excluding the 2014 break-flagged countries changed the 2014 national median to 39.97% (n = 15) and the conventional contrast ranking correlation to 0.9575. For the 2014 rest-of-industry contrast, excluding the same three countries left all 20 reportable sections reportable (n = 10 to 15); the median of the 20 section medians changed from +0.94 to +0.85 percentage points with a rank correlation of 0.9820, the bootstrap 95% CI excluded zero for A, B, F, H and R (positive) and C, G, I and N (negative), and the BH q was below 0.05 for seven sections: A (0.0098), B (0.0149), F (0.0098), G (0.0356), I (0.0098), N (0.0209) and R (0.0306). Section H rose from 0.0329 to 0.0549 and section R fell from 0.0542 to 0.0306, the median sign changed only in J (+0.35 to −0.06) and P (−0.11 to +1.33), and the largest absolute median shift was in U (+2.96 points, n = 10) (Supplementary Table S9). Leave-one-country-out deletion gave national medians from 39.97% to 40.75% in 2014 and from 46.99% to 48.24% in 2024. Capping the unspecified-duration share at 10%, 20% or 25% within the main sample (on top of the 0.90 coverage rule) did not change the sample (18 countries each year; 21 sections in 2024; Spearman 1.0000) because the main-sample unspecified share was at most 9.33% in 2014 and 7.02% in 2024.

The sector-level change under the unified rule (Supplementary Table S5) showed no change passing multiplicity correction. The bootstrapped 95% CI excluded zero only for K (+4.77 points; n = 15; CI 0.54 to 11.56; p = 0.2805) and N (+2.89; n = 14; CI 0.42 to 6.37; p = 0.0303), and no section had a BH q below 0.05 (smallest q = 0.5762 for N; all other reportable sections 0.9250). After excluding the 2014 break-flagged countries, N remained the largest positive median change at +3.22 (n = 11; 9 up, 2 down). In the unified change sample, excluding the 2014 flags flipped the median change sign in sections A (+0.26 to −0.87) and H (+0.15 to −0.18). Under the earlier sample rule that did not require country TOTAL coverage, excluding the 2014 flags flipped the median sign in five sections (A, D, E, J and P); these old-rule estimates are shown in Supplementary Table S5. A separate comparison, replacing the earlier sample rule with the unified rule, flipped the median sign in E, J and P (old-rule to unified-rule medians +0.08 to −0.53, +0.39 to −2.87 and +0.33 to −0.48 percentage points); the two comparisons therefore refer to different reference samples.

### External benchmark and independent validation

For the EU27_2020 aggregate, the coverage ratio was 0.6793 in 2014 and 0.9599 in 2024, and share21 was 44.08% and 41.92%, respectively (Table 6 Panel C). The 2014 aggregate had 32.07% of D_GE4 in the unspecified residual, giving a wide partial identification bound of 29.94% to 62.01%; in 2024 the residual share was 4.01% and the bound was 40.24% to 44.25%. The EU27 aggregate minus the main-sample national median was +3.72 percentage points in 2014 and −5.69 in 2024 (direction reversed), while minus the main-sample pooled share it was +1.43 and +0.06 points. In 2024 the sum of the 27 member states matched the EU27_2020 row within ±2 counts for all seven duration bands, UNK, D_GE4, TOTAL and FAT; in 2014 the seven-band sum of EU27_2020 exceeded the member-state sum by 8,136 counts, whereas the NSP residual was 8,140 counts lower, a difference that the JSON file does not explain. Among EU27 member states, in 2014 DE and HR had zero counts in all seven bands and D_GE4 entirely in NSP, and BE, EL, FR and NL carried break-in-series flags.

The independent national release from NSO Malta (Table 2, pp. 3 to 5) reported a proportion of ≥21 days among accidents of 4 days or more of 27.30% for calendar year 2023 (400 of 1,465), 27.59% for January to June 2023 (197 of 714) and 27.87% for January to June 2024 (209 of 750). The ESAW MT 2024 row had D_GE4 = 1,499, sum7 = 1,499, long4 = 413 and share21 = 27.55%. The three NSO proportions differed from the ESAW value by −0.25, +0.04 and +0.31 percentage points. The comparison is limited to one country's total and includes a half-year window for 2024.

### Exploratory two-digit NACE results and sector-level changes

In the exploratory two-digit NACE analysis for 2024, 65 of 90 codes were reportable and the median share21 ranged from 31.11% to 56.05%; the highest codes were A02 forestry 56.05% (n = 15), F42 civil engineering 55.42% (n = 18), L68 real estate 54.16% (n = 12), A01 crop and animal production 53.78% (n = 17) and R93 sports activities 53.62% (n = 14); the lowest were N78 employment activities 38.55% (n = 15), I56 food and beverage service 36.92% (n = 18), Q88 social work without accommodation 36.82% (n = 15), M75 veterinary activities 32.21% (n = 11) and H51 air transport 31.11% (n = 11).

Under the unified sample rule for the sector-level 2014 to 2024 change, five countries were excluded (AT, EL, RO, SI and SK), and 19 sections were reportable (A to S; T and U had n = 8 and are not reportable). The number of common countries was 13 to 15 per reportable section. The largest positive median changes were K +4.77 points (n = 15; 11 increased, 4 decreased; bootstrap 95% CI 0.54 to 11.56; p = 0.2805), D +3.08 (n = 14; 9/5; CI −4.60 to 6.69), N +2.89 (n = 14; 11/3; CI 0.42 to 6.37; p = 0.0303), B +2.35 (n = 13; 9/4), S +2.00 (n = 15; 9/6), F +1.56 (n = 15; 10/5), M +1.55 (n = 15), R +1.49 (n = 15), C and I +1.40 (n = 15 each) and G +1.12 (n = 15); the negative median changes were J −2.87 (n = 15; 7/8; CI −5.12 to 5.22), L −0.85 (n = 14; 6/8), E −0.53 (n = 15; 7/8) and P −0.48 (n = 15; 7/8), with A +0.26 (n = 15), H +0.15 (n = 14), O +0.58 (n = 13) and Q +0.98 (n = 15). Bootstrap 95% intervals excluded zero only for K and N. No section had a BH q below 0.05: the smallest was 0.5762 for N and 0.9250 for all other reportable sections. Sections T and U had n = 8 (not reportable): T +1.75 points and U −5.34 points (1 country equal).

---

## Discussion

### Principal findings

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries in 2014 and 30 in 2024 found that the long-term absence share of recorded non-fatal occupational accidents varied across countries and sectors and that the sector ordering of the rest-of-industry contrast was broadly similar between the two years (Spearman 0.8361). In the 2024 main sample (18 countries), the national median share of recorded accidents with 21 days or more of absence was 47.61%, compared with 40.36% in 2014; partial identification bounds for the unspecified-duration residual shifted these medians by at most 0.39 and 0.15 percentage points. Within the same country-year, mining, transport, agriculture, real estate and construction had long-term absence shares above the pooled share of their remaining 20 sections, whereas accommodation and food service, wholesale and retail trade and health and social work had lower shares. Estimated days lost per 100 recorded accidents were 2,733 to 3,839 days in 2014 and 2,920 to 4,293 days in 2024, and the long-term bands accounted for 85.05% to 86.65% of estimated days in 2024, far above their 47.61% share of recorded accident counts. Under the main specification excluding the three 2014 break-flagged countries, the paired national change was +0.50 percentage points (6 up, 6 down) and was not statistically supported (p = 0.4802); the sensitivity estimate retaining all 15 common countries was +1.34 points (p = 0.6496). Under the unified sample rule no sector-level 2014 to 2024 change passed multiplicity correction.

### Comparison with the literature

The sector gradient is the central descriptive finding. The rest-of-industry contrast compares a section with the pooled composition of all other sections in its own country, so it is not mechanically tied to the section's own share; the conventional contrast against the national share includes the section itself and is therefore reported only as a secondary reference. The ranking under the two definitions was closely similar (Spearman 0.9961 in 2024 and 0.9850 in 2014); only section D changed sign, with a contrast close to zero under both definitions. A higher long-absence share in mining, quarrying, construction, agriculture and transport is consistent with the contribution of severe injury types and physical hazards in these sectors and with the longer duration of sick leave after certain injury mechanisms reported in single-country studies [5, 6]. Sectors with higher long-term absence shares are also settings in which severe injury types have been documented, for example among older workers in transport and industry in Finland [9] and in time-loss claims among Canadian firefighters [21]. The lower shares in accommodation and food service, wholesale and retail trade, manufacturing and health and social work indicate that a larger fraction of recorded non-fatal accidents in these sectors involved shorter absences. The design does not isolate the mechanism. Sector differences may reflect the mix of accident types and body parts, age and employment structure, compensation rules, and differences in the recording of short versus long absences. The study therefore reports the contrast as a descriptive composition difference and makes no causal claim and no ranking for prevention priority.

The findings extend the small literature on days lost after occupational injury. National studies have examined average sick leave duration by accident mechanism and broad sector [6], determinants of long absences in a single county [5], occupational versus non-occupational injury duration in a clinical sample [4], and absence duration in a single health and social care sector [7]. Studies published in Injury Epidemiology illustrate the range of occupational injury surveillance: emergency-department surveillance in the United States [10], nationwide register comparisons in Sweden [11], compensation claim series among firefighters in Canada [21], and register-based burn cases with return to work in Finland [9]. These studies address rates, trends, claim counts or return to work, whereas the present analysis addresses the composition of recorded days lost across sectors and countries. The present analysis adds a harmonised cross-country sector comparison with an independent within-country contrast and shows that the sector ordering was similar in 2014 and 2024 (Spearman 0.8361 for the rest-of-industry contrast medians across the 20 common reportable sections). The broad sector gradient wording therefore refers to the rest-of-industry contrast ranking (Spearman 0.8361), not to the share21 median ranking (Spearman 0.6180). The official Eurostat table [3] publishes the underlying counts by activity and duration band and the ESAW methodology [2] documents the recording rules. No official derived product was identified that reports the long-absence share across countries and sections or a rest-of-industry contrast; the Statistics Explained pages could not be reopened during this revision (announced service interruption from 2026-12-23 to 2027-01-04), which is recorded as a verification gap. The cross-country accident literature [16-18] and the ESAW coding-quality literature [12-15] supply rates and measurement caveats rather than a sector-by-duration benchmark.

### Measurement and reporting implications

Reporting completeness proved to be part of the measurement result. The unspecified-duration residual was small in the main samples (maximum 9.33% in LV 2014 and 7.02% in DK 2024) but dominated some country-years (100% in DE 2014 and NO 2024; 55.20% in CZ 2014 and 54.46% in CZ 2024; 51.51% in LV 2024). If long4 were divided by D_GE4 without separating the residual, the long-absence share of CZ in 2014 would be 23.95% rather than 53.45% on the seven-band sum, because more than half of its D_GE4 was unspecified. If all of an all-unspecified country-year were treated as zero, DE, HR and NO in 2014 and NO in 2024 would enter as zero shares. The coverage-based restriction and the explicit residual reporting avoid both errors. The partial identification bounds make the size of this uncertainty explicit: for main-sample countries the bounds shifted the national median by less than half a percentage point, and among section-country pairs the contrast direction was determined in 89% (2014) and 95% (2024) of pairs. For low-coverage countries the bounds spanned tens of percentage points (for example CZ 23.95% to 79.15% in 2014), which supports restricting the main analysis to a coverage threshold and treating other countries descriptively.

The burden conversion shows that count composition and days-lost composition answer different questions. The long-term bands represented 82.89% to 86.65% of estimated days while representing 40.36% to 47.61% of recorded accident counts, because each long-term accident contributes many more days than each short-term accident. The pooled share, the country median and the days-weighted share therefore describe different quantities: the pooled share21 was 42.64% in 2014 and 41.86% in 2024, decreasing over time, whereas the country median increased from 40.36% to 47.61%, and the days-weighted long-term share was higher still. The EU27_2020 aggregate (44.08% in 2014 and 41.92% in 2024) is population-weighted and had a coverage ratio of only 0.6793 in 2014; the aggregate minus the main-sample median reversed sign between years (+3.72 and −5.69 points), while the aggregate minus the pooled main-sample share stayed close (+1.43 and +0.06 points). A pooled aggregate and a country median therefore answer different questions, and the country-level paired comparison is the relevant summary for change. The independent Maltese release reproduced the ESAW-based share21 for Malta within 0.31 percentage points, which is reassuring at the total level but does not validate sector rows or other countries.

The temporal comparison does not support a trend claim. Under the main specification excluding BE, FR and NL, which carried 2014 break-in-series flags and are three of the 15 common countries, the median change was +0.50 percentage points with 6 increases and 6 decreases and a bootstrap CI from −2.80 to 1.58; all tests were non-significant. The sensitivity estimate retaining all 15 common countries was +1.34 points (CI −2.43 to 3.33; 9 increases, 6 decreases). The range of median changes across thresholds (−1.66 to +0.50 points after excluding flagged countries) confirms the instability of the time signal. The sector-level change was estimated under the same eligibility rule as the cross-section: five countries (AT, EL, RO, SI and SK) that entered the earlier sector-change estimates without a country TOTAL coverage requirement were excluded. Relative to the earlier sample rule, this change of sample rule flipped the median sign in three sections (E, J and P; old-rule to unified-rule medians +0.08 to −0.53, +0.39 to −2.87 and +0.33 to −0.48 percentage points); this old-rule-to-unified-rule comparison is separate from the flag-exclusion comparison within the unified sample, in which the median sign flipped only in A and H. Under the unified rule, bootstrap intervals excluded zero only for K and N, and no section had a BH q below 0.05 (smallest q = 0.5762 for N). The United Kingdom is absent from 2024, the country set and reporting practices changed, and the analysis compares two cross-sections rather than an annual series (hsw_n2_04 also contains annual data for other years; a full multi-year panel was outside the scope of this analysis).

### Implications for injury surveillance and prevention

For occupational injury surveillance and prevention, days-lost composition adds information that accident counts and rates do not provide: it describes the proportion of recorded non-fatal accidents that involve long absence and can be tracked together with counts under a stated denominator and coverage rule. Sectors whose long-absence share is consistently above the pooled share of the other sections may provide context for further inspection of severe accident profiles, while lower-share sectors are not thereby safe, because the measure concerns only recorded non-fatal accidents with known duration. Because the recorded population depends on the surveillance source and on workforce composition [10, 11], and because claim series can shift across outcome categories [21], days-lost composition should be read together with coverage, residual and break-flag indicators rather than as a stand-alone trend measure. Reporting completeness indicators (coverage ratio, unspecified residual and break-in-series flags) should accompany any use of days-lost composition, because they change country levels and can create or erase apparent change. The same reporting elements are relevant to occupational injury statistics in other systems, including systems outside Europe: definitions and reporting rules differ from ESAW, so numeric values do not transfer directly, but the practice of stating the denominator, separating non-reporting from true zeros, benchmarking within the same country-year, quantifying the residual with bounds, converting counts into days lost and testing flag sensitivity is transferable.

### Limitations

This study has limitations. It is an ecological analysis of published aggregate statistics and cannot estimate individual risk, exposure or causal effects. Shares describe the composition of recorded accidents, not incidence or risk, because the data contain no employment denominator and fatal and non-fatal cases follow different recording criteria. The duration bands apply only to non-fatal accidents, and the unspecified residual is year-specific (NSP in 2014 and UNK in 2024) and much larger in some countries. The partial identification bounds assume only that residual cases fall either in the short-term or in the long-term bands and therefore give worst-case ranges; they do not use a distributional assumption and are wide for countries outside the main sample. The days-lost conversion is a deterministic band-to-days mapping based on assumed band midpoints and an open-ended band truncated at 183 days; it gives a conservative burden estimate and calendar days rather than working days or monetary costs, and individual durations were not observed. The 2014 data carry break-in-series flags in five countries, the United Kingdom is absent in 2024, and the paired change sample includes 15 common countries (12 in the main specification after excluding flagged countries), with 13 to 15 countries per section under the unified rule. The coverage threshold of 0.90 excludes 12 to 13 countries per year, most of them because of the unspecified residual; sector estimates rested on 11 to 18 countries; with 11 to 18 country clusters, percentile bootstrap intervals and rank tests are imprecise and their p values are exploratory; section U had a median D_GE4 of 4.0. The two-digit NACE analysis is exploratory and not part of the main conclusions. The external validation is limited to one country's total and a half-year window; the 2014 EU27 aggregate could not be fully reconciled with member-state sums because the difference of 8,136 counts across seven bands and −8,140 counts in NSP is not documented in the data file. The analysis plan was dated but not publicly registered; the plan is available in the public repository (docs/analysis_plan.md).

## Conclusions

Across 31 European countries in 2014 and 30 in 2024, the share of recorded non-fatal occupational accidents with 21 days or more of absence varied across countries and sectors. In 2024 the national median was 47.61%, with mining (59.30%), agriculture (54.73%) and real estate (54.16%) among the highest and accommodation and food service (38.53%), health and social work (42.43%) and extraterritorial organisations (42.50%) among the lowest. Worst-case bounds for the unspecified-duration residual shifted the national medians by less than half a percentage point and left the direction of the sector contrast determined in most section-country pairs. Estimated days lost per 100 recorded accidents were 2,920 to 4,293 days in 2024, and long-term bands accounted for 85.05% to 86.65% of estimated days, far above their share of accident counts. Within the same country-year, the bootstrap 95% confidence interval of the rest-of-industry contrast excluded zero for positive contrasts in 8 sectors and for negative contrasts in 3; the ordering was closely reproduced by the conventional national-share contrast and was similar in 2014 and 2024. Between 2014 and 2024 there was no statistically supported national change under the main specification excluding the 2014 break-flagged countries, and under a unified sample rule no sector change passed multiplicity adjustment. Reports of days-lost composition should state the denominator, coverage rule, unspecified-duration residual and break-flag treatment.

---

## Declarations

### Ethics approval and consent to participate

Not applicable. The study used published aggregate statistics and no individual-level data.

### Consent for publication

Not applicable.

### Availability of data and materials

Eurostat ESAW table hsw_n2_04 (DOI 10.2908/HSW_N2_04) is publicly available from Eurostat (https://ec.europa.eu/eurostat/databrowser/). The NSO Malta release "Accidents at Work: January–June 2024" is publicly available (https://ohsa.mt/sites/default/files/2025-04/NSO-Accidents-at-Work-Jan-Jun2024.pdf). Derived data, analysis scripts, result files, supplementary tables and the dated analysis plan (docs/analysis_plan.md) are available in the public repository https://github.com/wangchengxuanjunhui/eurostat-esaw-absence-duration-industry (manuscript, docs, supplementary and results folders); the repository contains aggregate statistics only and no individual-level data. The completed STROBE checklist and the supplementary tables are provided as Additional file 1.

### Competing interests

The authors declare that they have no competing interests.

### Funding

This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

### Authors' contributions

Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review and editing. Weihua Yang: Supervision, Writing – review and editing. Both authors read and approved the final manuscript.

### Acknowledgements

None.

### Authors' information

Not applicable.

### Abbreviations

BH: Benjamini–Hochberg; CI: confidence interval; D_GE4: Eurostat total of non-fatal accidents with more than three days of absence; ESAW: European Statistics on Accidents at Work; EU27_2020: aggregate of 27 European Union member states used in Eurostat table hsw_n2_04; NACE: statistical classification of economic activities in the European Community; NSP/UNK: unspecified-duration residual category in 2014/2024; share21: long-term absence share; STROBE: Strengthening the Reporting of Observational Studies in Epidemiology; sum7: sum of the seven duration bands.

### Use of AI-assisted technologies

An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the authors, who take responsibility for the content.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health. 2023;50(2):73–82. doi:10.5271/sjweh.4132.
2. European Commission, Eurostat. European Statistics on Accidents at Work (ESAW): summary methodology. Luxembourg: Publications Office of the European Union; 2013. doi:10.2785/40882.
3. Eurostat. Accidents at work by days lost and NACE Rev. 2 activity (hsw_n2_04). Dataset. 2022. doi:10.2908/HSW_N2_04. Updated 25 September 2026; accessed 25 December 2026.
4. Marić NP, Koprena J, Bulat P. Occupational injuries entail longer sick leave than non-occupational ones: evidence from a developing country and possible implications. Arch Ind Hyg Toxicol. 2026;77(3):213–9. doi:10.2478/aiht-2026-77-4165.
5. Emegwa LO. Determinants of sick leave duration following occupational injuries among workers in the county of Gävleborg, Sweden. Occup Med Health Aff. 2014;2(4):1000176. doi:10.4172/2329-6879.1000176.
6. Herrera-Pérez V, Suárez-Cebador M, Salguero-Caparrós F, Pardo-Ferreira MC. Analysis of the average duration of sick leave due to electrical contact in the primary, secondary and tertiary sectors in Spain (2013–2019). Heliyon. 2023;9(4):e14750. doi:10.1016/j.heliyon.2023.e14750.
7. de las Heras JM, Fontaneda I, Sierra-Medina MJ, Camino MA. Commuting accidents and sickness absence among health and social care workers in Spain: the role of age and accident characteristics. Healthcare (Basel). 2026;14(21):3709. doi:10.3390/healthcare14213709.
8. Rochford HI, Lê AB. Impact of earned sick leave policy on worker wellbeing across industries. Saf Health Work. 2025;16(2):164–71. doi:10.1016/j.shaw.2025.01.007.
9. Purola L, Kavola H, Vuola J. Occupational burn injuries in Finland 2011–2015. Inj Epidemiol. 2022;9(1):28. doi:10.1186/s40621-022-00387-5.
10. Lundstrom EW, Hendricks SA, Marsh SM, Groth CP, Smith GS, Bhandari R. Temporal trends in occupational injuries treated in US emergency departments, 2012–2019. Inj Epidemiol. 2023;10(1):13. doi:10.1186/s40621-023-00423-y.
11. Thern E, Nevriana A, Davis L, Wegman DH, Wadensjö E, Kjellberg K, et al. Trends in reported occupational injuries due to accidents among native-born Swedes and immigrant workers in Sweden 2003–2020. Inj Epidemiol. 2025;12(1):29. doi:10.1186/s40621-025-00581-1.
12. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martin-Bustamante M. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Saf Sci. 2015;79:72–9. doi:10.1016/j.ssci.2015.05.005.
13. Merisalu E, Leppälä J, Jakob M, Rautiainen RH. Variation in Eurostat and national statistics of accidents in agriculture. Agron Res. 2019;17(5):1969–83. doi:10.15159/ar.19.190.
14. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, et al. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med. 2021;79(1):3–9. doi:10.1136/oemed-2021-107856.
15. Jacinto C, Guedes Soares C. The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry. J Safety Res. 2008;39(6):631–44. doi:10.1016/j.jsr.2008.10.009.
16. Coelho DA. European countries social and working conditions association with fatal and non-fatal occupational accidents. In: Advances in Safety Management and Human Factors. Cham: Springer; 2017. p. 86–98. doi:10.1007/978-3-319-60525-8_10.
17. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A. Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Appl Econ. 2023;56(24):2931–46. doi:10.1080/00036846.2023.2203458.
18. Isik V. Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024. Saf Health Work. 2026;17(4):521–9. doi:10.1016/j.shaw.2026.08.006.
19. Salminen S, Saari J, Saarela KL, Räsänen T. Fatal and non-fatal occupational accidents: identical versus differential causation. Saf Sci. 1992;15(2):109–18. doi:10.1016/0925-7535(92)90011-N.
20. Bellamy LJ. Exploring the relationship between major hazard, fatal and non-fatal accidents through outcomes and causes. Saf Sci. 2015;71:93–103. doi:10.1016/j.ssci.2014.02.009.
21. Al-Hajj S, Thomas L, Garis L, El-Asmar K, El-Hajj F, Pike I. Occupational injury among firefighters in Canada: a trends analysis of fatality and time-loss injury claims (2007–2021). Inj Epidemiol. 2025;12(1):85. doi:10.1186/s40621-025-00639-0.
22. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–7. doi:10.1016/S0140-6736(07)61602-X.

---

## Tables

### Table 1. Sample coverage, eligibility, break flags and reporting completeness (Eurostat ESAW hsw_n2_04; 2014 and 2024)

Panel A. Countries by eligibility status under coverage thresholds (coverage ratio = seven-band sum / D_GE4)

| Item | 2014 | 2024 |
|---|---|---|
| Countries with data | 31 | 30 |
| Main sample (coverage ≥ 0.90) | 18 | 18 |
| Below 0.90 | 13 | 12 |
| Eligible at 0.80 | 23 | 23 |
| Eligible at 0.85 | 23 | 20 |
| Eligible at 0.95 | 15 | 16 |
| Reportable NACE one-digit sections (n ≥ 10) | 20 | 21 |
| 2014 break-in-series flag (b) cells | 5,165 cells in BE, EL, FR, NL and NO | 0 |

Panel B. Country sets

| Group | Countries |
|---|---|
| 2014 main sample (n = 18) | BE, BG, CH, DK, EE, ES, FI, FR, HU, IE, IT, LU, LV, MT, NL, PL, PT, UK |
| 2014 below 0.90 (n = 13) | AT, CY, CZ, DE, EL, HR, IS, LT, NO, RO, SE, SI, SK |
| 2024 main sample (n = 18) | BE, BG, CH, DE, DK, EE, ES, FI, FR, HR, IE, IT, LU, MT, NL, PL, PT, RO |
| 2024 below 0.90 (n = 12) | AT, CY, CZ, EL, HU, IS, LT, LV, NO, SE, SI, SK |
| Common main sample in both years (n = 15) | BE, BG, CH, DK, EE, ES, FI, FR, IE, IT, LU, MT, NL, PL, PT |
| 2014 break-flagged countries in the 2014 main sample | BE, FR, NL |

Panel C. Unspecified duration share (2014 NSP, 2024 UNK), share of D_GE4

| Group | n | Median | Q1 | Q3 | Maximum | Country of maximum | >10% |
|---|---|---|---|---|---|---|---|
| 2014 main sample | 18 | 0.00% | 0.00% | 1.30% | 9.33% | LV | 0 |
| 2014 all country-years | 31 | 6.21% | 0.00% | 17.96% | 100.00% | DE | — |
| 2024 main sample | 18 | 0.00% | 0.00% | 0.52% | 7.02% | DK | 0 |
| 2024 all country-years | 30 | 0.84% | 0.00% | 19.42% | 100.00% | NO | — |

Note. Coverage ratio = sum of the seven duration bands (D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6, D_GE183_PI) divided by D_GE4. Unspecified duration = residual category (2014 NSP, 2024 UNK) divided by D_GE4. In total, 1,903 (2014) and 1,404 (2024) country-year-sector-severity rows had a non-zero residual; median D_GE4 counts were 59,872 (2014) and 57,978 (2024) in the main samples. The 2014 main sample includes the United Kingdom, which has no 2024 data. Section T (households as employers) had n = 8 in 2014 and is excluded from the 2014 main sector reporting and multiplicity family.

### Table 2. National long-term absence share, partial identification bounds and within-country change, 2014 and 2024

Panel A. National long-term absence share (share21, %) in the main samples

| Group | n | Median | Q1 | Q3 | Mean | Bootstrap 95% CI | Min (country) | Max (country) |
|---|---|---|---|---|---|---|---|---|
| 2014 main sample | 18 | 40.36 | 33.11 | 46.85 | 41.20 | 33.32–46.80 | 0.77 (LV) | 78.72 (BG) |
| 2014 excluding 2014 break-flagged (BE, FR, NL) | 15 | 39.97 | 31.92 | 46.80 | 40.78 | 30.93–46.90 | 0.77 (LV) | 78.72 (BG) |
| 2014 TOTAL denominator (sensitivity) | 18 | 40.05 | 31.93 | 46.79 | 40.51 | 32.25–46.73 | — | — |
| 2024 main sample | 18 | 47.61 | 36.95 | 53.11 | 45.54 | 37.89–51.98 | 23.80 (IE) | 76.01 (BG) |
| 2024 TOTAL denominator (sensitivity) | 18 | 47.42 | 35.03 | 52.86 | 44.89 | 36.60–51.85 | — | — |

Panel B. Partial identification bounds for the unspecified-duration residual (main samples)

| Year | n | Countries with width > 0 | Width median (Q1–Q3), pp | Maximum width (country), pp | Point median, % | Lower-bound median, % | Upper-bound median, % | Pooled point, % | Pooled bounds, % | Residual total, n |
|---|---|---|---|---|---|---|---|---|---|---|
| 2014 | 18 | 6 | 0 (0–1.30) | 9.33 (LV) | 40.36 | 40.09 | 40.75 | 42.64 | 42.43–42.94 | 11,622 |
| 2024 | 18 | 6 | 0 (0–0.52) | 7.02 (DK) | 47.61 | 47.48 | 47.77 | 41.86 | 41.02–43.03 | 53,660 |

Panel C. Within-country change in long-term absence share (share21), 2014 to 2024 (percentage points)

| Group | n | Median | Q1 | Q3 | Bootstrap 95% CI | Up/Down/Equal | Wilcoxon p | Min (country) | Max (country) |
|---|---|---|---|---|---|---|---|---|---|
| Excluding 2014 break-flagged (BE, FR, NL) — main specification | 12 | +0.50 | −2.76 | 1.58 | −2.80 to 1.58 | 6/6/0 | 0.4802 | −7.45 (PL) | +6.24 (ES) |
| All common countries — sensitivity | 15 | +1.34 | −2.57 | 2.81 | −2.43 to 3.33 | 9/6/0 | 0.6496 | −7.45 (PL) | +7.46 (BE) |
| TOTAL denominator (sensitivity) | 15 | +1.35 | −2.06 | 2.66 | −1.67 to 3.47 | 9/6/0 | 0.5701 | −7.44 (PL) | +7.46 (BE) |

Note. share21 = sum of four long bands (D21-M1, M1-3, M3-6, D_GE183_PI) divided by the sum of the seven recorded duration bands (sum7). Bootstrap 95% CI from 2,000 country resamples (seed 20261225). TOTAL denominator = long4 divided by the official reported total; it includes fatal accidents and is not interchangeable with sum7. Quartiles were computed with the inclusive method (statistics.quantiles, method = "inclusive"). Panel B: lower bound = long4 / (sum7 + residual_n); upper bound = (long4 + residual_n) / (sum7 + residual_n); pooled bounds computed from summed counts; bounds are worst-case partial identification bounds, not confidence intervals. Panel C: change = 2024 share21 minus 2014 share21 in the same country; two-sided Wilcoxon signed-rank test with normal approximation and tie correction is the primary paired test; sign-flip permutation and exact sign test results are in Supplementary Table S4. In Panel C the main specification excludes the three 2014 break-flagged countries (n = 12), as designated in the dated analysis plan; the 15-country estimate including them is a sensitivity analysis.

### Table 3. Estimated days lost per 100 recorded non-fatal accidents from the seven duration bands, 2014 and 2024

Panel A. National estimates in the main samples

| Year | n | Scheme | Days lost per 100 seven-band accidents, median (IQR) | Long-term share of estimated days, median (IQR), % | Days lost per 100 D_GE4 accidents, median (IQR) | Pooled days per 100 seven-band accidents | Pooled long-term share of estimated days, % |
|---|---|---|---|---|---|---|---|
| 2014 | 18 | Lower bound | 2,733.26 (2,104.71–3,054.98) | 82.89 (75.98–86.12) | 2,634.06 (2,007.14–3,054.98) | 2,801.48 | 83.52 |
| 2014 | 18 | Midpoint | 3,839.40 (3,004.14–4,411.35) | 84.19 (78.06–86.51) | 3,697.96 (2,899.35–4,411.89) | 3,852.15 | 84.38 |
| 2024 | 18 | Lower bound | 2,919.52 (2,316.39–3,780.90) | 85.05 (79.94–90.51) | 2,919.24 (2,195.44–3,780.89) | 2,908.16 | 84.64 |
| 2024 | 18 | Midpoint | 4,292.78 (3,360.37–5,268.07) | 86.65 (81.98–89.71) | 4,292.35 (3,185.83–5,268.07) | 3,967.05 | 85.30 |

Panel B. Sector-level midpoint estimates, 2024 (five highest and five lowest; n = contributing countries)

| Rank | Highest days per 100 accidents (n) | Lowest days per 100 accidents (n) | Highest long-term share of days, % (n) | Lowest long-term share of days, % (n) |
|---|---|---|---|---|
| 1 | B 5,225.96 (17) | I 3,472.12 (18) | B 93.15 (17) | I 81.44 (18) |
| 2 | T 5,117.94 (12) | U 3,825.00 (11) | T 90.58 (12) | G 85.03 (18) |
| 3 | D 4,858.76 (17) | G 3,957.18 (18) | A 89.74 (18) | Q 85.39 (18) |
| 4 | F 4,781.19 (18) | Q 3,982.76 (18) | J 89.74 (17) | C 85.63 (18) |
| 5 | R 4,780.61 (17) | C 4,092.70 (18) | R 89.33 (17) | M 85.93 (17) |

Panel C. Agreement between schemes and paired change among the 15 common countries

| Item | 2014 | 2024 |
|---|---|---|
| Median ratio, midpoint/lower-bound days per 100 accidents (min–max) | 1.419 (1.154–1.560) | 1.427 (1.174–1.538) |
| Spearman correlation between schemes, days per 100 accidents, national | 0.9690 | 0.9856 |
| Spearman correlation between schemes, long-term day share, national | 0.9835 | 0.9959 |
| Spearman correlation between schemes, sector median days per 100 accidents | 0.9008 | 0.9532 |
| Median change in days per 100 accidents, 15 common countries, days | +85.60 (Q1 −137.81, Q3 448.11) lower; +146.96 (−245.29, 554.88) midpoint | — |
| Median change in long-term day share, 15 common countries, pp | +1.12 lower; +1.10 midpoint (9 up, 6 down for both) | — |
| Arithmetic midpoint sensitivity: ratio to preset midpoint; median change in long-term day share | 0.9932; −0.11 pp | 0.9933; −0.11 pp |

Note. Seven bands were multiplied by days values: lower bound 4, 7, 14, 21, 32, 92, 183 days; midpoint 5, 10, 17, 26, 61, 137, 183 days for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI. One month was taken as 30 days; the open-ended band was set to 183 days in both schemes. Calendar days were used without a 5/7 working-day conversion. Estimates are deterministic mappings of band counts, not observed individual durations; the two schemes define a sensitivity range rather than strict bounds on the true total, the midpoint scheme is a prespecified approximation to the arithmetic midpoints of 25.5, 60.5 and 135.5 days, and both schemes are conservative for the open-ended band. The lower-bound scheme is a prespecified mapping, not the lower endpoint of each band: M1-3 and M3-6 take 32 and 92 days rather than the 31-day and 91-day band lower edges. IQR, interquartile range; other abbreviations as in the text. The 2014 sector-level ranking is given in the text; full sector-level values for both years are in Table 4, Table 5 and Supplementary Table S6.

### Table 4. 2024 sector-level long-term absence share, rest-of-industry contrast, conventional contrast and estimated days lost (21 NACE one-digit sections)

| NACE section | n | share21 median (IQR), % | Rest-of-industry contrast median (95% CI), pp | Conventional contrast median (95% CI), pp | Positive/Negative (rest) | BH q (Wilcoxon, rest) | Estimated days lost per 100 accidents, median (midpoint) |
|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 18 | 54.73 (41.73–60.14) | +6.85 (3.03–10.92) | +6.59 (2.80–10.88) | 14/4 | 0.0581 | 4,755.08 |
| B Mining and quarrying | 17 | 59.30 (46.28–75.68) | +11.18 (5.93–27.15) | +11.10 (5.88–26.91) | 14/3 | 0.0169 | 5,225.96 |
| C Manufacturing | 18 | 44.65 (32.90–52.04) | −2.14 (−4.35 to 1.88) | −1.82 (−3.58 to 1.37) | 6/12 | 0.4646 | 4,092.70 |
| D Electricity, gas, steam and air conditioning | 17 | 47.00 (33.33–57.70) | −0.24 (−5.00 to 8.06) | +0.21 (−4.90 to 8.00) | 8/9 | 0.7648 | 4,858.76 |
| E Water supply, sewerage, waste management | 18 | 50.16 (30.84–53.87) | +2.40 (−2.72 to 3.15) | +2.27 (−2.72 to 3.06) | 12/6 | 0.8298 | 4,151.00 |
| F Construction | 18 | 50.51 (38.17–60.65) | +6.13 (3.96–8.20) | +5.06 (3.13–7.13) | 18/0 | 0.0029 | 4,781.19 |
| G Wholesale and retail trade | 18 | 43.66 (36.22–48.68) | −4.40 (−5.34 to −1.81) | −3.92 (−4.82 to −1.60) | 2/16 | 0.0078 | 3,957.18 |
| H Transportation and storage | 17 | 48.23 (45.19–57.39) | +5.21 (2.58–6.84) | +4.80 (2.32–6.13) | 16/1 | 0.0073 | 4,490.93 |
| I Accommodation and food service | 18 | 38.53 (32.80–43.26) | −7.14 (−11.01 to −4.30) | −6.81 (−10.58 to −4.19) | 1/17 | 0.0029 | 3,472.12 |
| J Information and communication | 17 | 50.00 (41.97–64.00) | +3.39 (1.13–6.19) | +3.21 (1.07–6.07) | 14/3 | 0.1950 | 4,340.00 |
| K Financial and insurance activities | 17 | 47.37 (38.40–58.30) | +4.44 (−3.56 to 10.83) | +4.38 (−3.57 to 10.81) | 10/7 | 0.4646 | 4,518.80 |
| L Real estate activities | 16 | 54.16 (44.32–56.58) | +6.21 (3.12–8.07) | +6.16 (3.03–7.92) | 15/1 | 0.0073 | 4,756.14 |
| M Professional, scientific and technical | 17 | 46.95 (40.87–51.04) | −1.10 (−2.95 to 3.54) | −1.15 (−2.97 to 3.48) | 8/9 | 0.9906 | 4,136.07 |
| N Administrative and support services | 17 | 45.52 (35.74–51.48) | −1.63 (−3.95 to 0.87) | −1.47 (−3.74 to 0.77) | 5/12 | 0.2169 | 4,273.08 |
| O Public administration and defence | 16 | 47.66 (36.32–56.12) | +1.19 (−3.00 to 5.67) | +1.37 (−2.89 to 5.22) | 8/8 | 0.6157 | 4,308.83 |
| P Education | 18 | 49.08 (35.24–53.12) | −0.20 (−3.01 to 2.68) | −0.21 (−2.99 to 2.55) | 9/9 | 0.9906 | 4,379.53 |
| Q Human health and social work | 18 | 42.43 (31.48–51.31) | −2.93 (−6.47 to −1.06) | −2.58 (−5.60 to −0.75) | 4/14 | 0.0221 | 3,982.76 |
| R Arts, entertainment and recreation | 17 | 52.91 (48.71–61.00) | +4.78 (1.92–10.57) | +4.67 (1.83–10.31) | 14/3 | 0.0169 | 4,780.61 |
| S Other service activities | 17 | 49.77 (39.30–54.93) | +1.96 (0.35–6.90) | +1.94 (0.29–6.67) | 13/4 | 0.2153 | 4,369.59 |
| T Households as employers | 12 | 48.11 (38.78–57.01) | +7.32 (−5.88 to 17.63) | +7.27 (−5.93 to 17.60) | 7/5 | 0.4395 | 5,117.94 |
| U Extraterritorial organisations | 11 | 42.50 (0.00–80.36) | −0.23 (−27.57 to 28.01) | −0.23 (−27.55 to 28.01) | 5/6 | 1.0000 | 3,825.00 |

Note. n = number of countries with coverage ≥ 0.90 at both the country TOTAL and the section level (minimum n = 10). share21 = long bands / seven-band sum. Rest-of-industry contrast = section share21 minus the pooled share21 of the other 20 sections in the same country-year; conventional contrast = section share21 minus the same country-year national share21 (secondary comparator, not independent). Bootstrap 95% CI (2,000 country resamples, seed 20261225). BH q: Benjamini–Hochberg correction across the 21 reportable sections for the rest-of-industry contrast; q values from the Wilcoxon test. Estimated days lost per 100 accidents: median across eligible country-year rows under the midpoint scheme (5, 10, 17, 26, 61, 137, 183 days; open-ended band at 183 days). Under partial identification bounds, the median contrast bound was strictly positive or strictly negative in 18 of 21 sections (crossing zero: M, O and P). Sign-flip permutation and exact sign test results are in Supplementary Table S4.

### Table 5. 2014 sector-level long-term absence share, rest-of-industry contrast, conventional contrast and estimated days lost (20 reportable NACE one-digit sections)

| NACE section | n | share21 median (IQR), % | Rest-of-industry contrast median (95% CI), pp | Conventional contrast median (95% CI), pp | Positive/Negative (rest) | BH q (Wilcoxon, rest) | Estimated days lost per 100 accidents, median (midpoint) |
|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 17 | 51.73 (41.92–54.84) | +8.21 (5.15–14.76) | +7.73 (4.82–13.61) | 15/2 | 0.0073 | 4,379.34 |
| B Mining and quarrying | 15 | 51.80 (45.15–59.93) | +7.96 (4.21–15.49) | +7.96 (4.67–15.44) | 14/1 | 0.0073 | 4,592.38 |
| C Manufacturing | 17 | 41.58 (34.76–43.18) | −3.91 (−4.90 to −1.52) | −2.51 (−3.87 to −1.27) | 4/13 | 0.0885 | 3,705.04 |
| D Electricity, gas, steam and air conditioning | 17 | 35.53 (26.92–51.19) | −3.10 (−6.84 to 5.63) | −3.00 (−6.81 to 5.56) | 6/11 | 0.4449 | 3,576.42 |
| E Water supply, sewerage, waste management | 18 | 40.00 (31.53–48.20) | +1.62 (−2.64 to 2.62) | +1.55 (−2.57 to 2.58) | 11/7 | 0.8534 | 3,705.68 |
| F Construction | 16 | 44.02 (40.89–52.82) | +5.52 (3.64–7.40) | +4.79 (2.72–6.57) | 16/0 | 0.0044 | 4,203.65 |
| G Wholesale and retail trade | 18 | 37.35 (34.84–42.99) | −3.75 (−6.13 to −1.36) | −3.37 (−5.44 to −0.95) | 3/15 | 0.0329 | 3,298.26 |
| H Transportation and storage | 17 | 48.02 (31.90–50.09) | +3.70 (0.12–5.56) | +3.10 (0.11–5.16) | 13/4 | 0.0329 | 4,379.29 |
| I Accommodation and food service | 18 | 33.86 (32.00–40.65) | −7.06 (−8.61 to −2.65) | −6.58 (−8.36 to −2.53) | 1/17 | 0.0044 | 3,071.92 |
| J Information and communication | 18 | 42.95 (35.94–54.54) | +0.35 (−1.78 to 5.56) | +0.58 (−1.92 to 5.53) | 9/9 | 0.4656 | 3,780.63 |
| K Financial and insurance activities | 18 | 40.81 (37.46–46.44) | +1.49 (−2.39 to 6.37) | +1.72 (−2.38 to 6.27) | 11/7 | 0.3065 | 3,694.62 |
| L Real estate activities | 17 | 44.49 (33.65–52.17) | +2.71 (−0.68 to 9.60) | +3.14 (−0.90 to 9.48) | 12/5 | 0.1004 | 4,036.36 |
| M Professional, scientific and technical | 18 | 41.05 (33.55–45.17) | +0.39 (−2.55 to 1.98) | +0.32 (−2.53 to 2.15) | 10/8 | 0.8534 | 3,527.00 |
| N Administrative and support services | 17 | 41.98 (30.37–47.78) | −1.80 (−8.01 to −0.26) | −1.91 (−7.65 to −0.25) | 3/14 | 0.0481 | 3,820.48 |
| O Public administration and defence | 14 | 41.17 (27.09–56.63) | −2.95 (−6.56 to 2.98) | −2.49 (−6.30 to 2.72) | 5/9 | 0.4407 | 3,596.20 |
| P Education | 17 | 41.75 (33.16–45.00) | −0.11 (−1.95 to 2.92) | −0.09 (−1.85 to 2.86) | 8/9 | 0.9811 | 3,446.67 |
| Q Human health and social work | 18 | 39.04 (30.57–48.75) | −1.92 (−5.88 to 1.18) | −1.70 (−5.22 to 1.08) | 7/11 | 0.2616 | 3,461.03 |
| R Arts, entertainment and recreation | 17 | 45.90 (35.35–51.57) | +4.73 (−0.51 to 8.45) | +4.66 (−0.50 to 8.46) | 12/5 | 0.0542 | 3,980.10 |
| S Other service activities | 17 | 41.22 (35.98–48.42) | +1.73 (−0.85 to 5.06) | +1.68 (−0.83 to 5.04) | 10/7 | 0.0877 | 3,961.54 |
| U Extraterritorial organisations | 12 | 48.81 (25.92–100.00) | +7.01 (−8.46 to 45.73) | +6.86 (−8.24 to 45.69) | 7/5 | 0.3065 | 4,654.32 |

Note. T (households as employers) had n = 8 in 2014 and is not reportable (below the n ≥ 10 rule) and was outside the BH family: share21 median 57.88% (IQR 47.75–64.81%), rest-of-industry contrast +15.87 pp (95% CI 4.56–22.29; 7/1), conventional contrast +15.72 pp (95% CI 4.55–22.11; 7/1). Section n = 12 to 18 for the 20 reportable sections (U 12, O 14, B 15, F 16, remaining 17 to 18). BH q across the 20 reportable sections for the rest-of-industry contrast. Estimated days lost per 100 accidents: median across eligible country-year rows under the midpoint scheme. Under partial identification bounds, the median contrast bound was strictly positive or strictly negative in 17 of 20 reportable sections (crossing zero: J, M and P). Sign-flip permutation and exact sign test results are in Supplementary Table S4.

### Table 6. Sensitivity analyses, external benchmark and independent validation

Panel A. Coverage-threshold sensitivity

| Threshold | Eligible 2014/2024 | Median share21 2014/2024 (%) | Reportable sections 2014/2024 | Rest-of-industry contrast ranking Spearman vs 0.90 (2014/2024) | All-common change (sensitivity) n; median (pp) | Unflagged change (main) n; median (pp) |
|---|---|---|---|---|---|---|
| 0.80 | 23/23 | 44.33/47.64 | 21/21 | 0.9865/0.9714 | 21; +1.21 | 17; −1.66 |
| 0.85 | 23/20 | 44.33/47.61 | 21/21 | 0.9895/0.9701 | 18; +1.38 | 14; +0.50 |
| 0.90 (main) | 18/18 | 40.36/47.61 | 20/21 | 1.0000/1.0000 | 15; +1.34 | 12; +0.50 |
| 0.95 | 15/16 | 40.75/48.25 | 20/21 | 0.9805/0.9403 | 14; +1.28 | 11; −0.22 |

Panel B. Other sensitivity analyses and robustness checks

| Analysis | Result |
|---|---|
| TOTAL denominator | National median 40.05% (2014) and 47.42% (2024); 15-country median change +1.35 pp (CI −1.67 to 3.47; 9/6; p = 0.5701); conventional contrast ranking Spearman 0.9925 (2014), 0.9883 (2024) |
| Unspecified-duration share cap 10%, 20%, 25% within the main sample (on top of the 0.90 coverage rule) | Sample unchanged (18 countries each year; 21 sections in 2024); median share21 40.36%/47.61%; Spearman 1.0000 |
| 2014 break-flag exclusion | 2014 median 39.97% (n = 15); conventional ranking Spearman 0.9575; unified change median sign flip in A (+0.26 to −0.87) and H (+0.15 to −0.18); 2014 rest-of-industry contrast excluding BE, FR, NL: 20 reportable sections, median of section medians +0.85 vs +0.94 (Spearman 0.9820), BH q < 0.05 in 7 sections with H and R changing status (Supplementary Table S9) |
| Extreme countries (exclude LV and BG in 2014; BG in 2024) | Median 40.36% (2014, n = 16), 46.99% (2024, n = 17); rest ranking Spearman 0.9895/0.9753; paired change excluding BG +1.45 pp (n = 14; 9/5) |
| Leave-one-country-out | 2014 median 39.97% to 40.75%; 2024 46.99% to 48.24%; paired change +1.28 to +1.45 pp |
| Small counts | Section U median D_GE4 4.5 (2014), 4.0 (2024); eligible rows with D_GE4 < 20: 24/344 (7.0%) and 31/352 (8.8%); < 10: 12/344 (3.5%) and 14/352 (4.0%) |
| Rest-of-industry vs conventional contrast | Spearman 0.9850 (2014), 0.9961 (2024); median absolute difference 0.23 and 0.16 pp; sign change only section D in 2024 (conventional +0.21, rest −0.24) |
| Partial identification bounds, section-country pairs | 2014: 336 pairs, 163 strictly positive, 135 strictly negative, 38 cross zero (11.3%); 2024: 352 pairs, 194 positive, 141 negative, 17 cross zero (4.8%); point estimate violations 0; section median sign determined 17/20 (2014) and 18/21 (2024) |
| Arithmetic midpoint sensitivity | Ratio to preset midpoint 0.9932 (2014) and 0.9933 (2024); median long-term day share difference −0.11 pp in both years |
| Exploratory two-digit NACE 2024 | 65/90 codes reportable; median share21 31.11%–56.05%; top A02 56.05%, F42 55.42%, L68 54.16%, A01 53.78%, R93 53.62%; bottom N78 38.55%, I56 36.92%, Q88 36.82%, M75 32.21%, H51 31.11% |

Panel C. External benchmark (EU27_2020 aggregate) and independent validation (NSO Malta)

| Item | 2014 | 2024 |
|---|---|---|
| EU27_2020 D_GE4 count | 3,031,648 | 2,780,969 |
| EU27_2020 seven-band sum | 2,059,348 | 2,669,432 |
| EU27_2020 long4 count | 907,672 | 1,119,050 |
| EU27_2020 residual (NSP 2014, UNK 2024) | 972,301 | 111,536 |
| EU27_2020 coverage ratio | 0.6793 | 0.9599 |
| EU27_2020 share21 | 44.08% | 41.92% |
| EU27_2020 residual share of D_GE4 | 32.07% | 4.01% |
| EU27_2020 partial identification bounds | 29.94%–62.01% | 40.24%–44.25% |
| EU27_2020 minus main-sample national median, pp | +3.72 | −5.69 |
| EU27_2020 minus main-sample pooled share, pp | +1.43 | +0.06 |
| Member-state sum vs EU27_2020 | Seven bands +8,136 counts; NSP −8,140 counts | Differences within ±2 counts for all items |

| NSO Malta period (Table 2, pp. 3–5) | ≥21 days / ≥4 days | Proportion | Difference from ESAW MT 2024 (27.55%), pp |
|---|---|---|---|
| Calendar year 2023 | 400 / 1,465 | 27.30% | −0.25 |
| January–June 2023 | 197 / 714 | 27.59% | +0.04 |
| January–June 2024 | 209 / 750 | 27.87% | +0.31 |

Note. The EU27_2020 aggregate is population-weighted and mixes countries with different reporting completeness; in 2014 its coverage ratio was 0.6793 and its residual share 32.07%, so it is an external reference only and cannot replace the within-country paired comparison. Among EU27 member states, in 2014 DE and HR had zero counts in all seven bands and D_GE4 entirely in NSP, and BE, EL, FR and NL carried break-in-series flags. The NSO Malta release tabulates non-fatal accidents in bands that also include a ≤3-day band; in this comparison the denominator is the sum of the bands of 4 days or more (4–6, 7–13, 14–20 and ≥21 days), excluding the ≤3-day band to match the ESAW D_GE4 concept; the release covers a half-year window for 2024, and no formal equivalence test was performed. In the 2014 EU27_2020 row, the seven-band sum plus the NSP residual exceeds D_GE4 by 1 count (2,059,348 + 972,301 = 3,031,649 against 3,031,648), a rounding-order difference; in the 2024 EU27_2020 row, the seven-band sum plus the UNK residual is 1 count below D_GE4 (2,669,432 + 111,536 = 2,780,968 against 2,780,969), also a rounding-order difference. In Panel A, the Unflagged change (main) column excludes the 2014 break-flagged countries present in each threshold sample: four countries (BE, EL, FR, NL) at thresholds 0.80 and 0.85, and three countries (BE, FR, NL) at thresholds 0.90 and 0.95. In Panel B, the unspecified-duration share caps of 10%, 20% and 25% were applied within the main sample in addition to the 0.90 coverage rule, not in place of it; because the largest main-sample unspecified share was 9.33% in 2014 (LV) and 7.02% in 2024 (DK), no main-sample country-year was removed. Panel A Spearman correlations are computed among sections reportable under the 0.90 main analysis.

### Supplementary tables (Additional file 1)

- Supplementary Table S1. Country-level long-term absence share (share21, %) in the 2014 and 2024 main samples, with break-flag and paired-sample markers.
- Supplementary Table S2. Country-level paired change in long-term absence share, 2014 to 2024 (15 common countries).
- Supplementary Table S3. Partial identification bounds for countries outside the main sample.
- Supplementary Table S4. Sign-flip permutation and exact sign tests for national and sector-level contrasts and paired changes.
- Supplementary Table S5. Sector-level paired change in long-term absence share, 2014 to 2024, unified sample rule and old-rule comparison.
- Supplementary Table S6. Sector-level estimated days lost per 100 accidents under lower-bound and midpoint schemes, 2014 and 2024.
- Supplementary Table S7. Exploratory two-digit NACE results, 2024.
- Supplementary Table S8. STROBE checklist (Additional file 1); Supplementary Table S9. 2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q.

---

## Figure legends

**Figure 1.** Sample coverage, reporting completeness and break flags, 2014 and 2024. Panel A: number of countries in the main sample (coverage ratio ≥ 0.90) and below 0.90 in 2014 and 2024. Panel B: unspecified-duration share (NSP 2014, UNK 2024, share of D_GE4) by country-year, with main-sample countries marked and the 10% and 20% reference lines. Source data: Figure1_source.csv.

**Figure 2.** National long-term absence share (share21) in the 2014 and 2024 main samples. Country values with paired lines for the 15 common countries, median and interquartile range for each year, and the three 2014 break-flagged countries marked. Source data: Figure2_source.csv.

**Figure 3.** Within-country change in long-term absence share (share21) from 2014 to 2024 for the 15 common countries (percentage points), with the three 2014 break-flagged countries marked and the median of the 12 unflagged countries shown. Source data: Figure3_source.csv.

**Figure 4.** Sector-level long-term absence share (share21) in 2024. Panel A: median and interquartile range across countries for the 21 NACE one-digit sections. Panel B: number of eligible countries by section. Source data: Figure4_source.csv.

**Figure 5.** Sector-level within-country-year rest-of-industry contrast in 2024 and its 2014 comparison. Panel A: rest-of-industry contrast median with bootstrap 95% confidence interval for the 21 sections (2024), filled markers where the interval excludes zero. Panel B: 2014 versus 2024 rest-of-industry contrast medians for the 20 common reportable sections with the 45-degree line. Source data: Figure5_source.csv.
