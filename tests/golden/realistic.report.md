> # ⚠️ SIMULATED DATA — NOT REAL RESULTS
>
> This report was generated from **synthetic fixtures** to build and validate the analysis code. **Every figure below is fabricated.** Do **not** cite, circulate, or interpret any number here as an actual evaluation result. A real run is stamped `Source: db-export` and carries no such banner.

# TMB 2026 Evaluation Report — cohort 2026  ⚠️ SIMULATED DATA

*Source: **simulate** · in-app generated 2026-09-15T12:00:00Z · Sway generated 2026-09-15T12:00:00Z.*

Confirmatory analyses per the pre-registration (H1–H5 + two registered gating checks). Ceiling-flagged engagement items report descriptive distributions only; H1 is always reported (no floor).

## TMB (module) effects — arm A (pre) vs arm B (post), completers

### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)

*No floor rule (§5.3): the test is reported at every baseline level.*

- Baseline (arm A): mean **51.90** (SD 19.06), n=236; median 50.5, IQR [39.0, 65.0].
- Post (arm B): mean **43.72** (SD 18.76), n=229.
- **Welch mean difference (post − pre): -8.18**, 95% CI [-11.63, -4.74], p=<0.0001 [a1]

- **Exact-0% sensitivity** [a2]: exact-0% rate arm A = 1.3%, arm B = 2.6% (3 / 6 excluded).
  Sensitivity mean difference -7.67, 95% CI [-10.97, -4.38], p=<0.0001 — **agrees with** the primary.

- Full distribution (decile bins) [a3]:

| bin (%) | baseline (arm A) | post (arm B) |
|---|---:|---:|
| 0–9 | 3 | 10 |
| 10–19 | 5 | 11 |
| 20–29 | 19 | 29 |
| 30–39 | 34 | 41 |
| 40–49 | 47 | 47 |
| 50–59 | 46 | 49 |
| 60–69 | 40 | 22 |
| 70–79 | 20 | 12 |
| 80–89 | 16 | 7 |
| 90–100 | 6 | 1 |

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 35 | 109 | 73 | 16 | 236 |
| post — arm B (post-module) | 3 | 21 | 81 | 94 | 30 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.063 95% CI [0.009, 0.119]; top-2-box: 0.164 95% CI [0.074, 0.251] [a4]
- Group means: baseline **3.27** (SD 0.84), n=236; post **3.55** (SD 0.88), n=229.
- **Welch mean difference (post − pre): 0.283**, 95% CI [0.126, 0.440], p=0.0004 [a5]
- Mann–Whitney U robustness: p=0.0002 [a6]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 1 | 48 | 94 | 74 | 19 | 236 |
| post — arm B (post-module) | 1 | 15 | 86 | 100 | 27 | 229 |

- Baseline top-box: 8.1% (ceiling threshold 60.0%).
- Top-box difference: 0.037 95% CI [-0.018, 0.093]; top-2-box: 0.161 95% CI [0.070, 0.248] [a7]
- Group means: baseline **3.26** (SD 0.89), n=236; post **3.60** (SD 0.80), n=229.
- **Welch mean difference (post − pre): 0.336**, 95% CI [0.182, 0.489], p=<0.0001 [a8]
- Mann–Whitney U robustness: p=<0.0001 [a9]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 2 | 12 | 43 | 42 | 16 | 115 |
| post — post-Sway | 0 | 8 | 40 | 54 | 13 | 115 |

- Baseline top-box: 13.9% (ceiling threshold 60.0%).
- Top-box difference: -0.026 95% CI [-0.114, 0.062]; top-2-box: 0.078 95% CI [-0.050, 0.203] [a10]
- Group means: baseline **3.50** (SD 0.92), n=115; post **3.63** (SD 0.78), n=115.
- **Welch mean difference (post − pre): 0.122**, 95% CI [-0.100, 0.343], p=0.2800 [a11]
- Mann–Whitney U robustness: p=0.3160 [a12]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a13]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a14]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 1 | 6 | 50 | 47 | 11 | 115 |
| post — post-Sway | 0 | 14 | 45 | 44 | 12 | 115 |

- Baseline top-box: 9.6% (ceiling threshold 60.0%).
- Top-box difference: 0.009 95% CI [-0.072, 0.089]; top-2-box: -0.017 95% CI [-0.144, 0.110] [a15]
- Group means: baseline **3.53** (SD 0.78), n=115; post **3.47** (SD 0.84), n=115.
- **Welch mean difference (post − pre): -0.061**, 95% CI [-0.271, 0.149], p=0.5690 [a16]
- Mann–Whitney U robustness: p=0.5798 [a17]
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

- in class comfort: p=0.4217, gap=0.105 SD → **arm-b-only**.
- out of class seeking: p=0.0067, gap=0.359 SD → **arm-b-only**.

### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (tolerance max(0.5%, 1 record)). [a22]

### Sway-baseline integrity (arm-B in-app join)

- ✓ No item-level missingness among the 115 baseline completers (forced-response). [a23]

## Secondary confirmatory — demographic (conditional on registrar release)

### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion

*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), reported beside the unadjusted two-sample estimate on the **same** complete-case subsample. **Additive by design** — main effects only, no `arm × group` interaction. Same directional claim as the primary; precision/robustness, not a replacement, reported regardless of result. [a24]*

| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |
|---|---:|---|---|
| H1 expected peer agreement (0–100%) | 209 / 193 | -7.95 [-11.55, -4.35], p=<0.0001 | -8.01 [-11.62, -4.41], p=<0.0001 |
| H2 in-class comfort (1–5) | 209 / 193 | 0.230 [0.055, 0.405], p=0.0102 | 0.235 [0.064, 0.405], p=0.0072 |
| H3 out-of-class seeking (1–5) | 209 / 193 | 0.364 [0.203, 0.524], p=<0.0001 | 0.374 [0.211, 0.537], p=<0.0001 |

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
| women vs men | 133 / 97 | 52.15 / 50.37 | 1.78 [-3.28, 6.84], p=0.4889 |
| URM vs non-URM | 34 / 195 | 50.15 / 51.99 | -1.84 [-10.20, 6.51], p=0.6584 |
| international vs domestic | 25 / 208 | 54.48 / 51.60 | 2.88 [-5.32, 11.08], p=0.4789 |
| first-gen vs continuing | 36 / 188 | 49.69 / 52.64 | -2.94 [-10.30, 4.42], p=0.4251 |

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
