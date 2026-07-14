> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **49.93** (SD 19.01), n=236; median 48.5, IQR [37.0, 63.0].
- Post (arm B): mean **48.58** (SD 19.06), n=229.
- **Welch mean difference (post − pre): -1.36**, 95% CI [-4.83, 2.11], p=0.4429 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 1.3%, arm B = 2.6% (3 / 6 excluded).
  Sensitivity mean difference -0.69, 95% CI [-3.99, 2.60], p=0.6801 — **agrees with** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 3 | 8 |
| 10–19 | 9 | 8 |
| 20–29 | 22 | 16 |
| 30–39 | 36 | 33 |
| 40–49 | 51 | 54 |
| 50–59 | 41 | 52 |
| 60–69 | 39 | 27 |
| 70–79 | 18 | 19 |
| 80–89 | 14 | 8 |
| 90–100 | 3 | 4 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 35 | 109 | 73 | 16 | 236 |
| post — arm B (post-module) | 3 | 24 | 79 | 94 | 29 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.059 95% CI [0.005, 0.114]; top-2-box: 0.160 95% CI [0.069, 0.247] [a4]
- Group means: baseline **3.27** (SD 0.84), n=236; post **3.53** (SD 0.89), n=229.
- **Welch mean difference (post − pre): 0.262**, 95% CI [0.103, 0.420], p=0.0012 [a5]
- Mann–Whitney U robustness: p=0.0007 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.73 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 0 | 0 | 1 | 63 | 172 | 236 |
| post — arm B (post-module) | 0 | 0 | 1 | 29 | 199 | 229 |

- Baseline top-box: 72.9% (ceiling threshold 60.0%).
- Top-box difference: 0.140 95% CI [0.068, 0.211]; top-2-box: -0.000 95% CI [-0.020, 0.020] [a7]
- **No inferential test** (item saturated at baseline; §5.3).

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 2 | 13 | 42 | 43 | 15 | 115 |
| post — post-Sway | 0 | 7 | 56 | 48 | 4 | 115 |

- Baseline top-box: 13.0% (ceiling threshold 60.0%).
- Top-box difference: -0.096 95% CI [-0.172, -0.024]; top-2-box: -0.052 95% CI [-0.178, 0.076] [a8]
- Group means: baseline **3.49** (SD 0.92), n=115; post **3.43** (SD 0.66), n=115.
- **Welch mean difference (post − pre): -0.061**, 95% CI [-0.270, 0.148], p=0.5658 [a9]
- Mann–Whitney U robustness: p=0.4693 [a10]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a11]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a12]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.88 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 0 | 1 | 13 | 101 | 115 |
| post — post-Sway | 0 | 0 | 3 | 50 | 62 | 115 |

- Baseline top-box: 87.8% (ceiling threshold 60.0%).
- Top-box difference: -0.339 95% CI [-0.442, -0.225]; top-2-box: -0.017 95% CI [-0.066, 0.025] [a13]
- **No inferential test** (item saturated at baseline; §5.3).
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a14]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a15]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 2.3 pp [a16]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a17]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.3441, gap=0.124 SD → **arm-b-only**.
- out of class seeking: p=0.0089, gap=0.346 SD → **arm-b-only**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a18]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 115 baseline completers (forced-response). [a19]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a20]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 209 / 193 | -1.10 [-4.71, 2.52], p=0.5520 | -1.16 [-4.79, 2.46], p=0.5280 |
| H2 in-class comfort (1–5) | 209 / 193 | 0.203 [0.026, 0.380], p=0.0246 | 0.209 [0.037, 0.381], p=0.0177 |
| H3 out-of-class seeking (1–5) | — | ceiling — test suppressed in the primary (§5.3) | — |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a21]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 133 / 97 | 3.226 / 3.361 | -0.135 [-0.363, 0.093], p=0.2436 |
| URM vs non-URM | 34 / 195 | 3.353 / 3.277 | 0.076 [-0.229, 0.381], p=0.6187 |
| international vs domestic | 25 / 208 | 3.160 / 3.284 | -0.124 [-0.451, 0.203], p=0.4470 |
| first-gen vs continuing | 36 / 188 | 3.444 / 3.271 | 0.173 [-0.125, 0.471], p=0.2486 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **465** completers: sex 97.8%, race 95.1%, international 98.3%, first-gen 94.2% coverage. [a22]
- race5 (completers): Asian 79, Black 26, Hispanic 33, Other/Multiple 49, White 255.

### Satisfaction ("recommend") by group [a23]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 243 / 212 | 3.918 / 3.854 | 0.064 [-0.093, 0.221], p=0.4237 |
| URM vs non-URM | 62 / 380 | 3.887 / 3.868 | 0.019 [-0.194, 0.232], p=0.8620 |
| international vs domestic | 47 / 410 | 3.872 / 3.885 | -0.013 [-0.282, 0.256], p=0.9230 |
| first-gen vs continuing | 63 / 375 | 3.952 / 3.864 | 0.088 [-0.141, 0.318], p=0.4465 |

### Baseline differences — other constructs (arm A completers) [a24]

*The in-class-comfort baseline is the confirmatory claim (above); these two constructs are its exploratory companions.*

**expected peer agreement (0–100%)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 133 / 97 | 50.17 / 48.43 | 1.73 [-3.32, 6.78], p=0.4993 |
| URM vs non-URM | 34 / 195 | 48.32 / 50.00 | -1.68 [-9.99, 6.64], p=0.6859 |
| international vs domestic | 25 / 208 | 52.48 / 49.64 | 2.84 [-5.36, 11.04], p=0.4846 |
| first-gen vs continuing | 36 / 188 | 47.75 / 50.67 | -2.92 [-10.23, 4.39], p=0.4260 |

**out-of-class seeking (1–5)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 133 / 97 | 4.707 / 4.742 | -0.036 [-0.155, 0.084], p=0.5588 |
| URM vs non-URM | 34 / 195 | 4.706 / 4.723 | -0.017 [-0.190, 0.156], p=0.8422 |
| international vs domestic | 25 / 208 | 4.760 / 4.726 | 0.034 [-0.155, 0.223], p=0.7162 |
| first-gen vs continuing | 36 / 188 | 4.750 / 4.718 | 0.032 [-0.130, 0.194], p=0.6938 |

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
