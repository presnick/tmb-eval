"""Simulator: synthetic cohorts emitted directly in both canonical formats.

Produces an `inapp-eval-1` object plus a `sway-return-1` object for a named
scenario, so the whole analysis pipeline can be exercised without a DB or a real
Sway export. The in-app side routes through `canonical.finalize_inapp`, so the
simulator obeys the same `user_ref` ordering and validation rules as the real
exporter.

Determinism: all randomness comes from a seeded numpy Generator, so a given
(scenario, seed) always yields byte-identical output. `generated_at` is a fixed
constant (never computed from the clock).

Scenarios (plan §"Simulated-data scenarios"):
  null                     No TMB/Sway effect; non-ceiling baselines; mid-range H1.
  realistic                Real TMB effect (H1 decrease, H2/H3 ~d=0.2); small Sway marginal.
  ceiling                  An engagement item baseline top-box >= 0.60 with a mild effect.
  sway_pooling_equal       Post-Sway A and B pools equal -> arm-invariance passes, pool.
  sway_pooling_diverge     Post-Sway A and B pools diverge -> check trips, arm-B-only fallback.
  differential_attrition   Arm-A starters complete at a materially lower rate.
  boundary                 Engagement baseline top-box near 0.60; a cluster of exact-0% H1.
"""

from __future__ import annotations

import argparse
import json
import math
import os
from dataclasses import dataclass, field
from typing import Any

import numpy as np

import canonical
from inapp_exporter import hash_user_ref

# Fixed provenance + a fixed simulator salt (simulated refs are not real people;
# the salt only needs to be stable so inapp rows and Sway flags hash identically).
DEFAULT_GENERATED_AT = "2026-09-15T12:00:00Z"
SIM_SALT = "sim-salt-2026"
DEFAULT_N = 600

# Exploratory gender proxy (§5.7). Simulated independently of arm and response
# (no gender-differential effect), so the moderation interaction is ~null on the
# named scenarios; a targeted unit test covers the interaction-present case.
SIM_UNKNOWN_GENDER_RATE = 0.08
SIM_FEMALE_SHARE = 0.5


# ---------------------------------------------------------------------------
# Distribution helpers
# ---------------------------------------------------------------------------

def bell(mean: float, sd: float) -> tuple[float, ...]:
    """A discretized-normal probability vector over Likert points 1..5.

    Weights are the normal pdf at each integer point, normalized. Pushing `mean`
    toward 5 with a small `sd` raises the top-box (point-5) mass — the knob the
    ceiling and boundary scenarios use.
    """
    w = [math.exp(-0.5 * ((k - mean) / sd) ** 2) for k in canonical.LIKERT_POINTS]
    total = sum(w)
    return tuple(x / total for x in w)


def sample_likert(rng: np.random.Generator, probs: tuple[float, ...]) -> int:
    return int(rng.choice(canonical.LIKERT_POINTS, p=probs))


def sample_peer(rng: np.random.Generator, mean: float, sd: float, zero_rate: float) -> int:
    """A 0-100 integer with an exact-0% spike (mass `zero_rate` at 0)."""
    if rng.random() < zero_rate:
        return 0
    return int(np.clip(round(rng.normal(mean, sd)), canonical.PEER_MIN, canonical.PEER_MAX))


# ---------------------------------------------------------------------------
# Scenario parameters
# ---------------------------------------------------------------------------

@dataclass
class LikertItem:
    """Per-arm Likert distribution for an engagement item, given as means on the
    1-5 scale (probs derived via `bell`)."""
    mean_A: float
    mean_B: float
    sd: float = 0.9

    def probs(self, arm: str) -> tuple[float, ...]:
        return bell(self.mean_A if arm == "A" else self.mean_B, self.sd)


@dataclass
class PeerItem:
    mean_A: float
    mean_B: float
    sd: float = 18.0
    zero_rate_A: float = 0.02
    zero_rate_B: float = 0.02


@dataclass
class SwayPost:
    """Aggregate post-Sway distribution means, per arm × engagement item. Drives
    the pools (and thus the arm-invariance / pooling gate)."""
    in_class_A: float
    in_class_B: float
    out_A: float
    out_B: float
    sd: float = 0.9

    def probs(self, arm: str, item: str) -> tuple[float, ...]:
        if item == "in_class_comfort":
            mean = self.in_class_A if arm == "A" else self.in_class_B
        else:
            mean = self.out_A if arm == "A" else self.out_B
        return bell(mean, self.sd)


@dataclass
class ScenarioParams:
    n: int
    completion_rate: dict[str, float]        # {"A": .., "B": ..}, among starters
    sway_completion_rate: float              # among referred (= completers)
    peer: PeerItem
    in_class: LikertItem
    out_of_class: LikertItem
    post_sway: SwayPost
    n_A_ratio: float = 0.5                    # share of starters in arm A (1:1 default)

    def likert(self, item: str) -> LikertItem:
        return self.in_class if item == "in_class_comfort" else self.out_of_class


# ---------------------------------------------------------------------------
# The six scenarios
# ---------------------------------------------------------------------------

def _scenarios() -> dict[str, ScenarioParams]:
    # Non-ceiling engagement baselines sit around mean 3.4 (top-box well under 0.60).
    def base_engagement(effect: float = 0.0) -> LikertItem:
        return LikertItem(mean_A=3.4, mean_B=3.4 + effect)

    return {
        "null": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.5,
            peer=PeerItem(mean_A=50.0, mean_B=50.0),
            in_class=base_engagement(0.0),
            out_of_class=base_engagement(0.0),
            post_sway=SwayPost(in_class_A=3.4, in_class_B=3.4, out_A=3.4, out_B=3.4),
        ),
        "realistic": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.5,
            # H1 decreases (arm B lower %); H2/H3 increase by ~0.2 latent units.
            peer=PeerItem(mean_A=52.0, mean_B=45.0),
            in_class=base_engagement(0.2),
            out_of_class=base_engagement(0.2),
            # Small Sway marginal lift over the post-module (arm-B) level.
            post_sway=SwayPost(in_class_A=3.7, in_class_B=3.7, out_A=3.7, out_B=3.7),
        ),
        "ceiling": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.5,
            peer=PeerItem(mean_A=50.0, mean_B=50.0),
            in_class=base_engagement(0.15),
            # out-of-class saturated at baseline: mean pushed high -> top-box >= 0.60.
            out_of_class=LikertItem(mean_A=5.2, mean_B=5.3, sd=0.7),
            post_sway=SwayPost(in_class_A=3.5, in_class_B=3.5, out_A=4.9, out_B=4.9, sd=0.7),
        ),
        "sway_pooling_equal": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.6,
            peer=PeerItem(mean_A=50.0, mean_B=48.0),
            in_class=base_engagement(0.2),
            out_of_class=base_engagement(0.2),
            # A and B post-Sway pools coincide -> arm-invariance passes -> pool.
            post_sway=SwayPost(in_class_A=3.7, in_class_B=3.7, out_A=3.7, out_B=3.7),
        ),
        "sway_pooling_diverge": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.6,
            peer=PeerItem(mean_A=50.0, mean_B=48.0),
            in_class=base_engagement(0.2),
            out_of_class=base_engagement(0.2),
            # A and B post-Sway pools pulled well apart -> check trips -> arm-B only.
            post_sway=SwayPost(in_class_A=3.2, in_class_B=4.2, out_A=3.2, out_B=4.2),
        ),
        "differential_attrition": ScenarioParams(
            n=DEFAULT_N,
            # Arm A completes materially less than arm B -> completion-by-arm trips.
            completion_rate={"A": 0.55, "B": 0.85},
            sway_completion_rate=0.5,
            peer=PeerItem(mean_A=52.0, mean_B=45.0),
            in_class=base_engagement(0.2),
            out_of_class=base_engagement(0.2),
            post_sway=SwayPost(in_class_A=3.7, in_class_B=3.7, out_A=3.7, out_B=3.7),
        ),
        "boundary": ScenarioParams(
            n=DEFAULT_N,
            completion_rate={"A": 0.80, "B": 0.80},
            sway_completion_rate=0.5,
            # A cluster of exact-0% H1 responses to exercise the sensitivity re-run.
            peer=PeerItem(mean_A=40.0, mean_B=38.0, zero_rate_A=0.20, zero_rate_B=0.22),
            in_class=base_engagement(0.1),
            # Engagement baseline top-box sits right around 0.60.
            out_of_class=LikertItem(mean_A=5.0, mean_B=5.05, sd=0.8),
            post_sway=SwayPost(in_class_A=3.5, in_class_B=3.5, out_A=4.7, out_B=4.7, sd=0.8),
        ),
    }


SCENARIO_NAMES = tuple(_scenarios().keys())


# ---------------------------------------------------------------------------
# Simulation
# ---------------------------------------------------------------------------

@dataclass
class _Participant:
    ref_raw: str
    user_ref: str
    arm: str
    started: bool
    completed: bool
    responses: dict[str, Any]
    gender_proxy: str = field(default="unknown")
    sway_completed: bool = field(default=False)


def simulate(
    scenario: str,
    *,
    seed: int,
    cohort: str = "2026",
    generated_at: str = DEFAULT_GENERATED_AT,
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Return (inapp-eval-1, sway-return-1) objects for a named scenario."""
    if scenario not in SCENARIO_NAMES:
        raise ValueError(f"unknown scenario {scenario!r}; choose from {SCENARIO_NAMES}")
    p = _scenarios()[scenario]
    rng = np.random.default_rng(seed)
    # Gender proxy is drawn from a SEPARATE stream so it doesn't perturb the main
    # draws (completion, responses, Sway) — keeps those byte-identical regardless of
    # the exploratory field, and gender stays independent of arm/response.
    grng = np.random.default_rng(seed + 1_000_003)

    participants: list[_Participant] = []
    for i in range(p.n):
        # Alternate arms for an exact 1:1 A/B split (mirrors production id % 2).
        arm = "A" if (i % 2 == 0) else "B"
        ref_raw = f"sim-{i:05d}"
        completed = bool(rng.random() < p.completion_rate[arm])

        # Arm A answers the pre-survey (present for any starter); arm B answers the
        # post-survey (present only if completed). Absent -> None (no imputation).
        has_response = (arm == "A") or completed
        if has_response:
            responses = {
                canonical.PEER_ITEM: sample_peer(
                    rng,
                    p.peer.mean_A if arm == "A" else p.peer.mean_B,
                    p.peer.sd,
                    p.peer.zero_rate_A if arm == "A" else p.peer.zero_rate_B,
                ),
                "in_class_comfort": sample_likert(rng, p.in_class.probs(arm)),
                "out_of_class_seeking": sample_likert(rng, p.out_of_class.probs(arm)),
            }
        else:
            responses = {k: None for k in canonical.INAPP_ITEMS}

        # Sway is offered at module completion, so only completers are referred.
        sway_completed = completed and bool(rng.random() < p.sway_completion_rate)

        # Gender proxy, independent of arm/response (no gender-differential effect).
        if grng.random() < SIM_UNKNOWN_GENDER_RATE:
            gender = "unknown"
        else:
            gender = "F" if grng.random() < SIM_FEMALE_SHARE else "M"

        participants.append(
            _Participant(
                ref_raw=ref_raw,
                user_ref=hash_user_ref(ref_raw, SIM_SALT),
                arm=arm,
                started=True,
                completed=completed,
                responses=responses,
                gender_proxy=gender,
                sway_completed=sway_completed,
            )
        )

    inapp = canonical.finalize_inapp(
        [
            {
                "user_ref": pt.user_ref,
                "arm": pt.arm,
                "started": pt.started,
                "completed": pt.completed,
                "gender_proxy": pt.gender_proxy,
                "responses": pt.responses,
            }
            for pt in participants
        ],
        cohort=cohort,
        generated_at=generated_at,
        source="simulate",
    )

    sway = _build_sway(participants, p, rng, cohort=cohort, generated_at=generated_at)
    canonical.validate_sway(sway)
    return inapp, sway


def _build_sway(
    participants: list[_Participant],
    p: ScenarioParams,
    rng: np.random.Generator,
    *,
    cohort: str,
    generated_at: str,
) -> dict[str, Any]:
    # Completion flags: one row per referred user (= completers), flagged with
    # whether they finished Sway.
    referred = [pt for pt in participants if pt.completed]
    completion_flags = [
        {"user_ref": pt.user_ref, "completed": pt.sway_completed} for pt in referred
    ]

    # Pools: aggregate the post-Sway responses of Sway-completers, per arm × item.
    counts: dict[tuple[str, str], dict[str, int]] = {
        (arm, item): {k: 0 for k in canonical.LIKERT_KEYS}
        for arm in canonical.ARMS
        for item in canonical.ENGAGEMENT_ITEMS
    }
    for pt in participants:
        if not pt.sway_completed:
            continue
        for item in canonical.ENGAGEMENT_ITEMS:
            resp = sample_likert(rng, p.post_sway.probs(pt.arm, item))
            counts[(pt.arm, item)][str(resp)] += 1

    post_sway_pools = [
        {"arm": arm, "item": item, "counts": counts[(arm, item)]}
        for arm in canonical.ARMS
        for item in canonical.ENGAGEMENT_ITEMS
    ]
    return {
        "schema_version": canonical.SCHEMA_SWAY,
        "cohort": cohort,
        "generated_at": generated_at,
        "completion_flags": completion_flags,
        "post_sway_pools": post_sway_pools,
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def write_scenario(scenario: str, out_dir: str, *, seed: int) -> tuple[str, str]:
    inapp, sway = simulate(scenario, seed=seed)
    os.makedirs(out_dir, exist_ok=True)
    inapp_path = os.path.join(out_dir, f"{scenario}.inapp.json")
    sway_path = os.path.join(out_dir, f"{scenario}.sway.json")
    with open(inapp_path, "w", encoding="utf-8") as fh:
        json.dump(inapp, fh, indent=2)
    with open(sway_path, "w", encoding="utf-8") as fh:
        json.dump(sway, fh, indent=2)
    return inapp_path, sway_path


def main() -> None:
    ap = argparse.ArgumentParser(description="Emit canonical fixtures for a scenario.")
    ap.add_argument("scenario", choices=SCENARIO_NAMES + ("all",))
    ap.add_argument("--out-dir", default="fixtures")
    ap.add_argument("--seed", type=int, default=20260703)
    args = ap.parse_args()

    names = SCENARIO_NAMES if args.scenario == "all" else (args.scenario,)
    for name in names:
        inapp_path, sway_path = write_scenario(name, args.out_dir, seed=args.seed)
        print(f"{name}: wrote {inapp_path} and {sway_path}")


if __name__ == "__main__":
    main()
