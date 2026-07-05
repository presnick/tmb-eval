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

### H2 — in class comfort (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 3 | 35 | 109 | 73 | 16 | 236 |
| post — arm B (post-module) | 5 | 29 | 89 | 82 | 24 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.037 95% CI [-0.015, 0.090]; top-2-box: 0.086 95% CI [-0.004, 0.174] [a3]
- **Welch mean difference (post − pre): 0.126**, 95% CI [-0.034, 0.287], p=0.1227 [a4]
- Mann–Whitney U robustness: p=0.0868 [a5]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 1 | 48 | 94 | 74 | 19 | 236 |
| post — arm B (post-module) | 1 | 27 | 93 | 97 | 11 | 229 |

- Baseline top-box: 8.1% (ceiling threshold 60.0%).
- Top-box difference: -0.032 95% CI [-0.079, 0.013]; top-2-box: 0.078 95% CI [-0.012, 0.166] [a6]
- **Welch mean difference (post − pre): 0.130**, 95% CI [-0.021, 0.282], p=0.0923 [a7]
- Mann–Whitney U robustness: p=0.0625 [a8]

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 3 | 16 | 43 | 40 | 13 | 115 |
| post — post-Sway | 0 | 18 | 50 | 39 | 8 | 115 |

- Baseline top-box: 11.3% (ceiling threshold 60.0%).
- Top-box difference: -0.043 95% CI [-0.122, 0.033]; top-2-box: -0.052 95% CI [-0.177, 0.075] [a9]
- **Welch mean difference (post − pre): -0.061**, 95% CI [-0.292, 0.170], p=0.6042 [a10]
- Mann–Whitney U robustness: p=0.4973 [a11]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a12]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a13]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 1 | 13 | 52 | 45 | 4 | 115 |
| post — post-Sway | 3 | 20 | 49 | 34 | 9 | 115 |

- Baseline top-box: 3.5% (ceiling threshold 60.0%).
- Top-box difference: 0.043 95% CI [-0.019, 0.111]; top-2-box: -0.052 95% CI [-0.176, 0.074] [a14]
- **Welch mean difference (post − pre): -0.104**, 95% CI [-0.323, 0.114], p=0.3483 [a15]
- Mann–Whitney U robustness: p=0.3138 [a16]
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a17]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a18]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 0.023 [a19]
- Materially-lower trigger (5.0% abs): **not tripped**.

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.2825, gap=0.141 SD → **arm-b-only**.
- out of class seeking: p=0.0306, gap=0.285 SD → **arm-b-only**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a20]

## Exploratory (non-confirmatory)

### Gender-proxy moderation of the TMB effect (H1–H3)

*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less accurate for unisex / non-Western names, so it partly stands in for name/culture. Suggestive only — **no confirmatory claim** — and because misclassification attenuates the interaction, a null here is not dispositive.*

- Proxy coverage: **91.6% classified** (F=227, M=199), unknown 8.4% of 465 completers. [a21]

Effect is the arm A→B mean difference (post − pre) within each stratum; the interaction is their difference (F − M) with a 95% CI and two-sided p. [a22]

| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |
|---|---|---|---|
| H1 peer agreement | -2.060 (n=124/103) | -0.975 (n=97/102) | -1.085 [-8.390, 6.220], p=0.7709 |
| H2 in class comfort | 0.077 (n=124/103) | 0.207 (n=97/102) | -0.129 [-0.463, 0.204], p=0.4472 |
| H3 out of class seeking | 0.205 (n=124/103) | 0.087 (n=97/102) | 0.117 [-0.204, 0.438], p=0.4740 |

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
- **[a20]** Sway completion ⇔ pool-inclusion check: per-arm completer count vs pool n (each item) + cross-item equality; sway.pool_integrity_check.
- **[a21]** Gender-proxy coverage among completers; exploratory._coverage. Coarse name-inferred proxy (§5.7), no confirmatory claim.
- **[a22]** Gender moderation: arm A→B Welch effect within each proxy stratum and the difference-in-differences (F−M) interaction; exploratory._moderation.

---

> ⚠️ **Reminder — this report is built on SIMULATED data. The figures above are fabricated and are NOT real evaluation results.**
