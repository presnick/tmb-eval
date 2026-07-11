# tmb-eval — 2026 Evaluation Analysis

Purpose-built, pre-registered analysis code for the 2026 **Trust My Brain (TMB)**
first-year module evaluation and its optional **Sway** component. Built and tested
against **simulated data** *before* the cohort runs; this repository is the frozen
artifact the pre-registration
([`docs/PRE-REGISTRATION.md`](docs/PRE-REGISTRATION.md)) points at.

This is a standalone extract of the analysis pipeline. The TMB application itself
(the module, its server, admin, and infrastructure) is a separate private
repository; **nothing here depends on it**. The code runs entirely on synthetic
fixtures — no database, no live Sway export — so anyone can reproduce the
pre-registered analysis from a clean clone.

The public repository is the single source of truth for the analysis code; the
private monorepo consumes it as a git submodule.

## Layout

| File | Role | Status |
|------|------|--------|
| [`FORMAT.md`](FORMAT.md) | The two canonical ingestion contracts (`inapp-eval-1`, `sway-return-1`) | ✅ Batch 0 |
| `canonical.py` | Format constants + validators + the `user_ref` ordering rule | ✅ Batch 0 |
| `inapp_exporter.py` | Raw DB rows → `inapp-eval-1` (B1→B, coercion, hash, de-order) | ✅ Batch 0 |
| `simulate.py` | Synthetic cohorts → both canonical files (6 scenarios) | ✅ Batch 0 |
| `decision_rule.py` | Ceiling rule (top-box ≥ 0.60) + H1 no-floor | ✅ Batch 1 |
| `comparisons.py` | H1–H5 (Welch; M–W + top-box CI for engagement; H1 exact-0%) | ✅ Batch 1 |
| `sway_adapter.py` | Custom Sway export → `sway-return-1` (validator lives in `canonical.py`) | ✅ Batch 2 |
| `sway.py` | Arm-invariance check + pooling gate → H4/H5 pooled estimate | ✅ Batch 2 |
| `attrition.py` | Completion-by-arm + Lee (2009) trimming bounds | ✅ Batch 3 |
| `pipeline.py` | Orchestrator: `analyze(inapp, sway)` → one structured results object (+ MDE) | ✅ Batch 4 |
| `report.py` | Pre-registered Markdown report + audit trail | ✅ Batch 4 |
| `queries.sql` | Raw-response extraction feeding `inapp_exporter` (DEFERRED real-data run) | ✅ Batch 4 |
| `demographics.py` | Shared §4.4 machinery: group contrasts, additive ANCOVA, coverage (conditional) | ✅ |
| `comparisons.py` (demographic) | §5.1a covariate-adjusted ATE + baseline group-difference hypotheses (conditional confirmatory) | ✅ |
| `exploratory.py` | §5.7 main-effect demographic looks: satisfaction-by-group + other-construct baselines (non-confirmatory) | ✅ |
| `latex.py` | Referenceable LaTeX: `\newcommand` macros + `booktabs` tables + index | ✅ |
| `tests/golden/` | Committed sample report + LaTeX per scenario (golden-file drift guard) | ✅ Batch 4 |

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt            # runtime: numpy, scipy, statsmodels
pip install -r requirements-dev.txt        # tests: pytest
```

`requirements.txt` is the pinned **runtime** dependency set — the frozen artifact
the pre-registration relies on. Test tooling lives separately in
`requirements-dev.txt`.

## Run

```bash
# Emit canonical fixtures for one scenario (or `all`) into ./fixtures/
python simulate.py all --out-dir fixtures --seed 20260703

# Render the pre-registered report for a scenario (or `all`) to stdout / a dir
python report.py realistic
python report.py all --out-dir tests/golden      # regenerate golden samples
python report.py all --out-dir tests/golden --latex   # also (re)emit the LaTeX

# Emit referenceable LaTeX for a scenario (macros + tables + index)
python latex.py realistic --out-dir latex

# Tests
python -m pytest
```

## Referencing results in LaTeX / Overleaf (no copy-paste)

`latex.py` renders the same `results` object as the report into three files so a
manuscript never hard-codes a number — regenerate and every figure updates:

- `<scenario>.results.tex` — `\newcommand` macros, one per figure. `\input` it and
  reference e.g. `\tmbHoneDiff`, `\tmbHoneCIlow`, `\tmbHoneP`, `\tmbHfourPooling`.
- `<scenario>.results-tables.tex` — ready-to-`\input` `booktabs` tables (H1–H5
  confirmatory + the §5.1a covariate-adjusted ATE + the conditional demographic
  group differences). Needs `\usepackage{booktabs}`. Conditional cells render `--`
  when the registrar demographics were not released.
- `<scenario>.results-macros.md` — index of every macro and its meaning.

```latex
\input{results.tex}
The module lowered expected peer agreement by \tmbHoneDiff\ points
(95\% CI $[\tmbHoneCIlow, \tmbHoneCIhigh]$, $p \tmbHoneP$).
```

**Stability:** the macro *set* is identical across runs/scenarios; inapplicable
values (a ceiling-suppressed test, Lee bounds when attrition didn't trip) render
`--`, so `\input` always resolves. **Simulated guard:** `\tmbSimulated` is
`true`/`false` and the header shouts SIMULATED — gate a "do not submit" watermark on
it. **Overleaf:** link the Overleaf project to this repo (git) so a regenerate +
commit propagates automatically; otherwise re-upload the one `results.tex`.

Scenarios: `null`, `realistic`, `ceiling`, `sway_pooling_equal`,
`sway_pooling_diverge`, `differential_attrition`, `boundary`, `baseline_gap`
(injected female-lower baseline, exercises the confirmatory demographic contrast),
`no_demographics` (no registrar join → demographic tiers "not conducted") — see
`simulate.py` docstring for what each exercises.

## Reproducibility & anonymization

- **Deterministic**: same (scenario, seed) → byte-identical output; `generated_at`
  is a fixed constant, never read from the clock.
- **Anonymized ordering**: exports are sorted by the salted `user_ref` hash (never
  DB/id order), which removes the signup-order / `id % 2` arm-parity side channel
  while staying deterministic. All downstream stats are order-invariant. See
  [`FORMAT.md`](FORMAT.md).

## Data

The [`data/`](data/) directory is the home for the de-identified canonical files
once the cohort completes. It ships empty. **Raw DB dumps, raw Sway exports, and
the hashing salt are never committed** — see [`data/README.md`](data/README.md) for
the policy and the `.gitignore` guard that enforces it.

## License

MIT — see [`LICENSE`](LICENSE).
