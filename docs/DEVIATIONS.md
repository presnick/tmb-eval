# Deviations and data-provenance log — TMB 2026 evaluation

Append-only. One entry per event that departs from the registered analysis plan,
or that an analyst needs to know before trusting a number.

The pre-registration is **frozen and registered** (`docs/PRE-REGISTRATION.md`, tag
`v2026-freeze`, https://osf.io/5b4fr/). It cannot be edited. This file is where
anything that happened *after* the freeze is recorded instead.

Entries are newest-last. Include: what changed, why, which participants, and —
most importantly — **what signal the pipeline will emit as a result**, so the next
person to see that signal can tell a known event from a new bug.

---

## 2026-08-11 — Two participants manually credited as complete

**What.** `progress.completed_at` was set by hand for two participants (app-DB
user ids 6579 and 7871; they reach the export only as salted hashes of their
referral email, so they are not identifiable in the analysis artifacts). Nothing
else on their rows was changed — in particular `last_completed` and
`currently_visiting` were deliberately **not** advanced, so both still sit
mid-module in the cursor fields.

**Why.** A session-cookie expiry defect silently discarded their module runs: the
browser's cookie lapsed at a fixed 7 days from login, every subsequent write was
rejected with 401, and their client predated the error-surfacing fix, so nothing
told them. Their responses were never persisted and are **unrecoverable** — the
payloads never reached the server, and the client cache does not survive the page
reload by which a student discovers the problem. Both students had in fact worked
through the module; crediting them was judged fairer than requiring them to redo
40+ minutes of work lost to our defect. See
`plans/2026-08-11-silent-write-loss-session-death.md` in the application repo.

**What the data looks like now.**

| user | arm | items present | notes |
|------|-----|---------------|-------|
| 7871 | A   | all three     | Arm-A items come from `introduction/pre-survey/*`, which saved normally on Aug 1. Missing only `recommend` (universal, `conclusion/post-survey/recommend`). |
| 6579 | B1  | **none**      | Zero answers, zero predictions, zero reflections. A completer with an entirely empty payload. |

**Expected pipeline signal — read this before investigating.**
`pipeline.inapp_integrity_check` will report **one missing completer on each of the
three arm-B items**, set `ok: false`, and `report.py` will surface it prominently
as a probable extraction/join bug. That is *this* event, not a new defect. The
check is behaving correctly: its own docstring names "persistence failure" as a
cause, and a persistence failure is exactly what happened.

If the shortfall is **more than 1 per arm-B item**, something else is wrong and is
worth investigating.

**Interaction with the registered plan.** §5.5 states that "in-app evaluation items
are forced-response, so completers have no missing item values". These two rows
violate that invariant by construction. The invariant held when it was written;
it is the persistence defect, not the interface, that broke it.

**Guidance for extraction.** Completion must **not** be the sole eligibility test.
`queries.sql` derives `completed` from `completed_at IS NOT NULL`, which now admits
a participant who answered nothing — a row that passes a naive completeness filter
and then silently dilutes an estimate rather than failing loudly. Pair the
completion flag with a payload check wherever eligibility is decided.
`comparisons.py` already drops null items per-item, so the outcome contrasts are
unaffected; the exposure is in any *count* of completers.

---

## 2026-12-11: H4/H5 deferred; the pipeline can run without a Sway file

Written before any analysis of the real cohort was run. It contains no counts and
no results.

**What.** `pipeline.analyze(inapp, sway_obj)` now accepts `sway_obj=None`. With no
Sway object it skips the Sway calls (`sway.run_sway`, the realized-MDE step,
`sway.pool_integrity_check`, `sway.sway_baseline_integrity`) and records each of the
three Sway result blocks as `{"status": "deferred", "reason": "Sway data not yet
received"}`. `report.py` and `latex.py` render that state. No registered statistic,
threshold, decision rule or test changed, and a run *with* a Sway object produces
byte-identical output to `v2026-freeze` (the golden files are unchanged).

**Why.** Sway has not yet delivered its return file, which H4 and H5 need. H1 to H3,
the completion-by-arm check, the in-app integrity check and the conditional
demographic tiers read only the in-app data, so they can be run now. Running them
now on the frozen tag was not possible because `analyze` required a Sway object.

**What signal the pipeline emits.**
- The Markdown report's source line reads `Sway: **deferred** (no Sway file
  supplied)`. The H4/H5 section is replaced by "H4 and H5: Deferred: Sway data not
  yet received", and the Sway gating checks by one "Deferred" line. This means H4/H5
  are pending, not null.
- In the LaTeX, every `\tmbHfour*` and `\tmbHfive*` macro and `\tmbSwayIntegrityOK`
  render `--`. The macro set is unchanged. The confirmatory table's H4 and H5 rows
  read "deferred (no Sway data)".
- H1 to H3 and everything else are computed by the same code as at the tag, and
  match a with-Sway run on the same in-app data
  (`tests/test_pipeline_no_sway.py` checks this on every simulated scenario).

**The final run.** When the Sway file arrives, the complete H1 to H5 analysis is run
on `tmb-eval` checked out at `v2026-freeze`, **unmodified**, with the same raw
in-app extract and the same anonymization salt. Its H1 to H3 figures must equal those
from the no-Sway run exactly. Any difference is investigated and logged here before
anything else is reported.

---

## 2026-12-11 (b): withdrawn invitees excluded from the extraction

Written before any outcome of the real cohort was computed. Found during the
counts-only pre-look checks.

**What.** Both `queries.sql` SELECTs (`inapp_export` and `starter_counts`) gain
`AND i.withdrawn_at IS NULL`. No analysis code changed.

**Why.** Five export rows had no registrar match. All five are pre-launch test
accounts: invited in a small tester upload before launch, marked withdrawn when
the real roster was loaded, never completed, and never answered any item. They
were not flagged `is_admin` or `is_developer`, so the existing test/staff
exclusion missed them. The registered population is the invited roster (FB-1,
§2.4), and a withdrawn invitee is, by the application's definition, no longer
on the roster. At extraction time every withdrawn invitee is a pre-launch test
row; no student on the real roster has been withdrawn.

**Effect.** Only the starter counts change (arm A by 3, arm B by 2), and so the
completion-by-arm check. No completer, item response or demographic record is
affected, because none of the five completed or answered anything.

**What signal the pipeline emits.** None directly. With the filter, every
exported participant matches the registrar file; before it, these five showed up
as registrar non-matches.

**Interaction with the final run.** The final with-Sway run on `v2026-freeze`
reuses the raw extract taken with this filter, so it is consistent with the
no-Sway run without re-extracting.
