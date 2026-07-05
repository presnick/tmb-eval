# `data/` — anonymized canonical data (home, ships empty)

This directory is the home for the **de-identified canonical files** produced once
the 2026 cohort completes. It ships **empty** (this README + `.gitkeep`);
populating it is a later, separate step gated on cohort completion and an
anonymization review.

## What may be committed here

Only **canonical, de-identified** files, matching the contracts in
[`../FORMAT.md`](../FORMAT.md):

- `inapp-eval-1` JSON — in-app rows keyed only by the salted `user_ref` hash.
- `sway-return-1` JSON — Sway pools, already aggregated and unpaired per Sway's
  consent terms.

To be committable, such a file must be named with the `*.canonical.json` suffix
(e.g. `inapp-eval-1.canonical.json`), which the repo's `.gitignore` allow-lists.

## What must NEVER be committed

- Raw DB dumps or raw response rows.
- A raw Sway export.
- The hashing **salt** (it lives in the exporter/environment, never in this repo).
- Anything mapping `user_ref` → a real person (uniqname, email, name, id).

## How the guard works

The repository `.gitignore` denies the whole `data/` tree by default and re-allows
only this README, `.gitkeep`, and `data/*.canonical.json`:

```gitignore
data/**
!data/README.md
!data/.gitkeep
!data/*.canonical.json
```

So a stray `data/raw.json` or `data/export.csv` is invisible to `git add`; only an
explicitly-named canonical file can be staged. This is a backstop, **not** a
substitute for the anonymization review — inspect every file before committing it.
