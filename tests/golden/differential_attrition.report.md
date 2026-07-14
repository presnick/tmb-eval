> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **50.41** (SD 19.45), n=168; median 50.0, IQR [38.0, 65.0].
- Post (arm B): mean **44.47** (SD 18.57), n=267.
- **Welch mean difference (post − pre): -5.94**, 95% CI [-9.65, -2.24], p=0.0017 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 2.4%, arm B = 2.2% (4 / 6 excluded).
  Sensitivity mean difference -6.15, 95% CI [-9.64, -2.66], p=0.0006 — **agrees with** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 4 | 9 |
| 10–19 | 3 | 14 |
| 20–29 | 16 | 36 |
| 30–39 | 23 | 46 |
| 40–49 | 35 | 56 |
| 50–59 | 31 | 48 |
| 60–69 | 29 | 35 |
| 70–79 | 16 | 14 |
| 80–89 | 9 | 8 |
| 90–100 | 2 | 1 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 2 | 30 | 70 | 55 | 11 | 168 |
| post — arm B (post-module) | 1 | 16 | 91 | 115 | 44 | 267 |

- Baseline top-box: 6.5% (ceiling threshold 60.0%).
- Top-box difference: 0.099 95% CI [0.037, 0.156]; top-2-box: 0.203 95% CI [0.106, 0.294] [a4]
- Group means: baseline **3.26** (SD 0.87), n=168; post **3.69** (SD 0.83), n=267.
- **Welch mean difference (post − pre): 0.437**, 95% CI [0.272, 0.602], p=<0.0001 [a5]
- Mann–Whitney U robustness: p=<0.0001 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 15 | 66 | 68 | 16 | 168 |
| post — arm B (post-module) | 3 | 21 | 88 | 127 | 28 | 267 |

- Baseline top-box: 9.5% (ceiling threshold 60.0%).
- Top-box difference: 0.010 95% CI [-0.053, 0.065]; top-2-box: 0.081 95% CI [-0.015, 0.175] [a7]
- Group means: baseline **3.47** (SD 0.85), n=168; post **3.58** (SD 0.82), n=267.
- **Welch mean difference (post − pre): 0.114**, 95% CI [-0.049, 0.277], p=0.1704 [a8]
- Mann–Whitney U robustness: p=0.1402 [a9]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 9 | 46 | 54 | 24 | 133 |
| post — post-Sway | 2 | 10 | 40 | 61 | 20 | 133 |

- Baseline top-box: 18.0% (ceiling threshold 60.0%).
- Top-box difference: -0.030 95% CI [-0.120, 0.060]; top-2-box: 0.023 95% CI [-0.094, 0.138] [a10]
- Group means: baseline **3.70** (SD 0.84), n=133; post **3.65** (SD 0.88), n=133.
- **Welch mean difference (post − pre): -0.045**, 95% CI [-0.253, 0.163], p=0.6698 [a11]
- Mann–Whitney U robustness: p=0.8691 [a12]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a13]
- Baseline (arm-B Sway-completers) n=133; post-Sway n=133 (pools B); Sway completers=231.
- Realized MDE: d=0.344 (threshold d=0.2) [a14]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 9 | 47 | 64 | 13 | 133 |
| post — post-Sway | 0 | 17 | 84 | 96 | 34 | 231 |

- Baseline top-box: 9.8% (ceiling threshold 60.0%).
- Top-box difference: 0.049 95% CI [-0.025, 0.114]; top-2-box: -0.016 95% CI [-0.119, 0.089] [a15]
- Group means: baseline **3.61** (SD 0.76), n=133; post **3.64** (SD 0.82), n=231.
- **Welch mean difference (post − pre): 0.027**, 95% CI [-0.140, 0.195], p=0.7481 [a16]
- Mann–Whitney U robustness: p=0.8297 [a17]
- Pooling decision: pooled A+B (invariance not tripped: p=0.7958 ≥ 0.10 and gap=0.035 SD ≤ 0.1) [a18]
- Baseline (arm-B Sway-completers) n=133; post-Sway n=231 (pools A, B); Sway completers=231.
- Realized MDE: d=0.305 (threshold d=0.2) [a19]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 56.0% (168/300); Arm B: 89.0% (267/300); difference (A−B) -33.0 pp [a20]
- Material-gap trigger (5.0% abs): **TRIPPED (arm A lower → Lee bounds)**.

Differential attrition detected → Lee (2009) bounds on the TMB effect (post − pre); headline framed within the bounds [a21]:

| hypothesis | point | Lee bounds | trim arm (q) |
|---|---:|---|---|
| h1-agreement | -5.943 | [-17.054, 5.089] | B (0.371) |
| h2-comfort | 0.437 | [-0.006, 0.952] | B (0.371) |
| h3-seeking | 0.114 | [-0.298, 0.619] | B (0.371) |

### In-app item integrity (forced-response completeness)

- ✓ No item-level missingness among completers (as expected — items are forced-response). [a22]

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.4037, gap=0.109 SD → **arm-b-only**.
- out of class seeking: p=0.7958, gap=0.035 SD → **pool**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a23]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 133 baseline completers (forced-response). [a24]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a25]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 147 / 235 | -6.61 [-10.54, -2.69], p=0.0010 | -6.20 [-10.09, -2.30], p=0.0019 |
| H2 in-class comfort (1–5) | 147 / 235 | 0.339 [0.163, 0.514], p=0.0002 | 0.353 [0.179, 0.528], p=<0.0001 |
| H3 out-of-class seeking (1–5) | 147 / 235 | 0.147 [-0.029, 0.323], p=0.1018 | 0.154 [-0.018, 0.327], p=0.0793 |

### Baseline hypotheses — in-class comfort (1–5) at baseline (arm A completers)

*Directional main-effect claim (conditional): women / URM / international / first-generation students start with **lower** baseline in-class comfort (estimand: arm A, untreated). Difference is focal − reference; a group cell below k=10 is suppressed. [a26]*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 93 / 73 | 3.301 / 3.219 | 0.082 [-0.189, 0.353], p=0.5511 |
| URM vs non-URM | 11 / 146 | 3.000 / 3.295 | -0.295 [-0.906, 0.317], p=0.3129 |
| international vs domestic | 12 / 153 | 3.333 / 3.255 | 0.078 [-0.557, 0.714], p=0.7931 |
| first-gen vs continuing | 27 / 135 | 3.296 / 3.274 | 0.022 [-0.260, 0.304], p=0.8749 |

## Exploratory (non-confirmatory)

*Conditional on the registrar demographic release; **main-effect group contrasts only**, no confirmatory claim. The name-inferred gender proxy has been retired.*

### Demographic coverage (completers)

- Among **435** completers: sex 97.7%, race 95.4%, international 98.6%, first-gen 95.6% coverage. [a27]
- race5 (completers): Asian 79, Black 17, Hispanic 29, Other/Multiple 60, White 230.

### Satisfaction ("recommend") by group [a28]

*Powered group-level difference, no strong prior; non-confirmatory.*

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 215 / 210 | 3.926 / 3.952 | -0.027 [-0.177, 0.123], p=0.7259 |
| URM vs non-URM | 48 / 367 | 4.000 / 3.937 | 0.063 [-0.167, 0.293], p=0.5881 |
| international vs domestic | 36 / 393 | 3.833 / 3.949 | -0.116 [-0.422, 0.191], p=0.4495 |
| first-gen vs continuing | 72 / 344 | 4.139 / 3.898 | 0.241 [0.045, 0.437], p=0.0167 |

### Baseline differences — other constructs (arm A completers) [a29]

*The in-class-comfort baseline is the confirmatory claim (above); these two constructs are its exploratory companions.*

**expected peer agreement (0–100%)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 93 / 73 | 50.37 / 50.07 | 0.30 [-5.88, 6.48], p=0.9244 |
| URM vs non-URM | 11 / 146 | 61.00 / 49.99 | 11.01 [1.81, 20.20], p=0.0225 |
| international vs domestic | 12 / 153 | 60.67 / 49.61 | 11.06 [1.70, 20.42], p=0.0237 |
| first-gen vs continuing | 27 / 135 | 51.11 / 50.45 | 0.66 [-8.74, 10.06], p=0.8874 |

**out-of-class seeking (1–5)**

| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |
|---|---:|---|---|
| women vs men | 93 / 73 | 3.538 / 3.397 | 0.140 [-0.122, 0.403], p=0.2922 |
| URM vs non-URM | 11 / 146 | 3.545 / 3.438 | 0.107 [-0.369, 0.583], p=0.6337 |
| international vs domestic | 12 / 153 | 3.250 / 3.477 | -0.227 [-0.789, 0.334], p=0.3973 |
| first-gen vs continuing | 27 / 135 | 3.333 / 3.481 | -0.148 [-0.489, 0.193], p=0.3856 |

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
- **[a21]** Lee (2009) trimming bounds on the affected TMB contrasts, trimming the over-selected arm; attrition.lee_bounds.
- **[a22]** In-app completer vs non-null count, per arm × item; forced-response means 0 expected; pipeline.inapp_integrity_check.
- **[a23]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a24]** Sway-baseline (arm-B ∩ Sway-completer) non-null vs eligible count, per item; sway.sway_baseline_integrity.
- **[a25]** Additive ANCOVA (outcome ~ arm + sex + race5 + intl + first_gen; OLS, HC1 robust SEs); arm coefficient = adjusted ATE (B − A), beside the unadjusted Welch on the same complete-case subsample; demographics.additive_ancova. Secondary confirmatory, conditional (§5.1a).
- **[a26]** Baseline group-difference contrasts on in-class comfort among arm-A completers (estimand: untreated baseline); focal − reference Welch mean difference; demographics.group_difference. Secondary confirmatory, conditional; k=10 small-cell suppression (§5 / §6).
- **[a27]** Per-field demographic coverage among completers (complete-case denominators) + k-anon-suppressed race5 breakdown; demographics.coverage. Conditional, non-confirmatory (§5.7).
- **[a28]** Differential satisfaction ('recommend') by demographic group (both arms); focal − reference Welch mean difference; demographics.group_difference. Exploratory, non-confirmatory (§5.7).
- **[a29]** Baseline (arm-A completer) group differences on the two non-confirmatory constructs (expected peer agreement, out-of-class seeking); demographics.group_difference. Exploratory (§5.7).

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
