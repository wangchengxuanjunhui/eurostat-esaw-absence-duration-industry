# Additional file 1. Supplementary tables for the v5 manuscript (Injury Epidemiology submission)

> Companion to `Manuscript_en_v5_InjuryEpidemiology.md` (English v5, Gate B v4 wording revision prepared 2026-12-28 under the rejection-handling lane R-01; supersedes Manuscript_en_v4_InjuryEpidemiology.md). This file contains Supplementary Tables S1 to S9, including the STROBE checklist as Table S8. Main text tables are Tables 1 to 6 and main figures are Figures 1 to 5.
> Frozen sources: `../阶段2-Eurostat缺勤时长行业/absence_industry_panel.csv` (1,342 rows), `../阶段2-Eurostat缺勤时长行业/results_stage2.json`, `../阶段2-Eurostat缺勤时长行业/results_v02_addendum.json`, `upgrade_U1_partial_bounds.json`, `upgrade_U2_burden_conversion.json`, `upgrade_U7_flag_rest_sensitivity.json`, `../阶段1-Eurostat缺勤时长行业/_cache/hsw_n2_04_NR_all_2024.json` (two-digit codes), and `STROBE_checklist_v5.md`.
> Definitions: share21 = long4 / sum7, where long4 = D21-M1 + M1-3 + M3-6 + D_GE183_PI and sum7 is the sum of the seven duration bands D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI. Coverage ratio = sum7 / D_GE4. Main sample: country-year coverage at least 0.90. Rest-of-industry contrast = section share21 minus the pooled share21 of the other 20 sections in the same country-year. 2014 break-in-series flag = b. All values are proportions of recorded non-fatal accidents, not incidence rates or individual risks; the analysis is descriptive and ecological.
> Build script: `build_additional_file_v5.py`; STROBE anchor check: `verify_strobe_v5.py`.

## Supplementary Table S1. Country-level long-term absence share (share21, %) in the 2014 and 2024 main samples, with break-flag and paired-sample markers

| Country | 2014 share21 (%) | 2014 break flag | 2024 share21 (%) | 2024 break flag | Paired in both years (n = 15) |
|---|---|---|---|---|---|
| BE | 37.21 | b | 44.67 | no | yes |
| BG | 78.72 | no | 76.01 | no | yes |
| CH | 38.80 | no | 40.39 | no | yes |
| DE | — | — | 27.12 | no | no |
| DK | 33.73 | no | 36.02 | no | yes |
| EE | 56.46 | no | 53.57 | no | yes |
| ES | 40.75 | no | 46.99 | no | yes |
| FI | 28.31 | no | 29.52 | no | yes |
| FR | 44.33 | b | 49.70 | no | yes |
| HR | — | — | 59.17 | no | no |
| HU | 45.06 | no | — | — | no |
| IE | 30.93 | no | 23.80 | no | yes |
| IT | 46.69 | no | 48.26 | no | yes |
| LU | 39.97 | no | 39.75 | no | yes |
| LV | 0.77 | no | — | — | no |
| MT | 29.98 | no | 27.55 | no | yes |
| NL | 48.39 | b | 51.72 | no | yes |
| PL | 61.72 | no | 54.27 | no | yes |
| PT | 46.90 | no | 48.24 | no | yes |
| RO | — | — | 63.02 | no | no |
| UK | 32.91 | no | — | — | no |

Note. Country-level TOTAL rows from Eurostat ESAW hsw_n2_04; share21 = sum of the four long duration bands (D21-M1, M1-3, M3-6, D_GE183_PI) divided by the seven-band sum (sum7). Main sample = country-year with coverage ratio (sum7/D_GE4) at least 0.90. "b" = 2014 break-in-series flag; no flag was present in 2024. "Paired" marks the 15 countries in the main sample in both years. — = not in the main sample for that year. The 21 countries shown are the union of the 18 countries in the 2014 main sample and the 18 countries in the 2024 main sample.

## Supplementary Table S2. Country-level paired change in long-term absence share, 2014 to 2024 (15 common countries)

| Country | 2014 share21 (%) | 2024 share21 (%) | Change (pp) | 2014 break flag |
|---|---|---|---|---|
| BE | 37.21 | 44.67 | +7.46 | b |
| BG | 78.72 | 76.01 | -2.71 | no |
| CH | 38.80 | 40.39 | +1.59 | no |
| DK | 33.73 | 36.02 | +2.28 | no |
| EE | 56.46 | 53.57 | -2.90 | no |
| ES | 40.75 | 46.99 | +6.24 | no |
| FI | 28.31 | 29.52 | +1.21 | no |
| FR | 44.33 | 49.70 | +5.36 | b |
| IE | 30.93 | 23.80 | -7.13 | no |
| IT | 46.69 | 48.26 | +1.57 | no |
| LU | 39.97 | 39.75 | -0.22 | no |
| MT | 29.98 | 27.55 | -2.43 | no |
| NL | 48.39 | 51.72 | +3.33 | b |
| PL | 61.72 | 54.27 | -7.45 | no |
| PT | 46.90 | 48.24 | +1.34 | no |

Note. Change = 2024 share21 minus 2014 share21 in the same country, in percentage points. Under the main specification excluding the three 2014 break-flagged countries (BE, FR, NL; n = 12), the median change was +0.50 pp (6 increased, 6 decreased; bootstrap 95% CI −2.80 to 1.58; Wilcoxon p = 0.4802). In the sensitivity analysis including all 15 common countries, the median change was +1.34 pp (9 increased, 6 decreased; bootstrap 95% CI −2.43 to 3.33; Wilcoxon p = 0.6496; Supplementary Table S4).

## Supplementary Table S3. Partial identification bounds for countries outside the main sample

| Year | Country | Coverage ratio | Point share21 (%) | Lower bound (%) | Upper bound (%) | Width (pp) | Residual n | sum7 | long4 |
|---|---|---|---|---|---|---|---|---|---|
| 2014 | AT | 0.8934 | 30.94 | 27.65 | 38.31 | 10.66 | 6,975 | 58,443 | 18,085 |
| 2014 | CY | 0.6553 | 45.32 | 29.70 | 64.17 | 34.47 | 556 | 1,057 | 479 |
| 2014 | CZ | 0.4480 | 53.45 | 23.95 | 79.15 | 55.20 | 23,353 | 18,953 | 10,131 |
| 2014 | DE | 0.0000 | undefined | 0.00 | 100.00 | 100.00 | 902,892 | 0 | 0 |
| 2014 | EL | 0.8751 | 62.50 | 54.69 | 67.18 | 12.49 | 426 | 2,984 | 1,865 |
| 2014 | HR | 0.0000 | undefined | 0.00 | 100.00 | 100.00 | 11,669 | 0 | 0 |
| 2014 | IS | 0.2091 | 38.49 | 8.05 | 87.14 | 79.09 | 953 | 252 | 97 |
| 2014 | LT | 0.8702 | 69.54 | 60.51 | 73.49 | 12.98 | 405 | 2,715 | 1,888 |
| 2014 | NO | 0.0000 | undefined | 0.00 | 100.00 | 100.00 | 10,108 | 0 | 0 |
| 2014 | RO | 0.8905 | 70.87 | 63.10 | 74.06 | 10.95 | 372 | 3,024 | 2,143 |
| 2014 | SE | 0.4695 | 53.99 | 25.35 | 78.40 | 53.05 | 18,726 | 16,572 | 8,947 |
| 2014 | SI | 0.8796 | 49.29 | 43.36 | 55.40 | 12.04 | 1,483 | 10,831 | 5,339 |
| 2014 | SK | 0.7706 | 67.25 | 51.82 | 74.77 | 22.94 | 1,962 | 6,590 | 4,432 |
| 2024 | AT | 0.8853 | 32.38 | 28.66 | 40.13 | 11.47 | 6,432 | 49,627 | 16,067 |
| 2024 | CY | 0.7205 | 45.01 | 32.42 | 60.38 | 27.95 | 369 | 951 | 428 |
| 2024 | CZ | 0.4554 | 48.09 | 21.90 | 76.36 | 54.46 | 19,537 | 16,337 | 7,857 |
| 2024 | EL | 0.8890 | 66.09 | 58.76 | 69.85 | 11.10 | 585 | 4,686 | 3,097 |
| 2024 | HU | 0.8044 | 30.01 | 24.14 | 43.70 | 19.56 | 5,123 | 21,067 | 6,322 |
| 2024 | IS | 0.6066 | 24.52 | 14.87 | 54.22 | 39.34 | 574 | 885 | 217 |
| 2024 | LT | 0.8101 | 59.89 | 48.52 | 67.50 | 18.99 | 614 | 2,620 | 1,569 |
| 2024 | LV | 0.4849 | 0.72 | 0.35 | 51.86 | 51.51 | 1,180 | 1,111 | 8 |
| 2024 | NO | 0.0000 | undefined | 0.00 | 100.00 | 100.00 | 18,885 | 0 | 0 |
| 2024 | SE | 0.6325 | 51.79 | 32.76 | 69.51 | 36.75 | 18,901 | 32,535 | 16,851 |
| 2024 | SI | 0.8356 | 47.64 | 39.80 | 56.24 | 16.44 | 2,280 | 11,588 | 5,520 |
| 2024 | SK | 0.6491 | 66.20 | 42.97 | 78.06 | 35.09 | 2,855 | 5,281 | 3,496 |

Note. Countries with valid data but country TOTAL coverage ratio (sum7/D_GE4) below 0.90 (compared at four decimals), shown for 2014 and 2024. Lower bound = long4/(sum7 + residual_n); upper bound = (long4 + residual_n)/(sum7 + residual_n); width = residual_n/(sum7 + residual_n) in percentage points. When sum7 = 0 the point share is undefined and the bounds span 0 to 100%. Bounds are worst-case partial identification bounds, not confidence intervals. Source: upgrade_U1_partial_bounds.json.

## Supplementary Table S4. Sign-flip permutation and exact sign tests for national and sector-level contrasts and paired changes

Panel A. National paired change 2014 to 2024 (share21, percentage points)

| Group | n | Median | Bootstrap 95% CI | Wilcoxon p | Permutation mean p | Permutation median p | Exact sign test p |
|---|---|---|---|---|---|---|---|
| Excluding 2014 break-flagged (BE, FR, NL) — main specification | 12 | +0.50 | -2.80 to 1.58 | 0.480177 | 0.547323 | 1.000000 | 1.000000 |
| All common countries — sensitivity | 15 | +1.34 | -2.43 to 3.33 | 0.649563 | 0.657717 | 0.577521 | 0.607239 |
| TOTAL denominator (sensitivity) | 15 | +1.35 | -1.67 to 3.47 | 0.570061 | 0.586721 | 0.577521 | 0.607239 |

Panel B. Rest-of-industry contrast tests, 2024 (percentage points)

| NACE section | n | Median | Wilcoxon p | Permutation mean p | Permutation median p | Exact sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A | 18 | +6.85 | 0.024907 | 0.055197 | 0.038648 | 0.030884 | 0.0581 | 0.0902 |
| B | 17 | +11.18 | 0.005618 | 0.007450 | 0.022149 | 0.012726 | 0.0169 | 0.0646 |
| C | 18 | -2.14 | 0.327144 | 0.349833 | 0.371231 | 0.237885 | 0.4646 | 0.4872 |
| D | 17 | -0.24 | 0.619154 | 0.633818 | 1.000000 | 1.000000 | 0.7648 | 1.0000 |
| E | 18 | +2.40 | 0.711250 | 0.733413 | 0.322384 | 0.237885 | 0.8298 | 0.4513 |
| F | 18 | +6.13 | 0.000196 | <0.0001 | 0.001750 | <0.0001 | 0.0029 | 0.0154 |
| G | 18 | -4.40 | 0.001847 | 0.000800 | 0.002200 | 0.001312 | 0.0078 | 0.0154 |
| H | 17 | +5.21 | 0.001397 | 0.000750 | 0.021849 | 0.000275 | 0.0073 | 0.0646 |
| I | 18 | -7.14 | 0.000276 | <0.0001 | 0.002100 | 0.000145 | 0.0029 | 0.0154 |
| J | 17 | +3.39 | 0.092860 | 0.172641 | 0.146943 | 0.012726 | 0.1950 | 0.2805 |
| K | 17 | +4.44 | 0.331832 | 0.309635 | 0.267437 | 0.629059 | 0.4646 | 0.4012 |
| L | 16 | +6.21 | 0.001123 | 0.000400 | 0.003700 | 0.000519 | 0.0073 | 0.0194 |
| M | 17 | -1.10 | 0.943392 | 0.649968 | 0.808660 | 1.000000 | 0.9906 | 0.9989 |
| N | 17 | -1.63 | 0.123929 | 0.150042 | 0.265237 | 0.143463 | 0.2169 | 0.4012 |
| O | 16 | +1.19 | 0.469113 | 0.299935 | 0.894105 | 1.000000 | 0.6157 | 1.0000 |
| P | 18 | -0.20 | 0.913301 | 0.819709 | 1.000000 | 1.000000 | 0.9906 | 1.0000 |
| Q | 18 | -2.93 | 0.008419 | 0.006700 | 0.012949 | 0.030884 | 0.0221 | 0.0544 |
| R | 17 | +4.78 | 0.005618 | 0.004200 | 0.024599 | 0.012726 | 0.0169 | 0.0646 |
| S | 17 | +1.96 | 0.112779 | 0.451477 | 0.141843 | 0.049042 | 0.2153 | 0.2805 |
| T | 12 | +7.32 | 0.272095 | 0.552622 | 0.205140 | 0.774414 | 0.4395 | 0.3590 |
| U | 11 | -0.23 | 1.000000 | 0.981351 | 1.000000 | 1.000000 | 1.0000 | 1.0000 |

Panel C. Rest-of-industry contrast tests, 2014 (percentage points)

| NACE section | n | Median | Wilcoxon p | Permutation mean p | Permutation median p | Exact sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A | 17 | +8.21 | 0.001397 | 0.000500 | 0.004150 | 0.002350 | 0.0073 | 0.0290 |
| B | 15 | +7.96 | 0.001470 | 0.000400 | 0.006850 | 0.000977 | 0.0073 | 0.0343 |
| C | 17 | -3.91 | 0.044234 | 0.027399 | 0.066897 | 0.049042 | 0.0885 | 0.1216 |
| D | 17 | -3.10 | 0.355959 | 0.589771 | 0.428479 | 0.332306 | 0.4449 | 0.5356 |
| E | 18 | +1.62 | 0.810697 | 0.829109 | 0.306235 | 0.480682 | 0.8534 | 0.4711 |
| F | 16 | +5.52 | 0.000438 | 0.000100 | 0.004350 | <0.0001 | 0.0044 | 0.0290 |
| G | 18 | -3.75 | 0.009563 | 0.008150 | 0.012299 | 0.007538 | 0.0329 | 0.0492 |
| H | 17 | +3.70 | 0.009882 | 0.007300 | 0.021099 | 0.049042 | 0.0329 | 0.0603 |
| I | 18 | -7.06 | 0.000386 | 0.000150 | 0.002200 | 0.000145 | 0.0044 | 0.0290 |
| J | 18 | +0.35 | 0.395752 | 0.150942 | 0.802910 | 1.000000 | 0.4656 | 0.8590 |
| K | 18 | +1.49 | 0.214537 | 0.174991 | 0.473426 | 0.480682 | 0.3065 | 0.5570 |
| L | 17 | +2.71 | 0.055213 | 0.653817 | 0.066147 | 0.143463 | 0.1004 | 0.1216 |
| M | 18 | +0.39 | 0.810697 | 0.732613 | 0.816009 | 0.814529 | 0.8534 | 0.8590 |
| N | 17 | -1.80 | 0.016822 | 0.017649 | 0.064947 | 0.012726 | 0.0481 | 0.1216 |
| O | 14 | -2.95 | 0.330536 | 0.289586 | 0.387481 | 0.423950 | 0.4407 | 0.5166 |
| P | 17 | -0.11 | 0.981117 | 0.778311 | 1.000000 | 1.000000 | 0.9811 | 1.0000 |
| Q | 18 | -1.92 | 0.156955 | 0.147393 | 0.142443 | 0.480682 | 0.2616 | 0.2374 |
| R | 17 | +4.73 | 0.021682 | 0.036048 | 0.019549 | 0.143463 | 0.0542 | 0.0603 |
| S | 17 | +1.73 | 0.039474 | 0.015099 | 0.066247 | 0.629059 | 0.0877 | 0.1216 |
| T (not reportable) | 8 | +15.87 | 0.017290 | 0.015099 | 0.065247 | 0.070312 | — | — |
| U | 12 | +7.01 | 0.209427 | 0.197740 | 0.382931 | 0.774414 | 0.3065 | 0.5166 |

Panel D. Unified-sample sector-level paired change tests, 2014 to 2024 (exploratory; percentage points)

| NACE section | n | Median change | Wilcoxon p | Permutation mean p | Permutation median p | Exact sign test p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A | 15 | +0.26 | 0.570061 | 0.577271 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| B | 13 | +2.35 | 0.345448 | 0.862907 | 0.344083 | 0.266846 | 0.9250 | 0.9239 |
| C | 15 | +1.40 | 0.172848 | 0.135993 | 0.575621 | 0.301758 | 0.9250 | 0.9239 |
| D | 14 | +3.08 | 0.432626 | 0.599920 | 0.425479 | 0.423950 | 0.9250 | 0.9239 |
| E | 15 | -0.53 | 0.649563 | 0.703165 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| F | 15 | +1.56 | 0.172848 | 0.222789 | 0.224139 | 0.301758 | 0.9250 | 0.9239 |
| G | 15 | +1.12 | 0.733271 | 0.901405 | 0.579571 | 0.607239 | 0.9250 | 0.9239 |
| H | 14 | +0.15 | 0.875291 | 0.929454 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| I | 15 | +1.40 | 0.211476 | 0.246938 | 0.386731 | 0.607239 | 0.9250 | 0.9239 |
| J | 15 | -2.87 | 0.909561 | 0.447778 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| K | 15 | +4.77 | 0.280531 | 0.520724 | 0.222789 | 0.118469 | 0.9250 | 0.9239 |
| L | 14 | -0.85 | 0.924978 | 0.781061 | 0.882506 | 0.790527 | 0.9250 | 1.0000 |
| M | 15 | +1.55 | 0.570061 | 0.632918 | 0.383831 | 0.607239 | 0.9250 | 0.9239 |
| N | 14 | +2.89 | 0.030327 | 0.100045 | 0.040048 | 0.057373 | 0.5762 | 0.7609 |
| O | 13 | +0.58 | 0.310897 | 0.292835 | 0.549273 | 0.581055 | 0.9250 | 0.9239 |
| P | 15 | -0.48 | 0.909561 | 0.941703 | 1.000000 | 1.000000 | 0.9250 | 1.0000 |
| Q | 15 | +0.98 | 0.909561 | 0.452877 | 0.788761 | 0.607239 | 0.9250 | 1.0000 |
| R | 15 | +1.49 | 0.495521 | 0.622869 | 0.574971 | 0.301758 | 0.9250 | 0.9239 |
| S | 15 | +2.00 | 0.776425 | 0.732563 | 0.583521 | 0.607239 | 0.9250 | 0.9239 |
| T (not reportable) | 8 | +1.75 | 0.575403 | 0.888956 | 0.493875 | 0.726562 | — | — |
| U (not reportable) | 8 | -5.34 | 0.398025 | 0.358182 | 0.528824 | 0.453125 | — | — |

Note. Wilcoxon signed-rank test (normal approximation with tie correction, two-sided) is the primary test in the main text; sign-flip permutation tests (20,000 permutations) on the mean and median and the exact two-sided sign test are secondary checks. BH q values are computed across reportable sections only; T (2014 cross-section, n = 8) and T and U (unified paired change, n = 8) are not reportable and are outside the multiplicity family. Rest-of-industry contrast = section share21 minus pooled share21 of the other 20 sections in the same country-year. Panel D uses the unified sample rule (both-year country TOTAL and section coverage at least 0.90; excludes AT, EL, RO, SI and SK). Sources: results_stage2.json (national_change) and results_v02_addendum.json (rest_contrast, unified_change).

## Supplementary Table S5. Sector-level paired change in long-term absence share, 2014 to 2024, unified sample rule and old-rule comparison

Panel A. Unified sample rule, all common countries (percentage points)

| NACE section | n | Median change | Q1 to Q3 | Bootstrap 95% CI | Up/Down | Wilcoxon p | BH q (Wilcoxon) | BH q (permutation median) |
|---|---|---|---|---|---|---|---|---|
| A | 15 | +0.26 | -8.12 to +3.71 | -5.23 to 2.84 | 8/7 | 0.570061 | 0.9250 | 1.0000 |
| B | 13 | +2.35 | -2.17 to +6.30 | -2.17 to 6.30 | 9/4 | 0.345448 | 0.9250 | 0.9239 |
| C | 15 | +1.40 | -2.36 to +4.43 | -1.77 to 4.67 | 10/5 | 0.172848 | 0.9250 | 0.9239 |
| D | 14 | +3.08 | -4.03 to +6.21 | -4.60 to 6.69 | 9/5 | 0.432626 | 0.9250 | 0.9239 |
| E | 15 | -0.53 | -6.60 to +3.13 | -8.56 to 3.74 | 7/8 | 0.649563 | 0.9250 | 1.0000 |
| F | 15 | +1.56 | -0.29 to +2.45 | -0.10 to 2.69 | 10/5 | 0.172848 | 0.9250 | 0.9239 |
| G | 15 | +1.12 | -2.70 to +2.89 | -3.65 to 1.93 | 9/6 | 0.733271 | 0.9250 | 0.9239 |
| H | 14 | +0.15 | -3.41 to +4.73 | -4.16 to 3.60 | 7/7 | 0.875291 | 0.9250 | 1.0000 |
| I | 15 | +1.40 | -1.59 to +3.49 | -1.39 to 3.33 | 9/6 | 0.211476 | 0.9250 | 0.9239 |
| J | 15 | -2.87 | -4.94 to +6.45 | -5.12 to 5.22 | 7/8 | 0.909561 | 0.9250 | 1.0000 |
| K | 15 | +4.77 | -1.60 to +12.45 | 0.54 to 11.56 | 11/4 | 0.280531 | 0.9250 | 0.9239 |
| L | 14 | -0.85 | -5.42 to +9.16 | -5.52 to 9.23 | 6/8 | 0.924978 | 0.9250 | 1.0000 |
| M | 15 | +1.55 | -3.44 to +5.71 | -1.07 to 5.33 | 9/6 | 0.570061 | 0.9250 | 0.9239 |
| N | 14 | +2.89 | +0.71 to +6.00 | 0.42 to 6.37 | 11/3 | 0.030327 | 0.5762 | 0.7609 |
| O | 13 | +0.58 | -2.41 to +7.13 | -2.41 to 7.13 | 8/5 | 0.310897 | 0.9250 | 0.9239 |
| P | 15 | -0.48 | -8.28 to +7.74 | -5.16 to 8.69 | 7/8 | 0.909561 | 0.9250 | 1.0000 |
| Q | 15 | +0.98 | -2.35 to +1.81 | -1.84 to 1.68 | 9/6 | 0.909561 | 0.9250 | 1.0000 |
| R | 15 | +1.49 | -3.27 to +4.15 | -2.96 to 4.38 | 10/5 | 0.495521 | 0.9250 | 0.9239 |
| S | 15 | +2.00 | -4.72 to +6.36 | -2.80 to 7.14 | 9/6 | 0.776425 | 0.9250 | 0.9239 |
| T (not reportable) | 8 | +1.75 | -1.36 to +3.64 | -4.22 to 4.33 | 5/3 | 0.575403 | — | — |
| U (not reportable) | 8 | -5.34 | -16.96 to +3.86 | -25.00 to 8.93 | 2/5 | 0.398025 | — | — |

Panel B. Excluding 2014 break-flagged countries and comparison with the earlier sample rule (percentage points)

| NACE section | Unflagged n | Unflagged median | Up/Down | Old-rule n | Old-rule median | Unified minus old (pp) | Sign flip vs old |
|---|---|---|---|---|---|---|---|
| A | 12 | -0.87 | 6/6 | 17 | +0.26 | +0.00 | no |
| B | 11 | +3.03 | 7/4 | 15 | +1.56 | +0.79 | no |
| C | 12 | +1.29 | 7/5 | 18 | +1.67 | -0.27 | no |
| D | 12 | +2.07 | 7/5 | 16 | +2.07 | +1.01 | no |
| E | 12 | -0.67 | 5/7 | 16 | +0.08 | -0.61 | yes |
| F | 12 | +1.16 | 8/4 | 17 | +1.56 | +0.00 | no |
| G | 12 | +0.30 | 6/6 | 17 | +1.21 | -0.09 | no |
| H | 11 | -0.18 | 5/6 | 15 | +0.49 | -0.34 | no |
| I | 12 | +0.30 | 6/6 | 16 | +1.28 | +0.12 | no |
| J | 12 | -3.30 | 5/7 | 16 | +0.39 | -3.26 | yes |
| K | 12 | +3.86 | 8/4 | 17 | +3.82 | +0.95 | no |
| L | 12 | -2.00 | 5/7 | 16 | -0.85 | +0.00 | no |
| M | 12 | +0.02 | 6/6 | 16 | +2.12 | -0.57 | no |
| N | 11 | +3.22 | 9/2 | 15 | +2.79 | +0.10 | no |
| O | 10 | +0.06 | 5/5 | 13 | +0.58 | +0.00 | no |
| P | 12 | -3.42 | 4/8 | 16 | +0.33 | -0.81 | yes |
| Q | 12 | +0.80 | 7/5 | 16 | +0.80 | +0.18 | no |
| R | 12 | +1.37 | 7/5 | 16 | +2.39 | -0.90 | no |
| S | 12 | +1.68 | 7/5 | 16 | +2.36 | -0.36 | no |
| T (not reportable) | 6 | +1.92 | 4/2 | 9 | +0.43 | +1.32 | no |
| U (not reportable) | 7 | -7.50 | 2/4 | 9 | -7.50 | +2.16 | no |

Note. The unified sample rule requires the country TOTAL coverage ratio and the section coverage ratio to be at least 0.90 in both years; it excludes AT, EL, RO, SI and SK (dropped countries by section: A: EL,RO, B: AT,SK, C: AT,EL,RO, D: AT,RO, E: EL, F: AT,EL, G: AT,EL, H: AT, I: AT, J: EL, K: AT,SI, L: AT,RO, M: AT, N: AT, P: EL, Q: RO, R: AT, S: EL, T: AT, U: AT). Nineteen sections (A to S) are reportable; T and U have n = 8 and are outside the multiplicity family. No reportable section had a BH q below 0.05 (smallest q = 0.5762 for N; 0.9250 for all other reportable sections). The bootstrap 95% CI excluded zero only for K (+4.77; n = 15; CI 0.54 to 11.56; p = 0.2805) and N (+2.89; n = 14; CI 0.42 to 6.37; p = 0.0303). After excluding the 2014 break-flagged countries, N remained the largest positive median change (+3.22; n = 11; 9 up, 2 down). Relative to the earlier sample rule, median change sign flipped in E, J and P; in the unified-sample flag-exclusion sensitivity sign flipped in A (+0.26 to −0.87) and H (+0.15 to −0.18). Sector-level change is a secondary exploratory outcome and does not support a trend claim.

## Supplementary Table S6. Sector-level estimated days lost per 100 accidents under lower-bound and midpoint schemes, 2014 and 2024

| Year | NACE section | n | share21 median (%) | Lower-bound days per 100 (IQR) | Midpoint days per 100 (IQR) | Midpoint/lower ratio | Long-term day share, lower (%) | Long-term day share, midpoint (%) |
|---|---|---|---|---|---|---|---|---|
| 2014 | A | 17 | 51.73 | 3,037.68 (2,651.93 to 4,174.45) | 4,379.34 (3,755.68 to 5,327.94) | 1.442 | 86.56 | 88.40 |
| 2014 | B | 15 | 51.80 | 3,291.69 (2,887.87 to 4,814.68) | 4,592.38 (4,053.15 to 6,313.79) | 1.395 | 86.81 | 87.21 |
| 2014 | C | 17 | 41.58 | 2,601.67 (1,989.24 to 2,918.78) | 3,705.04 (2,944.12 to 4,200.77) | 1.424 | 81.23 | 82.79 |
| 2014 | D | 17 | 35.53 | 2,777.26 (1,661.90 to 3,042.65) | 3,576.42 (2,606.40 to 4,302.38) | 1.288 | 83.30 | 81.22 |
| 2014 | E | 18 | 40.00 | 2,623.31 (2,044.35 to 3,096.16) | 3,705.68 (2,858.14 to 4,250.31) | 1.413 | 80.41 | 81.64 |
| 2014 | F | 16 | 44.02 | 3,097.34 (2,337.47 to 3,708.28) | 4,203.65 (3,474.89 to 5,215.64) | 1.357 | 85.51 | 86.06 |
| 2014 | G | 18 | 37.35 | 2,306.08 (1,989.64 to 2,808.24) | 3,298.26 (2,894.59 to 4,012.24) | 1.430 | 78.88 | 81.12 |
| 2014 | H | 17 | 48.02 | 3,143.17 (2,103.96 to 3,282.75) | 4,379.29 (2,945.83 to 4,525.31) | 1.393 | 86.05 | 87.03 |
| 2014 | I | 18 | 33.86 | 2,156.12 (1,675.72 to 2,521.23) | 3,071.92 (2,391.58 to 3,598.15) | 1.425 | 76.36 | 77.86 |
| 2014 | J | 18 | 42.95 | 2,603.35 (2,043.73 to 2,934.32) | 3,780.63 (3,049.69 to 4,456.16) | 1.452 | 82.01 | 83.93 |
| 2014 | K | 18 | 40.81 | 2,403.02 (2,048.43 to 2,923.27) | 3,694.62 (2,968.08 to 4,328.07) | 1.537 | 80.46 | 83.53 |
| 2014 | L | 17 | 44.49 | 2,667.65 (2,287.50 to 3,415.03) | 4,036.36 (3,137.50 to 5,032.50) | 1.513 | 85.34 | 85.98 |
| 2014 | M | 18 | 41.05 | 2,430.59 (2,011.87 to 2,888.12) | 3,527.00 (2,936.06 to 4,285.65) | 1.451 | 81.09 | 83.15 |
| 2014 | N | 17 | 41.98 | 2,547.76 (2,110.65 to 2,796.47) | 3,820.48 (2,933.38 to 3,958.93) | 1.500 | 81.56 | 83.31 |
| 2014 | O | 14 | 41.17 | 2,474.23 (1,888.20 to 3,004.97) | 3,596.20 (2,673.69 to 4,381.60) | 1.453 | 82.02 | 82.91 |
| 2014 | P | 17 | 41.75 | 2,427.32 (2,150.06 to 3,119.11) | 3,446.67 (2,997.79 to 4,376.62) | 1.420 | 80.26 | 82.43 |
| 2014 | Q | 18 | 39.04 | 2,420.11 (1,787.86 to 2,929.96) | 3,461.03 (2,646.39 to 4,188.96) | 1.430 | 80.69 | 82.44 |
| 2014 | R | 17 | 45.90 | 2,694.59 (2,239.53 to 3,448.00) | 3,980.10 (3,254.55 to 4,778.43) | 1.477 | 83.18 | 85.05 |
| 2014 | S | 17 | 41.22 | 2,783.59 (2,062.72 to 3,149.91) | 3,961.54 (2,918.87 to 4,352.37) | 1.423 | 82.53 | 83.63 |
| 2014 | U | 12 | 48.81 | 3,481.40 (1,509.22 to 9,200.00) | 4,654.32 (2,142.62 to 13,700.00) | 1.337 | 91.03 | 89.99 |
| 2024 | A | 18 | 54.73 | 3,233.39 (2,483.77 to 4,881.36) | 4,755.08 (3,536.83 to 6,079.23) | 1.471 | 88.47 | 89.74 |
| 2024 | B | 17 | 59.30 | 3,777.78 (2,828.19 to 5,087.50) | 5,225.96 (4,083.51 to 6,991.53) | 1.383 | 91.76 | 93.15 |
| 2024 | C | 18 | 44.65 | 2,824.91 (1,933.94 to 3,670.49) | 4,092.70 (2,843.17 to 5,217.03) | 1.449 | 84.14 | 85.63 |
| 2024 | D | 17 | 47.00 | 3,281.82 (1,858.33 to 3,877.88) | 4,858.76 (2,786.21 to 5,586.30) | 1.481 | 86.89 | 88.42 |
| 2024 | E | 18 | 50.16 | 2,721.91 (1,950.36 to 3,407.32) | 4,151.00 (2,883.84 to 4,757.90) | 1.525 | 85.50 | 87.30 |
| 2024 | F | 18 | 50.51 | 3,496.01 (2,510.58 to 4,756.26) | 4,781.19 (3,500.56 to 6,348.46) | 1.368 | 88.07 | 88.67 |
| 2024 | G | 18 | 43.66 | 2,713.33 (2,155.48 to 3,242.95) | 3,957.18 (3,157.21 to 4,519.59) | 1.458 | 83.29 | 85.03 |
| 2024 | H | 17 | 48.23 | 3,057.36 (2,687.73 to 4,257.56) | 4,490.93 (3,956.91 to 5,566.69) | 1.469 | 87.00 | 87.97 |
| 2024 | I | 18 | 38.53 | 2,402.15 (2,003.27 to 3,187.46) | 3,472.12 (2,974.75 to 4,277.73) | 1.445 | 79.34 | 81.44 |
| 2024 | J | 17 | 50.00 | 2,933.59 (2,305.07 to 4,035.59) | 4,340.00 (3,512.68 to 5,336.00) | 1.479 | 88.71 | 89.74 |
| 2024 | K | 17 | 47.37 | 3,474.80 (1,870.59 to 5,116.05) | 4,518.80 (3,045.40 to 6,373.52) | 1.300 | 86.92 | 88.03 |
| 2024 | L | 16 | 54.16 | 3,326.75 (2,544.61 to 4,799.83) | 4,756.14 (3,836.17 to 5,781.71) | 1.430 | 88.09 | 88.61 |
| 2024 | M | 17 | 46.95 | 2,899.27 (2,270.57 to 3,978.13) | 4,136.07 (3,406.31 to 5,180.96) | 1.427 | 84.55 | 85.93 |
| 2024 | N | 17 | 45.52 | 2,890.35 (2,378.69 to 3,969.77) | 4,273.08 (3,332.65 to 4,777.83) | 1.478 | 84.56 | 86.33 |
| 2024 | O | 16 | 47.66 | 2,803.56 (2,033.38 to 4,107.72) | 4,308.83 (3,062.93 to 5,288.52) | 1.537 | 85.28 | 86.96 |
| 2024 | P | 18 | 49.08 | 2,979.77 (1,992.40 to 4,804.15) | 4,379.53 (2,981.05 to 5,879.46) | 1.470 | 85.97 | 87.36 |
| 2024 | Q | 18 | 42.43 | 2,789.60 (1,922.55 to 3,645.57) | 3,982.76 (2,833.36 to 4,845.90) | 1.428 | 83.65 | 85.39 |
| 2024 | R | 17 | 52.91 | 3,321.19 (2,584.98 to 4,361.07) | 4,780.61 (3,875.30 to 5,769.69) | 1.439 | 88.37 | 89.33 |
| 2024 | S | 17 | 49.77 | 3,047.52 (2,230.16 to 4,110.55) | 4,369.59 (3,308.18 to 5,557.14) | 1.434 | 85.97 | 87.29 |
| 2024 | T | 12 | 48.11 | 3,544.78 (2,799.59 to 4,869.23) | 5,117.94 (3,891.03 to 6,157.38) | 1.444 | 89.81 | 90.58 |
| 2024 | U | 11 | 42.50 | 2,354.17 (700.00 to 3,954.86) | 3,825.00 (1,000.00 to 5,572.50) | 1.625 | 87.93 | 88.35 |

Note. Each of the seven duration-band counts was multiplied by a days value and summed. Lower-bound scheme days: 4, 7, 14, 21, 32, 92 and 183 for D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6 and D_GE183_PI; midpoint scheme: 5, 10, 17, 26, 61, 137 and 183. The lower-bound scheme is a prespecified mapping, not the lower endpoint of each band: M1-3 and M3-6 take 32 and 92 days rather than the 31-day and 91-day band lower edges. One month was taken as 30 days and the open-ended band was set to 183 days in both schemes. Calendar days were used without a 5/7 working-day conversion or monetary valuation. Estimates are medians across eligible country-section rows, expressed per 100 seven-band recorded accidents; IQR, interquartile range; n = number of contributing countries. 2014 has 20 reportable sections (section T n = 8 is not reportable and not listed); 2024 has all 21 sections reportable. Source: upgrade_U2_burden_conversion.json.

## Supplementary Table S7. Exploratory two-digit NACE results, 2024

| Rank | NACE code | Description | n countries | Median share21 (%) |
|---|---|---|---|---|
| 1 | A02 | Forestry and logging | 15 | 56.05 |
| 2 | F42 | Civil engineering | 18 | 55.42 |
| 3 | L68 | Real estate activities | 12 | 54.16 |
| 4 | A01 | Crop and animal production, hunting and related service activities | 17 | 53.78 |
| 5 | R93 | Sports activities and amusement and recreation activities | 14 | 53.62 |
| 6 | F41 | Construction of buildings | 18 | 53.24 |
| 7 | E36 | Water collection, treatment and supply | 14 | 52.96 |
| 8 | H50 | Water transport | 10 | 52.56 |
| 9 | H49 | Land transport and transport via pipelines | 17 | 52.49 |
| 10 | B08 | Other mining and quarrying | 12 | 52.11 |
| 11 | H53 | Postal and courier activities | 18 | 51.73 |
| 12 | J58 | Publishing activities | 10 | 50.95 |
| 13 | E38 | Waste collection, treatment and disposal activities; materials recovery | 17 | 50.91 |
| 14 | K64 | Financial service activities, except insurance and pension funding | 13 | 50.00 |
| 15 | N80 | Security and investigation activities | 15 | 50.00 |
| 16 | R90 | Creative, arts and entertainment activities | 12 | 49.98 |
| 17 | P85 | Education | 18 | 49.08 |
| 18 | J62 | Computer programming, consultancy and related activities | 11 | 48.97 |
| 19 | F43 | Specialised construction activities | 18 | 48.70 |
| 20 | C16 | Manufacture of wood and of products of wood and cork, except furniture; manufacture of articles of straw and plaiting materials | 17 | 48.33 |
| 21 | M71 | Architectural and engineering activities; technical testing and analysis | 15 | 48.22 |
| 22 | S95 | Repair of computers and personal and household goods | 10 | 48.15 |
| 23 | S94 | Activities of membership organisations | 11 | 48.10 |
| 24 | O84 | Public administration and defence; compulsory social security | 16 | 47.66 |
| 25 | E37 | Sewerage | 10 | 47.37 |
| 26 | C24 | Manufacture of basic metals | 16 | 47.13 |
| 27 | D35 | Electricity, gas, steam and air conditioning supply | 17 | 47.00 |
| 28 | C17 | Manufacture of paper and paper products | 14 | 46.79 |
| 29 | N77 | Rental and leasing activities | 13 | 46.26 |
| 30 | C23 | Manufacture of other non-metallic mineral products | 17 | 46.20 |
| 31 | N82 | Office administrative, office support and other business support activities | 12 | 46.17 |
| 32 | G46 | Wholesale trade, except of motor vehicles and motorcycles | 18 | 46.07 |
| 33 | C18 | Printing and reproduction of recorded media | 10 | 46.04 |
| 34 | J59 | Motion picture, video and television programme production, sound recording and music publishing activities | 10 | 45.90 |
| 35 | C31 | Manufacture of furniture | 15 | 45.86 |
| 36 | C33 | Repair and installation of machinery and equipment | 15 | 45.83 |
| 37 | J61 | Telecommunications | 14 | 45.75 |
| 38 | H52 | Warehousing and support activities for transportation | 18 | 45.34 |
| 39 | C10 | Manufacture of food products | 18 | 44.67 |
| 40 | C30 | Manufacture of other transport equipment | 14 | 44.45 |
| 41 | C29 | Manufacture of motor vehicles, trailers and semi-trailers | 16 | 44.43 |
| 42 | C20 | Manufacture of chemicals and chemical products | 14 | 44.42 |
| 43 | S96 | Other personal service activities | 14 | 44.40 |
| 44 | Q86 | Human health activities | 18 | 44.29 |
| 45 | C25 | Manufacture of fabricated metal products, except machinery and equipment | 18 | 44.21 |
| 46 | G45 | Wholesale and retail trade and repair of motor vehicles and motorcycles | 16 | 44.11 |
| 47 | C26 | Manufacture of computer, electronic and optical products | 13 | 43.75 |
| 48 | N81 | Services to buildings and landscape activities | 17 | 43.74 |
| 49 | C13 | Manufacture of textiles | 15 | 43.05 |
| 50 | M70 | Activities of head offices; management consultancy activities | 13 | 42.98 |
| 51 | C11 | Manufacture of beverages | 13 | 42.69 |
| 52 | R91 | Libraries, archives, museums and other cultural activities | 11 | 41.77 |
| 53 | G47 | Retail trade, except of motor vehicles and motorcycles | 18 | 41.53 |
| 54 | Q87 | Residential care activities | 17 | 41.53 |
| 55 | C21 | Manufacture of basic pharmaceutical products and pharmaceutical preparations | 13 | 41.38 |
| 56 | C27 | Manufacture of electrical equipment | 16 | 41.06 |
| 57 | C32 | Other manufacturing | 13 | 40.59 |
| 58 | C22 | Manufacture of rubber and plastic products | 17 | 40.30 |
| 59 | C28 | Manufacture of machinery and equipment n.e.c. | 17 | 40.04 |
| 60 | I55 | Accommodation | 18 | 39.25 |
| 61 | N78 | Employment activities | 15 | 38.55 |
| 62 | I56 | Food and beverage service activities | 18 | 36.92 |
| 63 | Q88 | Social work activities without accommodation | 15 | 36.82 |
| 64 | M75 | Veterinary activities | 11 | 32.21 |
| 65 | H51 | Air transport | 11 | 31.11 |

Note. Exploratory analysis of 2024 two-digit NACE codes (NACE Rev.2), outside the main conclusions. Eligibility: country-year in the 2024 main sample (country TOTAL coverage at least 0.90), code coverage ratio (seven-band sum/D_GE4) at least 0.90, code D_GE4 at least 20, and at least 10 countries; 65 of 90 two-digit codes were reportable. Median share21 ranged from 31.11% (H51 air transport) to 56.05% (A02 forestry and logging). Top five: A02 56.05% (n = 15), F42 55.42% (n = 18), L68 54.16% (n = 12), A01 53.78% (n = 17), R93 53.62% (n = 14). Bottom five: N78 38.55% (n = 15), I56 36.92% (n = 18), Q88 36.82% (n = 15), M75 32.21% (n = 11), H51 31.11% (n = 11). Recomputed from the stage-1 cache hsw_n2_04_NR_all_2024.json with the stage-2 rule and asserted equal to results_stage2.json twod_exploratory_2024.

## Supplementary Table S8. STROBE checklist for the v5 manuscript (Additional file 1)

> Date 2026-12-28 | Corresponds to `Manuscript_en_v5_InjuryEpidemiology.md` (518 lines, 98699 characters / 99438 bytes, abstract 345 words of text or 349 tokens including the four structure labels, 6 keywords, 6 main tables, 5 figure legends, 22 references) | Status: Reported = fully reported, Partial = partly reported or needs completion, Pending = still missing, N/A = not applicable
> Basis: STROBE Statement (von Elm E, et al. Lancet 2007;370(9596):1453–1457, reference [22] of the v5 manuscript), 22 items expanded to 34 sub-items. This manuscript is a descriptive ecological analysis of published Eurostat ESAW hsw_n2_04 aggregate statistics at country-year and country-year-sector level, so participants map to countries, country-years and country-year-sectors, outcomes map to the long-term absence share (share21) and the within-country-year rest-of-industry contrast, and there is no exposure variable.
> This checklist checks reporting completeness only. Statistical correctness and submission readiness are assessed separately by the number reconciliation and gate checks.

| # | STROBE item | Manuscript location | Status | Notes |
|---|---|---|---|---|
| 1a | Indicate the study's design with a commonly used term in the title or the abstract | Title L1, Abstract L17–L25 | Reported | Title states "a descriptive ecological analysis"; the Abstract labels Background L19, Methods L21, Results L23 and Conclusions L25 describe a cross-sectional ecological analysis of Eurostat ESAW aggregate data for 31 countries in 2014 and 30 in 2024, with no causal wording |
| 1b | Provide in the abstract an informative and balanced summary of what was done and what was found | Abstract L17–L25 | Reported | Structured abstract of 345 words of text (349 tokens including four labels, ≤350): 31 and 30 countries, main sample 18 countries each year, national median 40.36% and 47.61%, pooled bounds 42.64% (42.43–42.94%) and 41.86% (41.02–43.03%), main 12-country change +0.50 pp (95% CI −2.80 to 1.58) excluding three 2014 break-flagged countries and sensitivity 15-country change +1.34 pp (95% CI −2.43 to 3.33), rest-of-industry sector gradient broadly similar across years (Spearman 0.84), 2024 sector extremes (mining 59.30%, agriculture 54.73%, real estate 54.16%; accommodation and food service 38.53%, health and social work 42.43%, wholesale and retail trade 43.66%), bootstrap intervals excluding zero for 8 positive and 3 negative sections, days lost 2,733 to 3,839 in 2014 and 2,920 to 4,293 in 2024, long-term bands 85.05% to 86.65% of estimated days in 2024, EU27 44.08% and 41.92%, Maltese release 27.30% to 27.87% against ESAW 27.55%, and a balanced conclusion |
| 2 | Explain the scientific background and rationale for the investigation being reported | Background L31–L45 | Reported | Work-related burden and occupational injury deaths [1], duration of absence as the main severity dimension and days lost [2], ESAW framework and the seven duration bands [2, 3], sparse duration literature limited to single-country, single-sector or single-centre studies [4–9], surveillance sources and reporting practice [10–16], cross-country accident studies and coding quality [12–18], severity structure [19–21], gap for a harmonised cross-country sector-level comparison of long-absence share, and data check L45 on the D_GE4 identity, residual naming and 2014 flags |
| 3 | State specific objectives, including any prespecified hypotheses | Background L43 | Reported | Five questions: (i) national share21 level, variation and partial identification bounds in 2014 and 2024; (ii) 21 NACE section shares, rest-of-industry contrast and conventional contrast; (iii) days lost per 100 accidents and the long-term day share; (iv) national and sector change 2014 to 2024 under a uniform eligibility rule; (v) sensitivity to threshold, denominator, residual, flags, extreme countries, small counts, leave-one-out and the EU27 benchmark, plus comparison with an independent national release. Explicitly descriptive and ecological; no directional hypothesis and no causal claim |
| 4 | Present key elements of study design early in the paper | Title L1, Abstract L17–L25, Methods L51–L53, L65–L71 | Reported | Ecological cross-sectional description of published Eurostat ESAW hsw_n2_04 aggregates for 2014 (31 countries) and 2024 (30 countries), 21 NACE Rev.2 one-digit sections and TOTAL, seven duration bands, two benchmark years rather than follow-up |
| 5 | Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection | Methods L51–L55 | Reported | Eurostat dissemination API (JSON-stat 2.0) retrieved on 25 December 2026; hsw_n2_04 updated 25 September 2026; DOI 10.2908/HSW_N2_04; 31 two-letter country codes listed; unit NR; NACE Rev.2 sections A to U, TOTAL and 90 two-digit codes (two-digit exploratory only); comparison years 2014 and 2024; 2014 contains the United Kingdom and 2024 does not |
| 6a | Give the eligibility criteria, and the sources and methods of selection of participants | Methods L65–L71, L75, Results L122–L124, Table 1 L289–L324, Supplementary Table S1 | Reported | Valid country-year requires D_GE4 present and sum7 > 0; main sample requires coverage ratio sum7/D_GE4 ≥ 0.90 compared at four decimals; sector rows require a main-sample country, section sum7 > 0 and section coverage ≥ 0.90; reportable section requires at least 10 countries; 2014 section T (n = 8) is outside main reporting and the BH family; unified change rule requires country TOTAL and section coverage ≥ 0.90 in both years and excludes AT, EL, RO, SI and SK; 2014 break-in-series flags in BE, EL, FR, NL and NO; rest-of-industry contrast flag-exclusion sensitivity in Supplementary Table S9 |
| 6b | Give the matching criteria and the number of exposed and unexposed subjects (matched studies) | Not applicable | N/A | Not a matched study design; the 15 common countries are compared with themselves between 2014 and 2024 (L71, L136) |
| 7 | Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers. Give diagnostic criteria, if applicable | Methods L51–L63, L77 | Reported | Primary outcome share21 formula L59–L61 (four long bands divided by seven-band sum); rest-of-industry contrast L63 = section share21 minus pooled share21 of the other 20 sections in the same country-year; conventional contrast against the national share as secondary reference only; coverage ratio and unspecified-duration share defined L61–L63; TOTAL denominator sensitivity; stratification by year and section; no exposure variable, no confounder adjustment, no interaction testing; ecological description explicit |
| 8 | For each variable of interest, give sources of data and details of methods of assessment (measurement) | Methods L51–L63, L83, L85–L98, L100–L104, Table 1 note L324, Table 4 note L416 | Reported | Duration bands listed L55 (D4-6, D7-13, D14-20, D21-M1, M1-3, M3-6, D_GE183_PI; residual NSP 2014 and UNK 2024); unit NR; NACE Rev.2; coverage threshold 0.90 at four decimals; inclusive quartiles; bootstrap 2,000 resamples seed 20261225; partial identification formulas L89–L92; band-to-days values L98 |
| 9 | Describe any efforts to address potential sources of bias | Methods L67, L94, L108–L112, Discussion L196–L200, L208 | Reported | Reports national reporting and coding differences, unspecified-duration residual, 2014 break flags, absence of the United Kingdom in 2024, small sector counts, threshold and denominator choice, band-to-days assumptions and ecological confounding; countermeasures include the 0.90 coverage threshold, separate residual reporting with worst-case bounds, flag exclusion, within-country-year rest-of-industry contrast, bootstrap, permutation and BH correction, extreme-country exclusion, leave-one-out deletion, EU27 benchmark and independent national validation; notes the analysis plan was not registered (L75) and does not adjust for reporting-quality or sick-leave system variables (L208) |
| 10 | Explain how the study size was arrived at | Methods L112, Results L122–L124, Table 1 L289–L324, Table 6 L449–L454 | Reported | No a priori sample size or power calculation (descriptive census of eligible units); 2014: 31 countries with data to 18 main sample and 13 below 0.90; 2024: 30 countries to 18 main sample and 12 below 0.90; 15 common countries; reportable sections 20 and 21; unified change 19 reportable sections with 13 to 15 common countries; eligible countries under thresholds 0.80, 0.85, 0.90 and 0.95 were 23, 23, 18 and 15 in 2014 and 23, 20, 18 and 16 in 2024 |
| 11 | Explain how quantitative variables were handled in the analyses. If applicable, describe which groupings were chosen and why | Methods L57–L63, L83, L98 | Reported | Shares and contrasts computed from counts; median, inclusive quartiles and number of contributing countries; bootstrap percentile 95% CIs (2,000 resamples, seed 20261225); two-sided Wilcoxon signed-rank test with normal approximation and tie correction; BH q values across reportable sections; Spearman rank correlations; sign-flip permutation (20,000 permutations) on the mean and median and exact sign test reported in Supplementary Table S4; missing values not imputed; band-to-days mapping prespecified in L98 |
| 12a | Describe all statistical methods, including those used to control for confounding | Methods L67–L71, L79, L83 | Reported | Descriptive summaries, bootstrap intervals, Wilcoxon signed-rank tests with BH correction, permutation and exact sign tests, Spearman correlations; no regression model, no causal inference and no confounder control, stated explicitly; 11 to 18 country clusters noted as exploratory; software Python 3.14.7, NumPy 2.5.3, pandas 3.1.1, SciPy 1.18.1 |
| 12b | Describe any methods used to examine subgroups and interactions | Methods L69, L71, L77, L108, Results L140–L166, Table 6 | Reported | Analyses by year, NACE section, coverage threshold, denominator, unspecified-duration threshold, 2014 break flags, extreme countries, leave-one-out deletion, unified versus old sample rule and two-digit codes; no interaction tests; two-digit NACE and unified sector change labelled exploratory |
| 12c | Explain how missing data were addressed | Methods L65–L71, L112, L114, Results L124–L126, L132, Table 1 Panel C L315–L322 | Reported | No imputation; unspecified residual (NSP 2014, UNK 2024) excluded from the denominator, reported separately and bounded; non-zero residual rows 1,903 (2014) and 1,404 (2024); main-sample residual maximum 9.33% (LV 2014) and 7.02% (DK 2024); all-country maximum 100.00% (DE, HR and NO 2014; NO 2024); country-years below 0.90 excluded by the prespecified threshold; UK absent in 2024; dated analysis plan (25 December 2026) provided as supplementary material but not publicly registered |
| 12d | Describe sampling strategy and, if applicable, methods for weighting | Methods L63, L83, L102, Results L130, L170, Table 6 Panel C L471–L491 | Reported | Published aggregate counts with no individual sampling weights; each country-year or country-year-section contributes one unit; cross-country medians weight countries equally; bootstrap resamples countries; EU27_2020 aggregate is population-weighted and used as an external benchmark only (coverage 0.6793 in 2014 and 0.9599 in 2024; share21 44.08% and 41.92%), not as a country observation |
| 12e | Describe any sensitivity analyses | Methods L67, L106–L108, Results L156, L160–L166, Table 6 L445–L493 | Reported | Coverage thresholds 0.80, 0.85, 0.90 and 0.95; TOTAL denominator; unspecified-duration share caps of 10%, 20% and 25% within the main sample (on top of the 0.90 coverage rule); 2014 break-flag exclusion at national, sector-change and rest-of-industry contrast levels (Supplementary Table S9); extreme countries LV and BG in 2014 and BG in 2024; leave-one-country-out; small-count diagnostics; partial identification bounds integrated into national, sector and contrast results; two days conversion schemes and arithmetic midpoints; EU27 benchmark; two-digit NACE exploratory analysis; permutation and exact sign tests in Supplementary Table S4 |
| 13a | Report numbers of individuals at each stage of study | Methods L69–L71, Results L122–L124, L140, L146, L178, Table 1 L289–L324, Supplementary Table S1 | Reported | 2014: 31 countries with data to 18 main sample; 2024: 30 to 18 main sample; 15 common countries; reportable sectors 20 in 2014 and 21 in 2024; 2024 section n = 11 to 18; unified change 19 reportable sections with 13 to 15 common countries; Supplementary Table S1 lists the 21 countries in either main sample (18 each year) |
| 13b | Give reasons for non-participation at each stage | Results L124–L126, L132, Table 1 Panel B L304–L313, Supplementary Table S3 | Reported | 13 countries in 2014 and 12 in 2024 below 0.90 listed; low coverage mainly from the unspecified residual (CZ 55.20% in 2014 and 54.46% in 2024; LV 51.51% in 2024; DE, HR and NO 2014 and NO 2024 100.00%); section T n = 8 in 2014; UK absent in 2024; unified rule excludes AT, EL, RO, SI and SK; bounds for countries outside the main sample in Supplementary Table S3 |
| 13c | Consider use of a flow diagram | Results L122–L126, Table 1 L289–L324, Figure 1 legend L510, figures/Figure1_source.csv | Reported | Table 1 Panel A and B give the country flow 31 and 30 to 18 and 18, threshold counts, country lists and break flags; Figure 1 Panel A shows main-sample and below-threshold counts and Panel B the unspecified-duration share; Figures 1 to 5 are supplied with 600 dpi TIF and PNG files and source CSVs (L510–L518) |
| 14a | Give characteristics of study participants and information on exposures and potential confounders | Results L124, L130, L140–L148, L152–L154, Tables 1–6 | Reported | 2014 national median 40.36% (IQR 33.11% to 46.85%); 2024 median 47.61% (36.95% to 53.11%); ranges LV 0.77% to BG 78.72% in 2014 and IE 23.80% to BG 76.01% in 2024; main 12-country median change +0.50 pp and sensitivity 15-country +1.34 pp; 2024 section median highest B 59.30% and lowest I 38.53%; coverage and residual summaries; 2014 flags 5,165 cells and no flags in 2024 |
| 14b | Indicate the number of participants with missing data for each variable of interest | Results L124, L132, Table 1 Panel C L315–L322, Supplementary Table S3 | Reported | Seven duration bands have no missing values among valid country-years; residual non-zero rows 1,903 (2014) and 1,404 (2024); main-sample residual maximum 9.33% (LV 2014) and 7.02% (DK 2024); all-country maximum 100.00% (DE, HR and NO 2014; NO 2024); 2014 flags in 5,165 cells across BE, EL, FR, NL and NO; no flag in 2024; UK absent in 2024; Supplementary Table S1 lists main-sample country values and S3 the out-of-main bounds |
| 14c | Summarise follow-up time | Methods L53, Results L122, Discussion L200 | Reported | Two cross-sectional benchmark years 2014 and 2024 rather than a cohort; 2014 includes the United Kingdom and 2024 does not; hsw_n2_04 contains other annual data but only the two benchmark years were analysed (L200) |
| 15 | Report numbers of outcome events or summary measures over time | Results L122–L178, Tables 1–6 | Reported | Reports sample flow, coverage and unspecified shares, national and sector share21 medians and IQRs, bootstrap 95% CIs, paired changes with Wilcoxon p and BH q, rest and conventional contrasts, partial identification bounds, estimated days lost and long-term day shares, sensitivity and two-digit results; outcome is the aggregate composition of recorded accidents, not individual event counts; median national D_GE4 59,872 (2014) and 57,978 (2024); section U median D_GE4 4.0 |
| 16a | Give unadjusted estimates and, if applicable, confounder-adjusted estimates and their precision | Abstract L23, Results L130–L170, Tables 2–6 | Reported | 2014 national median 40.36% (bootstrap CI 33.32% to 46.80%) and 2024 47.61% (37.89% to 51.98%); pooled bounds 42.64% [42.43–42.94%] and 41.86% [41.02–43.03%]; main unflagged 12-country change +0.50 pp (CI −2.80 to 1.58; p = 0.4802) and sensitivity 15-country change +1.34 pp (CI −2.43 to 3.33; p = 0.6496); 2024 rest contrast highest B +11.18 (CI 5.93–27.15), A +6.85, L +6.21, F +6.13 and lowest I −7.14 (CI −11.01 to −4.30), G −4.40, Q −2.93; CI excludes zero for 8 positive and 3 negative sections; BH q < 0.05 in 8 sections; Spearman with conventional contrast 0.9961 and 2014-to-2024 contrast 0.8361; days lost medians 2,733.26–3,839.40 (2014) and 2,919.52–4,292.78 (2024); unified sector change K +4.77 (CI 0.54–11.56; p = 0.2805) and N +2.89 (CI 0.42–6.37; p = 0.0303) with no BH q below 0.05 (minimum 0.5762) |
| 16b | Report category boundaries | Methods L55–L63, L69, L71, L98, Table 2 note L353, Table 4 note L416 | Reported | Long-term absence = four bands of 21 days or more; seven band boundaries D4-6 to D_GE183_PI; coverage ratio sum7/D_GE4 with 0.90 threshold at four decimals; reportable section n ≥ 10; 2014 b flags in five countries and none in 2024; 21 NACE Rev.2 sections; no age or sex dimensions used; no imputation; band-to-days values and 30-day month assumption in L98; partial bounds formulas L89–L92 |
| 16c | Report absolute risk or absolute measures | Results L130, L140, L152, Discussion L186 | Reported | Absolute share medians and ranges (2024 national 47.61%, countries 23.80% to 76.01%, sections 38.53% to 59.30%) and absolute differences in percentage points; estimated days per 100 recorded accidents (2,733 to 3,839 in 2014 and 2,920 to 4,293 in 2024) and long-term day share 85.05% to 86.65% in 2024; explicitly states that shares describe the composition of recorded accidents and are not incidence or individual risk, with no employment denominator |
| 17 | Report other analyses done, e.g. analyses of subgroups and interactions, and sensitivity analyses | Methods L77, L106–L108, Results L156, L160–L178, Tables 3, 6, Supplementary Tables S4–S7 | Reported | Unified sector change, coverage-threshold, TOTAL denominator, unspecified-duration share cap, flag exclusion, extreme-country, leave-one-out, small-count, partial-bound integration, days conversion and arithmetic midpoint, EU27 aggregate, NSO Malta comparison, two-digit NACE, contrast comparison, permutation and exact sign tests in Supplementary Table S4; 2014 rest-of-industry contrast after excluding BE, FR and NL in Supplementary Table S9 |
| 18 | Summarise key results with reference to study objectives | Discussion L184–L186 | Reported | Summarises 2024 versus 2014 national median 47.61% versus 40.36%, bounds shifting medians by at most 0.39 and 0.15 pp, main unflagged 12-country change +0.50 pp (p = 0.4802) and sensitivity 15-country change +1.34 pp (p = 0.6496), sector gradient with mining, transport, agriculture, real estate and construction above the rest and accommodation and food service, wholesale and retail trade and health and social work below, contrast correlation 0.9961, no unified sector change passing multiplicity correction, days lost 2,733 to 3,839 in 2014 and 2,920 to 4,293 in 2024, long-term day share 85.05% to 86.65% in 2024, and no statistically supported trend |
| 19 | Discuss limitations of the study, taking into account sources of potential bias or imprecision | Discussion L206–L208 | Reported | Ecological aggregate data cannot estimate individual risk, exposure or causal effects; shares are composition not incidence and have no employment denominator; duration bands cover non-fatal accidents only; year-specific residual NSP/UNK; worst-case bounds without distributional assumption; band-to-days mapping with 183-day truncation, calendar days rather than working days or costs; 2014 flags in five countries; UK absent in 2024; change sample 12 unflagged in the main specification and 15 common in the sensitivity analysis, 13 to 15 per section; threshold excludes 12 to 13 countries per year; 11 to 18 clusters make intervals and tests imprecise; section U median D_GE4 4.0; two-digit analysis exploratory; external validation limited to one country and half-year window; 2014 EU27 difference of 8,136 counts and −8,140 NSP counts not documented in the data file; analysis plan not registered |
| 20 | Give a cautious overall interpretation of results considering objectives, limitations, multiplicity of analyses, results from similar studies, and other relevant evidence | Discussion L188–L204 | Reported | Sector gradient compared with injury type and physical hazard literature [5, 6] and single-country studies [9, 21]; design cannot isolate mechanisms and competing explanations are listed (accident type and body part, age and employment structure, compensation rules, recording practice); no causal claim and no prevention ranking; measurement and reporting implications (residual separation, bounds, pooled versus median versus days-weighted share); temporal comparison does not support a trend claim; EU27 aggregate and country median answer different questions; Maltese validation limited; transferable reporting practices; results compared with references [4–21] including four Injury Epidemiology articles [9–11, 21] |
| 21 | Discuss the generalisability (external validity) of the study results | Discussion L190, L204, L208, Conclusions L212 | Reported | Descriptive ecological analysis limited to 31 countries in 2014 and 30 in 2024, 21 NACE sections and recorded non-fatal accidents; cannot estimate individual risk or policy effects; definitions and reporting rules differ outside ESAW so numeric values do not transfer directly, while the reporting practice is transferable; no prevention ranking |
| 22 | Give the source of funding and the role of the funders | Declarations L216–L256, Title block L1–L13, Abstract L17–L27 | Reported | Ethics L220 and consent L224 not applicable (published aggregates); availability of data and materials L228 gives Eurostat DOI, NSO Malta URL, public GitHub repository and Additional file 1; competing interests none L232; funding none L236; authors' contributions L240; acknowledgements none L244; authors' information not applicable L248; abbreviations L252; AI-assisted technology use disclosed in Methods L114 and Declarations L256; author block L5–L13 gives affiliations, corresponding author email and ORCID |

## Summary

| Status | Count | Items |
|---|---:|---|
| Reported | 33 | 1a 1b 2 3 4 5 6a 7 8 9 10 11 12a 12b 12c 12d 12e 13a 13b 13c 14a 14b 14c 15 16a 16b 16c 17 18 19 20 21 22 |
| Partial | 0 | None |
| Pending | 0 | None |
| N/A | 1 | 6b (not a matched design) |

Note. Of 34 sub-items, 33 are Reported, 0 Partial, 0 Pending and 1 N/A. Reported coverage is 33/33 = 100% of applicable sub-items and 33/34 = 97.1% of all sub-items, both at or above 95%. Anchors refer to `Manuscript_en_v5_InjuryEpidemiology.md` (518 lines, 98699 characters / 99438 bytes). Line numbers are checked by `verify_strobe_v5.py`. `**Keywords:**` is L27 (6 keywords). Main tables: Table 1 L289, Table 2 L326, Table 3 L355, Table 4 L390, Table 5 L418, Table 6 L445. Figure legends: L510–L518. References: L262–L283 (22 entries, reference [22] is the STROBE statement). Supplementary tables S1 to S9 are listed at L497–L504. Declarations: L216–L256.

## Supplementary Table S9. 2014 rest-of-industry contrast excluding the 2014 break-flagged countries (BE, FR, NL), with bootstrap 95% CIs and BH q

| NACE section | Primary n | Primary median (pp) | Primary BH q | Excl. n | Excl. median (pp) | Excl. bootstrap 95% CI | Excl. Wilcoxon p | Excl. BH q | Median change (pp) | BH q < 0.05 change | Sign change |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A | 17 | +8.21 | 0.0073 | 14 | +8.28 | 6.24 to 14.75 | 0.001225 | 0.0098 | +0.07 | — | no |
| B | 15 | +7.96 | 0.0073 | 13 | +7.96 | 5.00 to 15.49 | 0.002977 | 0.0149 | +0.00 | — | no |
| C | 17 | -3.91 | 0.0885 | 14 | -4.07 | -4.86 to -1.52 | 0.073594 | 0.1338 | -0.16 | — | no |
| D | 17 | -3.10 | 0.4449 | 15 | -3.10 | -4.33 to 5.63 | 0.570061 | 0.6001 | +0.00 | — | no |
| E | 18 | +1.62 | 0.8534 | 15 | +1.83 | -0.78 to 2.62 | 0.334277 | 0.4457 | +0.21 | — | no |
| F | 16 | +5.52 | 0.0044 | 13 | +5.12 | 3.64 to 6.76 | 0.001474 | 0.0098 | -0.40 | — | no |
| G | 18 | -3.75 | 0.0329 | 15 | -3.85 | -7.64 to -2.05 | 0.012453 | 0.0356 | -0.10 | — | no |
| H | 17 | +3.70 | 0.0329 | 14 | +3.44 | 0.12 to 5.75 | 0.021944 | 0.0549 | -0.26 | loses q<0.05 | no |
| I | 18 | -7.06 | 0.0044 | 15 | -7.88 | -11.14 to -6.12 | 0.000987 | 0.0098 | -0.82 | — | no |
| J | 18 | +0.35 | 0.4656 | 15 | -0.06 | -2.94 to 3.55 | 0.570061 | 0.6001 | -0.41 | — | yes |
| K | 18 | +1.49 | 0.3065 | 15 | +0.04 | -2.52 to 5.51 | 0.495521 | 0.5830 | -1.45 | — | no |
| L | 17 | +2.71 | 0.1004 | 14 | +3.04 | -0.68 to 9.39 | 0.030327 | 0.0674 | +0.33 | — | no |
| M | 18 | +0.39 | 0.8534 | 15 | +0.36 | -2.55 to 0.66 | 0.820280 | 0.8203 | -0.03 | — | no |
| N | 17 | -1.80 | 0.0481 | 14 | -2.49 | -8.22 to -0.80 | 0.005213 | 0.0209 | -0.69 | — | no |
| O | 14 | -2.95 | 0.4407 | 11 | -3.09 | -6.56 to 3.12 | 0.328065 | 0.4457 | -0.14 | — | no |
| P | 17 | -0.11 | 0.9811 | 14 | +1.33 | -1.09 to 3.01 | 0.362686 | 0.4534 | +1.44 | — | yes |
| Q | 18 | -1.92 | 0.2616 | 15 | -3.10 | -6.06 to 1.68 | 0.060893 | 0.1218 | -1.18 | — | no |
| R | 17 | +4.73 | 0.0542 | 14 | +4.95 | 1.04 to 8.45 | 0.009181 | 0.0306 | +0.22 | gains q<0.05 | no |
| S | 17 | +1.73 | 0.0877 | 14 | +1.51 | -1.08 to 4.65 | 0.096197 | 0.1603 | -0.22 | — | no |
| T (not reportable) | 8 | +15.87 | — | 6 | +15.87 | 0.08 to 21.57 | 0.046399 | — | +0.00 | — | no |
| U | 12 | +7.01 | 0.3065 | 10 | +9.97 | -13.78 to 53.17 | 0.202622 | 0.3117 | +2.96 | — | no |

Note. 2014 rest-of-industry contrast = section share21 minus the pooled share21 of the remaining 20 one-digit sections in the same country-year (percentage points), under the 2014 main-sample eligibility rule (country TOTAL and section coverage at least 0.90) after excluding the 2014 break-flagged countries BE, FR and NL. Primary columns repeat the main 2014 cross-section. Excluded columns recompute the contrast without BE, FR and NL. Bootstrap 95% CI from 2,000 country resamples (seed 20261225). Wilcoxon signed-rank test two-sided (normal approximation with tie correction). BH q computed across the 20 reportable sections (n ≥ 10 after exclusion; section T has n = 6 and is outside the multiplicity family). Across the 20 reportable sections the median of section medians changed from +0.94 to +0.85 percentage points (Spearman 0.9820); the bootstrap 95% CI excluded zero for A, B, F, H and R (positive) and C, G, I and N (negative); BH q < 0.05 for A, B, F, G, I, N and R; section H lost and section R gained q < 0.05 status; median sign changed only in J (+0.35 to −0.06) and P (−0.11 to +1.33). Source: upgrade_U7_flag_rest_sensitivity.json.
