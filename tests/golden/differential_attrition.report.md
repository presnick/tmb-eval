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

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 2 | 30 | 70 | 55 | 11 | 168 |
| post — arm B (post-module) | 1 | 16 | 91 | 115 | 44 | 267 |

- Baseline top-box: 6.5% (ceiling threshold 60.0%).
- Top-box difference: 0.099 95% CI [0.037, 0.156]; top-2-box: 0.203 95% CI [0.106, 0.294] [a3]
- **Welch mean difference (post − pre): 0.437**, 95% CI [0.272, 0.602], p=<0.0001 [a4]
- Mann–Whitney U robustness: p=<0.0001 [a5]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 15 | 66 | 68 | 16 | 168 |
| post — arm B (post-module) | 3 | 21 | 88 | 127 | 28 | 267 |

- Baseline top-box: 9.5% (ceiling threshold 60.0%).
- Top-box difference: 0.010 95% CI [-0.053, 0.065]; top-2-box: 0.081 95% CI [-0.015, 0.175] [a6]
- **Welch mean difference (post − pre): 0.114**, 95% CI [-0.049, 0.277], p=0.1704 [a7]
- Mann–Whitney U robustness: p=0.1402 [a8]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 9 | 46 | 54 | 24 | 133 |
| post — post-Sway | 2 | 10 | 40 | 61 | 20 | 133 |

- Baseline top-box: 18.0% (ceiling threshold 60.0%).
- Top-box difference: -0.030 95% CI [-0.120, 0.060]; top-2-box: 0.023 95% CI [-0.094, 0.138] [a9]
- **Welch mean difference (post − pre): -0.045**, 95% CI [-0.253, 0.163], p=0.6698 [a10]
- Mann–Whitney U robustness: p=0.8691 [a11]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a12]
- Baseline (arm-B Sway-completers) n=133; post-Sway n=133 (pools B); Sway completers=231.
- Realized MDE: d=0.344 (threshold d=0.2) [a13]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 9 | 47 | 64 | 13 | 133 |
| post — post-Sway | 0 | 17 | 84 | 96 | 34 | 231 |

- Baseline top-box: 9.8% (ceiling threshold 60.0%).
- Top-box difference: 0.049 95% CI [-0.025, 0.114]; top-2-box: -0.016 95% CI [-0.119, 0.089] [a14]
- **Welch mean difference (post − pre): 0.027**, 95% CI [-0.140, 0.195], p=0.7481 [a15]
- Mann–Whitney U robustness: p=0.8297 [a16]
- Pooling decision: pooled A+B (invariance p=0.7958, gap=0.035 SD ≤ thresholds) [a17]
- Baseline (arm-B Sway-completers) n=133; post-Sway n=231 (pools A, B); Sway completers=231.
- Realized MDE: d=0.305 (threshold d=0.2) [a18]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 56.0% (168/300); Arm B: 89.0% (267/300); difference (A−B) -0.330 [a19]
- Materially-lower trigger (5.0% abs): **TRIPPED**.

Differential attrition detected → Lee (2009) bounds on the TMB effect (post − pre); headline framed within the bounds [a20]:

| hypothesis | point | Lee bounds | trim arm (q) |
|---|---:|---|---|
| h1-agreement | -5.943 | [-17.054, 5.089] | B (0.371) |
| h2-comfort | 0.437 | [-0.006, 0.952] | B (0.371) |
| h3-seeking | 0.114 | [-0.298, 0.619] | B (0.371) |

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.4037, gap=0.109 SD → **arm-b-only**.
- out of class seeking: p=0.7958, gap=0.035 SD → **pool**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a21]

## Exploratory (non-confirmatory)

### Gender-proxy moderation of the TMB effect (H1–H3)

*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less accurate for unisex / non-Western names, so it partly stands in for name/culture. Suggestive only — **no confirmatory claim** — and because misclassification attenuates the interaction, a null here is not dispositive.*

- Proxy coverage: **91.7% classified** (F=211, M=188), unknown 8.3% of 435 completers. [a22]

Effect is the arm A→B mean difference (post − pre) within each stratum; the interaction is their difference (F − M) with a 95% CI and two-sided p. [a23]

| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |
|---|---|---|---|
| H1 peer agreement | -8.898 (n=86/125) | -2.363 (n=73/115) | -6.535 [-14.285, 1.215], p=0.0984 |
| H2 in class comfort | 0.539 (n=86/125) | 0.342 (n=73/115) | 0.197 [-0.149, 0.543], p=0.2644 |
| H3 out of class seeking | 0.107 (n=86/125) | 0.061 (n=73/115) | 0.046 [-0.293, 0.384], p=0.7910 |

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
- **[a20]** Lee (2009) trimming bounds on the affected TMB contrasts, trimming the over-selected arm; attrition.lee_bounds.
- **[a21]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a22]** Gender-proxy coverage among completers; exploratory._coverage. Coarse name-inferred proxy (§5.7), no confirmatory claim.
- **[a23]** Gender moderation: arm A→B Welch effect within each proxy stratum and the difference-in-differences (F−M) interaction; exploratory._moderation.

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
