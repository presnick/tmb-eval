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
- Post (arm B): mean **46.64** (SD 18.95), n=229.
- **Welch mean difference (post − pre): -3.29**, 95% CI [-6.75, 0.16], p=0.0619 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 1.3%, arm B = 2.6% (3 / 6 excluded).
  Sensitivity mean difference -2.68, 95% CI [-5.98, 0.61], p=0.1105 — **agrees with** the primary.

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 35 | 109 | 73 | 16 | 236 |
| post — arm B (post-module) | 3 | 21 | 81 | 94 | 30 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.063 95% CI [0.009, 0.119]; top-2-box: 0.164 95% CI [0.074, 0.251] [a3]
- **Welch mean difference (post − pre): 0.283**, 95% CI [0.126, 0.440], p=0.0004 [a4]
- Mann–Whitney U robustness: p=0.0002 [a5]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 1 | 48 | 94 | 74 | 19 | 236 |
| post — arm B (post-module) | 1 | 15 | 86 | 100 | 27 | 229 |

- Baseline top-box: 8.1% (ceiling threshold 60.0%).
- Top-box difference: 0.037 95% CI [-0.018, 0.093]; top-2-box: 0.161 95% CI [0.070, 0.248] [a6]
- **Welch mean difference (post − pre): 0.336**, 95% CI [0.182, 0.489], p=<0.0001 [a7]
- Mann–Whitney U robustness: p=<0.0001 [a8]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 2 | 12 | 53 | 53 | 19 | 139 |
| post — post-Sway | 2 | 18 | 87 | 136 | 35 | 278 |

- Baseline top-box: 13.7% (ceiling threshold 60.0%).
- Top-box difference: -0.011 95% CI [-0.086, 0.054]; top-2-box: 0.097 95% CI [-0.003, 0.196] [a9]
- **Welch mean difference (post − pre): 0.122**, 95% CI [-0.054, 0.298], p=0.1727 [a10]
- Mann–Whitney U robustness: p=0.1393 [a11]
- Pooling decision: pooled A+B (invariance p=0.4581, gap=0.089 SD ≤ thresholds) [a12]
- Baseline (arm-B Sway-completers) n=139; post-Sway n=278 (pools A, B); Sway completers=278.
- Realized MDE: d=0.291 (threshold d=0.2) [a13]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 1 | 8 | 56 | 56 | 18 | 139 |
| post — post-Sway | 0 | 22 | 103 | 114 | 39 | 278 |

- Baseline top-box: 12.9% (ceiling threshold 60.0%).
- Top-box difference: 0.011 95% CI [-0.064, 0.076]; top-2-box: 0.018 95% CI [-0.082, 0.119] [a14]
- **Welch mean difference (post − pre): 0.022**, 95% CI [-0.146, 0.189], p=0.7997 [a15]
- Mann–Whitney U robustness: p=0.8023 [a16]
- Pooling decision: pooled A+B (invariance p=0.5613, gap=0.070 SD ≤ thresholds) [a17]
- Baseline (arm-B Sway-completers) n=139; post-Sway n=278 (pools A, B); Sway completers=278.
- Realized MDE: d=0.291 (threshold d=0.2) [a18]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 0.023 [a19]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a20]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.4581, gap=0.089 SD → **pool**.
- out of class seeking: p=0.5613, gap=0.070 SD → **pool**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a21]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 139 baseline completers (forced-response). [a22]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a23]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 209 / 193 | -3.05 [-6.66, 0.56], p=0.0978 | -3.11 [-6.73, 0.50], p=0.0914 |
| H2 in-class comfort (1–5) | 209 / 193 | 0.230 [0.055, 0.405], p=0.0102 | 0.235 [0.064, 0.405], p=0.0072 |
| H3 out-of-class seeking (1–5) | 209 / 193 | 0.364 [0.203, 0.524], p=<0.0001 | 0.374 [0.211, 0.537], p=<0.0001 |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a24]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 133 / 97 | 3.226 / 3.361 | -0.135 [-0.363, 0.093], p=0.2436 |
| URM vs non-URM | 34 / 195 | 3.353 / 3.277 | 0.076 [-0.229, 0.381], p=0.6187 |
| international vs domestic | 25 / 208 | 3.160 / 3.284 | -0.124 [-0.451, 0.203], p=0.4470 |
| first-gen vs continuing | 36 / 188 | 3.444 / 3.271 | 0.173 [-0.125, 0.471], p=0.2486 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **465** completers: sex 97.8%, race 95.1%, international 98.3%, first-gen 94.2% coverage. [a25]
- race5 (completers): Asian 79, Black 26, Hispanic 33, Other/Multiple 49, White 255.

### Satisfaction ("recommend") by group [a26]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 243 / 212 | 3.918 / 3.854 | 0.064 [-0.093, 0.221], p=0.4237 |
| URM vs non-URM | 62 / 380 | 3.887 / 3.868 | 0.019 [-0.194, 0.232], p=0.8620 |
| international vs domestic | 47 / 410 | 3.872 / 3.885 | -0.013 [-0.282, 0.256], p=0.9230 |
| first-gen vs continuing | 63 / 375 | 3.952 / 3.864 | 0.088 [-0.141, 0.318], p=0.4465 |

### Baseline differences — other constructs (arm A completers) [a27]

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
| women vs men | 133 / 97 | 3.226 / 3.299 | -0.073 [-0.304, 0.157], p=0.5310 |
| URM vs non-URM | 34 / 195 | 3.265 / 3.262 | 0.003 [-0.383, 0.389], p=0.9869 |
| international vs domestic | 25 / 208 | 3.280 / 3.269 | 0.011 [-0.392, 0.413], p=0.9568 |
| first-gen vs continuing | 36 / 188 | 3.278 / 3.255 | 0.022 [-0.310, 0.355], p=0.8925 |

*`arm × group` moderation (differential treatment effects) is **deliberately omitted** as underpowered: at a fixed enrollment N the interaction MDE (≈ 0.13 SD balanced, up to ≈ 0.19 SD on skewed axes) dwarfs the plausible differential (~0.05 SD) and the main-effect MDE (≈ 0.06 SD), additional cohorts cannot rescue it (N is ~fixed per year), and single-axis moderation is blind to intersectional effects while the full crossing explodes into hopeless cells. Every demographic look here is therefore a **main effect** (§5.7).*

## Audit trail

Each headline figure above cites a tag resolving here to its computation and data source.

- **[a1]** Welch t on peer_agreement (0–100), arm A vs arm B completers; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a2]** H1 exact-0% sensitivity: Welch re-run excluding exact-0% placements; comparisons.compare_h1.
- **[a3]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a4]** Welch t on in_class_comfort; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a5]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; data queries.sql:tmb_responses.
- **[a6]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a7]** Welch t on out_of_class_seeking; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a8]** Mann–Whitney U (two-sided) on out_of_class_seeking; stats_primitives.mann_whitney; data queries.sql:tmb_responses.
- **[a9]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; data sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a10]** Welch t on in_class_comfort; stats_primitives.welch_test; data sway-return-1 pools (via sway_adapter).
- **[a11]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; data sway-return-1 pools (via sway_adapter).
- **[a12]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a13]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a14]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; data sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a15]** Welch t on out_of_class_seeking; stats_primitives.welch_test; data sway-return-1 pools (via sway_adapter).
- **[a16]** Mann–Whitney U (two-sided) on out_of_class_seeking; stats_primitives.mann_whitney; data sway-return-1 pools (via sway_adapter).
- **[a17]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a18]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a19]** Completion rate among starters, per arm; attrition.completion_by_arm; data queries.sql:starter_counts.
- **[a20]** In-app completer vs non-null count, per arm × item; forced-response means 0 expected; pipeline.inapp_integrity_check.
- **[a21]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a22]** Sway-baseline (arm-B ∩ Sway-completer) non-null vs eligible count, per item; sway.sway_baseline_integrity.
- **[a23]** Additive ANCOVA (outcome ~ arm + sex + race5 + intl + first_gen; OLS, HC1 robust SEs); arm coefficient = adjusted ATE (B − A), beside the unadjusted Welch on the same complete-case subsample; demographics.additive_ancova. Secondary confirmatory, conditional (§5.1a).
- **[a24]** Baseline group-difference contrasts on in-class comfort among arm-A completers (estimand: untreated baseline); focal − reference Welch mean difference; demographics.group_difference. Secondary confirmatory, conditional; k=10 small-cell suppression (§5 / §6).
- **[a25]** Per-field demographic coverage among completers (complete-case denominators) + k-anon-suppressed race5 breakdown; demographics.coverage. Conditional, non-confirmatory (§5.7).
- **[a26]** Differential satisfaction ('recommend') by demographic group (both arms); focal − reference Welch mean difference; demographics.group_difference. Exploratory, non-confirmatory (§5.7).
- **[a27]** Baseline (arm-A completer) group differences on the two non-confirmatory constructs (expected peer agreement, out-of-class seeking); demographics.group_difference. Exploratory (§5.7).

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
