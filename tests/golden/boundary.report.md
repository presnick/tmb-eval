> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **32.15** (SD 23.29), n=236; median 32.5, IQR [11.0, 49.0].
- Post (arm B): mean **30.51** (SD 22.76), n=243.
- **Welch mean difference (post − pre): -1.63**, 95% CI [-5.77, 2.50], p=0.4380 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 19.5%, arm B = 24.3% (46 / 59 excluded).
  Sensitivity mean difference 0.37, 95% CI [-3.30, 4.03], p=0.8439 — **diverges from** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 55 | 64 |
| 10–19 | 21 | 14 |
| 20–29 | 26 | 32 |
| 30–39 | 43 | 43 |
| 40–49 | 34 | 40 |
| 50–59 | 26 | 26 |
| 60–69 | 19 | 14 |
| 70–79 | 9 | 7 |
| 80–89 | 2 | 2 |
| 90–100 | 1 | 1 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 4 | 36 | 79 | 94 | 23 | 236 |
| post — arm B (post-module) | 2 | 25 | 90 | 107 | 19 | 243 |

- Baseline top-box: 9.7% (ceiling threshold 60.0%).
- Top-box difference: -0.019 95% CI [-0.072, 0.032]; top-2-box: 0.023 95% CI [-0.066, 0.111] [a4]
- Group means: baseline **3.41** (SD 0.92), n=236; post **3.48** (SD 0.81), n=243.
- **Welch mean difference (post − pre): 0.071**, 95% CI [-0.086, 0.227], p=0.3750 [a5]
- Mann–Whitney U robustness: p=0.4546 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.63 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 0 | 0 | 8 | 80 | 148 | 236 |
| post — arm B (post-module) | 0 | 0 | 7 | 76 | 160 | 243 |

- Baseline top-box: 62.7% (ceiling threshold 60.0%).
- Top-box difference: 0.031 95% CI [-0.054, 0.116]; top-2-box: 0.005 95% CI [-0.029, 0.040] [a7]
- **No inferential test** (item saturated at baseline; §5.3).

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 14 | 48 | 48 | 14 | 124 |
| post — post-Sway | 0 | 23 | 95 | 97 | 17 | 232 |

- Baseline top-box: 11.3% (ceiling threshold 60.0%).
- Top-box difference: -0.040 95% CI [-0.113, 0.021]; top-2-box: -0.009 95% CI [-0.116, 0.099] [a8]
- Group means: baseline **3.50** (SD 0.84), n=124; post **3.47** (SD 0.77), n=232.
- **Welch mean difference (post − pre): -0.034**, 95% CI [-0.214, 0.145], p=0.7050 [a9]
- Mann–Whitney U robustness: p=0.7437 [a10]
- Pooling decision: pooled A+B (invariance not tripped: p=0.6444 ≥ 0.10 and gap=0.061 SD ≤ 0.1) [a11]
- Baseline (arm-B Sway-completers) n=124; post-Sway n=232 (pools A, B); Sway completers=232.
- Realized MDE: d=0.312 (threshold d=0.2) [a12]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.68 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 0 | 2 | 38 | 84 | 124 |
| post — post-Sway | 0 | 1 | 5 | 54 | 64 | 124 |

- Baseline top-box: 67.7% (ceiling threshold 60.0%).
- Top-box difference: -0.161 95% CI [-0.277, -0.039]; top-2-box: -0.032 95% CI [-0.087, 0.016] [a13]
- **No inferential test** (item saturated at baseline; §5.3).
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a14]
- Baseline (arm-B Sway-completers) n=124; post-Sway n=124 (pools B); Sway completers=232.
- Realized MDE: d=0.356 (threshold d=0.2) [a15]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 81.0% (243/300); difference (A−B) -2.3 pp [a16]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a17]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.6444, gap=0.061 SD → **pool**.
- out of class seeking: p=0.3484, gap=0.124 SD → **arm-b-only**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a18]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 124 baseline completers (forced-response). [a19]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a20]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 202 / 213 | -1.18 [-5.66, 3.31], p=0.6075 | -0.82 [-5.29, 3.65], p=0.7188 |
| H2 in-class comfort (1–5) | 202 / 213 | 0.090 [-0.074, 0.254], p=0.2815 | 0.091 [-0.075, 0.256], p=0.2828 |
| H3 out-of-class seeking (1–5) | — | ceiling — test suppressed in the primary (§5.3) | — |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a21]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 111 / 121 | 3.360 / 3.430 | -0.069 [-0.307, 0.168], p=0.5655 |
| URM vs non-URM | 34 / 189 | 3.412 / 3.439 | -0.027 [-0.363, 0.308], p=0.8702 |
| international vs domestic | 14 / 214 | 3.714 / 3.383 | 0.331 [-0.039, 0.701], p=0.0761 |
| first-gen vs continuing | 46 / 179 | 3.478 / 3.385 | 0.093 [-0.243, 0.429], p=0.5829 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **479** completers: sex 98.3%, race 95.4%, international 97.5%, first-gen 94.8% coverage. [a22]
- race5 (completers): Asian 76, Black 23, Hispanic 33, Other/Multiple 57, White 268.

### Satisfaction ("recommend") by group [a23]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 225 / 246 | 3.978 / 3.785 | 0.193 [0.049, 0.338], p=0.0089 |
| URM vs non-URM | 61 / 396 | 4.033 / 3.838 | 0.194 [-0.033, 0.422], p=0.0930 |
| international vs domestic | 35 / 432 | 3.857 / 3.873 | -0.016 [-0.303, 0.272], p=0.9136 |
| first-gen vs continuing | 74 / 380 | 3.851 / 3.866 | -0.014 [-0.195, 0.166], p=0.8746 |

### Baseline differences — other constructs (arm A completers) [a24]

*The in-class-comfort baseline is the confirmatory claim (above); these two constructs are its exploratory companions.*

**expected peer agreement (0–100%)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 111 / 121 | 30.42 / 33.23 | -2.81 [-8.80, 3.19], p=0.3570 |
| URM vs non-URM | 34 / 189 | 22.59 / 33.75 | -11.16 [-19.07, -3.26], p=0.0066 |
| international vs domestic | 14 / 214 | 39.43 / 31.47 | 7.96 [-4.50, 20.41], p=0.1935 |
| first-gen vs continuing | 46 / 179 | 31.37 / 32.47 | -1.11 [-8.28, 6.07], p=0.7599 |

**out-of-class seeking (1–5)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 111 / 121 | 4.586 / 4.603 | -0.018 [-0.161, 0.126], p=0.8078 |
| URM vs non-URM | 34 / 189 | 4.735 / 4.566 | 0.169 [-0.006, 0.345], p=0.0584 |
| international vs domestic | 14 / 214 | 4.500 / 4.593 | -0.093 [-0.474, 0.287], p=0.6075 |
| first-gen vs continuing | 46 / 179 | 4.587 / 4.598 | -0.011 [-0.201, 0.179], p=0.9099 |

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
- **[a8]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a9]** Welch t on in_class_comfort; stats_primitives.welch_test; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a10]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter).
- **[a11]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a12]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a13]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; baseline in-app arm-B (queries.sql:tmb_responses); post sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a14]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a15]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a16]** Completion rate among starters, per arm; attrition.completion_by_arm; data queries.sql:starter_counts.
- **[a17]** In-app completer vs non-null count, per arm × item; forced-response means 0 expected; pipeline.inapp_integrity_check.
- **[a18]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a19]** Sway-baseline (arm-B ∩ Sway-completer) non-null vs eligible count, per item; sway.sway_baseline_integrity.
- **[a20]** Additive ANCOVA (outcome ~ arm + sex + race5 + intl + first_gen; OLS, HC1 robust SEs); arm coefficient = adjusted ATE (B − A), beside the unadjusted Welch on the same complete-case subsample; demographics.additive_ancova. Secondary confirmatory, conditional (§5.1a).
- **[a21]** Baseline group-difference contrasts on in-class comfort among arm-A completers (estimand: untreated baseline); focal − reference Welch mean difference; demographics.group_difference. Secondary confirmatory, conditional; k=10 small-cell suppression (§5 / §6).
- **[a22]** Per-field demographic coverage among completers (complete-case denominators) + k-anon-suppressed race5 breakdown; demographics.coverage. Conditional, non-confirmatory (§5.7).
- **[a23]** Differential satisfaction ('recommend') by demographic group (both arms); focal − reference Welch mean difference; demographics.group_difference. Exploratory, non-confirmatory (§5.7).
- **[a24]** Baseline (arm-A completer) group differences on the two non-confirmatory constructs (expected peer agreement, out-of-class seeking); demographics.group_difference. Exploratory (§5.7).

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
