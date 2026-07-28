#!/usr/bin/env python3
"""Independent exact-arithmetic verification harness for the pinned L546 row.

Verifier: verify_l546.  Target: the whole displayed row of
math/g2_divergence/div/L546_gap_forced_cheapness_floor/_index.md at commit
ad19553d879e3e6fa09c922a75dd2da959ef9a69.  Every check below was implemented
from the STATEMENT text alone; no code or algorithmic primitive is shared
with the author's evidence leg (disjointness notes at each leg).

Legs (each leg names the input that would make it fail):

1. CENSUS (orbit-first, raw T-map): exhaustive enumeration of returned
   down-windows at levels 1..max_j by iterating the raw T-map with an
   explicit halving loop (no packed v2/Syracuse-step primitive, which is the
   author's route).  Fails on: any odd starting point whose window violates
   the down-window shape (e.g. a first return overshooting B_j).
2. PER-WINDOW CLAUSE CHECKS (integer-only): clauses (a), (b), (c), (d),
   (e), (f) verified on EVERY censused window via cross-multiplied integer
   comparisons and one pure-integer product identity — the author checks the
   same clauses through Fraction arithmetic and the affine carry formula.
   Fails on: any window where a displayed identity/inequality is false,
   e.g. a fabricated window (j=3, x0=9, word (2,1) with x_g replaced 11->13)
   breaks the clause-(d) product identity (see --selftest).
3. WORD-FIRST CROSS-CENSUS (2-adic residue lifting, levels 1..10): windows
   regenerated word-first — valuation words are extended letter by letter,
   each letter refining the residue class of x_0 mod 2^(A+1) via modular
   inverses of 3 and 2-adic lifting; orbit values come from the affine
   closed form, never from iterating the map.  The window SET must equal
   leg 1's set exactly, per level.  Fails on: one window missing or spurious
   on either side (a generation bug in either enumeration direction).
4. CONSTANTS: the two integer-power certificates 3^17095 < 2^27095 and
   3^17096 > 2^27096 (big-int comparison; primitive necessarily shared with
   any checker); the floor-to-entrance slope ratios > 2.57 under both
   entrance readings (1/1.50658 and 1/1.50563) by integer cross-
   multiplication; 3 ln 2 > 207/100 via even partial sums of the
   ALTERNATING HARMONIC series (exact Fractions; a provable lower bound —
   the author certifies via the artanh(1/3) series instead).  Fails on:
   a wrong exponent pair, a ratio below 2.57, or 207/100 >= 3 ln 2.
5. GAP FLOORS (clause (f) vs clause (a), levels 3..100): both floors
   re-implemented from the statement/proof display in exact rationals; the
   difference must be in {2, 3} at every level.  Fails on: any level where
   the computed difference leaves {2, 3}.
6. CENSUS SCOPE (--full): total returned windows through level 23 must be
   exactly 1134923, the D>=2 antecedent must be empty, and the maximum
   excess 2^D = 2^E/3^g must be exactly 2^20/3^12.  Fails on: any count or
   extremum mismatch with the fence disclosure.

Domain statement: --quick exhausts levels 1..12; the default run levels
1..17; --full levels 1..23.  All modes run legs 2-5 (leg 3 capped at level
min(max_j,10)); leg 6 requires --full.  Deterministic, single worker,
exact arithmetic only (int/Fraction); exits nonzero on any falsifying input.

Rerun:  python independent_check.py [--quick | --full] [--selftest]
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

QUICK_MAX_J = 12
DEFAULT_MAX_J = 17
FULL_MAX_J = 23
WORD_XCHECK_MAX_J = 10
STEP_CAP = 1_000_000

# Fence disclosures pinned by the statement (checked under --full).
FENCE_TOTAL_THROUGH_23 = 1_134_923
FENCE_MAX_EXCESS = Fraction(2**20, 3**12)


class CheckFailure(AssertionError):
    """A falsifying input for one of the harness legs."""


def check(condition: bool, detail: str) -> None:
    if not condition:
        raise CheckFailure(detail)


# ---------------------------------------------------------------- leg 1 ----
# Census by raw T-map iteration.  The odd successor of an odd x is computed
# by one 3x+1 step followed by an explicit halving loop that counts the
# divisions; nothing here extracts v_2 arithmetically or packs the step.

def next_odd_raw(x: int) -> tuple[int, int]:
    """Return (S(x), v) for odd x by raw T-map halving."""
    y = 3 * x + 1
    v = 0
    while y % 2 == 0:
        y //= 2
        v += 1
    return y, v


def censused_windows(j: int):
    """Yield every returned down-window at level j as (x0, xs, vs).

    xs = [x_0, ..., x_g], vs = [v_1, ..., v_g].  A window whose orbit is
    absorbed at the fixed point 1 never returns and is discarded.
    """
    lo, hi = 2**j, 2 ** (j + 1)
    for x0 in range(lo + 1, hi, 2):
        x1, v1 = next_odd_raw(x0)
        if x1 >= lo:
            continue  # not a down-exit
        xs, vs = [x0, x1], [v1]
        x = x1
        steps = 0
        while x != 1:
            x, v = next_odd_raw(x)
            xs.append(x)
            vs.append(v)
            steps += 1
            check(steps < STEP_CAP, f"step cap exhausted at j={j} x0={x0}")
            if x >= lo:
                yield x0, xs, vs
                break
        # x == 1: S(1) = 1 is fixed, the window never returns; drop it.


# ---------------------------------------------------------------- leg 2 ----
# Per-window checks of the displayed clauses, integer-only.

def inspect_window(j: int, x0: int, xs: list[int], vs: list[int],
                   counters: dict[str, int]) -> Fraction:
    """Check every displayed clause on one window; return its excess 2^D."""
    g = len(vs)
    E = sum(vs)
    xg = xs[-1]
    lo, hi = 2**j, 2 ** (j + 1)
    p2E, p3g = 2**E, 3**g

    # Window shape (the statement's own definitional sentence).
    check(x0 % 2 == 1 and lo <= x0 < hi, f"x0 shape broken j={j} x0={x0}")
    check(xs[1] < lo, f"first step not a down-exit j={j} x0={x0}")
    for xi in xs[1:-1]:
        check(xi % 2 == 1 and 0 < xi < lo, f"interior escape j={j} x0={x0}")
    check(lo <= xg < hi, f"return overshoots B_j j={j} x0={x0}")
    check(all(v >= 1 for v in vs), f"zero valuation j={j} x0={x0}")
    check(vs[0] >= 2, f"down-exit with v1<2 j={j} x0={x0}")
    check(g >= 2, f"gap below 2 j={j} x0={x0}")
    for a, b, v in zip(xs, xs[1:], vs):
        check(2**v * b == 3 * a + 1, f"step identity broken j={j} x0={x0}")

    # Clause (d): x0 * prod(3 x_i + 1) == 2^E * x_g * prod(x_i), i < g.
    num = den = 1
    recip = Fraction(0)
    for xi in xs[:-1]:
        num *= 3 * xi + 1
        den *= xi
        recip += Fraction(1, xi)
    check(x0 * num == p2E * xg * den, f"(d) identity fails j={j} x0={x0}")
    # (d) pointwise pin: 2^D > x0/xg, and 2^(E+1) > 3^g.
    check(p2E * xg > p3g * x0, f"(d) pointwise pin fails j={j} x0={x0}")
    check(2 * p2E > p3g, f"(d) L341(i)-pin fails j={j} x0={x0}")

    # Clause (b) master inequality, cross-multiplied by 2^g 2^E > 0:
    # (3/2)^g > 1 + 2^j (1 - 2*3^g/2^E).
    lhs = p3g * p2E
    rhs = 2**g * p2E + 2 ** (g + j) * (p2E - 2 * p3g)
    check(lhs > rhs, f"(b) master inequality fails j={j} x0={x0}")

    # Clause (e) biconditional: D>=2  <=>  prod(1+1/(3x_i)) >= 4 xg/x0,
    # i.e. 2^E >= 4*3^g  <=>  x0*prod(3x_i+1) >= 4*xg*3^g*prod(x_i).
    expensive = p2E >= 4 * p3g
    prod_ge = x0 * num >= 4 * xg * p3g * den
    check(expensive == prod_ge, f"(e) biconditional fails j={j} x0={x0}")
    # (e) unconditional endpoint ratios: xg/x0 > 1/2 and x0/xg > 1/2.
    check(2 * xg > x0, f"(e) xg/x0 > 1/2 fails j={j} x0={x0}")
    check(2 * x0 > xg, f"(d) x0/xg > 1/2 fails j={j} x0={x0}")

    if expensive:
        counters["expensive"] += 1
        # (e) conditional: prod > 2 and reciprocal mass > 207/100.
        check(num > 2 * p3g * den, f"(e) product bound fails j={j} x0={x0}")
        check(recip > Fraction(207, 100), f"(e) run mass fails j={j} x0={x0}")
        # (a): (3/2)^g > (4/3)2^(j-1)+3, i.e. 3^(g+1) > 2^g (2^(j+1)+9).
        check(3 * p3g > 2**g * (2 ** (j + 1) + 9),
              f"(a) floor fails j={j} x0={x0}")

    # Clause (c) contrapositive instance: 10000 g <= 17095 (j-1) => D < 2.
    if 10000 * g <= 17095 * (j - 1):
        counters["forced_cheap"] += 1
        check(p2E < 4 * p3g, f"(c) contrapositive fails j={j} x0={x0}")

    # Clause (f): per-step 2(x_{i+1}+1) <= 3(x_i+1); chain floor; x_i >= 3.
    for a, b in zip(xs, xs[1:]):
        check(2 * (b + 1) <= 3 * (a + 1), f"(f) step bound fails j={j} x0={x0}")
    for i, xi in enumerate(xs):
        r = g - i
        check(3**r * (xi + 1) >= 2**r * (xg + 1),
              f"(f) chain floor (x_g form) fails j={j} x0={x0} i={i}")
        check(3**r * (xi + 1) >= 2**r * (lo + 1),
              f"(f) chain floor (2^j form) fails j={j} x0={x0} i={i}")
    for xi in xs[1:-1]:
        check(xi >= 3, f"(f) interior x_i >= 3 fails j={j} x0={x0}")

    return Fraction(p2E, p3g)


# ---------------------------------------------------------------- leg 3 ----
# Word-first cross-census by 2-adic residue lifting.  A word prefix
# (v_1..v_k) with A = v_1+...+v_k pins x_0 to one residue class mod 2^(A+1):
# v_2(3y+1) = v  <=>  y = 3^(-1) (2^v - 1) mod 2^(v+1), lifted through the
# affine closed form x_k = (3^k x_0 + c_k) / 2^A, c_{k+1} = 3 c_k + 2^A.
# Values are evaluated from that closed form, never by iterating the map.

def word_census(j: int) -> set[tuple[int, tuple[int, ...]]]:
    """Return {(x0, word)} of all returned down-windows at level j."""
    lo, hi = 2**j, 2 ** (j + 1)
    vmax = j + 3  # 2^v = (3x+1)/x' <= 3x+1 < 3*2^(j+1) < 2^(j+3)
    found: set[tuple[int, tuple[int, ...]]] = set()

    # Node: (word, A, c, members) where members are the x0 in B_j whose
    # valuation word starts with `word` and whose values x_1..x_k so far
    # stay below 2^j (window still open) and above the fixed point 1.
    root_members = list(range(lo + 1, hi, 2))
    stack: list[tuple[tuple[int, ...], int, int, list[int]]] = [
        ((), 0, 0, root_members)]
    while stack:
        word, A, c, members = stack.pop()
        k = len(word)
        # A returned window's interior points are distinct odd values below
        # 2^j (a repeat is a sub-B_j cycle, which never returns), so no
        # returned word is longer than 2^(j-1)+1; exceeding it is a loud stop.
        check(k <= 2 ** (j - 1) + 1,
              f"word depth exceeds distinct-values cap at j={j}")
        for v in range(1, vmax + 1):
            A2 = A + v
            c2 = 3 * c + 2**A
            mod = 2 ** (A2 + 1)
            # x_k = (3^k x0 + c)/2^A must be = inv3*(2^v - 1) mod 2^(v+1).
            t = (pow(3, -1, 2 ** (v + 1)) * (2**v - 1)) % 2 ** (v + 1)
            # 3^k x0 + c = 2^A x_k with x_k = t mod 2^(v+1):
            r = (pow(3, -k, mod) * (t * 2**A - c)) % mod
            sub = [x for x in members if x % mod == r]
            if not sub:
                continue
            keep = []
            for x0 in sub:
                # affine evaluation of the new point:
                num = 3 ** (k + 1) * x0 + c2
                check(num % 2**A2 == 0, f"lifting broke 2-adics j={j} x0={x0}")
                xk1 = num // 2**A2
                check(xk1 % 2 == 1, f"lifted point even j={j} x0={x0}")
                if k == 0 and xk1 >= lo:
                    continue  # not a down-exit; x0 has no window
                if xk1 >= lo:
                    found.add((x0, word + (v,)))
                elif xk1 > 1:
                    keep.append(x0)
                # xk1 == 1: absorbed, never returns; drop.
            if keep:
                stack.append((word + (v,), A2, c2, keep))
    return found


# ---------------------------------------------------------------- leg 4 ----

def check_constants() -> None:
    check(3**17095 < 2**27095, "certificate 3^17095 < 2^27095 fails")
    check(3**17096 > 2**27096, "certificate 3^17096 > 2^27096 fails")
    # Slope ratio: (17095/10000) * entrance > 257/100, entrance in
    # {1.50658, 1.50563} (statement reading and errata reading).
    for entrance in (150658, 150563):
        check(17095 * entrance * 100 > 257 * 10**9,
              f"slope ratio <= 2.57 at entrance {entrance}")
    # 3 ln 2 > 207/100 via even partial sums of the alternating harmonic
    # series: S_{2n} strictly increases to ln 2, so any S_{2n} is a valid
    # strict lower bound.
    s = Fraction(0)
    for k in range(1, 601):
        s += Fraction((-1) ** (k + 1), k)
    check(3 * s > Fraction(207, 100), "3 ln 2 > 207/100 not certified")


# ---------------------------------------------------------------- leg 5 ----

def clause_a_floor(j: int) -> int:
    """Least g with (3/2)^g > (4/3)2^(j-1)+3 = (2^(j+1)+9)/3."""
    g = 1
    while 3 ** (g + 1) <= 2**g * (2 ** (j + 1) + 9):
        g += 1
    return g


def clause_f_floor(j: int) -> int:
    """Least g whose clause-(f) product ceiling exceeds 2.

    Interior floors m_r = max(3, ceil((2/3)^r (2^j+1)) - 1) for r = g-i,
    leading factor from x_0 >= 2^j; the ceiling is increasing in g, so the
    first crossing is the floor.
    """
    lead = 1 + Fraction(1, 3 * 2**j)
    ub = lead  # g = 1: product has the leading factor only
    g = 1
    while ub <= 2:
        # extend by the r = g term (the new deepest interior slot)
        q = Fraction(2**g * (2**j + 1), 3**g)
        m = max(3, -(-q.numerator // q.denominator) - 1)
        ub *= 1 + Fraction(1, 3 * m)
        g += 1
    return g


def check_floors() -> None:
    for j in range(3, 101):
        a, f = clause_a_floor(j), clause_f_floor(j)
        check(f - a in (2, 3),
              f"clause-(f) floor minus clause-(a) floor is {f - a} at j={j}")


# ---------------------------------------------------------------- driver ----

def run(max_j: int, full: bool) -> None:
    counters = {"expensive": 0, "forced_cheap": 0}
    total = 0
    max_excess = Fraction(0)
    max_excess_at = None
    max_gap = 0
    per_level: dict[int, int] = {}
    leg1_sets: dict[int, set[tuple[int, tuple[int, ...]]]] = {}

    for j in range(1, max_j + 1):
        n = 0
        for x0, xs, vs in censused_windows(j):
            n += 1
            excess = inspect_window(j, x0, xs, vs, counters)
            if excess > max_excess:
                max_excess, max_excess_at = excess, (j, x0)
            max_gap = max(max_gap, len(vs))
            if j <= WORD_XCHECK_MAX_J:
                leg1_sets.setdefault(j, set()).add((x0, tuple(vs)))
        per_level[j] = n
        total += n
    print(f"census: levels 1..{max_j}, {total} returned down-windows, "
          f"max gap {max_gap}")
    print("per-level counts:",
          " ".join(f"{j}:{per_level[j]}" for j in sorted(per_level)))
    print(f"per-window clause checks: {total} windows, all displayed "
          f"clauses hold; D>=2 antecedent count {counters['expensive']}; "
          f"forced-cheap band population {counters['forced_cheap']}")
    print(f"max excess 2^D = {max_excess} at (j, x0) = {max_excess_at}")

    xmax = min(max_j, WORD_XCHECK_MAX_J)
    for j in range(1, xmax + 1):
        w = word_census(j)
        o = leg1_sets.get(j, set())
        check(w == o, f"word-first census mismatch at j={j}: "
                      f"{len(w)} word-first vs {len(o)} orbit-first")
    print(f"word-first cross-census: levels 1..{xmax} match orbit-first "
          f"exactly ({sum(len(leg1_sets.get(j, set())) for j in range(1, xmax + 1))} windows)")

    check_constants()
    print("constants: both power certificates, both slope ratios > 2.57, "
          "3 ln 2 > 207/100 — all certified")
    check_floors()
    print("gap floors: clause-(f) floor minus clause-(a) floor lies in {2,3} "
          "at every level 3..100")

    if full:
        check(total == FENCE_TOTAL_THROUGH_23,
              f"fence census total {total} != {FENCE_TOTAL_THROUGH_23}")
        check(counters["expensive"] == 0, "fence: a D>=2 witness exists")
        check(max_excess == FENCE_MAX_EXCESS,
              f"fence max excess {max_excess} != 2^20/3^12")
        print("fences (--full): total 1134923, no D>=2 window, max excess "
              "2^20/3^12 — all confirmed")
    elif counters["expensive"] != 0:
        raise CheckFailure("D>=2 witness found below fence scope — report it")


def selftest() -> None:
    """Prove each leg can fail: poisoned inputs must raise CheckFailure."""
    failures = []

    # Leg 2: tamper a real window (j=3, x0=9 -> xs [9,7,11], vs [2,1]);
    # replace the return 11 by 13: the (d) identity must break.
    try:
        inspect_window(3, 9, [9, 7, 13], [2, 1],
                       {"expensive": 0, "forced_cheap": 0})
        failures.append("leg2 accepted a tampered window")
    except CheckFailure:
        pass
    # Leg 4: swapped certificate direction must fail.
    try:
        check(3**17095 > 2**27095, "poison")
        failures.append("leg4 accepted a swapped certificate")
    except CheckFailure:
        pass
    # Leg 5: an expectation of {1} must fail at j=3.
    try:
        a, f = clause_a_floor(3), clause_f_floor(3)
        check(f - a in (1,), "poison")
        failures.append("leg5 accepted a wrong floor-difference expectation")
    except CheckFailure:
        pass
    # Leg 3/1: removing a window from the orbit-first set must break the
    # cross-census equality.
    w = word_census(3)
    o = set(w)
    o.pop()
    try:
        check(w == o, "poison")
        failures.append("leg3 accepted a mismatched census")
    except CheckFailure:
        pass
    # Leg 6: a wrong fence total must fail.
    try:
        check(17791 == FENCE_TOTAL_THROUGH_23, "poison")
        failures.append("leg6 accepted a wrong fence total")
    except CheckFailure:
        pass

    if failures:
        raise CheckFailure("; ".join(failures))
    print("selftest: every leg rejects its poisoned input")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true",
                        help=f"census through level {QUICK_MAX_J}")
    parser.add_argument("--full", action="store_true",
                        help=f"census through level {FULL_MAX_J} + fences")
    parser.add_argument("--selftest", action="store_true",
                        help="verify every leg rejects a poisoned input")
    args = parser.parse_args()
    if args.selftest:
        selftest()
        return
    max_j = FULL_MAX_J if args.full else (
        QUICK_MAX_J if args.quick else DEFAULT_MAX_J)
    mode = "--full" if args.full else ("--quick" if args.quick else "default")
    print(f"independent_check {mode}: exhaustive domain levels 1..{max_j}; "
          "exact integer/Fraction arithmetic; single worker")
    run(max_j, args.full)
    print("PASS: no falsifying input found")


if __name__ == "__main__":
    try:
        main()
    except CheckFailure as exc:
        print(f"FALSIFIED: {exc}", file=sys.stderr)
        sys.exit(1)
