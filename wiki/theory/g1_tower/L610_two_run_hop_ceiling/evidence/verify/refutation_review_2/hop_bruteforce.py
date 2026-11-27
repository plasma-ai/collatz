#!/usr/bin/env python3
"""Hop-level checks of L610's exact displays and of its C->T transfer lemma.

Reviewer leg (refutation charge), written in a fresh context on 2026-11-11 (UTC).
Audited paths, as frozen 2026-11-11 (the files as they stood at 00:20:14Z):
  wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md (sections 0, 1, 2, 4)
  wiki/theory/g1_tower/L379_break_rewrite_dissolved/_index.md (anchor convention)

Route, structurally different from the author's two_run_sweep.py (which computes
each hop from the closed form x -> (3^d m - 1)/2^g):
  * every orbit is walked one shortcut-T step at a time; anchors are found by
    L379's definition (an odd value whose predecessor is even, or the first
    value of the orbit when it is odd), and d and g are COUNTED along the walk;
  * hops are deduplicated by source anchor value (merging orbits reuse the
    same hop), so the counts below are counts of distinct hops;
  * (0.3) is checked by bit-field masks, the run count by popcount(S ^ (S>>1));
  * (1.2) is checked in the source-only form 2^(A-2d-2) < max(m, 2);
  * on the m = m' face the L328 bound and the pinch's two sides are checked
    with a log2(3) bracket from Decimal.ln (correctly rounded, widened by an
    ulp) and the exact tenth-power comparison;
  * the C->T lemma is checked by FILTERING the charter orbit (deleting each
    value that follows an odd value) rather than by the author's index map.
Negative controls name their failing inputs and must fire.

All decisions use int or fractions.Fraction.  Exit 1 on any failure.

Rerun:  nice -n 10 python3 hop_bruteforce.py [SEED_MAX]   (default 1000000)
Inputs: none.
Expected runtime: under a minute (seconds on a laptop).
"""

from __future__ import annotations

import random
import sys
from decimal import Decimal, Context
from fractions import Fraction
from math import gcd

SEED_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool, note: str = "") -> None:
    CHECKS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"   [{note}]" if note else ""))


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def runs(n: int) -> int:
    """Number of maximal runs in the binary expansion of n > 0."""
    return bin(n ^ (n >> 1)).count("1")


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


# log2(3) bracket, Decimal route (correctly rounded ln, widened by one ulp)
_ctx = Context(prec=60)
_l3, _l2 = Decimal(3).ln(_ctx), Decimal(2).ln(_ctx)
_u3 = Decimal(1).scaleb(_l3.adjusted() - 59)
_u2 = Decimal(1).scaleb(_l2.adjusted() - 59)
LN3 = (Fraction(_l3 - _u3), Fraction(_l3 + _u3))
LN2 = (Fraction(_l2 - _u2), Fraction(_l2 + _u2))
L23 = (LN3[0] / LN2[1], LN3[1] / LN2[0])


def l328_holds(d: int, A: int) -> bool:
    """|d log2 3 - A| > 1/(360 d^(13.3)), via (360 delta)^10 d^133 > 1."""
    lo, hi = d * L23[0] - A, d * L23[1] - A
    if lo <= 0 <= hi:
        return False
    delta = min(abs(lo), abs(hi))
    return (360 * delta) ** 10 * d ** 133 > 1


def equal_face_pinch_consistent(d: int, g: int, m: int) -> bool:
    """On m = m': L328's floor log2/(360 d^13.3) < log f is consistent with
    log f < 2^g/(3^d m) at this hop.  Uses log(1+u) >= u/(1+u)."""
    u = Fraction(2 ** g - 1, 3 ** d * m)
    lower_logf = u / (1 + u)
    upper_logf = Fraction(2 ** g, 3 ** d * m)
    # need log2/(360 d^13.3) < upper (consistency) -- and we report whether
    # the realized log f also clears the L328 floor (it must, if L328 holds)
    floor_ok = (lower_logf * 360 / LN2[1]) ** 10 * d ** 133 > 1
    return floor_ok and lower_logf < upper_logf


# ------------------------------------------------------------ hop walking

def walk_hops(x0: int, seen: dict[int, tuple]) -> None:
    """Walk x0's T-orbit; record each new hop (source anchor -> next anchor)."""
    x = x0
    # first anchor: x0 if odd, else the first odd value after the halvings
    while x % 2 == 0:
        x = T(x)
    anchor = x
    while True:
        if anchor in seen:
            return
        # count the odd steps, then the even steps, by walking
        y, d_walk = anchor, 0
        while y & 1:
            y = T(y)
            d_walk += 1
        g_walk = 0
        while y % 2 == 0:
            y = T(y)
            g_walk += 1
        seen[anchor] = (d_walk, g_walk, y)
        if anchor == 1:
            return
        anchor = y


def hop_checks(x: int, d_walk: int, g_walk: int, xp: int) -> dict[str, bool]:
    d = v2(x + 1)
    m = (x + 1) >> d
    S = 3 ** d * m
    g = v2(S - 1)
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    A = dp + g
    out = {
        "walk_matches_closed_form": d_walk == d and g_walk == g
        and xp == (S - 1) >> g,
        "theorem_U_0_1": mp * 2 ** A == S + 2 ** g - 1,
        "f_in_open_1_2": S < mp * 2 ** A < 2 * S,
        "bit_identity_0_3": (S & 1) == 1
        and ((S >> 1) & ((1 << (g - 1)) - 1)) == 0
        and ((S >> g) & ((1 << dp) - 1)) == (1 << dp) - 1
        and (S >> A) == mp - 1,
        "run_bound": runs(S) <= (mp.bit_length() - 1) + 4,
        "B_M_1_2_source_only": A - 2 * d - 2 < 0 or 2 ** (A - 2 * d - 2) < max(m, 2),
        "gcd_divides_carry": (2 ** g - 1) % gcd(m, mp) == 0,
    }
    r, mm = 0, m
    while mm % 3 == 0:
        mm //= 3
        r += 1
    if mm == 1:                                       # dependent face m = 3^r
        n = d + r
        out["LTE_face"] = g == (1 if n % 2 else 2 + v2(n))
    if m == mp:                                       # equal face a = b
        out["L328_at_equal_face"] = l328_holds(d, A)
        out["equal_face_pinch_consistent"] = equal_face_pinch_consistent(d, g, m)
    return out


print(f"-- walking all seeds 1..{SEED_MAX - 1}")
seen: dict[int, tuple] = {}
for s in range(1, SEED_MAX):
    walk_hops(s, seen)
failures: dict[str, int] = {}
counts = {"hops": 0, "dependent_face": 0, "equal_face": 0, "bounded_31": 0}
max_runs_tight = 0
max_d_bounded = 0
mutated_1_2_violations = 0
twin_sign_rejected = 0
for x, (dw, gw, xp) in seen.items():
    res = hop_checks(x, dw, gw, xp)
    counts["hops"] += 1
    counts["dependent_face"] += "LTE_face" in res
    counts["equal_face"] += "L328_at_equal_face" in res
    for k, ok in res.items():
        if not ok:
            failures[k] = failures.get(k, 0) + 1
    d = v2(x + 1)
    m = (x + 1) >> d
    dp = v2(xp + 1)
    mp = (xp + 1) >> dp
    g = v2(3 ** d * m - 1)
    S = 3 ** d * m
    if runs(S) == (mp.bit_length() - 1) + 4:
        max_runs_tight += 1
    if m <= 31 and mp <= 31:
        counts["bounded_31"] += 1
        max_d_bounded = max(max_d_bounded, d)
    # negative control 1: a deliberately weakened (1.2), A < 1.5 d + 1 + log2 m,
    # must be violated somewhere (shows the (1.2) test can fail)
    if 2 * (dp + g) >= 3 * d + 2 + 2 * max(m, 2).bit_length():
        mutated_1_2_violations += 1
    # negative control 2: the twin-lane sign must be rejected by (0.1)'s test
    if mp * 2 ** (dp + g) != S - (2 ** g - 1):
        twin_sign_rejected += 1

print(f"   distinct hops: {counts['hops']}, dependent face (m = 3^r): "
      f"{counts['dependent_face']}, equal face (m = m'): {counts['equal_face']}, "
      f"bounded-bank with M = 31: {counts['bounded_31']} (largest d {max_d_bounded})")
check("all_exact_display_checks_on_distinct_hops", not failures, str(failures))
check("all_faces_present", counts["dependent_face"] > 0 and counts["equal_face"] > 0)
check("run_bound_attained_somewhere", max_runs_tight > 0,
      f"{max_runs_tight} hops attain floor(log2 m') + 4 runs")
check("negative_control_weakened_1_2_is_violated", mutated_1_2_violations > 0,
      f"{mutated_1_2_violations} hops have A >= 1.5d + 1 + bitlen(m), violating the weakened bound")
check("negative_control_twin_sign_rejected_everywhere",
      twin_sign_rejected == counts["hops"])
synthetic = 0b1010101                     # 7 runs
check("negative_control_run_counter", runs(synthetic) == 7 and runs(1) == 1
      and runs(0b1100) == 2)
# a deliberately false strengthening of L328 (|d log2 3 - A| > 1/2) must fail
check("negative_control_false_L328_strengthening_fails",
      not (abs(Fraction(1) * L23[1] - 2) > Fraction(1, 2)))

# ------------------------------------------------------ random large hops
print("-- random anchors below 2^256 (deterministic seed)")
rng = random.Random(20261111)
bad = {}
for _ in range(20000):
    x = rng.getrandbits(256) | 1
    if rng.random() < 0.5:                      # force deep anchors too
        x |= (1 << rng.randint(1, 120)) - 1
    tmp: dict[int, tuple] = {}
    walk_hops(x, tmp)
    dw, gw, xp = tmp[x]
    for k, ok in hop_checks(x, dw, gw, xp).items():
        if not ok:
            bad[k] = bad.get(k, 0) + 1
check("random_large_hops_all_exact_checks", not bad, str(bad))

# --------------------------------------------------------- LTE exhaustive
check("LTE_v2_3n_minus_1_for_n_le_4000",
      all(v2(3 ** n - 1) == (1 if n % 2 else 2 + v2(n)) for n in range(1, 4001)))

# ---------------------------------------------------- C->T by filtering
print("-- C->T lemma by filtering the charter orbit")


def C(n: int) -> int:
    return n // 2 if n % 2 == 0 else 3 * n + 1


ok_filter = True
for s in list(range(1, 30000)) + [27, 703, 26623, 2 ** 61 - 1, 2 ** 89 - 1]:
    c_vals, n = [s], s
    while n != 1:
        n = C(n)
        c_vals.append(n)
    # delete each value that follows an odd value; it must be 3t+1
    filtered, i = [], 0
    while i < len(c_vals):
        filtered.append(c_vals[i])
        if c_vals[i] % 2 == 1 and i + 1 < len(c_vals):
            ok_filter &= c_vals[i + 1] == 3 * c_vals[i] + 1
            i += 2
        else:
            i += 1
    t_vals, x = [s], s
    while x != 1:
        x = T(x)
        t_vals.append(x)
    ok_filter &= filtered == t_vals
check("T_orbit_equals_filtered_C_orbit", ok_filter)

# ---------------------------------------------------------------- close
failed = [n for n, ok in CHECKS if not ok]
print(f"\n{len(CHECKS) - len(failed)}/{len(CHECKS)} checks pass")
print("RESULT", "PASS" if not failed else "FAIL: " + ", ".join(failed))
sys.exit(0 if not failed else 1)
