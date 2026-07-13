"""Sway adapter: Sway's raw export -> canonical `sway-return-1`.

The in-app analogue is `inapp_exporter`; this is the *only* module that knows
Sway's real export shape. Everything downstream (`sway.py`) sees canonical only, so
Sway-side format churn is isolated here.

Two delivery paths (plan §"Sway data-exchange format"):

  (a) Sway implements the canonical format directly -> `adapt` validates and
      passes it through.
  (b) Sway ships a custom export -> `adapt` converts it, then validates.

What the converter corrects (all guaranteed by the field contract in FORMAT.md):

- **Arm labels `B1 -> B`, drop `B2`.** The app sends Sway the *raw stored*
  `assignment_group` (`"A"` / `"B1"`; `"B2"` never assigned), so Sway tags its pools
  `"A"` / `"B1"`. We map `B1 -> B` exactly as `queries.sql` / `inapp_exporter` do.
- **Scale flip (optional).** If Sway stores the Likert reversed (5 = Strongly
  disagree), `reverse_scale=True` remaps counts `k -> 6-k` so 1..5 matches our
  coding.
- **`user_ref` hashing (required, FB-7).** Sway returns the **raw referral email**
  (the whole return file is encrypted in transit; we decrypt on ingest). We
  normalize (trim + lowercase) and salted-hash it here with the SAME salt the in-app
  side uses, so the completion flags join to `inapp-eval-1` rows by hash value. The
  salt is required — a plaintext `user_ref` in the canonical artifact would be a
  de-identification leak (`canonical.finalize_sway` rejects any non-hex ref).

A validation failure stops the run — we never analyze a malformed or
partially-mapped Sway return.
"""

from __future__ import annotations

from typing import Any

import canonical

# Raw Sway arm label -> canonical arm. B2 is unassigned legacy and is dropped.
_ARM_MAP = {"A": "A", "B": "B", "B1": "B", "B2": None}


def _hash_ref(ref: str, salt: str) -> str:
    """Normalize + salted-hash a raw referral email. Delegates to the shared
    `canonical.hash_referral` so the in-app and Sway sides hash identically."""
    return canonical.hash_referral(ref, salt, where="sway_adapter")


def _remap_counts(counts: dict[str, Any], reverse_scale: bool) -> dict[str, int]:
    if not isinstance(counts, dict):
        raise canonical.ValidationError("sway_adapter: counts must be an object")
    if not reverse_scale:
        return dict(counts)
    # k -> 6-k : 1<->5, 2<->4, 3 fixed.
    return {str(6 - int(k)): v for k, v in counts.items()}


def adapt(
    raw: dict[str, Any],
    *,
    reverse_scale: bool = False,
    salt: str,
) -> dict[str, Any]:
    """Convert a raw Sway export to a validated canonical `sway-return-1` object.

    `salt` is required (FB-7): Sway returns raw referral emails, which we normalize
    and salted-hash here into de-identified `user_ref`s. The output is de-ordered
    (flags sorted by hash) and validated via `canonical.finalize_sway`."""
    if not isinstance(raw, dict):
        raise canonical.ValidationError("sway_adapter: top level must be an object")

    # Completion flags: content-free; hash the raw referral emails on ingest.
    raw_flags = raw.get("completion_flags", [])
    if not isinstance(raw_flags, list):
        raise canonical.ValidationError("sway_adapter: completion_flags must be a list")
    flags = []
    for i, f in enumerate(raw_flags):
        if not isinstance(f, dict) or "user_ref" not in f:
            raise canonical.ValidationError(f"sway_adapter: completion_flags[{i}] missing user_ref")
        flags.append(
            {
                "user_ref": _hash_ref(f["user_ref"], salt),
                "completed": f.get("completed"),
            }
        )

    # Pools: map arm labels (B1->B, drop B2), optionally reverse the scale. Merging
    # two source pools onto the same (arm, item) is an error, not a silent add.
    raw_pools = raw.get("post_sway_pools", [])
    if not isinstance(raw_pools, list):
        raise canonical.ValidationError("sway_adapter: post_sway_pools must be a list")
    pools: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()
    for i, pool in enumerate(raw_pools):
        if not isinstance(pool, dict):
            raise canonical.ValidationError(f"sway_adapter: post_sway_pools[{i}] must be an object")
        raw_arm = pool.get("arm")
        if raw_arm not in _ARM_MAP:
            raise canonical.ValidationError(f"sway_adapter: post_sway_pools[{i}].arm unexpected {raw_arm!r}")
        arm = _ARM_MAP[raw_arm]
        if arm is None:  # B2 dropped
            continue
        key = (arm, pool.get("item"))
        if key in seen:
            raise canonical.ValidationError(f"sway_adapter: duplicate pool for {key} after arm mapping")
        seen.add(key)
        pools.append(
            {"arm": arm, "item": pool.get("item"), "counts": _remap_counts(pool.get("counts"), reverse_scale)}
        )

    # finalize_sway de-orders the flags by hashed user_ref (FB-6), guards against a
    # plaintext ref leaking in (FB-7), and validates.
    return canonical.finalize_sway(
        cohort=raw.get("cohort"),
        generated_at=raw.get("generated_at"),
        completion_flags=flags,
        post_sway_pools=pools,
    )
