> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **49.51** (SD 19.05), n=1197; median 51.0, IQR [37.0, 62.0].
- Post (arm B): mean **47.07** (SD 19.24), n=1186.
- **Welch mean difference (post − pre): -2.44**, 95% CI [-3.98, -0.90], p=0.0019 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 1.9%, arm B = 2.6% (23 / 31 excluded).
  Sensitivity mean difference -2.14, 95% CI [-3.60, -0.69], p=0.0039 — **agrees with** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 37 | 46 |
| 10–19 | 36 | 56 |
| 20–29 | 103 | 86 |
| 30–39 | 166 | 216 |
| 40–49 | 236 | 238 |
| 50–59 | 253 | 248 |
| 60–69 | 209 | 160 |
| 70–79 | 89 | 86 |
| 80–89 | 53 | 33 |
| 90–100 | 15 | 17 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 22 | 158 | 505 | 395 | 117 | 1197 |
| post — arm B (post-module) | 11 | 110 | 429 | 492 | 144 | 1186 |

- Baseline top-box: 9.8% (ceiling threshold 60.0%).
- Top-box difference: 0.024 95% CI [-0.001, 0.049]; top-2-box: 0.109 95% CI [0.068, 0.148] [a4]
- Group means: baseline **3.36** (SD 0.89), n=1197; post **3.55** (SD 0.86), n=1186.
- **Welch mean difference (post − pre): 0.190**, 95% CI [0.119, 0.260], p=<0.0001 [a5]
- Mann–Whitney U robustness: p=<0.0001 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 10 | 180 | 493 | 413 | 101 | 1197 |
| post — arm B (post-module) | 8 | 112 | 425 | 472 | 169 | 1186 |

- Baseline top-box: 8.4% (ceiling threshold 60.0%).
- Top-box difference: 0.058 95% CI [0.033, 0.084]; top-2-box: 0.111 95% CI [0.071, 0.151] [a7]
- Group means: baseline **3.35** (SD 0.86), n=1197; post **3.58** (SD 0.87), n=1186.
- **Welch mean difference (post − pre): 0.228**, 95% CI [0.159, 0.298], p=<0.0001 [a8]
- Mann–Whitney U robustness: p=<0.0001 [a9]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 8 | 74 | 245 | 291 | 87 | 705 |
| post — post-Sway | 6 | 100 | 453 | 612 | 248 | 1419 |

- Baseline top-box: 12.3% (ceiling threshold 60.0%).
- Top-box difference: 0.051 95% CI [0.019, 0.082]; top-2-box: 0.070 95% CI [0.025, 0.115] [a10]
- Group means: baseline **3.53** (SD 0.88), n=705; post **3.70** (SD 0.85), n=1419.
- **Welch mean difference (post − pre): 0.170**, 95% CI [0.091, 0.249], p=<0.0001 [a11]
- Mann–Whitney U robustness: p=<0.0001 [a12]
- Pooling decision: pooled A+B (invariance not tripped: p=0.9425 ≥ 0.10 and gap=0.004 SD ≤ 0.1) [a13]
- Baseline (arm-B Sway-completers) n=705; post-Sway n=1419 (pools A, B); Sway completers=1419.
- Realized MDE: d=0.129 (threshold d=0.2) [a14]

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 6 | 67 | 261 | 264 | 107 | 705 |
| post — post-Sway | 9 | 111 | 469 | 624 | 206 | 1419 |

- Baseline top-box: 15.2% (ceiling threshold 60.0%).
- Top-box difference: -0.007 95% CI [-0.040, 0.025]; top-2-box: 0.059 95% CI [0.014, 0.103] [a15]
- Group means: baseline **3.57** (SD 0.89), n=705; post **3.64** (SD 0.85), n=1419.
- **Welch mean difference (post − pre): 0.073**, 95% CI [-0.006, 0.152], p=0.0697 [a16]
- Mann–Whitney U robustness: p=0.0487 [a17]
- Pooling decision: pooled A+B (invariance not tripped: p=0.9812 ≥ 0.10 and gap=0.001 SD ≤ 0.1) [a18]
- Baseline (arm-B Sway-completers) n=705; post-Sway n=1419 (pools A, B); Sway completers=1419.
- Realized MDE: d=0.129 (threshold d=0.2) [a19]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 79.8% (1197/1500); Arm B: 79.1% (1186/1500); difference (A−B) 0.7 pp [a20]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a21]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.9425, gap=0.004 SD → **pool**.
- out of class seeking: p=0.9812, gap=0.001 SD → **pool**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a22]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 705 baseline completers (forced-response). [a23]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a24]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 1050 / 1020 | -2.24 [-3.88, -0.60], p=0.0074 | -2.26 [-3.91, -0.62], p=0.0069 |
| H2 in-class comfort (1–5) | 1050 / 1020 | 0.193 [0.117, 0.269], p=<0.0001 | 0.193 [0.117, 0.269], p=<0.0001 |
| H3 out-of-class seeking (1–5) | 1050 / 1020 | 0.248 [0.173, 0.322], p=<0.0001 | 0.250 [0.176, 0.324], p=<0.0001 |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a25]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 585 / 588 | 3.321 / 3.383 | -0.061 [-0.164, 0.041], p=0.2408 |
| URM vs non-URM | 165 / 982 | 3.327 / 3.370 | -0.042 [-0.189, 0.105], p=0.5703 |
| international vs domestic | 94 / 1078 | 3.255 / 3.364 | -0.108 [-0.289, 0.072], p=0.2366 |
| first-gen vs continuing | 172 / 972 | 3.442 / 3.349 | 0.093 [-0.045, 0.232], p=0.1866 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **2383** completers: sex 98.2%, race 95.0%, international 98.0%, first-gen 95.0% coverage. [a26]
- race5 (completers): Asian 425, Black 120, Hispanic 158, Other/Multiple 287, White 1275.

### Satisfaction ("recommend") by group [a27]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 1163 / 1178 | 3.936 / 3.930 | 0.007 [-0.059, 0.073], p=0.8399 |
| URM vs non-URM | 305 / 1960 | 3.980 / 3.928 | 0.052 [-0.045, 0.150], p=0.2921 |
| international vs domestic | 182 / 2153 | 3.956 / 3.935 | 0.022 [-0.099, 0.142], p=0.7260 |
| first-gen vs continuing | 344 / 1920 | 3.994 / 3.917 | 0.077 [-0.016, 0.170], p=0.1037 |

### Baseline differences — other constructs (arm A completers) [a28]

*The in-class-comfort baseline is the confirmatory claim (above); these two constructs are its exploratory companions.*

**expected peer agreement (0–100%)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 585 / 588 | 49.66 / 49.01 | 0.65 [-1.53, 2.83], p=0.5584 |
| URM vs non-URM | 165 / 982 | 50.26 / 49.29 | 0.97 [-2.32, 4.26], p=0.5623 |
| international vs domestic | 94 / 1078 | 51.80 / 49.31 | 2.49 [-1.29, 6.27], p=0.1939 |
| first-gen vs continuing | 172 / 972 | 50.15 / 49.37 | 0.78 [-2.17, 3.73], p=0.6041 |

**out-of-class seeking (1–5)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 585 / 588 | 3.347 / 3.340 | 0.007 [-0.092, 0.106], p=0.8917 |
| URM vs non-URM | 165 / 982 | 3.248 / 3.356 | -0.108 [-0.256, 0.040], p=0.1527 |
| international vs domestic | 94 / 1078 | 3.234 / 3.364 | -0.130 [-0.292, 0.033], p=0.1174 |
| first-gen vs continuing | 172 / 972 | 3.337 / 3.341 | -0.003 [-0.142, 0.136], p=0.9625 |

*`arm × group` moderation (differential treatment effects) is **deliberately omitted** as underpowered: at a fixed enrollment N the interaction MDE (≈ 0.13 SD balanced, up to ≈ 0.19 SD on skewed axes) dwarfs the plausible differential (~0.05 SD) and the main-effect MDE (≈ 0.06 SD), additional cohorts cannot rescue it (N is ~fixed per year), and single-axis moderation is blind to intersectional effects while the full crossing explodes into hopeless cells. Every demographic look here is therefore a **main effect** (§5.7).*

## Audit trail

Each headline figure above cites a tag resolving here to its computation and data source.

- **[a1]** Welch t on peer_agreement (0–100), arm A vs arm B completers; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a2]** H1 exact-0% sensitivity: Welch re-run excluding exact-0% placements; comparisons.compare_h1.
- **[a3]** Decile-binned distribution of the 0–100 estimate, arm A vs arm B completers; comparisons._bin_percent; data queries.sql:tmb_responses.
- **[a4]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a5]** Welch t on in_class_comfort; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a6]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; data queries.sql:tmb_responses.
- **[a7]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a8]** Welch t on out_of_class_seeking; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a9]** Mann–Whitney U (two-sided) on out_of_class_seeking; stats_primitives.mann_whitney; data queries.sql:tmb_responses.
- **[a10]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a11]** Welch t on in_class_comfort; stats_primitives.welch_test; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a12]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a13]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a14]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a15]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a16]** Welch t on out_of_class_seeking; stats_primitives.welch_test; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a17]** Mann–Whitney U (two-sided) on out_of_class_seeking; stats_primitives.mann_whitney; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a18]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a19]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a20]** Completion rate among starters, per arm; attrition.completion_by_arm; data queries.sql:starter_counts.
- **[a21]** In-app completer vs non-null count, per arm × item; forced-response means 0 expected; pipeline.inapp_integrity_check.
- **[a22]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a23]** Sway-baseline (arm-B ∩ Sway-completer) non-null vs eligible count, per item; sway.sway_baseline_integrity.
- **[a24]** Additive ANCOVA (outcome ~ arm + sex + race5 + intl + first_gen; OLS, HC1 robust SEs); arm coefficient = adjusted ATE (B − A), beside the unadjusted Welch on the same complete-case subsample; demographics.additive_ancova. Secondary confirmatory, conditional (§5.1a).
- **[a25]** Baseline group-difference contrasts on in-class comfort among arm-A completers (estimand: untreated baseline); focal − reference Welch mean difference; demographics.group_difference. Secondary confirmatory, conditional; k=10 small-cell suppression (§5 / §6).
- **[a26]** Per-field demographic coverage among completers (complete-case denominators) + k-anon-suppressed race5 breakdown; demographics.coverage. Conditional, non-confirmatory (§5.7).
- **[a27]** Differential satisfaction ('recommend') by demographic group (both arms); focal − reference Welch mean difference; demographics.group_difference. Exploratory, non-confirmatory (§5.7).
- **[a28]** Baseline (arm-A completer) group differences on the two non-confirmatory constructs (expected peer agreement, out-of-class seeking); demographics.group_difference. Exploratory (§5.7).

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
