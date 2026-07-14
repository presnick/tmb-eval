> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **51.09** (SD 19.13), n=782; median 51.0, IQR [39.0, 64.0].
- Post (arm B): mean **44.22** (SD 18.79), n=791.
- **Welch mean difference (post − pre): -6.87**, 95% CI [-8.74, -4.99], p=<0.0001 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 1.8%, arm B = 2.3% (14 / 18 excluded).
  Sensitivity mean difference -6.77, 95% CI [-8.55, -4.98], p=<0.0001 — **agrees with** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 20 | 35 |
| 10–19 | 23 | 36 |
| 20–29 | 54 | 85 |
| 30–39 | 105 | 157 |
| 40–49 | 151 | 172 |
| 50–59 | 167 | 150 |
| 60–69 | 141 | 83 |
| 70–79 | 69 | 45 |
| 80–89 | 39 | 19 |
| 90–100 | 13 | 9 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 28 | 168 | 328 | 205 | 53 | 782 |
| post — arm B (post-module) | 14 | 115 | 342 | 254 | 66 | 791 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.016 95% CI [-0.011, 0.042]; top-2-box: 0.075 95% CI [0.027, 0.122] [a4]
- Group means: baseline **3.11** (SD 0.94), n=782; post **3.31** (SD 0.88), n=791.
- **Welch mean difference (post − pre): 0.196**, 95% CI [0.106, 0.286], p=<0.0001 [a5]
- Mann–Whitney U robustness: p=<0.0001 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 7 | 132 | 314 | 259 | 70 | 782 |
| post — arm B (post-module) | 7 | 73 | 292 | 313 | 106 | 791 |

- Baseline top-box: 9.0% (ceiling threshold 60.0%).
- Top-box difference: 0.044 95% CI [0.013, 0.076]; top-2-box: 0.109 95% CI [0.060, 0.158] [a7]
- Group means: baseline **3.32** (SD 0.89), n=782; post **3.55** (SD 0.87), n=791.
- **Welch mean difference (post − pre): 0.230**, 95% CI [0.143, 0.317], p=<0.0001 [a8]
- Mann–Whitney U robustness: p=<0.0001 [a9]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 10 | 54 | 171 | 122 | 40 | 397 |
| post — post-Sway | 7 | 65 | 271 | 318 | 132 | 793 |

- Baseline top-box: 10.1% (ceiling threshold 60.0%).
- Top-box difference: 0.066 95% CI [0.024, 0.103]; top-2-box: 0.159 95% CI [0.099, 0.218] [a10]
- Group means: baseline **3.32** (SD 0.92), n=397; post **3.63** (SD 0.88), n=793.
- **Welch mean difference (post − pre): 0.312**, 95% CI [0.202, 0.421], p=<0.0001 [a11]
- Mann–Whitney U robustness: p=<0.0001 [a12]
- Pooling decision: pooled A+B (invariance not tripped: p=0.7595 ≥ 0.10 and gap=0.022 SD ≤ 0.1) [a13]
- Baseline (arm-B Sway-completers) n=397; post-Sway n=793 (pools A, B); Sway completers=793.
- Realized MDE: d=0.172 (threshold d=0.2) [a14]

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 4 | 36 | 155 | 149 | 53 | 397 |
| post — post-Sway | 4 | 74 | 250 | 365 | 100 | 793 |

- Baseline top-box: 13.4% (ceiling threshold 60.0%).
- Top-box difference: -0.007 95% CI [-0.050, 0.032]; top-2-box: 0.078 95% CI [0.018, 0.137] [a15]
- Group means: baseline **3.53** (SD 0.87), n=397; post **3.61** (SD 0.84), n=793.
- **Welch mean difference (post − pre): 0.078**, 95% CI [-0.026, 0.182], p=0.1434 [a16]
- Mann–Whitney U robustness: p=0.0850 [a17]
- Pooling decision: pooled A+B (invariance not tripped: p=0.4895 ≥ 0.10 and gap=0.049 SD ≤ 0.1) [a18]
- Baseline (arm-B Sway-completers) n=397; post-Sway n=793 (pools A, B); Sway completers=793.
- Realized MDE: d=0.172 (threshold d=0.2) [a19]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.2% (782/1000); Arm B: 79.1% (791/1000); difference (A−B) -0.9 pp [a20]
- Material-gap trigger (5.0% abs): **not tripped**.

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a21]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.7595, gap=0.022 SD → **pool**.
- out of class seeking: p=0.4895, gap=0.049 SD → **pool**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a22]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 397 baseline completers (forced-response). [a23]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a24]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 685 / 673 | -6.61 [-8.60, -4.63], p=<0.0001 | -6.69 [-8.68, -4.70], p=<0.0001 |
| H2 in-class comfort (1–5) | 685 / 673 | 0.206 [0.112, 0.301], p=<0.0001 | 0.191 [0.093, 0.288], p=0.0001 |
| H3 out-of-class seeking (1–5) | 685 / 673 | 0.251 [0.159, 0.344], p=<0.0001 | 0.255 [0.163, 0.347], p=<0.0001 |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a25]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 375 / 387 | 2.845 / 3.346 | -0.501 [-0.630, -0.372], p=<0.0001 |
| URM vs non-URM | 111 / 644 | 3.162 / 3.110 | 0.052 [-0.132, 0.236], p=0.5782 |
| international vs domestic | 65 / 699 | 3.000 / 3.119 | -0.119 [-0.344, 0.107], p=0.2974 |
| first-gen vs continuing | 112 / 635 | 3.223 / 3.113 | 0.110 [-0.067, 0.286], p=0.2207 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **1573** completers: sex 97.9%, race 95.2%, international 97.6%, first-gen 94.9% coverage. [a26]
- race5 (completers): Asian 287, Black 80, Hispanic 109, Other/Multiple 186, White 836.

### Satisfaction ("recommend") by group [a27]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 762 / 778 | 3.937 / 3.916 | 0.021 [-0.061, 0.102], p=0.6201 |
| URM vs non-URM | 207 / 1291 | 3.947 / 3.927 | 0.020 [-0.096, 0.135], p=0.7375 |
| international vs domestic | 128 / 1408 | 3.953 / 3.933 | 0.021 [-0.131, 0.172], p=0.7884 |
| first-gen vs continuing | 227 / 1265 | 4.018 / 3.911 | 0.107 [-0.004, 0.218], p=0.0587 |

### Baseline differences — other constructs (arm A completers) [a28]

*The in-class-comfort baseline is the confirmatory claim (above); these two constructs are its exploratory companions.*

**expected peer agreement (0–100%)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 375 / 387 | 51.69 / 50.05 | 1.64 [-1.07, 4.35], p=0.2358 |
| URM vs non-URM | 111 / 644 | 52.48 / 50.80 | 1.68 [-2.23, 5.59], p=0.3967 |
| international vs domestic | 65 / 699 | 51.63 / 50.99 | 0.64 [-3.84, 5.11], p=0.7769 |
| first-gen vs continuing | 112 / 635 | 52.79 / 50.91 | 1.89 [-1.81, 5.59], p=0.3152 |

**out-of-class seeking (1–5)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 375 / 387 | 3.325 / 3.307 | 0.018 [-0.109, 0.144], p=0.7821 |
| URM vs non-URM | 111 / 644 | 3.243 / 3.328 | -0.084 [-0.276, 0.107], p=0.3857 |
| international vs domestic | 65 / 699 | 3.262 / 3.345 | -0.083 [-0.291, 0.124], p=0.4276 |
| first-gen vs continuing | 112 / 635 | 3.312 / 3.317 | -0.004 [-0.179, 0.171], p=0.9637 |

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
