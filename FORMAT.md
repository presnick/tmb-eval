# Canonical data-exchange formats

The confirmatory analysis code consumes **two canonical JSON formats** and nothing
else. Both are frozen contracts: format churn on either source (our DB, or Sway's
export) is isolated to the producer (`inapp_exporter`, `sway_adapter`) and never
touches the analysis logic. The simulator emits fixtures in these same formats, so
tests are independent of the real DB and of whatever Sway ultimately delivers.

Two source-shaped producers feed the pipeline:

```
in-app:  queries.sql ──▶ inapp_exporter ──▶  [inapp-eval-1]  ─┐
                         (DB rows → canonical, de-identified)  │
                                                               ├─▶ decision_rule / comparisons / attrition / sway
Sway:    Sway export ──▶ sway_adapter   ──▶  [sway-return-1]  ─┘         (consume canonical only)

simulate.py ──▶ emits BOTH canonical files directly (tests never touch the DB or a real Sway export)
```

Shared item vocabulary across both formats (`canonical.py`):

| Canonical key            | Hypotheses | Scale                     | Where it lives            |
|--------------------------|------------|---------------------------|---------------------------|
| `peer_agreement`         | H1         | 0–100 integer (continuous)| in-app only               |
| `in_class_comfort`       | H2, H4     | 1–5 Likert                | in-app **and** Sway       |
| `out_of_class_seeking`   | H3, H5     | 1–5 Likert                | in-app **and** Sway       |

Likert coding is fixed: **1 = Strongly disagree … 5 = Strongly agree**.

---

## `inapp-eval-1` — in-app per-user responses

This is **our** data, so it is **per-user rows** (unlike the Sway pools, which are
aggregated + unpaired per Sway's consent terms). Per-user rows are required because
H4/H5's baseline — "arm-B Sway-completers' post-module answers" — is built by
joining these rows to Sway's `completion_flags` on `user_ref`.

```jsonc
{
  "schema_version": "inapp-eval-1",
  "cohort": "2026",
  "generated_at": "2026-09-15T12:00:00Z",  // stamped by exporter/sim; provenance only, never computed in analysis
  "source": "db-export",                     // "db-export" | "simulate"
  "participants": [
    {
      "user_ref": "<salted hash of the normalized referral email>",
      "arm": "A",                            // "A" | "B"
      "started": true,
      "completed": true,
      "satisfaction": 5,                     // 1–5 "recommend" (§4.2) — OPTIONAL; null for a non-completer
      "responses": {
        "peer_agreement":        73,         // 0–100 integer, or null if unanswered
        "in_class_comfort":       4,         // 1–5 integer, or null
        "out_of_class_seeking":   5          // 1–5 integer, or null
      },
      "demographics": {                      // OPTIONAL, all-or-none (§4.4) — present iff registrar join applied
        "sex": "female",                     // "female" | "male" | null
        "race5": "White",                    // 5-bucket race | null
        "urm": false,                        // Black+Hispanic+Native-American | null
        "intl": false,                       // international | null
        "first_gen": true                    // first-generation | null
      }
    }
    // one row per participant who at least started (has a progress record)
  ]
}
```

Field contract (guaranteed by `inapp_exporter`):

- **`arm`** ∈ `{"A","B"}`. The DB stores `assignment_group` as `"A"` / `"B1"`
  (`"B2"` is unassigned legacy — see plan §2.4). The exporter **maps `B1 → B`** and
  **drops `B2`**, exactly as the Sway adapter does. Canonical has exactly two arms.
- **`user_ref`** — the **salted hash** of the referral **email** (normalized: trimmed
  + lowercased before hashing). Both exporters route through `canonical.hash_referral`,
  so the Sway adapter applies the *same* normalization + salt to Sway's returned email
  and the two formats join by hash value (FB-7). The salt is **ours** (env
  `ANONYMIZATION_SALT`), never shared with Sway and never emitted; an empty salt is a
  hard error. The numeric DB `id` is never emitted (de-identification).
- **`started` / `completed`** — booleans. `completed` implies `started`. `started`
  is the denominator of the completion-by-arm check; `completed` is its numerator
  and the completers-only restriction for the TMB contrasts.
- **`responses`** — exactly the three canonical item keys. `peer_agreement` is an
  integer in `[0, 100]` or `null`; the two engagement items are integers in
  `{1..5}` or `null`. `null` = unanswered (e.g. an arm-B non-completer never
  reached the post-survey). The exporter coerces the DB's stringified values via
  `Number()` and maps `null`/empty → `null` (no imputation).
- **`satisfaction`** *(optional)* — the universal post-completion "recommend" item
  (§4.2), integer `1..5` or `null`. Present for completers of both arms (they all
  reach `conclusion/post-survey/recommend`), `null` otherwise. Not one of the three
  evaluation constructs; used only in the conditional exploratory
  satisfaction-by-group look (§5.7).
- **`demographics`** *(optional, all-or-none)* — administrative fields from an IRB +
  data-steward-approved **Registrar** pull (§4.4), joined by the exporter on the raw
  referral id **before** de-identification (the raw id is never emitted). When the
  join was applied, **every** participant carries the dict (fields `null` for a
  non-match / an unreleased field); when it was not, **no** participant carries it
  and the demographic tiers no-op. Fields: `sex` ∈ `{"female","male"}`|null; `race5`
  ∈ `{White, Asian, Black, Hispanic, Other/Multiple}`|null (rare raw categories fold
  to `Other/Multiple` a priori); `urm` (Black + Hispanic + Native American, derived
  from the **raw** race so the race5 folding doesn't lose it) / `intl` / `first_gen`
  boolean|null. The retired name-inferred gender proxy is **gone**. The open
  published microdata **omits** `demographics` (§6); the real linked dataset is
  restricted-access.
  - *Input & coding.* The pull is the file `data/registrar-2026.csv` (raw RO short
    labels, restricted PII, gitignored — see [`data/README.md`](data/README.md)),
    loaded by `registrar.py` and coded to the fields above by the registered
    `canonical.code_*` maps at export time: `Sex` `F`/`M`→`female`/`male` (else null);
    `Ethnic Group Descrshort` short labels→`race5`/`urm` (`Not Indic`→null);
    `Citizenship Status Descrshort` `Non Res.`→`intl` true, citizen/permanent-resident
    →false; `First Gen … Ind` `Y`/`N`→bool. All missing/unmapped values → `null`
    (complete-case per analysis; **sex is binary as recorded — `U`/unknown is null, not
    a third category**).

### Anonymization — id ordering is removed

`participants` is emitted **sorted by the anonymized `user_ref` hash**, sorted
*after* hashing, inside the exporter — **never** in DB/`id` order and **never** via
a SQL `ORDER BY` on an id-derived column. `queries.sql` returns rows in any order;
the exporter hashes, then sorts by `user_ref`, then writes.

This destroys the signup/`id` sequence, and with it the `id % 2` → arm-parity side
channel and any re-link to invite-list order. It stays within the **reproducibility
constraint** — deterministic, no RNG: same input + same salt → same output. (A
plain `shuffle()` would violate reproducibility; sorting by the hash achieves the
same de-ordering deterministically.)

This is safe because every downstream computation — means, counts, Welch t,
Mann–Whitney U, top-box CIs, completion/attrition tallies — is **order-invariant**.
The loader/validator therefore treat `participants` as an **unordered set** and
assert no ordering. (`user_ref` uniqueness *is* asserted — a duplicate would
double-count and break the Sway join.)

**The de-ordering invariant applies to _both_ de-identified artifacts (FB-6).** The
`sway-return-1` `completion_flags` are likewise emitted **sorted by hashed `user_ref`**
(via `canonical.finalize_sway`, used by both the real adapter and the simulator), never
in referral/id order. Otherwise the retained flag order — combined with the shared
salted hashes — would leak a position → identity → responses re-link. Sorting both files
by hash is safe: hash order is pseudorandom w.r.t. identity, and the cross-file join is
by hash *value*, not position.

---

## `sway-return-1` — de-identified, arm-stratified post-Sway pools

Sway carries only the **two engagement items** (not H1, which is in-app only). The
return has two artifacts: content-free per-user completion flags (to identify
Sway-completers in our own data) and de-identified per-arm × per-item Likert-point
count distributions (unpaired, per Sway's consent terms).

```jsonc
{
  "schema_version": "sway-return-1",
  "cohort": "2026",
  "generated_at": "2026-09-15T12:00:00Z",   // stamped by Sway; we do not compute it
  "completion_flags": [
    // Sway sends raw email (whole file encrypted); we hash on ingest. Emitted
    // canonical rows carry the salted hash, de-ordered by that hash.
    { "user_ref": "<raw referral email in; salted hash out>", "completed": true }
    // ... one row per referred user
  ],
  "post_sway_pools": [
    { "arm": "A", "item": "in_class_comfort",     "counts": {"1":3,"2":12,"3":40,"4":88,"5":61} },
    { "arm": "A", "item": "out_of_class_seeking",  "counts": {"1":6,"2":20,"3":55,"4":80,"5":43} },
    { "arm": "B", "item": "in_class_comfort",     "counts": {"1":2,"2":9, "3":33,"4":95,"5":70} },
    { "arm": "B", "item": "out_of_class_seeking",  "counts": {"1":5,"2":17,"3":49,"4":86,"5":52} }
  ]
}
```

Field contract (guaranteed by `sway_adapter`):

- **`arm`** ∈ `{"A","B"}` — the adapter maps Sway's raw `B1 → B` (the app sends
  Sway the raw stored `assignment_group`; see plan §2.4).
- **`item`** ∈ `{"in_class_comfort","out_of_class_seeking"}` — matches our keys.
- **`counts`** — integer count at each Likert point `"1".."5"`, same 1–5 coding as
  ours (the adapter corrects any Sway-side scale flip). Pool `n` = sum of counts.
- Exactly **4 pool objects** (2 arms × 2 items). A missing pool is an error, not a
  silent skip.
- **`user_ref`** — Sway returns the **raw referral email** (unmodified, not hashed);
  the whole returned file is **encrypted** in transit/at-rest (asymmetric — we provide
  Sway a public key). On ingest we decrypt, then normalize + salted-hash the email
  (`canonical.hash_referral`, the same as the in-app side) so it joins to `inapp-eval-1`
  rows by hash value. The salt is **ours** and never shared with Sway (FB-7); the adapter
  rejects any `user_ref` that is not a 64-hex digest after hashing, so a plaintext ref can
  never reach the canonical artifact. Flags are emitted **de-ordered** by that hash (FB-6).

**Completion ⇔ pool-inclusion (data-sharing contract).** Sway's post-survey is
**forced-response**, and a referred user is flagged `completed: true` **if and only
if** that user's responses are included in the returned aggregate pool. `completed`
means the student **answered the post-chat survey**, not merely finished the chat
(confirmed with Sway 2026-07-14). Two consequences the analysis relies on
(pre-registration §5.4 / §5.6):

- Per arm, the number of `completed` flags **equals** that arm's pool `n` (each
  item). Arm is not in the flags; we recover it by joining `user_ref` to our own
  in-app records.
- Within an arm, both engagement items' pool `n`'s are **equal** (every completer
  answers both forced items).

Because there is no benign nonresponse under this contract, `sway.py` runs a
**data-integrity check** (not a nonresponse caveat): any discrepancy beyond a small
tolerance (≤ 1%) is flagged as a **probable export/join error** — a dropped record,
a `user_ref` hashing mismatch, a partial pool — to resolve before the pool is
trusted. Neither the adapter nor the analysis imputes.

**Validation.** Both formats are validated on ingest (`canonical.validate_inapp` /
`canonical.validate_sway`): schema version, required structure, value ranges, arms
exactly `{A,B}`. A validation failure **stops the run** — we never analyze a
malformed or partially-mapped return.
