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
