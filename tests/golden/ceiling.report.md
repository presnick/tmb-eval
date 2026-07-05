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
| post — arm B (post-module) | 3 | 24 | 79 | 94 | 29 | 229 |

- Baseline top-box: 6.8% (ceiling threshold 60.0%).
- Top-box difference: 0.059 95% CI [0.005, 0.114]; top-2-box: 0.160 95% CI [0.069, 0.247] [a3]
- **Welch mean difference (post − pre): 0.262**, 95% CI [0.103, 0.420], p=0.0012 [a4]
- Mann–Whitney U robustness: p=0.0007 [a5]

### H3 — out of class seeking (1–5) · TMB effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.73 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm A (pre-module) | 0 | 0 | 1 | 63 | 172 | 236 |
| post — arm B (post-module) | 0 | 0 | 1 | 29 | 199 | 229 |

- Baseline top-box: 72.9% (ceiling threshold 60.0%).
- Top-box difference: 0.140 95% CI [0.068, 0.211]; top-2-box: -0.000 95% CI [-0.020, 0.020] [a6]
- **No inferential test** (item saturated at baseline; §5.3).

## Sway marginal effects — post-module baseline vs pooled post-Sway

### H4 — in class comfort (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 2 | 13 | 42 | 43 | 15 | 115 |
| post — post-Sway | 0 | 7 | 56 | 48 | 4 | 115 |

- Baseline top-box: 13.0% (ceiling threshold 60.0%).
- Top-box difference: -0.096 95% CI [-0.172, -0.024]; top-2-box: -0.052 95% CI [-0.178, 0.076] [a7]
- **Welch mean difference (post − pre): -0.061**, 95% CI [-0.270, 0.148], p=0.5658 [a8]
- Mann–Whitney U robustness: p=0.4693 [a9]
- Pooling decision: **arm-B pool only** (invariance tripped: gap>0.1SD) [a10]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a11]
  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant result cannot rule out a small marginal effect (§5.4).

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ceiling**

*Baseline top-box 0.88 ≥ 0.60: item saturated at baseline; descriptive distributions only, no inferential test (§5.3).*

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 0 | 0 | 1 | 13 | 101 | 115 |
| post — post-Sway | 0 | 0 | 3 | 50 | 62 | 115 |

- Baseline top-box: 87.8% (ceiling threshold 60.0%).
- Top-box difference: -0.339 95% CI [-0.442, -0.225]; top-2-box: -0.017 95% CI [-0.066, 0.025] [a12]
- **No inferential test** (item saturated at baseline; §5.3).
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a13]
- Baseline (arm-B Sway-completers) n=115; post-Sway n=115 (pools B); Sway completers=233.
- Realized MDE: d=0.369 (threshold d=0.2) [a14]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 0.023 [a15]
- Materially-lower trigger (5.0% abs): **not tripped**.

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=0.3441, gap=0.124 SD → **arm-b-only**.
- out of class seeking: p=0.0089, gap=0.346 SD → **arm-b-only**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a16]

## Exploratory (non-confirmatory)

### Gender-proxy moderation of the TMB effect (H1–H3)

*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less accurate for unisex / non-Western names, so it partly stands in for name/culture. Suggestive only — **no confirmatory claim** — and because misclassification attenuates the interaction, a null here is not dispositive.*

- Proxy coverage: **91.6% classified** (F=227, M=199), unknown 8.4% of 465 completers. [a17]

Effect is the arm A→B mean difference (post − pre) within each stratum; the interaction is their difference (F − M) with a 95% CI and two-sided p. [a18]

| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |
|---|---|---|---|
| H1 peer agreement | -2.060 (n=124/103) | -0.975 (n=97/102) | -1.085 [-8.390, 6.220], p=0.7709 |
| H2 in class comfort | 0.174 (n=124/103) | 0.373 (n=97/102) | -0.199 [-0.527, 0.129], p=0.2345 |
| H3 out of class seeking | 0.116 (n=124/103) | 0.153 (n=97/102) | -0.038 [-0.197, 0.122], p=0.6436 |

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
