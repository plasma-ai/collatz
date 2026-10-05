#!/usr/bin/env python3
# evidence: full
"""Exact b>0 extension of the ESS-window route probe.

Three sweeps are run:

1. b=0 through K<=200000 (the original regime);
2. 1<=b<=32 through K<=200000;
3. every (b,t) in 3^b 2^t<=2^(bits(D)+16), rung by complete rung,
   until a 120,000,000 signed-point resource boundary.

Every representative below 2^64 is retained in a globally deduplicated
census.  At fixed (rung,b,sign), the whole scanned doubling segment is keyed
by its member with least representative (then least t), while the complete
list of its small members remains in the artifact.  Signs are never pooled.

Declared scope narrowings (stated here so the census is never read as
saying more than it tests):

* The rung pair ((3,2),(5,3)) — the only consecutive pair with D' = 1 —
  is skipped by every sweep (the ``dprev == 1`` guard below), so the
  degeneracy lemma's s = 0 branch, which forces D' = 1, is untested by
  this probe.  It is exercised on witnesses by the degenerate-tree leg's
  grid, and the powered kill test's sweep includes the pair.  The "43"
  rung-pair count throughout is 44 consecutive pairs minus this skip.
* The absolute 2^64 census threshold has essentially no detection power
  past rung 8: every conductor through K = 41 has at most 59 bits, so
  every representative there is below the threshold by construction, and
  past K = 53 the equidistribution expectation of a sub-2^64 event is
  astronomically small.  The recurrence facts this census reports are
  finite bookkeeping, not a powered test of the route's kill condition;
  the powered kill test beside this probe is the leg with power.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterable


CANONICAL_FIXTURE: dict[str, Any] = {
    "baseline_k_cap": 200_000,
    "bounded_b_max": 32,
    "joint_signed_point_budget": 120_000_000,
    "window_extra_bits": 16,
    "small_threshold": 1 << 64,
    "large_conductor_alert_bits": 128,
    "per_sign": True,
    "chain_rule": "whole_window_indexed_doubling_segment_choose_least_y_then_t",
    "known_identity": {
        "A_prev": 5,
        "K_prev": 3,
        "A": 8,
        "K": 5,
        "sign": -1,
        "b": 0,
        "t": 3,
        "y": 1,
        "s": 1,
    },
    "planted_small_events": [],
}


def fail(message: str) -> None:
    raise AssertionError(message)


def cmp_alpha(a: int, k: int) -> int:
    x, y = 3**k, 1 << a
    return (x > y) - (x < y)


def spine(k_cap: int):
    al, kl, ar, kr = 1, 1, 2, 1
    while True:
        a, k = al + ar, kl + kr
        if k > k_cap:
            return
        yield a, k
        if cmp_alpha(a, k) > 0:
            al, kl = a, k
        else:
            ar, kr = a, k


def t_max_for_joint_window(power3: int, w: int) -> int:
    target = 1 << w
    if power3 > target:
        return -1
    t = w - (power3.bit_length() - 1)
    while (power3 << t) > target:
        t -= 1
    if t < 0 or (power3 << t) > target or (power3 << (t + 1)) <= target:
        fail("exact joint-window endpoint calculation failed")
    return t


def joint_b_t_ranges(w: int) -> list[tuple[int, int, int]]:
    """Triples (b,3^b,t_max) for the complete joint window."""
    rows = []
    p3, b = 1, 0
    while p3 <= (1 << w):
        rows.append((b, p3, t_max_for_joint_window(p3, w)))
        p3 *= 3
        b += 1
    return rows


def signed_cost(ranges: Iterable[tuple[int, int, int]]) -> int:
    return 2 * sum(tmax + 1 for _, _, tmax in ranges)


def exact_int(n: int) -> dict[str, Any]:
    bits = n.bit_length()
    raw = n.to_bytes(max(1, (bits + 7) // 8), "big")
    return {
        "bit_length": bits,
        "hex": "0x" + format(n, "x"),
        "sha256": hashlib.sha256(raw).hexdigest(),
    }


def five_terms(
    aprev: int,
    kprev: int,
    a: int,
    k: int,
    sign: int,
    b: int,
    t: int,
    y: int,
    s: int,
) -> list[int]:
    delta_prev = (1 << aprev) - 3**kprev
    delta = (1 << a) - 3**k
    eprev = 1 if delta_prev > 0 else -1
    e = 1 if delta > 0 else -1
    return [
        eprev * y * (1 << aprev),
        -eprev * y * 3**kprev,
        -sign * 3**b * (1 << t),
        -e * s * (1 << a),
        e * s * 3**k,
    ]


class Probe:
    def __init__(self, fixture: dict[str, Any]):
        self.f = fixture
        # Raw event key -> set of sweep names.  A key includes sign, so signs
        # cannot be silently pooled.
        self.small: dict[tuple[int, ...], set[str]] = defaultdict(set)
        self.small_meta: dict[tuple[int, ...], dict[str, Any]] = {}
        self.minima: list[dict[str, Any]] = []
        self.sweep_stats: dict[str, dict[str, Any]] = {}
        self.known_seen = False

    def record_small(
        self,
        *,
        sweep: str,
        aprev: int,
        kprev: int,
        dprev: int,
        a: int,
        k: int,
        d: int,
        sign: int,
        b: int,
        t: int,
        x: int,
        y: int,
    ) -> None:
        numerator = y * dprev - sign * x
        if numerator % d:
            fail("small event has no integral lift")
        s = numerator // d
        if sum(five_terms(aprev, kprev, a, k, sign, b, t, y, s)):
            fail("small event failed its five-monomial identity")
        key = (aprev, kprev, a, k, sign, b, t, y, s)
        self.small[key].add(sweep)
        self.small_meta[key] = {
            "A_prev": aprev,
            "K_prev": kprev,
            "A": a,
            "K": k,
            "D_bits": d.bit_length(),
            "sign": sign,
            "b": b,
            "t": t,
            "y": y,
            "s": s,
        }
        known = self.f["known_identity"]
        if all(self.small_meta[key][field] == value for field, value in known.items()):
            terms = five_terms(aprev, kprev, a, k, sign, b, t, y, s)
            if terms != [32, -27, 8, -256, 243]:
                fail("known identity was found with corrupted terms")
            self.known_seen = True

    def scan_rung(
        self,
        *,
        sweep: str,
        aprev: int,
        kprev: int,
        dprev: int,
        a: int,
        k: int,
        d: int,
        ranges: list[tuple[int, int, int]],
    ) -> int:
        inv = pow(dprev, -1, d)
        threshold = self.f["small_threshold"]
        mins: dict[int, tuple[int, int, int] | None] = {1: None, -1: None}
        count = 0
        for b, p3, tmax in ranges:
            x = (p3 * inv) % d
            raw_x = p3
            for t in range(tmax + 1):
                count += 2
                for sign, y in ((1, x), (-1, d - x)):
                    old = mins[sign]
                    candidate = (y, b, t)
                    if old is None or candidate < old:
                        mins[sign] = candidate
                    if y < threshold:
                        self.record_small(
                            sweep=sweep,
                            aprev=aprev,
                            kprev=kprev,
                            dprev=dprev,
                            a=a,
                            k=k,
                            d=d,
                            sign=sign,
                            b=b,
                            t=t,
                            x=raw_x,
                            y=y,
                        )
                x = (x << 1) % d
                raw_x <<= 1
        if not self.f["per_sign"]:
            fail("per-sign split disabled")
        self.minima.append(
            {
                "sweep": sweep,
                "A": a,
                "K": k,
                "D": exact_int(d),
                "plus": {
                    "value": exact_int(mins[1][0]),
                    "b": mins[1][1],
                    "t": mins[1][2],
                },
                "minus": {
                    "value": exact_int(mins[-1][0]),
                    "b": mins[-1][1],
                    "t": mins[-1][2],
                },
            }
        )
        return count

    def run_fixed_b_sweep(self, sweep: str, b_values: range, k_cap: int) -> None:
        stats = {
            "k_cap": k_cap,
            "b_min": b_values.start,
            "b_max": b_values.stop - 1,
            "signed_points": 0,
            "rungs": 0,
        }
        previous = None
        for a, k in spine(k_cap):
            d = abs((1 << a) - 3**k)
            if previous is None:
                previous = (a, k, d)
                continue
            aprev, kprev, dprev = previous
            previous = (a, k, d)
            if dprev == 1:
                continue
            if math.gcd(dprev, d) != 1:
                fail("consecutive conductors are not coprime")
            w = d.bit_length() + self.f["window_extra_bits"]
            rows = []
            for b in b_values:
                p3 = 3**b
                tmax = t_max_for_joint_window(p3, w)
                if tmax >= 0:
                    rows.append((b, p3, tmax))
            stats["signed_points"] += self.scan_rung(
                sweep=sweep,
                aprev=aprev,
                kprev=kprev,
                dprev=dprev,
                a=a,
                k=k,
                d=d,
                ranges=rows,
            )
            stats["rungs"] += 1
        self.sweep_stats[sweep] = stats

    def run_joint_budget_sweep(self) -> None:
        sweep = "full_joint_budgeted"
        cap = self.f["baseline_k_cap"]
        budget = self.f["joint_signed_point_budget"]
        stats: dict[str, Any] = {
            "k_cap_available": cap,
            "signed_point_budget": budget,
            "signed_points": 0,
            "rungs": 0,
            "last_complete_rung": None,
            "first_skipped_rung": None,
            "first_skipped_cost": None,
            "boundary_rule": "complete rungs only; stop before first rung exceeding signed-point budget",
        }
        previous = None
        for a, k in spine(cap):
            d = abs((1 << a) - 3**k)
            if previous is None:
                previous = (a, k, d)
                continue
            aprev, kprev, dprev = previous
            previous = (a, k, d)
            if dprev == 1:
                continue
            w = d.bit_length() + self.f["window_extra_bits"]
            rows = joint_b_t_ranges(w)
            cost = signed_cost(rows)
            if stats["signed_points"] + cost > budget:
                stats["first_skipped_rung"] = {"A": a, "K": k, "D_bits": d.bit_length()}
                stats["first_skipped_cost"] = cost
                break
            got = self.scan_rung(
                sweep=sweep,
                aprev=aprev,
                kprev=kprev,
                dprev=dprev,
                a=a,
                k=k,
                d=d,
                ranges=rows,
            )
            if got != cost:
                fail("joint point pre-count disagrees with scan")
            stats["signed_points"] += got
            stats["rungs"] += 1
            stats["last_complete_rung"] = {"A": a, "K": k, "D_bits": d.bit_length()}
        self.sweep_stats[sweep] = stats

    def chain_census(self) -> tuple[list[dict[str, Any]], dict[str, list[int]]]:
        groups: dict[tuple[int, int, int], list[tuple[tuple[int, ...], dict[str, Any]]]] = defaultdict(list)
        for key, meta in self.small_meta.items():
            groups[(meta["A"], meta["K"], meta["b"], meta["sign"])].append((key, meta))

        chains = []
        by_value: dict[int, set[int]] = defaultdict(set)
        for (a, k, b, sign), rows in sorted(groups.items()):
            rows.sort(key=lambda item: item[1]["t"])
            # All offsets for fixed (rung,b,sign) form one indexed doubling
            # segment in the scanned window, even when intermediate members
            # exceed the smallness threshold.  If any member is small, the
            # least member of the full segment is itself small, so choosing the
            # least retained y is exactly the least window-chain head.
            _, head = min(rows, key=lambda item: (item[1]["y"], item[1]["t"]))
            members = []
            sources = set()
            for key, meta in rows:
                sources.update(self.small[key])
                members.append({"t": meta["t"], "y": meta["y"], "s": meta["s"]})
                by_value[meta["y"]].add(meta["K"])
            chains.append(
                {
                    "A": a,
                    "K": k,
                    "D_bits": head["D_bits"],
                    "b": b,
                    "sign": sign,
                    "head": {"t": head["t"], "y": head["y"], "s": head["s"]},
                    "members": members,
                    "sources": sorted(sources),
                }
            )
        recurrences = {
            str(value): sorted(rungs)
            for value, rungs in sorted(by_value.items())
            if len(rungs) >= 2
        }
        return chains, recurrences


def validate_fixture(f: dict[str, Any]) -> None:
    if f != CANONICAL_FIXTURE:
        fail("probe fixture differs from the pre-registered canonical sweep")
    if f["planted_small_events"]:
        fail("planted event fixture must be empty")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", type=Path)
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
    )
    ns = ap.parse_args()
    fixture = json.loads(ns.fixture.read_text()) if ns.fixture else json.loads(json.dumps(CANONICAL_FIXTURE))
    try:
        validate_fixture(fixture)
        p = Probe(fixture)
        p.run_fixed_b_sweep("baseline_b0", range(0, 1), fixture["baseline_k_cap"])
        p.run_fixed_b_sweep(
            "bounded_positive_b",
            range(1, fixture["bounded_b_max"] + 1),
            fixture["baseline_k_cap"],
        )
        p.run_joint_budget_sweep()
        if not p.known_seen:
            fail("known five-term identity did not reappear")
        chains, recurrences = p.chain_census()

        # A finite recurrence is never called an infinite-family kill.  The
        # alert is only an exact finite-search alarm at a pre-registered scale.
        large_bits = fixture["large_conductor_alert_bits"]
        value_to_large_rungs: dict[int, set[int]] = defaultdict(set)
        for chain in chains:
            if chain["D_bits"] >= large_bits:
                for member in chain["members"]:
                    value_to_large_rungs[member["y"]].add(chain["K"])
        large_alerts = {
            str(y): sorted(ks)
            for y, ks in value_to_large_rungs.items()
            if len(ks) >= 2
        }

        report = {
            "claim": "finite exact probe of signed indexed initial-anchor windows",
            "arithmetic": "Python arbitrary-precision integers only",
            "fixture": fixture,
            "sweeps": p.sweep_stats,
            "global_raw_small_event_count": len(p.small),
            "least_chain_head_count": len(chains),
            "chain_rule": fixture["chain_rule"],
            "census": chains,
            "recurring_values_all_scanned_rungs": recurrences,
            "large_conductor_recurrence_alerts": large_alerts,
            "per_sign_minima": p.minima,
            "known_identity_reappeared": p.known_seen,
            "scope_limit": (
                "The joint sweep stops at an exact signed-point budget and the bounded-index "
                f"sweep stops at b={fixture['bounded_b_max']}.  "
                "No finite null proves asymptotic nonrecurrence."
            ),
        }
        ns.output_dir.mkdir(parents=True, exist_ok=True)
        out = ns.output_dir / "extended_probe.json"
        out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        stats = p.sweep_stats
        print(
            "COMPUTATIONAL EVIDENCE (tier 0): "
            f"b=0 and 1<=b<={fixture['bounded_b_max']} exhausted through K<={fixture['baseline_k_cap']}; "
            f"full joint sweep {stats['full_joint_budgeted']['signed_points']} signed points through "
            f"K={stats['full_joint_budgeted']['last_complete_rung']['K']}; "
            f"{len(p.small)} raw small events -> {len(chains)} least-chain heads; "
            f"large recurrence alerts={len(large_alerts)}; output={out}"
        )
        return 0
    except (AssertionError, KeyError, TypeError, ValueError) as exc:
        print(f"PROBE FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
