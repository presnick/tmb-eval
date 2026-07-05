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
| post — post-Sway | 1 | 1 | 23 | 66 | 48 | 139 |

- Baseline top-box: 13.7% (ceiling threshold 60.0%).
- Top-box difference: 0.209 95% CI [0.109, 0.304]; top-2-box: 0.302 95% CI [0.193, 0.401] [a9]
- **Welch mean difference (post − pre): 0.604**, 95% CI [0.409, 0.800], p=<0.0001 [a10]
- Mann–Whitney U robustness: p=<0.0001 [a11]
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a12]
- Baseline (arm-B Sway-completers) n=139; post-Sway n=139 (pools B); Sway completers=278.
- Realized MDE: d=0.336 (threshold d=0.2) [a13]

### H5 — out of class seeking (1–5) · Sway marginal effect (predicted **increase**) · flag: **ok**

| group | 1 | 2 | 3 | 4 | 5 | n |
|---|---:|---:|---:|---:|---:|---:|
| pre — arm-B baseline (post-module) | 1 | 8 | 56 | 56 | 18 | 139 |
| post — post-Sway | 0 | 2 | 31 | 67 | 39 | 139 |

- Baseline top-box: 12.9% (ceiling threshold 60.0%).
- Top-box difference: 0.151 95% CI [0.056, 0.243]; top-2-box: 0.230 95% CI [0.118, 0.334] [a14]
- **Welch mean difference (post − pre): 0.439**, 95% CI [0.254, 0.624], p=<0.0001 [a15]
- Mann–Whitney U robustness: p=<0.0001 [a16]
- Pooling decision: **arm-B pool only** (invariance tripped: p<0.1, gap>0.1SD) [a17]
- Baseline (arm-B Sway-completers) n=139; post-Sway n=139 (pools B); Sway completers=278.
- Realized MDE: d=0.336 (threshold d=0.2) [a18]

## Registered gating checks

### Completion-by-arm (gates the completers-only exclusion)

- Arm A: 78.7% (236/300); Arm B: 76.3% (229/300); difference (A−B) 0.023 [a19]
- Materially-lower trigger (5.0% abs): **not tripped**.

### Sway arm-invariance / pooling (gates H4–H5)

- in class comfort: p=<0.0001, gap=1.293 SD → **arm-b-only**.
- out of class seeking: p=<0.0001, gap=1.047 SD → **arm-b-only**.

### Sway pool integrity (completion ⇔ pool-inclusion contract)

- ✓ Consistent: per arm the completer count matches each item's pool n (within 1.0% tolerance). [a20]

## Exploratory (non-confirmatory)

### Gender-proxy moderation of the TMB effect (H1–H3)

*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less accurate for unisex / non-Western names, so it partly stands in for name/culture. Suggestive only — **no confirmatory claim** — and because misclassification attenuates the interaction, a null here is not dispositive.*

- Proxy coverage: **91.6% classified** (F=227, M=199), unknown 8.4% of 465 completers. [a21]

Effect is the arm A→B mean difference (post − pre) within each stratum; the interaction is their difference (F − M) with a 95% CI and two-sided p. [a22]

| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |
|---|---|---|---|
| H1 peer agreement | -3.983 (n=124/103) | -2.916 (n=97/102) | -1.066 [-8.348, 6.216], p=0.7741 |
| H2 in class comfort | 0.184 (n=124/103) | 0.393 (n=97/102) | -0.209 [-0.537, 0.119], p=0.2118 |
| H3 out of class seeking | 0.399 (n=124/103) | 0.293 (n=97/102) | 0.106 [-0.218, 0.429], p=0.5222 |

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
