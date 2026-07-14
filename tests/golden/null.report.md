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
| post — arm B (post-module) | 5 | 29 | 89 | 82 | 24 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.037 95% CI [-0.015, 0.090]; top-2-box: 0.086 95% CI [-0.004, 0.174] [a4]
- Group means: baseline **3.27** (SD 0.84), n=236; post **3.40** (SD 0.91), n=229.
- **Welch mean difference (post − pre): 0.126**, 95% CI [-0.034, 0.287], p=0.1227 [a5]
- Mann–Whitney U robustness: p=0.0868 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 1 | 48 | 94 | 74 | 19 | 236 |
| post — arm B (post-module) | 1 | 27 | 93 | 97 | 11 | 229 |

- Baseline top-box: 8.1% (ceiling threshold 60.0%).
- Top-box difference: -0.032 95% CI [-0.079, 0.013]; top-2-box: 0.078 95% CI [-0.012, 0.166] [a7]
- Group means: baseline **3.26** (SD 0.89), n=236; post **3.39** (SD 0.77), n=229.
- **Welch mean difference (post − pre): 0.130**, 95% CI [-0.021, 0.282], p=0.0923 [a8]
- Mann–Whitney U robustness: p=0.0625 [a9]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 3 | 16 | 43 | 40 | 13 | 115 |
| post — post-Sway | 0 | 18 | 50 | 39 | 8 | 115 |

- Baseline top-box: 11.3% (ceiling threshold 60.0%).
- Top-box difference: -0.043 95% CI [-0.122, 0.033]; top-2-box: -0.052 95% CI [-0.177, 0.075] [a10]
- Group means: baseline **3.38** (SD 0.95), n=115; post **3.32** (SD 0.82), n=115.
- **Welch mean difference (post − pre): -0.061**, 95% CI [-0.292, 0.170], p=0.6042 [a11]
- Mann–Whitney U robustness: p=0.4973 [a12]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a13]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a14]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 1 | 13 | 52 | 45 | 4 | 115 |
| post — post-Sway | 3 | 20 | 49 | 34 | 9 | 115 |

- Baseline top-box: 3.5% (ceiling threshold 60.0%).
- Top-box difference: 0.043 95% CI [-0.019, 0.111]; top-2-box: -0.052 95% CI [-0.176, 0.074] [a15]
- Group means: baseline **3.33** (SD 0.76), n=115; post **3.23** (SD 0.92), n=115.
- **Welch mean difference (post − pre): -0.104**, 95% CI [-0.323, 0.114], p=0.3483 [a16]
- Mann–Whitney U robustness: p=0.3138 [a17]
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a18]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a19]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 2.3 pp [a20]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a21]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.2825, gap=0.141 SD → **arm-b-only**.
- out of class seeking: p=0.0306, gap=0.285 SD → **arm-b-only**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a22]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 115 baseline completers (forced-response). [a23]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a24]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 209 / 193 | -1.10 [-4.71, 2.52], p=0.5520 | -1.16 [-4.79, 2.46], p=0.5280 |
| H2 in-class comfort (1–5) | 209 / 193 | 0.075 [-0.104, 0.254], p=0.4128 | 0.079 [-0.095, 0.253], p=0.3721 |
| H3 out-of-class seeking (1–5) | 209 / 193 | 0.166 [0.006, 0.326], p=0.0425 | 0.172 [0.010, 0.333], p=0.0369 |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a25]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 133 / 97 | 3.226 / 3.361 | -0.135 [-0.363, 0.093], p=0.2436 |
| URM vs non-URM | 34 / 195 | 3.353 / 3.277 | 0.076 [-0.229, 0.381], p=0.6187 |
| international vs domestic | 25 / 208 | 3.160 / 3.284 | -0.124 [-0.451, 0.203], p=0.4470 |
| first-gen vs continuing | 36 / 188 | 3.444 / 3.271 | 0.173 [-0.125, 0.471], p=0.2486 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **465** completers: sex 97.8%, race 95.1%, international 98.3%, first-gen 94.2% coverage. [a26]
- race5 (completers): Asian 79, Black 26, Hispanic 33, Other/Multiple 49, White 255.

### Satisfaction ("recommend") by group [a27]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 243 / 212 | 3.918 / 3.854 | 0.064 [-0.093, 0.221], p=0.4237 |
| URM vs non-URM | 62 / 380 | 3.887 / 3.868 | 0.019 [-0.194, 0.232], p=0.8620 |
| international vs domestic | 47 / 410 | 3.872 / 3.885 | -0.013 [-0.282, 0.256], p=0.9230 |
| first-gen vs continuing | 63 / 375 | 3.952 / 3.864 | 0.088 [-0.141, 0.318], p=0.4465 |

### Baseline differences — other constructs (arm A completers) [a28]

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
