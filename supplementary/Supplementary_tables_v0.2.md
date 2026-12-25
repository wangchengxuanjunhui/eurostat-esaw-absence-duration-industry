# Supplementary tables v0.2 (round-013 candidate 1, Eurostat ESAW hsw_n2_04)

Companion to `Manuscript_draft_v0.2.md`. Table S1 is a separate CSV file. Table S2 lists the full test results for the primary contrasts and paired changes, including the secondary sign-flip permutation and exact sign tests that are summarised in the main text.

## Table S1. Country-year-sector eligible rows for 2014 and 2024

File: `Table_S1_country_year_sector_v0.2.csv` (696 rows: 344 in 2014 and 352 in 2024). Eligible rows are country-year-sectors with country TOTAL coverage ≥ 0.90 and section coverage ≥ 0.90. Columns: sum7, long4, share21_pct, coverage_ratio, conventional_contrast_pp (section share21 minus same country-year national share21), rest_share21_pct (pooled share21 of the other 20 sections in the same country-year), rest_contrast_pp (section share21 minus rest_share21_pct), flag_b_nace (2014 break flag).

## Table S2. Test results for paired contrasts and paired changes

### Panel A. National paired change 2014 to 2024 (share21, percentage points)

| Group | n | Median | Bootstrap 95% CI | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p |
|---|---|---|---|---|---|---|---|
| All common countries | 15 | +1.34 | -2.43 to 3.33 | 0.649563 | 0.657717 | 0.577521 | 0.607239 |
| Excluding 2014 break-flagged (BE, FR, NL) | 12 | +0.50 | -2.80 to 1.58 | 0.480177 | 0.547323 | 1.000000 | 1.000000 |
| TOTAL denominator (sensitivity) | 15 | +1.35 | -1.67 to 3.47 | 0.570061 | 0.586721 | 0.577521 | 0.607239 |

### Panel B. Rest-of-industry contrast tests, 2024 (percentage points)

| NACE section | n | Rest median | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 18 | +6.85 | 0.024907 | 0.055197 | 0.038648 | 0.030884 | 0.0581 | 0.0902 |
| B Mining and quarrying | 17 | +11.18 | 0.005618 | 0.007450 | 0.022149 | 0.012726 | 0.0169 | 0.0646 |
| C Manufacturing | 18 | -2.14 | 0.327144 | 0.349833 | 0.371231 | 0.237885 | 0.4646 | 0.4872 |
| D Electricity, gas, steam and air conditioning | 17 | -0.24 | 0.619154 | 0.633818 | 1.000000 | 1.000000 | 0.7648 | 1.0000 |
| E Water supply, sewerage, waste management | 18 | +2.40 | 0.711250 | 0.733413 | 0.322384 | 0.237885 | 0.8298 | 0.4513 |
| F Construction | 18 | +6.13 | 0.000196 | 0.000050 | 0.001750 | <0.0001 | 0.0029 | 0.0154 |
| G Wholesale and retail trade | 18 | -4.40 | 0.001847 | 0.000800 | 0.002200 | 0.001312 | 0.0078 | 0.0154 |
| H Transportation and storage | 17 | +5.21 | 0.001397 | 0.000750 | 0.021849 | 0.000275 | 0.0073 | 0.0646 |
| I Accommodation and food service | 18 | -7.14 | 0.000276 | 0.000050 | 0.002100 | 0.000145 | 0.0029 | 0.0154 |
| J Information and communication | 17 | +3.39 | 0.092860 | 0.172641 | 0.146943 | 0.012726 | 0.1950 | 0.2805 |
| K Financial and insurance activities | 17 | +4.44 | 0.331832 | 0.309635 | 0.267437 | 0.629059 | 0.4646 | 0.4012 |
| L Real estate activities | 16 | +6.21 | 0.001123 | 0.000400 | 0.003700 | 0.000519 | 0.0073 | 0.0194 |
| M Professional, scientific and technical | 17 | -1.10 | 0.943392 | 0.649968 | 0.808660 | 1.000000 | 0.9906 | 0.9989 |
| N Administrative and support services | 17 | -1.63 | 0.123929 | 0.150042 | 0.265237 | 0.143463 | 0.2169 | 0.4012 |
| O Public administration and defence | 16 | +1.19 | 0.469113 | 0.299935 | 0.894105 | 1.000000 | 0.6157 | 1.0000 |
| P Education | 18 | -0.20 | 0.913301 | 0.819709 | 1.000000 | 1.000000 | 0.9906 | 1.0000 |
| Q Human health and social work | 18 | -2.93 | 0.008419 | 0.006700 | 0.012949 | 0.030884 | 0.0221 | 0.0544 |
| R Arts, entertainment and recreation | 17 | +4.78 | 0.005618 | 0.004200 | 0.024599 | 0.012726 | 0.0169 | 0.0646 |
| S Other service activities | 17 | +1.96 | 0.112779 | 0.451477 | 0.141843 | 0.049042 | 0.2153 | 0.2805 |
| T Households as employers | 12 | +7.32 | 0.272095 | 0.552622 | 0.205140 | 0.774414 | 0.4395 | 0.3590 |
| U Extraterritorial organisations | 11 | -0.23 | 1.000000 | 0.981351 | 1.000000 | 1.000000 | 1.0000 | 1.0000 |

### Panel C. Rest-of-industry contrast tests, 2014 (percentage points)

| NACE section | n | Rest median | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 17 | +8.21 | 0.001397 | 0.000500 | 0.004150 | 0.002350 | 0.0073 | 0.0290 |
| B Mining and quarrying | 15 | +7.96 | 0.001470 | 0.000400 | 0.006850 | 0.000977 | 0.0073 | 0.0343 |
| C Manufacturing | 17 | -3.91 | 0.044234 | 0.027399 | 0.066897 | 0.049042 | 0.0885 | 0.1216 |
| D Electricity, gas, steam and air conditioning | 17 | -3.10 | 0.355959 | 0.589771 | 0.428479 | 0.332306 | 0.4449 | 0.5356 |
| E Water supply, sewerage, waste management | 18 | +1.62 | 0.810697 | 0.829109 | 0.306235 | 0.480682 | 0.8534 | 0.4711 |
| F Construction | 16 | +5.52 | 0.000438 | 0.000100 | 0.004350 | <0.0001 | 0.0044 | 0.0290 |
| G Wholesale and retail trade | 18 | -3.75 | 0.009563 | 0.008150 | 0.012299 | 0.007538 | 0.0329 | 0.0492 |
| H Transportation and storage | 17 | +3.70 | 0.009882 | 0.007300 | 0.021099 | 0.049042 | 0.0329 | 0.0603 |
| I Accommodation and food service | 18 | -7.06 | 0.000386 | 0.000150 | 0.002200 | 0.000145 | 0.0044 | 0.0290 |
| J Information and communication | 18 | +0.35 | 0.395752 | 0.150942 | 0.802910 | 1.000000 | 0.4656 | 0.8590 |
| K Financial and insurance activities | 18 | +1.49 | 0.214537 | 0.174991 | 0.473426 | 0.480682 | 0.3065 | 0.5570 |
| L Real estate activities | 17 | +2.71 | 0.055213 | 0.653817 | 0.066147 | 0.143463 | 0.1004 | 0.1216 |
| M Professional, scientific and technical | 18 | +0.39 | 0.810697 | 0.732613 | 0.816009 | 0.814529 | 0.8534 | 0.8590 |
| N Administrative and support services | 17 | -1.80 | 0.016822 | 0.017649 | 0.064947 | 0.012726 | 0.0481 | 0.1216 |
| O Public administration and defence | 14 | -2.95 | 0.330536 | 0.289586 | 0.387481 | 0.423950 | 0.4407 | 0.5166 |
| P Education | 17 | -0.11 | 0.981117 | 0.778311 | 1.000000 | 1.000000 | 0.9811 | 1.0000 |
| Q Human health and social work | 18 | -1.92 | 0.156955 | 0.147393 | 0.142443 | 0.480682 | 0.2616 | 0.2374 |
| R Arts, entertainment and recreation | 17 | +4.73 | 0.021682 | 0.036048 | 0.019549 | 0.143463 | 0.0542 | 0.0603 |
| S Other service activities | 17 | +1.73 | 0.039474 | 0.015099 | 0.066247 | 0.629059 | 0.0877 | 0.1216 |
| U Extraterritorial organisations | 12 | +7.01 | 0.209427 | 0.197740 | 0.382931 | 0.774414 | 0.3065 | 0.5166 |
| T Households as employers (not reportable) | 8 | +15.87 | 0.017290 | 0.015099 | 0.065247 | 0.070312 | — | — |

### Panel D. Unified-sample sector-level paired change 2014 to 2024 (exploratory, percentage points)

| NACE section | n | Median change | Wilcoxon p | Permutation mean p | Permutation median p | Sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A Agriculture, forestry and fishing | 15 | +0.26 | 0.570061 | 0.577271 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| B Mining and quarrying | 13 | +2.35 | 0.345448 | 0.862907 | 0.344083 | 0.266846 | 0.9250 | 0.9239 |
| C Manufacturing | 15 | +1.40 | 0.172848 | 0.135993 | 0.575621 | 0.301758 | 0.9250 | 0.9239 |
| D Electricity, gas, steam and air conditioning | 14 | +3.08 | 0.432626 | 0.599920 | 0.425479 | 0.423950 | 0.9250 | 0.9239 |
| E Water supply, sewerage, waste management | 15 | -0.53 | 0.649563 | 0.703165 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| F Construction | 15 | +1.56 | 0.172848 | 0.222789 | 0.224139 | 0.301758 | 0.9250 | 0.9239 |
| G Wholesale and retail trade | 15 | +1.12 | 0.733271 | 0.901405 | 0.579571 | 0.607239 | 0.9250 | 0.9239 |
| H Transportation and storage | 14 | +0.15 | 0.875291 | 0.929454 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| I Accommodation and food service | 15 | +1.40 | 0.211476 | 0.246938 | 0.386731 | 0.607239 | 0.9250 | 0.9239 |
| J Information and communication | 15 | -2.87 | 0.909561 | 0.447778 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| K Financial and insurance activities | 15 | +4.77 | 0.280531 | 0.520724 | 0.222789 | 0.118469 | 0.9250 | 0.9239 |
| L Real estate activities | 14 | -0.85 | 0.924978 | 0.781061 | 0.882506 | 0.790527 | 0.9250 | 1.0000 |
| M Professional, scientific and technical | 15 | +1.55 | 0.570061 | 0.632918 | 0.383831 | 0.607239 | 0.9250 | 0.9239 |
| N Administrative and support services | 14 | +2.89 | 0.030327 | 0.100045 | 0.040048 | 0.057373 | 0.5762 | 0.7609 |
| O Public administration and defence | 13 | +0.58 | 0.310897 | 0.292835 | 0.549273 | 0.581055 | 0.9250 | 0.9239 |
| P Education | 15 | -0.48 | 0.909561 | 0.941703 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| Q Human health and social work | 15 | +0.98 | 0.909561 | 0.452877 | 0.788761 | 0.607239 | 0.9250 | 1.0000 |
| R Arts, entertainment and recreation | 15 | +1.49 | 0.495521 | 0.622869 | 0.574971 | 0.301758 | 0.9250 | 0.9239 |
| S Other service activities | 15 | +2.00 | 0.776425 | 0.732563 | 0.583521 | 0.607239 | 0.9250 | 0.9239 |
| T Households as employers | 8 | +1.75 | 0.575403 | 0.888956 | 0.493875 | 0.726562 | — | — |
| U Extraterritorial organisations | 8 | -5.34 | 0.398025 | 0.358182 | 0.528824 | 0.453125 | — | — |

Note. Bootstrap 95% CI from 2,000 country resamples (seed 20261225). Wilcoxon signed-rank normal approximation with tie correction; sign-flip permutation 20,000 draws; exact two-sided sign test. BH q computed across the reportable sections: 21 in 2024, 20 in 2014, and 19 under the unified change rule. The main text retains the Wilcoxon test and BH q as the primary paired test; the permutation and sign tests are secondary checks.
