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

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 4 | 36 | 79 | 94 | 23 | 236 |
| post — arm B (post-module) | 2 | 25 | 90 | 107 | 19 | 243 |

- Baseline top-box: 9.7% (ceiling threshold 60.0%).
- Top-box difference: -0.019 95% CI [-0.072, 0.032]; top-2-box: 0.023 95% CI [-0.066, 0.111] [a3]
- **Welch mean difference (post − pre): 0.071**, 95% CI [-0.086, 0.227], p=0.3750 [a4]
- Mann–Whitney U robustness: p=0.4546 [a5]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.63 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 0 | 0 | 8 | 80 | 148 | 236 |
| post — arm B (post-module) | 0 | 0 | 7 | 76 | 160 | 243 |

- Baseline top-box: 62.7% (ceiling threshold 60.0%).
- Top-box difference: 0.031 95% CI [-0.054, 0.116]; top-2-box: 0.005 95% CI [-0.029, 0.040] [a6]
- **No inferential test** (item saturated at baseline; §5.3).

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 14 | 48 | 48 | 14 | 124 |
| post — post-Sway | 0 | 23 | 95 | 97 | 17 | 232 |

- Baseline top-box: 11.3% (ceiling threshold 60.0%).
- Top-box difference: -0.040 95% CI [-0.113, 0.021]; top-2-box: -0.009 95% CI [-0.116, 0.099] [a7]
- **Welch mean difference (post − pre): -0.034**, 95% CI [-0.214, 0.145], p=0.7050 [a8]
- Mann–Whitney U robustness: p=0.7437 [a9]
- Pooling decision: pooled A+B (invariance p=0.6444, gap=0.061 SD ≤ thresholds) [a10]
- Baseline (arm-B Sway-completers) n=124; post-Sway n=232 (pools A, B); Sway completers=232.
- Realized MDE: d=0.312 (threshold d=0.2) [a11]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.68 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 0 | 2 | 38 | 84 | 124 |
| post — post-Sway | 0 | 1 | 5 | 54 | 64 | 124 |

- Baseline top-box: 67.7% (ceiling threshold 60.0%).
- Top-box difference: -0.161 95% CI [-0.277, -0.039]; top-2-box: -0.032 95% CI [-0.087, 0.016] [a12]
- **No inferential test** (item saturated at baseline; §5.3).
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a13]
- Baseline (arm-B Sway-completers) n=124; post-Sway n=124 (pools B); Sway completers=232.
- Realized MDE: d=0.356 (threshold d=0.2) [a14]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 81.0% (243/300); difference (A−B) -0.023 [a15]
- Materially-lower trigger (5.0% abs): **not tripped**.

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.6444, gap=0.061 SD → **pool**.
- out of class seeking: p=0.3484, gap=0.124 SD → **arm-b-only**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a16]

## Exploratory (non-confirmatory)

### Gender-proxy moderation of the TMB effect (H1–H3)

*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less accurate for unisex / non-Western names, so it partly stands in for name/culture. Suggestive only — **no confirmatory claim** — and because misclassification attenuates the interaction, a null here is not dispositive.*

- Proxy coverage: **93.1% classified** (F=244, M=202), unknown 6.9% of 479 completers. [a17]

Effect is the arm A→B mean difference (post − pre) within each stratum; the interaction is their difference (F − M) with a 95% CI and two-sided p. [a18]

| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |
|---|---|---|---|
| H1 peer agreement | -1.879 (n=120/124) | -3.020 (n=101/101) | 1.141 [-7.498, 9.780], p=0.7958 |
| H2 in class comfort | 0.084 (n=120/124) | 0.109 (n=101/101) | -0.025 [-0.350, 0.300], p=0.8812 |
| H3 out of class seeking | 0.004 (n=120/124) | 0.069 (n=101/101) | -0.065 [-0.274, 0.144], p=0.5407 |

## Audit trail

Each headline figure above cites a tag resolving here to its computation and data source.

- **[a1]** Welch t on peer_agreement (0–100), arm A vs arm B completers; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a2]** H1 exact-0% sensitivity: Welch re-run excluding exact-0% placements; comparisons.compare_h1.
- **[a3]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a4]** Welch t on in_class_comfort; stats_primitives.welch_test; data queries.sql:tmb_responses.
- **[a5]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; data queries.sql:tmb_responses.
- **[a6]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; data queries.sql:tmb_responses. Descriptive, no test.
- **[a7]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on in_class_comfort; stats_primitives.topbox_diff; data sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a8]** Welch t on in_class_comfort; stats_primitives.welch_test; data sway-return-1 pools (via sway_adapter).
- **[a9]** Mann–Whitney U (two-sided) on in_class_comfort; stats_primitives.mann_whitney; data sway-return-1 pools (via sway_adapter).
- **[a10]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a11]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a12]** Top-box/top-2-box difference (post − pre) with 95% Newcombe CI on out_of_class_seeking; stats_primitives.topbox_diff; data sway-return-1 pools (via sway_adapter). Descriptive, no test.
- **[a13]** Arm-invariance check (Welch on the two post-Sway pools) + pooling gate; sway.arm_invariance_check; data sway-return-1 pools (via sway_adapter).
- **[a14]** Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 two-sided, 80% power; pipeline.realized_mde.
- **[a15]** Completion rate among starters, per arm; attrition.completion_by_arm; data queries.sql:starter_counts.
- **[a16]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a17]** Gender-proxy coverage among completers; exploratory._coverage. Coarse name-inferred proxy (§5.7), no confirmatory claim.
- **[a18]** Gender moderation: arm A→B Welch effect within each proxy stratum and the difference-in-differences (F−M) interaction; exploratory._moderation.

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
