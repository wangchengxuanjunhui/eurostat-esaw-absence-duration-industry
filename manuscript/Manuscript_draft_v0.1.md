> **DRAFT v0.1 — English working draft for internal review; target journal 中国安全科学学报 (Chinese submission version to follow).** Prepared 2026-12-25 for round-013 candidate 1. Numbered citations (GB/T 7714-2015 sequential), 10 tables, 5 figure legends, 3 journal self-citations. Descriptive ecological analysis; no causal claims.

# Long-term absence duration composition of non-fatal occupational accidents across 21 economic sectors in 31 European countries, 2014 and 2024: a descriptive ecological analysis

**Running title:** LONG-TERM ABSENCE IN EUROPE BY SECTOR

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

**Purpose:** Days lost after non-fatal occupational accidents describe the recovery burden of recorded injuries, yet cross-country evidence on how long absences are distributed across economic sectors is limited. This study describes the composition of days lost across 21 sectors in 31 European countries in 2014 and 2024. **Methods:** Eurostat ESAW table hsw_n2_04 was analysed. The long-term absence share (share21) was the sum of four bands of 21 days or more divided by the sum of all seven recorded absence bands (sum7). Country-years with a coverage ratio (sum7 divided by D_GE4) of at least 0.90 entered the main sample (18 countries in 2014 and 18 in 2024). Sector shares were summarised by country medians and compared with the same country-year national share (contrast, percentage points). Uncertainty was quantified with country bootstrap confidence intervals, Wilcoxon, permutation and sign tests, and Benjamini–Hochberg (BH) correction. **Results:** The national median share21 was 40.36% in 2014 and 47.61% in 2024. The paired change among the 15 common countries was +1.34 percentage points (95% CI -2.43 to 3.33; 9 up, 6 down; p = 0.6496), and +0.50 points (6 up, 6 down) after excluding three break-flagged countries (n = 12). In 2024 all 21 sectors were reportable (n = 11–18). Median share21 was highest in mining 59.30%, agriculture and forestry 54.73%, real estate 54.16%, arts and recreation 52.91% and construction 50.51%, and lowest in accommodation and food service 38.53%, health and social work 42.43%, wholesale and retail trade 43.66%, manufacturing 44.65% and administrative support 45.52%. The bootstrap 95% confidence interval of the within-country-year contrast excluded zero for positive contrasts in eight sectors (mining +11.10; agriculture +6.59; construction +5.06) and for negative contrasts in three (accommodation and food service -6.81; wholesale and retail trade -3.92; health and social work -2.58). Sector contrast medians correlated between 2014 and 2024 (Spearman 0.8241), and no 2014–2024 sector change passed BH adjustment. **Conclusions:** Long-term absence shares varied across countries and sectors and exceeded national benchmarks in mining, agriculture and construction. Days-lost composition complements accident counts, and reporting completeness indicators should be reported alongside it.

**Keywords:** Occupational accidents; Days lost; Long-term absence; Industry; Eurostat; Europe

---

## 1. Introduction

Occupational injuries remain a major component of the work-related burden of disease and death. Global estimates for 2019 attributed 2.9 million deaths to work-related causes, including 0.32 million deaths from occupational injuries [1]. For non-fatal accidents, the duration of absence from work is the main severity dimension recorded in national and European accident statistics, and the number of working days lost is used to assess the seriousness of an accident and its economic consequences [2], while a long absence from work carries extended rehabilitation, reduced earnings and a prolonged return-to-work process. The composition of recorded days lost, that is, the share of accidents that lead to long rather than short absences, describes how the recovery burden is distributed within the recorded non-fatal accident population.

European accident statistics are compiled under the European Statistics on Accidents at Work (ESAW) framework, which covers non-fatal accidents with more than three calendar days of absence and fatal accidents and records the duration of absence in seven bands, together with activity, injury and circumstance variables [2]. Eurostat publishes table hsw_n2_04, 'Accidents at work by days lost and NACE Rev. 2 activity', covering 31 countries and 21 one-digit NACE sectors for 2014 and 2024 [3]. The seven bands are D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI (permanent incapacity or 183 days or more). The four long bands (21 days or more) describe the upper part of the duration distribution of recorded non-fatal accidents. The official D_GE4 total includes an unspecified-duration residual (named NSP in 2014 and UNK in 2024), which is small in most countries but dominant in some, so a share of days lost should state its denominator explicitly [3].

Published evidence on how long absences are distributed across sectors and countries is sparse. Marić et al. [4] compared occupational and non-occupational injuries in a single-centre sample from Bosnia and Herzegovina and found that occupational injuries entailed longer sick leave (mean 91.1 versus 78.4 days). Emegwa [5] examined a county register in Sweden and reported that sick leave longer than two weeks was more likely after fall injuries and in some employment groups, while injured workers in health and manufacturing had shorter durations. Herrera-Pérez et al. [6] analysed the average duration of sick leave due to electrical contact in Spain from 2013 to 2019 across the primary, secondary and tertiary sectors and found the longest duration in the primary sector. De las Heras et al. [7] studied commuting accidents among Spanish health and social care workers and reported a mean sickness absence of 44.15 days, with age, traffic involvement and injury site associated with duration. Rochford and Lê [8] analysed earned sick leave policies in the United States and reported rates, not duration composition. These studies are single-country, single-sector or single-centre analyses and do not provide a harmonised cross-country, sector-level comparison of the long-absence share of recorded days lost.

Reporting and coding quality are also documented: the reliability and validity of ESAW coding have been analysed [9], Eurostat and national agricultural accident statistics differ substantially [10], under-reporting of non-fatal injuries is more common among precarious workers [11], and the added value of ESAW variables has been illustrated in the mining and quarrying sector [12]. A separate literature has examined cross-country variation in European occupational accident counts and rates and national social, cultural and labour-market conditions [13, 14], as well as cross-national determinants of fatal injury rates [15]. These studies show that the recorded accident population and its composition depend on reporting, coding and coverage, so any comparison of days-lost composition across countries or over time has to separate true zeros from non-reporting and to account for break-in-series flags.

Severity structure has been studied mainly by comparing fatal and non-fatal accidents with respect to causation [16] and with respect to outcomes and causes in major-hazard events [17]. Domestic accident statistics follow a related but separate tradition: Li et al. [18] analysed 41 chemical major accidents in China from 2000 to 2023 across time, region, production stage, accident type and cause. Zhang et al. [19] analysed 579 chemical and hazardous-chemical accidents with 739 deaths from 2021 to 2025, including industry category and accident type. Wan and Xiao [20] described 165 fatal accidents in the electricity sector from 2020 to 2024, with falls from height (32.7%) and electric shock (18.2%) together accounting for 50.9% of accidents. These Chinese studies show how statistics on the composition of accidents across industry categories and accident types serve accident prevention, but none uses a harmonised multi-country duration table.

The present study describes the long-term absence share of recorded non-fatal occupational accidents in 31 European countries in 2014 and 2024 using Eurostat ESAW table hsw_n2_04. It asked: (i) how large the national long-term absence share is and how widely it varies between countries in 2014 and 2024; (ii) how large the share is in each of the 21 NACE one-digit sectors and how the sector share compares with the same country-year's national share; (iii) how the national and sector-level shares changed between 2014 and 2024; and (iv) how sensitive the results are to the coverage threshold, the denominator, the unspecified-duration share, the 2014 break-in-series flags, small sector counts and an EU-wide aggregate benchmark. The analysis is descriptive and ecological. It does not estimate incidence, individual risk or causal effects, and it does not rank sectors for prevention priority.

A data check before analysis showed that D_GE4 equals the seven-band sum plus an unspecified residual, that the residual category is named NSP in 2014 and UNK in 2024, that low-coverage countries are mostly low because of the unspecified residual rather than missing data, and that the 2014 data carry break-in-series flags in five countries while 2024 has none. The main analysis therefore uses the seven-band sum as the primary denominator, reports the unspecified residual separately, restricts the main sample to a coverage ratio of at least 0.90, and treats the official D_GE4 total as a sensitivity denominator only.

---

## 2. Data and methods

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat table hsw_n2_04, 'Accidents at work by days lost and NACE Rev. 2 activity' (DOI 10.2908/HSW_N2_04), updated on September 25, 2026 [3]. Definitions and recording rules follow the ESAW summary methodology [2]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 25, 2026 for 31 two-letter country codes (AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK). Counts refer to unit NR. The years 2014 and 2024 were analysed. The 2014 file contains 31 countries including the United Kingdom; the 2024 file contains 30 countries and no rows for the United Kingdom.

The activity dimension covers the 21 NACE Rev. 2 one-digit sections A to U, the aggregate TOTAL and 90 two-digit codes, of which the two-digit codes were used only in an exploratory supplement. The duration dimension contains TOTAL, D_GE4, the seven duration bands, FAT, and the year-specific residual categories NSP (2014) and UNK (2024). The duration bands apply to non-fatal accidents only; fatal accidents have no duration and FAT was used only as background context.

For each country-year and sector, the seven-band sum (sum7) was the sum of D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI, and the long-term absence share was:

$$
\text{Share}_{21} = \frac{N_{D21\text{-}M1} + N_{M1\text{-}3} + N_{M3\text{-}6} + N_{D\_GE183\_PI}}{\sum_{b=1}^{7} N_b}
$$

The coverage ratio was cov = sum7 / D_GE4. The unspecified-duration share was residual_n / D_GE4, where residual_n is NSP in 2014 and UNK in 2024. The sensitivity denominator used the official reported total: share21_total = long4 / TOTAL, where TOTAL contains fatal accidents and other accidents and is not interchangeable with sum7. Shares are proportions of recorded accidents and are not incidence rates or individual risks.

### 2.2 Sample construction and definitions

A country-year was valid when D_GE4 was present and sum7 was greater than zero. A country-year entered the national main sample when it was valid and its coverage ratio was at least 0.90 (compared at four decimal places). Coverage thresholds of 0.80, 0.85 and 0.95 were examined as sensitivity analyses.

For the sector cross-section, a country-year-sector row was eligible when the country-year was in the national main sample (country coverage ≥ 0.90), the sector sum7 was greater than zero and the sector coverage ratio was at least 0.90. A sector was reportable when at least 10 countries were eligible. In 2024 all 21 one-digit sections were reportable (n = 11 to 18). In 2014, 20 sections were reportable; section T (households as employers) had n = 8 and was excluded from the main sector reporting and from multiplicity correction, with its estimates reported in a footnote only.

For the sector-level 2014 to 2024 change, a country entered the paired sample for a section when both the 2014 and the 2024 sector coverage ratios were at least 0.90 (the pre-specified step-1 definition; country TOTAL coverage was not additionally required). The 2014 break-in-series flag was present in five countries (BE, EL, FR, NL and NO) in all sector and severity cells, of which BE, FR and NL are in the 2014 national main sample; no flag was present in 2024. Main change estimates excluded the 2014 break-flagged countries, and estimates including them are reported as sensitivity.

### 2.3 Analysis plan and outcomes

Outcomes were specified in a dated analysis plan (December 25, 2026) before the analysis; the analysis was not publicly registered. The primary outcomes were: P1, the 2024 national share21 in the 18-country main sample; P2, the 2014 national share21 in the 18-country main sample; P3, the 2014 to 2024 within-country paired change in share21 among the 15 common countries, with the exclusion of the three 2014 break-flagged countries reported as the pre-specified main specification; P4, the 2024 share21 medians and within-country contrasts for the 21 NACE sections; and P5, the 2014 sector cross-section for the 20 reportable sections. The within-country contrast was defined as the sector share21 minus the same country-year national share21, in percentage points.

Secondary and exploratory outcomes were: S1, the sector-level 2014 to 2024 paired change (exploratory because the pre-specified main change outcome was national); S2, coverage-threshold sensitivity (0.80, 0.85 and 0.95); S3, the TOTAL denominator sensitivity; S4, unspecified-duration threshold checks (10%, 20% and 25%); S5, exclusion of the 2014 break-flagged countries; S6, small-count diagnostics; and S7, two-digit NACE codes as an exploratory supplement.

The pre-specified decision rule was to describe a contrast when its direction was consistent and its bootstrap 95% confidence interval excluded zero; otherwise estimates were reported descriptively. Wilcoxon, permutation and sign-test p values are reported for all paired tests. Benjamini–Hochberg (BH) q values were computed within the 21 reportable sections in 2024 (and 20 in 2014) separately for the Wilcoxon and the permutation median tests. Significance was judged against the pre-specified outcomes and the q values.

### 2.4 Statistical analysis

Shares and contrasts were summarised across countries by the median, quartiles (Q1 and Q3) and the number of contributing countries (n). Percentile 95% confidence intervals (CIs) for medians and paired statistics were obtained by a nonparametric bootstrap that resampled countries with replacement (2,000 replicates, seed 20261225). Paired changes (2024 minus 2014 within a country) were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations) on the mean and on the median, and the exact sign test, all two-sided. Section-level contrasts were tested with the same tests against zero. Spearman rank correlations compared sector contrast medians across sensitivity specifications and between 2014 and 2024. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.5 Study size, bias and missing data

All country-years and country-year-sectors meeting the stated rules were included; no a priori sample size or power calculation was performed. Missing values were not imputed. Potential sources of bias include differences between national reporting systems in recording and coding; the unspecified-duration residual (NSP in 2014, UNK in 2024), which is much larger in some countries; break-in-series flags in five countries in 2014; the absence of the United Kingdom in 2024; small sector counts in sections such as U, T, B, K and L; the choice of coverage threshold and denominator; and ecological confounding by employment structure, compensation and sick-leave systems and reporting practice. The study is reported in line with the STROBE statement [21].

---

## 3. Results

### 3.1 Sample coverage, reporting completeness and flags

Table 1 summarises the sample flow. In 2014, 31 countries had data and 18 entered the national main sample (coverage ratio at least 0.90); 13 were below 0.90. In 2024, 30 countries had data (no United Kingdom) and 18 entered the main sample; 12 were below 0.90. Fifteen countries were in the main sample in both years. Under thresholds of 0.80, 0.85, 0.90 and 0.95, the numbers of eligible countries were 23, 23, 18 and 15 in 2014 and 23, 20, 18 and 16 in 2024. At the 0.90 threshold the number of reportable sections was 20 in 2014 and 21 in 2024.

The unspecified-duration share was low in the main samples. In 2014 its median was 0.00% (Q3 1.30%; maximum 9.33% in LV), and in 2024 its median was 0.00% (Q3 0.52%; maximum 7.02% in DK); no main-sample country exceeded 10%. Across all country-years, the unspecified share had a median of 6.21% (Q3 17.96%; maximum 100.00% in DE) in 2014 and 0.84% (Q3 19.42%; maximum 100.00% in NO) in 2024. Low coverage was driven by the unspecified residual rather than missing data: the share was 55.20% in CZ in 2014 and 54.46% in CZ in 2024, 51.51% in LV in 2024, and 100.00% in DE in 2014 and in NO in 2024. The residual category had 1,903 non-zero rows (NSP) in 2014 and 1,404 non-zero rows (UNK) in 2024. A break-in-series flag was present in 2014 in 5,165 cells for BE, EL, FR, NL and NO; no flag was present in 2024. In 2014, section T had only n = 8 and was not reportable. Median national D_GE4 counts were 59,872 in 2014 and 57,978 in 2024. In 2024 the median section D_GE4 count was below 20 only in section U (median 4.0; 9 of 11 countries below 20 and 7 below 10).

### 3.2 National long-term absence share in 2014 and 2024

Table 2, Table 2B and Figure 2 show the national long-term absence share. In 2014 (n = 18), the median share21 was 40.36% (IQR 33.11% to 46.85%; bootstrap 95% CI 33.32% to 46.80%; mean 41.20%); the lowest country value was 0.77% in LV and the highest 78.72% in BG. Excluding the three 2014 break-flagged countries (n = 15), the median was 39.97% (IQR 31.92% to 46.80%; CI 30.93% to 46.90%). In 2024 (n = 18), the median share21 was 47.61% (IQR 36.95% to 53.11%; CI 37.89% to 51.98%; mean 45.54%); the lowest value was 23.80% in IE and the highest 76.01% in BG. Under the TOTAL denominator, the median was 40.05% in 2014 and 47.42% in 2024. Country values ranged widely in both years (Table 2B): for example, in 2024 the values were 23.80% in IE, 27.12% in DE and 27.55% in MT at the lower end and 63.02% in RO and 76.01% in BG at the upper end.

### 3.3 Changes between 2014 and 2024

Table 3, Table 3B and Figure 3 show the within-country paired change. Among the 15 common countries, the median change in share21 was +1.34 percentage points (IQR -2.57 to 2.81; bootstrap 95% CI -2.43 to 3.33); 9 countries increased and 6 decreased. The Wilcoxon test gave p = 0.6496, the sign-flip permutation test p = 0.6577 for the mean and p = 0.5775 for the median, and the sign test p = 0.6072. The country change ranged from -7.45 points in PL to +7.46 points in BE. After excluding the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change was +0.50 points (IQR -2.76 to 1.58; CI -2.80 to 1.58); 6 countries increased and 6 decreased (Wilcoxon p = 0.4802; permutation p = 0.5473 for the mean and p = 1.0000 for the median; sign test p = 1.0000), with a range from -7.45 points in PL to +6.24 points in ES. Under the TOTAL denominator (n = 15), the median change was +1.35 points (IQR -2.06 to 2.66; CI -1.67 to 3.47; 9 increased and 6 decreased; p = 0.5701).

### 3.4 Sector-level composition in 2024 and 2014

Table 4 and Figure 4 show the 2024 sector-level results. All 21 sections were reportable, with n = 16 to 18 for most sections (T n = 12; U n = 11). The highest median share21 values were in B mining and quarrying 59.30% (n = 17; IQR 46.28% to 75.68%), A agriculture, forestry and fishing 54.73% (n = 18), L real estate activities 54.16% (n = 16), R arts, entertainment and recreation 52.91% (n = 17) and F construction 50.51% (n = 18). The lowest median values were in I accommodation and food service activities 38.53% (n = 18), Q human health and social work activities 42.43% (n = 18), G wholesale and retail trade 43.66% (n = 18), C manufacturing 44.65% (n = 18) and N administrative and support service activities 45.52% (n = 17).

The within-country-year contrast (sector share21 minus the same country-year national share21) had its largest positive median values in B +11.10 percentage points (CI 5.88 to 26.91; 14 positive, 3 negative), T +7.27 (n = 12; CI -5.93 to 17.60; 7 positive, 5 negative), A +6.59 (CI 2.80 to 10.88; 14 positive, 4 negative), L +6.16 (CI 3.03 to 7.92; 15 positive, 1 negative), F +5.06 (CI 3.13 to 7.13; 18 positive, 0 negative), H +4.80 (CI 2.32 to 6.13; 15 positive, 2 negative), R +4.67 (CI 1.83 to 10.31; 14 positive, 3 negative), J +3.21 (CI 1.07 to 6.07; 14 positive, 3 negative) and S +1.94 (CI 0.29 to 6.67; 13 positive, 4 negative). Negative median contrasts were found in I -6.81 (CI -10.58 to -4.19; 1 positive, 17 negative), G -3.92 (CI -4.82 to -1.60; 2 positive, 16 negative), Q -2.58 (CI -5.60 to -0.75; 5 positive, 13 negative), C -1.82 (CI -3.58 to 1.37; 6/12), N -1.47 (CI -3.74 to 0.77; 5/12), M -1.15 (CI -2.97 to 3.48; 8 positive, 9 negative), P -0.21 (CI -2.99 to 2.55; 9/9) and U -0.23 (n = 11; CI -27.55 to 28.01; 5/6); the remaining positives were D +0.21, E +2.27, K +4.38 and O +1.37. The bootstrap 95% CI excluded zero for positive contrasts in 8 sections (A, B, F, H, J, L, R and S) and for negative contrasts in 3 sections (G, I and Q); the intervals contained zero in the other 10 sections. After BH correction across the 21 sections, the Wilcoxon q was below 0.05 for 8 sections: B (0.0169), F (0.0029), G (0.0078), H (0.0078), I (0.0029), L (0.0078), Q (0.0251) and R (0.0169). The permutation median q was below 0.05 for 4 sections: F (0.0154), G (0.0154), I (0.0154) and L (0.0194); the permutation median q for B, H, Q and R lay between 0.055 and 0.065 (B 0.0646, H 0.0646, Q 0.0550, R 0.0646), and the Wilcoxon q for A was 0.0650.

In 2014 (Table 5), 20 sections were reportable. The highest median share21 values were B 51.80% (n = 15), A 51.73% (n = 17), U 48.81% (n = 12), H 48.02% (n = 17) and R 45.90% (n = 17); the lowest were I 33.86% (n = 18), G 37.35% (n = 18), Q 39.04% (n = 18), E 40.00% (n = 18) and C 41.58% (n = 17). The largest positive contrasts were B +7.96 (14 positive, 1 negative), A +7.73 (15/2), U +6.86 (7/5), F +4.79 (16/0) and R +4.66 (12/5), and the largest negative contrasts were I -6.58 (1 positive, 17 negative), G -3.37 (3/15), D -3.00 (6/11), C -2.51 (4/13), O -2.49 (4/10) and N -1.91 (3/14). The bootstrap CI excluded zero for positive contrasts in 4 sections (A, B, F and H) and for negative contrasts in 4 sections (C, G, I and N). The Wilcoxon BH q was below 0.05 for 6 sections: A (0.0082), B (0.0080), F (0.0044), G (0.0329), H (0.0329) and I (0.0044). Section T had n = 8 and is reported in a footnote only: share21 57.88% and contrast +15.72 points (CI 4.55 to 22.11; 7 positive, 1 negative). The Spearman correlation between the 2014 and 2024 contrast medians was 0.8241 across the 20 common reportable sections, and the correlation between the share21 medians was 0.6180.

### 3.5 Sector-level changes between 2014 and 2024

Table 6 shows the exploratory sector-level paired change. The number of common countries was 9 to 18 per section (T and U n = 9). The largest positive median changes were K financial and insurance activities +3.82 points (n = 17; 11 increased, 6 decreased), N administrative and support services +2.79 (n = 15; CI 0.24 to 4.87; 12/3; Wilcoxon p = 0.0199; BH q = 0.3777), R +2.39 (n = 16), S +2.36 (n = 16), M +2.12 (n = 16) and D +2.07 (n = 16); C, B and F each changed by +1.56 to +1.67. The negative changes were U -7.50 (n = 9; 2 increased, 6 decreased, 1 equal) and L -0.85 (n = 16). No section had a BH q below 0.05; the smallest q was 0.3777 for N. After excluding the 2014 break-flagged countries, median changes changed sign in five sections: A (from +0.26 to -1.99), D (+2.07 to -0.30), E (+0.08 to -0.67), J (+0.39 to -3.30) and P (+0.33 to -3.42); N remained +3.01 (n = 12; 10/2; p = 0.0414) and B remained +1.56 (n = 13; 7/6).

### 3.6 Sensitivity analyses

Table 7 and Table 8 summarise the sensitivity analyses. Across coverage thresholds of 0.80, 0.85, 0.90 and 0.95, the median national share21 was 44.33%, 44.33%, 40.36% and 40.75% in 2014 and 47.64%, 47.61%, 47.61% and 48.25% in 2024; the number of reportable sections was stable at 20 to 21, and the Spearman rank correlation between sector contrast medians under each threshold and the 0.90 main analysis ranged from 0.91 to 0.99 (2014: 0.9835 to 1.0000; 2024: 0.9100 to 1.0000). The common-country median change was +1.21, +1.38, +1.34 and +1.28 points under the four thresholds, and the unflagged median change was -1.66, +0.50, +0.50 and -0.22 points.

Under the TOTAL denominator, the national median was 40.05% in 2014 and 47.42% in 2024, the median change among 15 common countries was +1.35 points (CI -1.67 to 3.47; 9 increased, 6 decreased; p = 0.5701), and the sector contrast ranking correlation with the main analysis was 0.9925 in 2014 and 0.9883 in 2024 (2024 top: B +11.00, T +6.72, L +6.06, A +5.34, R +4.72; bottom: I -6.79, G -3.72, Q -2.07, C -1.68, N -1.17). The unspecified-duration thresholds of 10%, 20% and 25% did not change the sample (18 countries each year; 21 sections in 2024; Spearman 1.0000) because the main-sample unspecified share was at most 9.33% in 2014 and 7.02% in 2024. Excluding the 2014 break-flagged countries changed the 2014 national median to 39.97% (n = 15) and the section contrast ranking correlation to 0.9575; five sections changed sign (A, D, E, J and P), and U (n = 10; +9.85), B (n = 13; +7.96) and A (n = 14; +7.88) were at the top.

For the EU27_2020 aggregate (population-weighted, external reference), the coverage ratio was 0.6793 in 2014 and 0.9599 in 2024 and the share21 was 44.08% and 41.92%, respectively (Table 8 Panel E). In the exploratory two-digit NACE analysis for 2024, 65 of 90 codes were reportable and the median share21 ranged from 31.11% to 56.05%; the highest codes were A02 forestry 56.05% (n = 15), F42 civil engineering 55.42% (n = 18), L68 real estate 54.16% (n = 12), A01 crop and animal production 53.78% (n = 17) and R93 sports activities 53.62% (n = 14); the lowest were N78 employment activities 38.55% (n = 15), I56 food and beverage service 36.92% (n = 18), Q88 social work without accommodation 36.82% (n = 15), M75 veterinary activities 32.21% (n = 11) and H51 air transport 31.11% (n = 11).

---

## 4. Discussion

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the long-term absence share of recorded non-fatal occupational accidents varied across countries and sectors and was stable in its broad sector pattern between 2014 and 2024. In the 2024 main sample (18 countries), the national median share of recorded days lost in bands of 21 days or more was 47.61%, compared with 40.36% in 2014. Within the same country-year, mining, agriculture, construction, transport, information, real estate, arts and recreation and other services had higher long-term absence shares than their own national level, whereas accommodation and food service, wholesale and retail trade and health and social work had lower shares. The paired national change among the 15 common countries was +1.34 percentage points and was not statistically supported (p = 0.6496); after excluding the three 2014 break-flagged countries it was +0.50 points (6 up, 6 down). No sector-level 2014 to 2024 change passed BH correction.

The sector gradient is the central descriptive finding. A higher long-absence share in mining, quarrying, construction, agriculture and real estate is consistent with the contribution of severe injury types and physical hazards in these sectors and with the longer duration of sick leave after certain injury mechanisms reported in single-country studies [5, 6]. The lower shares in accommodation and food service, wholesale and retail trade, manufacturing and health and social work indicate that a larger fraction of recorded non-fatal accidents in these sectors involved shorter absences. The contrast measures a composition difference within the same country-year: it removes the national level of long-absence recording and sick-leave practice, so the difference is specific to the sector within its own country. This design does not isolate the mechanism. Sector differences may reflect the mix of accident types and body parts, age and employment structure, compensation rules, and differences in the recording of short versus long absences. The study therefore reports the contrast as a descriptive composition difference and makes no causal claim and no ranking for prevention priority.

The findings extend the small literature on days lost after occupational injury. National-level studies have examined average sick leave duration by accident mechanism and broad sector [6], determinants of long absences in a single county [5], occupational versus non-occupational injury duration in a clinical sample [4], and absence duration in a single health and social care sector [7]. The present analysis adds a harmonised cross-country sector comparison and a same-country-year national benchmark, and shows that the sector ordering was similar in 2014 and 2024 (Spearman 0.8241 for the contrast medians). The official published table [3] and the cross-country accident literature [13, 14, 15] provide totals or rates rather than a sector-by-duration composition benchmark. The domestic accident statistics tradition likewise reports multi-dimensional composition statistics for specific countries, industries and accident types [18, 19, 20], without a multi-country duration comparison. Differences in recording systems and coding [9, 10, 11, 12] caution against reading the level of share21 as a property of occupational risk alone.

Reporting completeness proved to be part of the measurement result. The unspecified-duration residual was small in the main samples (maximum 9.33% in LV 2014 and 7.02% in DK 2024) but dominated some country-years (100% in DE 2014 and NO 2024; 55.20% in CZ 2014 and 54.46% in CZ 2024; 51.51% in LV 2024). If long4 were divided by D_GE4 without separating the residual, the long-absence share of CZ in 2014 would be 23.95% rather than 53.45% on the seven-band sum, because more than half of its D_GE4 was unspecified. If all of an all-unspecified country-year were treated as zero, DE in 2014 and NO in 2024 would enter as zero shares. The coverage-based restriction and the explicit residual reporting avoid both errors. The 0.90 threshold kept 18 countries per year; thresholds from 0.80 to 0.95 changed the eligible count but left the sector ordering strongly correlated (Spearman 0.91 to 0.99), and unspecified-duration thresholds of 10%, 20% and 25% did not change the sample. The EU27_2020 aggregate, which is population-weighted and had a coverage ratio of only 0.6793 in 2014, showed a lower share21 in 2024 (41.92%) than in 2014 (44.08%), whereas the within-country median change was positive (+1.34 points, and +0.50 after excluding flagged countries). This contrast shows that a pooled aggregate and a country median answer different questions and that the country-level paired comparison is needed.

The temporal comparison does not support a trend claim. The 15-country median change of +1.34 percentage points had a bootstrap CI from -2.43 to 3.33 and all tests were non-significant; 9 countries increased and 6 decreased. Excluding BE, FR and NL, which carried 2014 break-in-series flags and are three of the 15 common countries, reduced the median to +0.50 points with 6 increases and 6 decreases, so about two-thirds of the apparent median increase came from the flagged countries. The range of median changes across thresholds (-1.66 to +0.50 points after excluding flagged countries) confirms the instability of the time signal. The United Kingdom is absent from 2024, the country set and reporting practices changed, and the analysis compares two cross-sections rather than annual time series. The sector-level change should be read as an exploratory signal: N had an unadjusted p of 0.0199 but a BH q of 0.3777, and five sections changed sign after excluding break-flagged countries.

For occupational safety management and safety statistics, three uses follow. First, days-lost composition adds information that accident counts and rates do not provide: it describes the proportion of recorded accidents that involve long absence and can be tracked together with counts under a stated denominator and coverage rule. Sectors whose long-absence share is consistently above their national level are candidate context for further inspection of severe accident profiles, while the lower-share sectors are not thereby safe, because the measure concerns only recorded non-fatal accidents with known duration. Second, reporting completeness indicators (coverage ratio, unspecified residual, break flags) should accompany any use of days-lost composition for target setting or monitoring, because they change country levels and can create or erase apparent trends. Third, the same principles apply to national accident statistics in other systems, including Chinese occupational injury statistics: definitions and reporting rules differ from ESAW, so the numeric values do not transfer directly, but the procedural practices of an explicit denominator, separating non-reporting from true zeros, same-country-year benchmarking and flag sensitivity are transferable. Accelerating prevention science in safety engineering, as reflected in the Chinese statistical studies cited above [18, 19, 20], depends on such denominator transparency and composition reporting.

This study has limitations. It is an ecological analysis of published aggregate statistics and cannot estimate individual risk, exposure or causal effects. Shares describe the composition of recorded accidents, not incidence or risk, because the data contain no employment denominator and fatal and non-fatal cases follow different recording criteria. The duration bands apply only to non-fatal accidents, and the unspecified residual is year-specific (NSP in 2014 and UNK in 2024) and much larger in some countries. The 2014 data carry break-in-series flags in five countries, the United Kingdom is absent in 2024, and the main change sample includes only 15 countries (12 after excluding flagged countries). The coverage threshold of 0.90 excludes 12 to 13 countries per year, most of them because of the unspecified residual; sector estimates rested on 11 to 18 countries, and section U had a median D_GE4 of 4.0. The two-digit NACE analysis is exploratory and not part of the main conclusions. The analysis was not publicly registered; the dated analysis plan is provided as supplementary material.

## 5. Conclusions

Across 31 European countries in 2014 and 2024, the share of recorded non-fatal occupational accidents with 21 days or more of absence varied across countries and sectors. In 2024 the national median was 47.61%, with mining (59.30%), agriculture (54.73%) and construction (50.51%) among the highest and accommodation and food service (38.53%), health and social work (42.43%) and wholesale and retail trade (43.66%) among the lowest. Within the same country-year, the bootstrap 95% confidence interval of the contrast against the national share excluded zero for positive contrasts in 8 sectors and for negative contrasts in 3, and the sector ordering was similar in 2014 and 2024. Between 2014 and 2024 there was no statistically supported national change after excluding the 2014 break-flagged countries, and no sector change passed multiplicity adjustment. Reports of days-lost composition should state the denominator, the coverage rule, the unspecified-duration residual and the break-flag treatment.

---

## Declarations

**Ethics statement:** Not applicable; the study used published aggregate statistics without individual-level data. [To be confirmed at submission]

**Consent for publication:** Not applicable.

**Data availability (数据可用性):** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (table hsw_n2_04; DOI 10.2908/HSW_N2_04). Derived data, analysis scripts, result files, figure source data and the supplementary tables will be deposited in a public repository [repository link to be added; to be confirmed at submission].

**Code availability (代码可用性):** [public repository link to be added; to be confirmed at submission].

**Declaration of competing interest:** [To be confirmed at submission]

**Funding:** This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors. [To be confirmed at submission]

**CRediT authorship contribution statement:** [To be completed at submission]

**Acknowledgements:** [To be completed at submission]

**Declaration of generative AI and AI-assisted technologies in the manuscript preparation process:** [To be completed at submission]

**Reporting guideline:** The study is reported in line with the STROBE statement for cross-sectional studies [21]; the completed checklist is provided as a supplement.

**Chinese journal note (working draft):** This is an internal English working draft. The submission version will be prepared in Chinese for 中国安全科学学报 following its Guide for Authors; the Chinese abstract, title and keywords will be aligned with the journal's requirements.

---

## References

[1] Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S. Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019[J]. Scandinavian Journal of Work, Environment & Health, 2023, 50(2): 73-82. DOI:10.5271/sjweh.4132.
[2] European Commission, Eurostat. European Statistics on Accidents at Work (ESAW): summary methodology[M]. Luxembourg: Publications Office of the European Union, 2013. DOI:10.2785/40882.
[3] Eurostat. Accidents at work by days lost and NACE Rev. 2 activity (hsw_n2_04)[DS]. 2022. DOI:10.2908/HSW_N2_04.
[4] Marić NP, Koprena J, Bulat P. Occupational injuries entail longer sick leave than non-occupational ones: evidence from a developing country and possible implications[J]. Archives of Industrial Hygiene and Toxicology, 2026, 77(3): 213-219. DOI:10.2478/aiht-2026-77-4165.
[5] Emegwa LO. Determinants of sick leave duration following occupational injuries among workers in the county of Gävleborg, Sweden[J]. Occupational Medicine & Health Affairs, 2014, 2(4): 1000176. DOI:10.4172/2329-6879.1000176.
[6] Herrera-Pérez V, Suárez-Cebador M, Salguero-Caparrós F, Pardo-Ferreira MC. Analysis of the average duration of sick leave due to electrical contact in the primary, secondary and tertiary sectors in Spain (2013–2019)[J]. Heliyon, 2023, 9(4): e14750. DOI:10.1016/j.heliyon.2023.e14750.
[7] de las Heras JM, Fontaneda I, Sierra-Medina MJ, Camino MA. Commuting accidents and sickness absence among health and social care workers in Spain: the role of age and accident characteristics[J]. Healthcare, 2026, 14(21): 3709. DOI:10.3390/healthcare14213709.
[8] Rochford HI, Lê AB. Impact of earned sick leave policy on worker wellbeing across industries[J]. Safety and Health at Work, 2025, 16(2): 164-171. DOI:10.1016/j.shaw.2025.01.007.
[9] Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martin-Bustamante M. How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies[J]. Safety Science, 2015, 79: 72-79. DOI:10.1016/j.ssci.2015.05.005.
[10] Merisalu E, Leppälä J, Jakob M, Rautiainen RH. Variation in Eurostat and national statistics of accidents in agriculture[J]. Agronomy Research, 2019, 17(5): 1969-1983. DOI:10.15159/ar.19.190.
[11] Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, et al. Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden[J]. Occupational and Environmental Medicine, 2021, 79(1): 3-9. DOI:10.1136/oemed-2021-107856.
[12] Jacinto C, Guedes Soares C. The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry[J]. Journal of Safety Research, 2008, 39(6): 631-644. DOI:10.1016/j.jsr.2008.10.009.
[13] Coelho DA. European countries social and working conditions association with fatal and non-fatal occupational accidents[C]//Advances in Safety Management and Human Factors. Cham: Springer, 2017: 86-98. DOI:10.1007/978-3-319-60525-8_10.
[14] Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A. Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity[J]. Applied Economics, 2023, 56(24): 2931-2946. DOI:10.1080/00036846.2023.2203458.
[15] Isik V. Fatal occupational injuries in cross-national perspective: panel evidence from 46 countries, 2008–2024[J]. Safety and Health at Work, 2026, 17(4): 521-529. DOI:10.1016/j.shaw.2026.08.006.
[16] Salminen S, Saari J, Saarela KL, Räsänen T. Fatal and non-fatal occupational accidents: identical versus differential causation[J]. Safety Science, 1992, 15(2): 109-118. DOI:10.1016/0925-7535(92)90011-N.
[17] Bellamy LJ. Exploring the relationship between major hazard, fatal and non-fatal accidents through outcomes and causes[J]. Safety Science, 2015, 71: 93-103. DOI:10.1016/j.ssci.2014.02.009.
[18] 李敏, 朱柏坚, 谌庭苇, 贺珊, 施式亮, 鲁义. 近20年重特大化工生产事故统计分析[J]. 中国安全科学学报, 2024, 34(11): 43-50. DOI:10.16265/j.cnki.issn1003-3033.2024.11.0437.
[19] 张圣柱, 韩玉鑫, 魏利军, 吴宗之, 张道斌, 李佳航. 2021—2025年全国化工和危险化学品事故分析[J]. 中国安全科学学报, 2026, 36(10): 29-37. DOI:10.16265/j.cnki.issn1003-3033.2026.10.0751.
[20] 万里, 肖琦. 电力行业人身伤亡事故致因量化分析与防控策略[J]. 中国安全科学学报, 2026, 36(S1): 61-66. DOI:10.16265/j.cnki.issn1003-3033.2026.S1.0010.
[21] von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies[J]. The Lancet, 2007, 370(9596): 1453-1457. DOI:10.1016/S0140-6736(07)61602-X.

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

Note. Coverage ratio = sum of the seven duration bands (D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6, D_GE183_PI) divided by D_GE4. Unspecified duration = residual category (2014 NSP, 2024 UNK) divided by D_GE4. In total, 1,903 (2014) and 1,404 (2024) country-year-sector-severity rows had a non-zero residual; median D_GE4 counts were 59,872 (2014) and 57,978 (2024) in the main samples. The 2014 main sample includes the United Kingdom, which has no 2024 data. T (households) was reportable in 2014 with n = 8 and is excluded from the 2014 main sector reporting and multiplicity family.

### Table 2. National long-term absence share (share21, %) in the main samples, 2014 and 2024

| Group | n | Median | Q1 | Q3 | Mean | Bootstrap 95% CI | Min (country) | Max (country) |
|---|---|---|---|---|---|---|---|---|
| 2014 main sample | 18 | 40.36 | 33.11 | 46.85 | 41.20 | 33.32–46.80 | 0.77 (LV) | 78.72 (BG) |
| 2014 excluding 2014 break-flagged (BE, FR, NL) | 15 | 39.97 | 31.92 | 46.80 | 40.78 | 30.93–46.90 | 0.77 (LV) | 78.72 (BG) |
| 2014 TOTAL denominator (sensitivity) | 18 | 40.05 | 31.93 | 46.79 | 40.51 | 32.25–46.73 | — | — |
| 2024 main sample | 18 | 47.61 | 36.95 | 53.11 | 45.54 | 37.89–51.98 | 23.80 (IE) | 76.01 (BG) |
| 2024 TOTAL denominator (sensitivity) | 18 | 47.42 | 35.03 | 52.86 | 44.89 | 36.60–51.85 | — | — |

Note. share21 = sum of four long bands (D21-M1, M1-3, M3-6, D_GE183_PI) divided by the sum of the seven recorded duration bands (sum7). Bootstrap 95% CI from 2,000 country resamples (seed 20261225). TOTAL denominator = long4 divided by the official reported total; it includes fatal accidents and is not interchangeable with sum7.

### Table 2B. Country-level long-term absence share (share21, %) in the 2014 and 2024 main samples

| Country | 2014 share21 | 2024 share21 | 2014 break flag | Paired sample |
|---|---|---|---|---|
| BE Belgium | 37.21 | 44.67 | yes | yes |
| BG Bulgaria | 78.72 | 76.01 | no | yes |
| CH Switzerland | 38.80 | 40.39 | no | yes |
| DE Germany | — | 27.12 | no | no |
| DK Denmark | 33.73 | 36.02 | no | yes |
| EE Estonia | 56.46 | 53.57 | no | yes |
| ES Spain | 40.75 | 46.99 | no | yes |
| FI Finland | 28.31 | 29.52 | no | yes |
| FR France | 44.33 | 49.70 | yes | yes |
| HR Croatia | — | 59.17 | no | no |
| HU Hungary | 45.06 | — | no | no |
| IE Ireland | 30.93 | 23.80 | no | yes |
| IT Italy | 46.69 | 48.26 | no | yes |
| LU Luxembourg | 39.97 | 39.75 | no | yes |
| LV Latvia | 0.77 | — | no | no |
| MT Malta | 29.98 | 27.55 | no | yes |
| NL Netherlands | 48.39 | 51.72 | yes | yes |
| PL Poland | 61.72 | 54.27 | no | yes |
| PT Portugal | 46.90 | 48.24 | no | yes |
| RO Romania | — | 63.02 | no | no |
| UK United Kingdom | 32.91 | — | no | no |

Note. Country values are long4 divided by sum7 for country TOTAL rows passing the coverage threshold of 0.90 in the respective year. Dashes indicate not in that year's main sample. The paired sample column marks the 15 countries in the main sample in both years.

### Table 3. Within-country change in long-term absence share (share21), 2014 to 2024 (percentage points)

| Group | n | Median | Q1 | Q3 | Bootstrap 95% CI | Up/Down/Equal | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | Min (country) | Max (country) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All common countries | 15 | +1.34 | -2.57 | 2.81 | -2.43 to 3.33 | 9/6/0 | 0.6496 | 0.6577 | 0.5775 | 0.6072 | -7.45 (PL) | +7.46 (BE) |
| Excluding 2014 break-flagged (BE, FR, NL) | 12 | +0.50 | -2.76 | 1.58 | -2.80 to 1.58 | 6/6/0 | 0.4802 | 0.5473 | 1.0000 | 1.0000 | -7.45 (PL) | +6.24 (ES) |
| TOTAL denominator (sensitivity) | 15 | +1.35 | -2.06 | 2.66 | -1.67 to 3.47 | 9/6/0 | 0.5701 | 0.5867 | 0.5775 | 0.6072 | -7.44 (PL) | +7.46 (BE) |

Note. Change = 2024 share21 minus 2014 share21 in the same country. Tests are two-sided: Wilcoxon signed-rank normal approximation with tie correction; sign-flip permutation 20,000 draws on the mean and on the median; exact sign test. Bootstrap 95% CI from 2,000 country resamples (seed 20261225).

### Table 3B. Country-level paired change in long-term absence share, 2014 to 2024 (15 common countries)

| Country | 2014 share21 | 2024 share21 | Change (pp) | 2014 break flag |
|---|---|---|---|---|
| BE Belgium | 37.21 | 44.67 | +7.46 | yes |
| BG Bulgaria | 78.72 | 76.01 | -2.71 | no |
| CH Switzerland | 38.80 | 40.39 | +1.59 | no |
| DK Denmark | 33.73 | 36.02 | +2.28 | no |
| EE Estonia | 56.46 | 53.57 | -2.90 | no |
| ES Spain | 40.75 | 46.99 | +6.24 | no |
| FI Finland | 28.31 | 29.52 | +1.21 | no |
| FR France | 44.33 | 49.70 | +5.36 | yes |
| IE Ireland | 30.93 | 23.80 | -7.13 | no |
| IT Italy | 46.69 | 48.26 | +1.57 | no |
| LU Luxembourg | 39.97 | 39.75 | -0.22 | no |
| MT Malta | 29.98 | 27.55 | -2.43 | no |
| NL Netherlands | 48.39 | 51.72 | +3.33 | yes |
| PL Poland | 61.72 | 54.27 | -7.45 | no |
| PT Portugal | 46.90 | 48.24 | +1.34 | no |

Note. Change computed as 2024 share21 minus 2014 share21; values may differ from the difference of rounded percentages by 0.01 pp.

### Table 4. 2024 sector-level long-term absence share and within-country-year contrast (21 NACE one-digit sections)

| NACE section | n | share21 median (IQR), % | Contrast median (95% CI), pp | Positive/Negative | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 18 | 54.73 (41.73–60.14) | +6.59 (2.80–10.88) | 14/4 | 0.0650 | 0.0902 |
| B Mining and quarrying | 17 | 59.30 (46.28–75.68) | +11.10 (5.88–26.91) | 14/3 | 0.0169 | 0.0646 |
| C Manufacturing | 18 | 44.65 (32.90–52.04) | -1.82 (-3.58 to 1.37) | 6/12 | 0.4290 | 0.4274 |
| D Electricity, gas, steam and air conditioning | 17 | 47.00 (33.33–57.70) | +0.21 (-4.90 to 8.00) | 9/8 | 0.7241 | 1.0000 |
| E Water supply, sewerage, waste management | 18 | 50.16 (30.84–53.87) | +2.27 (-2.72 to 3.06) | 12/6 | 0.8298 | 0.4274 |
| F Construction | 18 | 50.51 (38.17–60.65) | +5.06 (3.13–7.13) | 18/0 | 0.0029 | 0.0154 |
| G Wholesale and retail trade | 18 | 43.66 (36.22–48.68) | -3.92 (-4.82 to -1.60) | 2/16 | 0.0078 | 0.0154 |
| H Transportation and storage | 17 | 48.23 (45.19–57.39) | +4.80 (2.32–6.13) | 15/2 | 0.0078 | 0.0646 |
| I Accommodation and food service | 18 | 38.53 (32.80–43.26) | -6.81 (-10.58 to -4.19) | 1/17 | 0.0029 | 0.0154 |
| J Information and communication | 17 | 50.00 (41.97–64.00) | +3.21 (1.07–6.07) | 14/3 | 0.1974 | 0.2805 |
| K Financial and insurance activities | 17 | 47.37 (38.40–58.30) | +4.38 (-3.57 to 10.81) | 10/7 | 0.4646 | 0.4012 |
| L Real estate activities | 16 | 54.16 (44.32–56.58) | +6.16 (3.03–7.92) | 15/1 | 0.0078 | 0.0194 |
| M Professional, scientific and technical | 17 | 46.95 (40.87–51.04) | -1.15 (-2.97 to 3.48) | 8/9 | 0.9511 | 0.9434 |
| N Administrative and support services | 17 | 45.52 (35.74–51.48) | -1.47 (-3.74 to 0.77) | 5/12 | 0.1974 | 0.4012 |
| O Public administration and defence | 16 | 47.66 (36.32–56.12) | +1.37 (-2.89 to 5.22) | 9/7 | 0.4979 | 0.8031 |
| P Education | 18 | 49.08 (35.24–53.12) | -0.21 (-2.99 to 2.55) | 9/9 | 0.9335 | 0.9961 |
| Q Human health and social work | 18 | 42.43 (31.48–51.31) | -2.58 (-5.60 to -0.75) | 5/13 | 0.0251 | 0.0550 |
| R Arts, entertainment and recreation | 17 | 52.91 (48.71–61.00) | +4.67 (1.83–10.31) | 14/3 | 0.0169 | 0.0646 |
| S Other service activities | 17 | 49.77 (39.30–54.93) | +1.94 (0.29–6.67) | 13/4 | 0.1974 | 0.2805 |
| T Households as employers | 12 | 48.11 (38.78–57.01) | +7.27 (-5.93 to 17.60) | 7/5 | 0.4290 | 0.3590 |
| U Extraterritorial organisations | 11 | 42.50 (0.00–80.36) | -0.23 (-27.55 to 28.01) | 5/6 | 1.0000 | 1.0000 |

Note. n = number of countries with coverage ≥ 0.90 at both the country TOTAL and the section level (minimum n = 10). share21 = long bands / seven-band sum. Contrast = section share21 minus the same country-year national share21 (percentage points), computed only where both the national and the section coverage ratios are ≥ 0.90. Bootstrap 95% CI (2,000 country resamples, seed 20261225). BH q: Benjamini–Hochberg correction across the 21 reportable sections; q values from the Wilcoxon and the permutation median tests are shown separately.

### Table 5. 2014 sector-level long-term absence share and within-country-year contrast (20 reportable NACE one-digit sections)

| NACE section | n | share21 median (IQR), % | Contrast median (95% CI), pp | Positive/Negative | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 17 | 51.73 (41.92–54.84) | +7.73 (4.82–13.61) | 15/2 | 0.0082 | 0.0603 |
| B Mining and quarrying | 15 | 51.80 (45.15–59.93) | +7.96 (4.67–15.44) | 14/1 | 0.0080 | 0.0457 |
| C Manufacturing | 17 | 41.58 (34.76–43.18) | -2.51 (-3.87 to -1.27) | 4/13 | 0.1243 | 0.2681 |
| D Electricity, gas, steam and air conditioning | 17 | 35.53 (26.92–51.19) | -3.00 (-6.81 to 5.56) | 6/11 | 0.4188 | 0.5041 |
| E Water supply, sewerage, waste management | 18 | 40.00 (31.53–48.20) | +1.55 (-2.57 to 2.58) | 11/7 | 0.8891 | 0.4375 |
| F Construction | 16 | 44.02 (40.89–52.82) | +4.79 (2.72–6.57) | 16/0 | 0.0044 | 0.0435 |
| G Wholesale and retail trade | 18 | 37.35 (34.84–42.99) | -3.37 (-5.44 to -0.95) | 3/15 | 0.0329 | 0.0603 |
| H Transportation and storage | 17 | 48.02 (31.90–50.09) | +3.10 (0.11–5.16) | 13/4 | 0.0329 | 0.0603 |
| I Accommodation and food service | 18 | 33.86 (32.00–40.65) | -6.58 (-8.36 to -2.53) | 1/17 | 0.0044 | 0.0435 |
| J Information and communication | 18 | 42.95 (35.94–54.54) | +0.58 (-1.92 to 5.53) | 9/9 | 0.4188 | 0.5717 |
| K Financial and insurance activities | 18 | 40.81 (37.46–46.44) | +1.72 (-2.38 to 6.27) | 11/7 | 0.3065 | 0.4540 |
| L Real estate activities | 17 | 44.49 (33.65–52.17) | +3.14 (-0.90 to 9.48) | 12/5 | 0.1230 | 0.1325 |
| M Professional, scientific and technical | 18 | 41.05 (33.55–45.17) | +0.32 (-2.53 to 2.15) | 10/8 | 0.8891 | 0.8590 |
| N Administrative and support services | 17 | 41.98 (30.37–47.78) | -1.91 (-7.65 to -0.25) | 3/14 | 0.0542 | 0.1325 |
| O Public administration and defence | 14 | 41.17 (27.09–56.63) | -2.49 (-6.30 to 2.72) | 4/10 | 0.3626 | 0.4375 |
| P Education | 17 | 41.75 (33.16–45.00) | -0.09 (-1.85 to 2.86) | 8/9 | 0.9811 | 1.0000 |
| Q Human health and social work | 18 | 39.04 (30.57–48.75) | -1.70 (-5.22 to 1.08) | 7/11 | 0.2216 | 0.3277 |
| R Arts, entertainment and recreation | 17 | 45.90 (35.35–51.57) | +4.66 (-0.50 to 8.46) | 12/5 | 0.0542 | 0.0603 |
| S Other service activities | 17 | 41.22 (35.98–48.42) | +1.68 (-0.83 to 5.04) | 11/6 | 0.0877 | 0.1325 |
| U Extraterritorial organisations | 12 | 48.81 (25.92–100.00) | +6.86 (-8.24 to 45.69) | 7/5 | 0.3065 | 0.4787 |

Note. T (households as employers) had n = 8 in 2014 and is not reportable (below the n ≥ 10 rule) and was outside the BH family: share21 median 57.88% (IQR 47.75–64.81%), contrast +15.72 pp (95% CI 4.55–22.11; 7/1). Section n = 14 to 18 for the 20 reportable sections except T. BH q across the 20 reportable sections.

### Table 6. Sector-level paired change in long-term absence share, 2014 to 2024 (exploratory, percentage points)

| NACE section | n | Median change | Q1 | Q3 | Bootstrap 95% CI | Up/Down/Equal | Wilcoxon p | BH q (Wilcoxon) | n unflagged | Unflagged median | Median sign flip |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 17 | +0.26 | -6.69 | 4.57 | -6.69 to 4.57 | 9/8/0 | 0.5228 | 0.9240 | 13 | -1.99 | yes |
| B Mining and quarrying | 15 | +1.56 | -2.65 | 4.97 | -2.17 to 3.65 | 9/6/0 | 0.5321 | 0.9240 | 13 | +1.56 | no |
| C Manufacturing | 18 | +1.67 | -2.65 | 4.04 | -2.36 to 3.57 | 12/6/0 | 0.2860 | 0.9240 | 14 | +1.29 | no |
| D Electricity, gas, steam and air conditioning | 16 | +2.07 | -5.18 | 5.24 | -5.14 to 5.21 | 9/7/0 | 0.8767 | 0.9588 | 14 | -0.30 | yes |
| E Water supply, sewerage, waste management | 16 | +0.08 | -5.62 | 3.69 | -6.46 to 3.68 | 8/8/0 | 0.7564 | 0.9588 | 12 | -0.67 | yes |
| F Construction | 17 | +1.56 | -0.10 | 2.69 | -0.10 to 2.69 | 12/5/0 | 0.0840 | 0.7982 | 13 | +1.56 | no |
| G Wholesale and retail trade | 17 | +1.21 | -1.76 | 2.22 | -1.76 to 2.22 | 11/6/0 | 0.4925 | 0.9240 | 13 | +0.78 | no |
| H Transportation and storage | 15 | +0.49 | -2.66 | 4.61 | -1.16 to 3.25 | 8/7/0 | 0.7333 | 0.9588 | 12 | +0.15 | no |
| I Accommodation and food service | 16 | +1.28 | -1.49 | 3.41 | -1.39 to 3.48 | 10/6/0 | 0.1961 | 0.9240 | 13 | +0.58 | no |
| J Information and communication | 16 | +0.39 | -4.85 | 5.84 | -4.76 to 5.22 | 8/8/0 | 0.9588 | 0.9588 | 12 | -3.30 | yes |
| K Financial and insurance activities | 17 | +3.82 | -9.21 | 11.56 | -9.21 to 11.56 | 11/6/0 | 0.6192 | 0.9588 | 14 | +1.75 | no |
| L Real estate activities | 16 | -0.85 | -5.74 | 9.61 | -5.76 to 9.44 | 7/9/0 | 0.7960 | 0.9588 | 14 | -2.00 | no |
| M Professional, scientific and technical | 16 | +2.12 | -2.25 | 5.52 | -1.07 to 5.33 | 10/6/0 | 0.4691 | 0.9240 | 13 | +0.83 | no |
| N Administrative and support services | 15 | +2.79 | 1.18 | 5.62 | 0.24–4.87 | 12/3/0 | 0.0199 | 0.3777 | 12 | +3.01 | no |
| O Public administration and defence | 13 | +0.58 | -2.41 | 7.13 | -2.41 to 7.13 | 8/5/0 | 0.3109 | 0.9240 | 10 | +0.06 | no |
| P Education | 16 | +0.33 | -6.72 | 7.27 | -7.00 to 6.80 | 8/8/0 | 0.9588 | 0.9588 | 12 | -3.42 | yes |
| Q Human health and social work | 16 | +0.80 | -2.10 | 1.74 | -1.95 to 1.68 | 9/7/0 | 0.9588 | 0.9588 | 13 | +0.62 | no |
| R Arts, entertainment and recreation | 16 | +2.39 | -3.11 | 4.45 | -2.96 to 4.38 | 11/5/0 | 0.3794 | 0.9240 | 13 | +1.49 | no |
| S Other service activities | 16 | +2.36 | -3.76 | 7.15 | -2.80 to 7.14 | 10/6/0 | 0.5349 | 0.9240 | 12 | +1.68 | no |
| T Households as employers | 9 | +0.43 | -4.22 | 3.41 | -8.33 to 4.33 | 5/4/0 | 0.9528 | — | 7 | +0.43 | no |
| U Extraterritorial organisations | 9 | -7.50 | -25.00 | 0.00 | -37.50 to 15.44 | 2/6/1 | 0.2076 | — | 8 | -10.89 | no |

Note. Paired change among common countries with both-year section coverage ≥ 0.90 (not additionally restricted on country TOTAL coverage, as pre-specified). Exploratory secondary outcome; no multiplicity-adjusted q was below 0.05. Unflagged: excluding the 2014 break-flagged countries BE, EL, FR, NL and NO; median sign flip marks sections whose median change changed sign after exclusion.

### Table 7. Coverage-threshold sensitivity

| Threshold | Eligible 2014/2024 | Median share21 2014/2024 (%) | Reportable sections 2014/2024 | Spearman contrast vs 0.90 (2014/2024) | Common change n | Median change (pp) | Unflagged median change (pp) |
|---|---|---|---|---|---|---|---|
| 0.80 | 23/23 | 44.33/47.64 | 21/21 | 0.9865/0.9750 | 21 | +1.21 | -1.66 |
| 0.85 | 23/20 | 44.33/47.61 | 21/21 | 0.9895/0.9714 | 18 | +1.38 | +0.50 |
| 0.90 (main) | 18/18 | 40.36/47.61 | 20/21 | 1.0000/1.0000 | 15 | +1.34 | +0.50 |
| 0.95 | 15/16 | 40.75/48.25 | 20/21 | 0.9835/0.9100 | 14 | +1.28 | -0.22 |

Note. Spearman rank correlation between the section-level contrast medians under the given threshold and under the 0.90 main threshold. Threshold 0.90 is the pre-specified main analysis. The change sample consists of countries eligible in both years under the given threshold.

### Table 8. Other sensitivity analyses and exploratory two-digit results

Panel A. TOTAL denominator (long4 / official reported TOTAL)

| Item | 2014 | 2024 |
|---|---|---|
| National median share21_total, % | 40.05 | 47.42 |
| National median share21_total IQR, % | 31.93–46.79 | 35.03–52.86 |
| Change median (common 15), pp | — | +1.35 (CI -1.67 to 3.47; 9/6; p = 0.5701) |
| Section contrast ranking Spearman vs sum7 | 0.9925 | 0.9883 |
| 2024 contrast top five | — | B +11.00; T +6.72; L +6.06; A +5.34; R +4.72 |
| 2024 contrast bottom five | — | I -6.79; G -3.72; Q -2.07; C -1.68; N -1.17 |

Panel B. Unspecified-duration thresholds (10%, 20%, 25%)

| Threshold | 2014 countries | 2024 countries | 2014 median share21 (%) | 2024 median share21 (%) | 2024 reportable sections |
|---|---|---|---|---|---|
| 10% | 18 | 18 | 40.36 | 47.61 | 21 |
| 20% | 18 | 18 | 40.36 | 47.61 | 21 |
| 25% | 18 | 18 | 40.36 | 47.61 | 21 |

Note. In the main sample the unspecified-duration share is small (maximum 9.33% in LV 2014 and 7.02% in DK 2024), so thresholds of 10%, 20% and 25% do not change the sample or the results; section contrast Spearman vs the main analysis is 1.0000 under all three thresholds.

Panel C. 2014 break-in-series flag sensitivity

| Item | Value |
|---|---|
| 2014 national median excluding BE, FR, NL (n = 15) | 39.97% |
| 2014 section contrast Spearman vs primary | 0.9575 |
| 2014 contrast top five | U +9.85 (n=10); B +7.96 (n=13); A +7.88 (n=14); R +4.77 (n=14); F +4.62 (n=13) |
| 2014 contrast bottom five | I -7.58 (n=15); G -3.48 (n=15); D -3.00 (n=15); Q -2.96 (n=15); O -2.95 (n=11) |
| Sections with median change sign flip after exclusion | A, D, E, J, P |

Panel D. Small counts and exploratory two-digit NACE (2024)

| Item | Value |
|---|---|
| National median D_GE4 | 59,872 (2014); 57,978 (2024) |
| 2024 sections with median D_GE4 < 20 | U only (median 4.0; 9/11 countries < 20; 7/11 < 10) |
| Two-digit NACE codes reportable / total | 65 / 90 |
| Top five two-digit codes (median share21) | A02 56.05% (n=15); F42 55.42% (n=18); L68 54.16% (n=12); A01 53.78% (n=17); R93 53.62% (n=14) |
| Bottom five two-digit codes (median share21) | N78 38.55% (n=15); I56 36.92% (n=18); Q88 36.82% (n=15); M75 32.21% (n=11); H51 31.11% (n=11) |
| Two-digit median share21 range | 31.11%–56.05% |

Panel E. EU27_2020 aggregate (descriptive external benchmark, population-weighted; not a country-level observation)

| Item | 2014 | 2024 |
|---|---|---|
| D_GE4 count | 3,031,648 | 2,780,969 |
| Seven-band sum | 2,059,348 | 2,669,432 |
| Coverage ratio | 0.6793 | 0.9599 |
| share21 | 44.08% | 41.92% |

Note. The EU27_2020 aggregate is population-weighted and mixes countries with different reporting completeness; in 2014 its coverage ratio was 0.6793. It is shown only as an external reference and cannot replace the within-country paired comparison. Two-digit NACE results are exploratory and not part of the main tables.

---

## Figure legends

**Figure 1.** Sample coverage, reporting completeness and break flags, 2014 and 2024. Panel A: number of countries in the main sample (coverage ratio ≥ 0.90) and below 0.90 in 2014 and 2024. Panel B: unspecified-duration share (NSP 2014, UNK 2024, share of D_GE4) by country-year, with main-sample countries marked and the 10% and 20% reference lines. Source data: Figure1_source.csv.

**Figure 2.** National long-term absence share (share21) in the 2014 and 2024 main samples. Country values with paired lines for the 15 common countries, median and interquartile range for each year, and the three 2014 break-flagged countries marked. Source data: Figure2_source.csv.

**Figure 3.** Within-country change in long-term absence share (share21) from 2014 to 2024 for the 15 common countries (percentage points), with the three 2014 break-flagged countries marked and the median of the 12 unflagged countries shown. Source data: Figure3_source.csv.

**Figure 4.** Sector-level long-term absence share (share21) in 2024. Panel A: median and interquartile range across countries for the 21 NACE one-digit sections. Panel B: number of eligible countries by section. Source data: Figure4_source.csv.

**Figure 5.** Sector-level within-country-year contrast in 2024 and its 2014 comparison. Panel A: contrast median with bootstrap 95% confidence interval for the 21 sections (2024), filled markers where the interval excludes zero. Panel B: 2014 versus 2024 contrast medians for the 20 common reportable sections with the 45-degree line. Source data: Figure5_source.csv.


---

*Internal working draft. Numbers traceable to `阶段2-Eurostat缺勤时长行业/results_stage2.json` and `absence_industry_panel.csv`; see Numbers_traceability.md and check_numbers_v01.py. The EU27 aggregate benchmark is recomputed from the stage-1 cache JSON.*
