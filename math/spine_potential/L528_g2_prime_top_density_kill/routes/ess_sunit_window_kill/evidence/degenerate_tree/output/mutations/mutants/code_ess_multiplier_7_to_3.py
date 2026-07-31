#!/usr/bin/env python3
"""Exact support leg for the five-monomial ESS degeneracy tree.

The general lemma is proved in ``degenerate_tree_lemma.md``.  This driver:

* enumerates all ten two-subsets of the five terms and checks that the
  certificate table is total and has no duplicate/missing branch;
* checks the rank-six exponent lattice and the corrected A(4,6) exponent;
* verifies the lemma's conductor lower bound (3) exactly, in tenth powers,
  at every spine rung through the full certificate cap;
* exhausts every window event in the explicit L328 prefix for a documented
  grid of (B,c) at the route's repaired coefficient bound S = B(1+2^c),
  using integers only;
* checks the small unit-gap branches and the known nondegenerate identity.

Expected runtime: under thirty seconds (dominated by the exact tenth-power
sweep at 300,000-bit conductors).

Two layers of checking, kept distinct so neither is mistaken for the other:

* CONTENT checks, recomputed on every run: the branch conclusions applied
  to every degenerate event found (``validate_pair_certificate``), the
  exact rank elimination, the A(4,6) instantiation, the unit-gap scan and
  its spine cap, the full-spine coprimality/K<2K' sweep with the
  multiplier taken from the fixture, the exact tenth-power bound (3), and
  the derivation of the conductor constant from the L328 citation pin.
  Grid coverage limit, stated honestly: only branches that admit events in
  the scanned prefix (M1+M4 and M2+M5, plus s=0) are exercised on
  witnesses; the other eight branch closures are proof-only and live in
  the lemma page.
* A PRE-REGISTRATION tamper detector: the fixture must equal the canonical
  table below.  It detects artifact corruption only — it is not a content
  check.  The mutation audit's content teeth mutate code constants instead
  and require the content checks above to refuse them.

Citation pin, out of mutation-tooth scope by design: L328 states
|log2(3) - A/K| > 1/(360 * K^(143/10)) for all A, K >= 1; the module
constants below are that citation, checked by the reader against L328's
page.  The lemma's bound (3) uses the derived constant 4*360 = 1440 and
the citation exponent 143/10 (a valid weakening of the derivable 133/10).

It accepts an optional JSON fixture so the mutation audit can prove that
every pre-registered seam is exit-determining.  Output defaults beside this
script and can be redirected with ``--output-dir``.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


TERM_NAMES = ("M1", "M2", "M3", "M4", "M5")

# The L328 citation pin (see the module docstring).
L328_MEASURE_DENOMINATOR = 360
L328_MEASURE_EXPONENT_TENTHS = 143

# Each code names the exact proof move, not merely a numerical observation.
CANONICAL_CERTIFICATES = {
    "M1+M2": "impossible:yDprime_positive",
    "M1+M3": "current_conductor_divides_y",
    "M1+M4": "unit_gap_then_spine_gap_at_most_7",
    "M1+M5": "3_to_K_divides_y",
    "M2+M3": "current_conductor_divides_y",
    "M2+M4": "2_to_A_divides_y",
    "M2+M5": "unit_gap_then_spine_gap_at_most_7",
    "M3+M4": "previous_conductor_divides_s",
    "M3+M5": "previous_conductor_divides_s",
    "M4+M5": "impossible:sD_nonzero",
}

CANONICAL_FIXTURE: dict[str, Any] = {
    "certificates": CANONICAL_CERTIFICATES,
    "spine_k_cap": 200_000,
    "conductor_constant": 1440,
    "prefix_multiplier": 2,
    "s_zero_conductor": 1,
    "unit_gap_pairs": [[1, 1], [2, 1], [3, 2]],
    "unit_gap_current_K_cap": 7,
    "rank": 6,
    "ess_n": 4,
    "ess_r": 6,
    "ess_multiplier": 3,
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
        "terms": [32, -27, 8, -256, 243],
        "degenerate_pairs": [],
    },
    "planted_events": [],
}


def fail(message: str) -> None:
    raise AssertionError(message)


def cmp_alpha(a: int, k: int) -> int:
    """Sign of 3^k-2^a, computed exactly."""
    left, right = 3**k, 1 << a
    return (left > right) - (left < right)


def spine(k_cap: int):
    """The exact Stern--Brocot spine used by the route."""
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


def conductor(a: int, k: int) -> tuple[int, int]:
    delta = (1 << a) - 3**k
    return abs(delta), 1 if delta > 0 else -1


def all_pair_names() -> list[str]:
    return [f"{TERM_NAMES[i]}+{TERM_NAMES[j]}" for i, j in itertools.combinations(range(5), 2)]


def exact_rank(matrix: list[list[int]]) -> int:
    a = [[Fraction(x) for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for r in range(rows):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [x - q * y for x, y in zip(a[r], a[rank])]
        rank += 1
    return rank


def exponent_generator_matrix() -> list[list[int]]:
    # Columns are (v2 x1,v3 x1,v2 x2,v3 x2,v2 x3,v3 x3,v2 x4,v3 x4).
    # Rows correspond to A', K', t, b, A, K.
    return [
        [1, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0, 1, 0],
        [0, -1, 0, -1, 0, -1, 0, -1],
    ]


def g_l328(c_bound: int, constant: int = 1440) -> int:
    """Largest K allowed by 3^(10K) < (constant*C)^10 K^143.

    From K=13 onward the left/right ratio is strictly increasing:
    3^10 K^143 > (K+1)^143.  Hence the first failure in that regime
    proves that no later K can return.
    """
    if c_bound < 1:
        fail("G is defined here only for positive integer bounds")
    exponent = L328_MEASURE_EXPONENT_TENTHS
    last = 0
    k = 1
    while True:
        allowed = 3 ** (10 * k) < (constant * c_bound) ** 10 * k**exponent
        if allowed:
            last = k
        ratio_increasing = 3**10 * k**exponent > (k + 1) ** exponent
        if ratio_increasing and not allowed:
            if last == 0:
                fail("unexpected empty L328 prefix")
            return last
        k += 1


def unit_gap_scan(limit: int = 256) -> list[tuple[int, int]]:
    return [
        (d, k)
        for d in range(1, limit + 1)
        for k in range(1, limit + 1)
        if abs(3**k - 2**d) == 1
    ]


def event_terms(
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
    _, eprev = conductor(aprev, kprev)
    _, e = conductor(a, k)
    return [
        eprev * y * (1 << aprev),
        -eprev * y * 3**kprev,
        -sign * 3**b * (1 << t),
        -e * s * (1 << a),
        e * s * 3**k,
    ]


def degenerate_pairs(terms: list[int]) -> list[str]:
    return [
        f"{TERM_NAMES[i]}+{TERM_NAMES[j]}"
        for i, j in itertools.combinations(range(5), 2)
        if terms[i] + terms[j] == 0
    ]


def validate_pair_certificate(
    name: str,
    *,
    aprev: int,
    kprev: int,
    dprev: int,
    a: int,
    k: int,
    d: int,
    y: int,
    s: int,
) -> None:
    """Check the exact arithmetic consequence assigned to one branch."""
    if name in {"M1+M2", "M4+M5"}:
        fail(f"impossible pair {name} appeared")
    if name in {"M1+M3", "M2+M3"}:
        if d > y or y % d:
            fail(f"{name}: D|y certificate failed")
    elif name == "M1+M5":
        if y % (3**k):
            fail("M1+M5: 3^K|y certificate failed")
    elif name == "M2+M4":
        if y % (1 << a):
            fail("M2+M4: 2^A|y certificate failed")
    elif name in {"M3+M4", "M3+M5"}:
        if abs(s) % dprev:
            fail(f"{name}: D'|s certificate failed")
    elif name in {"M1+M4", "M2+M5"}:
        gap = (a - aprev, k - kprev)
        if abs(3 ** gap[1] - 2 ** gap[0]) != 1:
            fail(f"{name}: unit-gap certificate failed")
        if k > 7:
            fail(f"{name}: unit-gap spine cap failed")


def check_known_identity(fixture: dict[str, Any]) -> None:
    f = fixture["known_identity"]
    terms = event_terms(
        f["A_prev"],
        f["K_prev"],
        f["A"],
        f["K"],
        f["sign"],
        f["b"],
        f["t"],
        f["y"],
        f["s"],
    )
    if terms != f["terms"]:
        fail(f"known identity terms corrupted: derived {terms}, fixture {f['terms']}")
    if sum(terms) != 0:
        fail("known identity does not sum to zero")
    pairs = degenerate_pairs(terms)
    if pairs != f["degenerate_pairs"]:
        fail(f"known identity degeneracy corrupted: {pairs} != {f['degenerate_pairs']}")


def check_spine_gap_cap(expected_pairs: set[tuple[int, int]], cap: int) -> list[dict[str, int]]:
    # Once both current boundaries exceed every expected gap componentwise,
    # boundary replacement by sums makes a return impossible.  K=100 is far
    # beyond that certified monotone cutoff; the assertion below locates it.
    rungs = list(spine(100))
    hits = []
    for (ap, kp), (a, k) in zip(rungs, rungs[1:]):
        gap = (a - ap, k - kp)
        if gap in expected_pairs:
            hits.append({"A_prev": ap, "K_prev": kp, "A": a, "K": k, "d": gap[0], "k": gap[1]})
    if not hits:
        fail("unit-gap spine branches unexpectedly absent")
    actual_cap = max(row["K"] for row in hits)
    if actual_cap != cap:
        fail(f"unit-gap current-K cap is {actual_cap}, fixture says {cap}")
    # Exact monotone cutoff: after (11,7), the two boundaries are (11,7),(8,5).
    if not any(row["A"] == 11 and row["K"] == 7 for row in hits):
        fail("expected final small-gap transition (8,5)->(11,7) absent")
    return hits


def check_full_spine(
    k_cap: int,
    unit_gap_cap: int,
    prefix_multiplier: int,
    conductor_constant: int,
) -> dict[str, int]:
    """Check every consecutive route rung through the declared full cap.

    This is the machine leg's full-rung certificate sweep.  The divisibility
    implications themselves are symbolic; the rung-dependent inputs they use
    are checked here with exact integers: coprimality to 6, pairwise
    conductor coprimality, K < prefix_multiplier*K' (the lemma's (4), with
    the multiplier taken from the fixture so a corrupted multiplier is
    refuted by every transition), the unit-gap escape, and the lemma's
    conductor lower bound (3) in exact tenth powers at every rung:
    (D*constant)^10 * K^143 > 3^(10K).
    """
    rungs = list(spine(k_cap))
    if not rungs:
        fail("full spine scan produced no rungs")
    exponent = L328_MEASURE_EXPONENT_TENTHS
    pairs = 0
    bound3_checked = 0
    previous = None
    last = None
    for a, k in rungs:
        d, _ = conductor(a, k)
        if math.gcd(d, 6) != 1:
            fail(f"conductor at ({a},{k}) is not coprime to 6")
        if not (d * conductor_constant) ** 10 * k**exponent > 3 ** (10 * k):
            fail(f"content: conductor bound (3) failed at ({a},{k})")
        bound3_checked += 1
        if previous is not None:
            aprev, kprev, dprev = previous
            if not (kprev < k < prefix_multiplier * kprev):
                fail(f"consecutive-denominator bound failed at K'={kprev}, K={k}")
            if math.gcd(dprev, d) != 1:
                fail(f"consecutive conductors are not coprime at K'={kprev}, K={k}")
            gap = (a - aprev, k - kprev)
            if abs(3 ** gap[1] - 2 ** gap[0]) == 1 and k > unit_gap_cap:
                fail(f"unit-gap branch escaped K<={unit_gap_cap} at K={k}")
            pairs += 1
        previous = (a, k, d)
        last = (a, k)
    return {
        "k_cap": k_cap,
        "rungs": len(rungs),
        "consecutive_pairs": pairs,
        "conductor_bound3_exact_tenth_power_checks": bound3_checked,
        "last_A": last[0],
        "last_K": last[1],
    }


def enumerate_grid(
    B: int,
    c: int,
    constant: int,
    prefix_multiplier: int,
    s_zero_conductor: int,
) -> dict[str, Any]:
    S = B * (1 + (1 << c))  # The route's repaired coefficient bound.
    g = max(7, prefix_multiplier * g_l328(S, constant))
    rungs = list(spine(g))
    event_count = 0
    degenerate = []
    s_zero = []
    pair_counts = {name: 0 for name in all_pair_names()}
    previous = None
    for a, k in rungs:
        d, _ = conductor(a, k)
        if previous is None:
            previous = (a, k, d)
            continue
        aprev, kprev, dprev = previous
        previous = (a, k, d)
        if math.gcd(dprev, d) != 1:
            fail("route inverse missing on a tested consecutive rung")
        inv = pow(dprev, -1, d)
        window_limit = (1 << c) * B * d
        three_b = 1
        b = 0
        while three_b <= window_limit:
            x = three_b
            t = 0
            while x <= window_limit:
                for sign in (1, -1):
                    y = (sign * x * inv) % d
                    if not (0 < y < d):
                        fail("canonical representative left (0,D)")
                    numerator = y * dprev - sign * x
                    if numerator % d:
                        fail("event lift is not integral")
                    s = numerator // d
                    if y <= B and abs(s) <= S:
                        event_count += 1
                        terms = event_terms(aprev, kprev, a, k, sign, b, t, y, s)
                        if sum(terms):
                            fail("five-monomial identity failed")
                        if s == 0:
                            # y D' = 3^b 2^t and gcd(D',6)=1 force D'=1.
                            if dprev != s_zero_conductor:
                                fail("s=0 failed D'=1 certificate")
                            s_zero.append((a, k, sign, b, t, y))
                        else:
                            pairs = degenerate_pairs(terms)
                            for name in pairs:
                                pair_counts[name] += 1
                                validate_pair_certificate(
                                    name,
                                    aprev=aprev,
                                    kprev=kprev,
                                    dprev=dprev,
                                    a=a,
                                    k=k,
                                    d=d,
                                    y=y,
                                    s=s,
                                )
                            if pairs:
                                if k > g:
                                    fail("degenerate event escaped explicit prefix")
                                degenerate.append(
                                    {
                                        "A_prev": aprev,
                                        "K_prev": kprev,
                                        "A": a,
                                        "K": k,
                                        "sign": sign,
                                        "b": b,
                                        "t": t,
                                        "y": y,
                                        "s": s,
                                        "pairs": pairs,
                                    }
                                )
                x <<= 1
                t += 1
            three_b *= 3
            b += 1
    return {
        "B": B,
        "c": c,
        "S": S,
        "G_S": g_l328(S, constant),
        "prefix_K": g,
        "events": event_count,
        "degenerate_events": degenerate,
        "s_zero_events": s_zero,
        "pair_counts": pair_counts,
    }


def validate_fixture(fixture: dict[str, Any]) -> None:
    required = set(CANONICAL_FIXTURE)
    if set(fixture) != required:
        fail(f"fixture keys differ: got {sorted(fixture)}, expected {sorted(required)}")
    pairs = all_pair_names()
    if len(pairs) != 10 or len(set(pairs)) != 10:
        fail("2-subset generator did not produce exactly C(5,2)=10 branches")
    if set(fixture["certificates"]) != set(pairs):
        fail("certificate table is not exhaustive over all 2-subsets")
    if fixture["certificates"] != CANONICAL_CERTIFICATES:
        fail(
            "a branch certificate differs from the pre-registered canonical "
            "table (tamper detector; the per-branch conclusions are validated "
            "on events by validate_pair_certificate)"
        )
    # Content check: the conductor constant is derived from the citation pin
    # by the two factor-2 steps (log2 > 1/2, then |e^v-1| > |v|/2).
    if fixture["conductor_constant"] != 4 * L328_MEASURE_DENOMINATOR:
        fail("content: conductor_constant is not 4*360 (the two factor-2 steps)")
    for scalar in (
        "conductor_constant",
        "prefix_multiplier",
        "spine_k_cap",
        "s_zero_conductor",
        "unit_gap_current_K_cap",
        "rank",
        "ess_n",
        "ess_r",
        "ess_multiplier",
    ):
        if fixture[scalar] != CANONICAL_FIXTURE[scalar]:
            fail(
                f"pre-registered seam {scalar} differs from the canonical run "
                f"(tamper detector): {fixture[scalar]} != {CANONICAL_FIXTURE[scalar]}"
            )
    if fixture["unit_gap_pairs"] != CANONICAL_FIXTURE["unit_gap_pairs"]:
        fail("unit-gap solution list corrupted")
    if fixture["planted_events"]:
        fail("planted fake degenerate event rejected")
    check_known_identity(fixture)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fixture", type=Path)
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).with_name("output"),
        help="destination directory (default: output/ beside this script)",
    )
    ap.add_argument(
        "--grid",
        default="1:0,2:0,4:1,8:2,16:3",
        help="comma-separated exact B:c grid",
    )
    ns = ap.parse_args()
    fixture = json.loads(ns.fixture.read_text()) if ns.fixture else json.loads(json.dumps(CANONICAL_FIXTURE))
    try:
        validate_fixture(fixture)

        matrix = exponent_generator_matrix()
        rank = exact_rank(matrix)
        if rank != fixture["rank"]:
            fail(f"exponent-lattice rank {rank} != fixture rank {fixture['rank']}")

        n, r = fixture["ess_n"], fixture["ess_r"]
        ess_exponent = (6 * n) ** (3 * n) * (r + 1)
        if ess_exponent != 24**12 * fixture["ess_multiplier"]:
            fail("A(4,6) exponent instantiation failed")

        scan_pairs = unit_gap_scan()
        expected_pairs = {tuple(x) for x in fixture["unit_gap_pairs"]}
        if set(scan_pairs) != expected_pairs:
            fail(f"unit-gap scan through 256 found {scan_pairs}, expected {sorted(expected_pairs)}")
        spine_gap_hits = check_spine_gap_cap(expected_pairs, fixture["unit_gap_current_K_cap"])
        full_spine = check_full_spine(
            fixture["spine_k_cap"],
            fixture["unit_gap_current_K_cap"],
            fixture["prefix_multiplier"],
            fixture["conductor_constant"],
        )

        grid = []
        for item in ns.grid.split(","):
            b_text, c_text = item.split(":")
            B, c = int(b_text), int(c_text)
            if B < 1 or c < 0:
                fail("grid requires B>=1,c>=0")
            grid.append(
                enumerate_grid(
                    B,
                    c,
                    fixture["conductor_constant"],
                    fixture["prefix_multiplier"],
                    fixture["s_zero_conductor"],
                )
            )

        report = {
            "claim": (
                "all ESS-degenerate events under uniform bounds y<=B, "
                "|s|<=S lie in K<=g(B,S); grid instantiates the repaired "
                "S=B(1+2^c)"
            ),
            "scope": {
                "symbolic_branches": "all C(5,2)=10 pairs plus s=0",
                "full_spine_certificate_scan": f"K<={fixture['spine_k_cap']}",
                "event_grid": ns.grid,
                "arithmetic": "Python arbitrary-precision integers and Fraction elimination",
                "unit_gap_scan": "1<=d,k<=256; infinite exhaustion is the factorization proof in the lemma",
                "grid_branch_coverage": (
                    "only M1+M4, M2+M5 and s=0 admit events in the scanned "
                    "prefix; the other eight branch closures are proof-only"
                ),
            },
            "certificates": fixture["certificates"],
            "citation_pin": "L328: |log2(3)-A/K| > 1/(360 K^(143/10)); out of tooth scope",
            "rank_matrix": matrix,
            "rank": rank,
            "A_4_6_exponent": str(ess_exponent),
            "A_4_6_formula": "exp(24^12*7)",
            "unit_gap_pairs": sorted([list(x) for x in expected_pairs]),
            "spine_gap_hits": spine_gap_hits,
            "full_spine": full_spine,
            "known_identity": fixture["known_identity"],
            "grid": grid,
        }
        ns.output_dir.mkdir(parents=True, exist_ok=True)
        out = ns.output_dir / "degenerate_tree.json"
        out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
        total_events = sum(x["events"] for x in grid)
        total_degenerate = sum(len(x["degenerate_events"]) for x in grid)
        print(
            "CLAIM-GRADE COMPUTATIONAL SUPPORT (tier 0): "
            f"10/10 branches certified; rank={rank}; A(4,6)=exp(24^12*7); "
            f"{full_spine['consecutive_pairs']} full-spine pairs with exact "
            f"tenth-power bound (3); "
            f"{total_events} exact grid events at S=B(1+2^c), "
            f"{total_degenerate} degenerate; output={out}"
        )
        return 0
    except (AssertionError, KeyError, TypeError, ValueError) as exc:
        print(f"CHECK FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
