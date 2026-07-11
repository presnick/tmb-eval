"""Load an approved Registrar demographic pull (§4.4) into the
`{referral id → raw record}` map that `inapp_exporter.export_inapp` joins on.

STRUCTURAL ONLY. This module parses the CSV and keys each row by referral id; it
does **no** value coding. The raw RO labels (`F`/`M`, short race labels,
`Non Res.`, `Y`/`N`, …) are preserved verbatim — the registered raw→canonical
mapping lives in `canonical.code_*` and is applied at export time, so the on-disk
file stays raw and the coding is reproducible from frozen code.

Keying: the exporter joins on `user_ref_raw = COALESCE(uniqname, email)` (see
queries.sql), where `uniqname` is stored lowercased. We therefore key every row by
its lowercased Campus Id *and* its lowercased email, so a join hits regardless of
which the COALESCE picked. The demographic columns themselves are never used as
keys and are passed through untouched.

The full file is restricted PII and lives only under `data/` (gitignored); it is
never emitted to the canonical output. A missing file yields None so the demographic
tiers cleanly no-op (the primary H1–H5 pipeline is unaffected).
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

# Identity columns used only for keying (not demographics).
CAMPUS_ID_COL = "Campus Id"
EMAIL_COL = "EMAIL"

# Default location of the approved pull: the sole, gitignored home of the sensitive
# file, which is also the eval join source (see the ingestion-split plan).
DEFAULT_REGISTRAR_PATH = Path(__file__).parent / "data" / "registrar-2026.csv"


def load_registrar(path: str | Path | None = None) -> dict[str, dict[str, Any]] | None:
    """Parse the registrar CSV → `{lowercased uniqname|email → raw row dict}`.

    Returns None when the file is absent (demographic tiers no-op). Raw values are
    stripped of surrounding whitespace but otherwise preserved verbatim.
    """
    path = Path(path) if path is not None else DEFAULT_REGISTRAR_PATH
    if not path.exists():
        return None

    out: dict[str, dict[str, Any]] = {}
    with path.open(newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            rec = {k: (v.strip() if isinstance(v, str) else v) for k, v in row.items()}
            uniqname = (rec.get(CAMPUS_ID_COL) or "").strip().lower()
            email = (rec.get(EMAIL_COL) or "").strip().lower()
            if uniqname:
                out[uniqname] = rec
            if email:
                # Don't let an email key clobber a uniqname key on collision
                # (a uniqname is the primary join id; emails contain "@" so they
                # never actually collide with a uniqname, but be explicit).
                out.setdefault(email, rec)
    return out or None
