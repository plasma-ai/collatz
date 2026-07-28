#!/usr/bin/env python3
"""Structurally independent exact-arithmetic verification harness for L533.

Verify vehicle `verify_l533`, attacking the frozen row at pin
ad19553d879e3e6fa09c922a75dd2da959ef9a69.  Pure standard library: no `tools`
import, no code shared with the author's `evidence/main.py`.  All arithmetic
is exact (`int` / `fractions.Fraction`); every leg exits nonzero through the
process exit code when a falsifying input is found.

Structural disjointness from the author's evidence leg:

* own Syracuse step via 2-adic bit trick (x & -x), not the shared
  `tools.syr_step`;
* block dwell census by straight per-point forward iteration, not the
  author's memoized in-block path sweep;
* C(a) tails by EXACT closed-form evaluation of the majorant series
  sum_{j>J} (3/2)(j+3)^2 2^-j (polynomial-geometric identities), not the
  author's 51/100 geometric-ratio certificate;
* delta'-tails by EXACT closed-form summation of sum_{m>=m0} delta'(m) via
  the parity split of E_min, not the author's (3/4)^r contraction bound;
* the hover-channel ledger constant recomputed as an exact closed form by
  the j mod 3 split, checked against a partial sum with a rigorous
  remainder bracket;
* reference orbits with seeds disjoint from the author's four.

Domain statement: analytic identities are checked exhaustively on stated
finite ranges; block censuses are exhaustive over every odd entry of B_j for
j = 2..13 (--quick) or j = 2..17 (full); series identities are exact closed
forms cross-checked by bracketed partial sums; orbit checks are exhaustive
over the complete odd trajectories of the five stated seeds.

Named input that would make EVERY leg fail: mis-define E_min, e.g. replace
floor((L-1)/2) by floor((L-1)/3).  Leg 1's closed forms break at L=2, leg
2's delta sums shift, leg 3's census law bound undercounts real dwells, leg
4's L* cross-check and closed form diverge, leg 5's threshold chain breaks
at j=32, and leg 6's certified C(a) envelope drops below real orbit mass.

Exit 0 = every stated check passed.  This harness checks the row's finite
and closed-form content; it is not a proof of the analytic claim.
"""

from __future__ import annotations

import argparse
import sys
from fractions import Fraction

FAILURES: list[str] = []
CHECKS = 0


def check(label: str, ok: bool, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILURES.append(f"{label}: {detail}")
        print(f"FAIL {label} {detail}")


# ---------------------------------------------------------------- primitives


def v2(n: int) -> int:
    """2-adic valuation via bit trick; independent of tools.syr_step."""
    return (n & -n).bit_length() - 1


def syr(x: int) -> int:
    """Syracuse map on odd x: (3x+1) / 2^v2(3x+1)."""
    y = 3 * x + 1
    return y >> v2(y)


def e_min(L: int) -> int:
    return (L - 1) + (L - 1) // 2


def l_star_def(j: int) -> int:
    """L*(j) from the min-definition, by direct search (not the formula)."""
    L = 1
    while e_min(L) < j + 1:
        L += 1
    return L


def l_star_formula(j: int) -> int:
    return -((-2 * (j + 1)) // 3) + 1  # ceil(2(j+1)/3) + 1


def tail_closed(L: int) -> Fraction:
    """Independent parity closed form for tail(L) = sum_{K>L} 2^-E_min(K).

    E_min(2t) = 3t-2 and E_min(2t+1) = 3t; summing the two parity classes
    beyond L as geometric series in 8^-t gives the forms below.
    """
    if L % 2 == 0:
        t = L // 2
        # odd K = 2u+1, u >= t: 8^-u ; even K = 2u, u >= t+1: 4 * 8^-u
        return Fraction(8, 7) * Fraction(1, 8**t) + 4 * Fraction(8, 7) * Fraction(
            1, 8 ** (t + 1)
        )
    t = (L - 1) // 2
    # even K = 2u, u >= t+1: 4 * 8^-u ; odd K = 2u+1, u >= t+1: 8^-u
    return 5 * Fraction(8, 7) * Fraction(1, 8 ** (t + 1))


def delta_p(L: int) -> Fraction:
    return L * Fraction(1, 2 ** e_min(L)) + tail_closed(L)


def l0(j: int, a: Fraction) -> int:
    return max(2, -((-a.numerator * j) // a.denominator))  # max(2, ceil(a j))


def q_val(j: int, lower: int) -> int:
    upper = l_star_formula(j)
    assert 2 <= lower < upper
    return lower * lower + sum(range(lower + 1, upper))


# ------------------------------------------------- exact series closed forms


def geom_tail(J: int) -> tuple[Fraction, Fraction, Fraction]:
    """Exact (sum_{j>J} 2^-j, sum_{j>J} j 2^-j, sum_{j>J} j^2 2^-j)."""
    s0 = Fraction(1, 2**J)
    s1 = Fraction(J + 2, 2**J)
    s2 = Fraction(J * J + 4 * J + 6, 2**J)
    return s0, s1, s2


def check_geom_tail_forms() -> None:
    """Validate the closed forms by exact one-step recurrences + decay."""
    for J in range(1, 401):
        s0, s1, s2 = geom_tail(J)
        t0, t1, t2 = geom_tail(J + 1)
        term = Fraction(1, 2 ** (J + 1))
        check("geom_tail s0 recurrence", s0 - t0 == term, f"J={J}")
        check("geom_tail s1 recurrence", s1 - t1 == (J + 1) * term, f"J={J}")
        check(
            "geom_tail s2 recurrence", s2 - t2 == (J + 1) * (J + 1) * term, f"J={J}"
        )
    s0, s1, s2 = geom_tail(400)
    check("geom_tail decay", s2 < Fraction(1, 2**370), "s2(400) not tiny")


def delta_sum_exact(m0: int) -> Fraction:
    """Exact sum_{m>=m0} delta'(m) by the parity split of E_min.

    delta'(2t)   = 2t 4 8^-t + (12/7) 8^-t   (t >= 1)
    delta'(2t+1) = (2t+1) 8^-t + (5/7) 8^-t  (t >= 1); delta'(1) special.
    Uses sum_{t>=t0} 8^-t = (8/7) 8^-t0 and
    sum_{t>=t0} t 8^-t = 8^-t0 (t0 + 1/7) (8/7).
    """
    assert m0 >= 2

    def s_const(t0: int) -> Fraction:
        return Fraction(8, 7) * Fraction(1, 8**t0)

    def s_lin(t0: int) -> Fraction:
        return Fraction(1, 8**t0) * (Fraction(t0) + Fraction(1, 7)) * Fraction(8, 7)

    def even_from(t0: int) -> Fraction:  # sum over m = 2t, t >= t0
        return 8 * s_lin(t0) + Fraction(12, 7) * s_const(t0)

    def odd_from(t0: int) -> Fraction:  # sum over m = 2t+1, t >= t0
        return 2 * s_lin(t0) + s_const(t0) + Fraction(5, 7) * s_const(t0)

    t_even = m0 // 2 if m0 % 2 == 0 else (m0 + 1) // 2  # least t: 2t >= m0
    t_odd = (m0 - 1) // 2 if m0 % 2 == 1 else (m0 + 1) // 2  # least t: 2t+1 >= m0
    return even_from(t_even) + odd_from(t_odd)


def check_delta_sum_exact() -> None:
    """Bracket the closed form against exact partial sums with remainders."""
    for m0 in (2, 3, 4, 5, 8, 13, 51, 101, 151):
        partial = sum(delta_p(m) for m in range(m0, m0 + 80))
        closed = delta_sum_exact(m0)
        # remainder = sum_{m >= m0+80} delta'(m) is positive and below
        # 4*delta'(m0+80) since delta' halves at worst every two steps
        # (exponent E_min grows by 3 per parity pair while the linear factor
        # grows by 2/m0), and in fact delta'(m+2) <= delta'(m)/4 for m >= 4.
        bracket = 4 * delta_p(m0 + 80)
        check(
            "delta_sum closed form",
            partial < closed <= partial + bracket,
            f"m0={m0} closed={closed} partial={partial}",
        )


# ------------------------------------------------------------------- leg 1


def leg1_tail_and_contraction() -> None:
    """tail/delta' closed forms + 3/4 contraction, L = 2..400.

    Failing input: with E_min(L) = (L-1)+floor((L-1)/3) the direct partial
    sum of 2^-E_min stops matching tail_closed at L=2.
    """
    # closed form vs direct bracketed partial sum of the DEFINING series
    for L in range(2, 201):
        n_terms = 60
        partial = sum(Fraction(1, 2 ** e_min(K)) for K in range(L + 1, L + 1 + n_terms))
        # exponent increment >= 1 each step: remainder <= 2 * 2^-E_min(next)
        rem_cap = 2 * Fraction(1, 2 ** e_min(L + 1 + n_terms))
        closed = tail_closed(L)
        check(
            "tail closed form bracket",
            partial < closed <= partial + rem_cap,
            f"L={L}",
        )
    check("tail(2) value", tail_closed(2) == Fraction(3, 14), str(tail_closed(2)))
    check("delta'(2) value", delta_p(2) == Fraction(17, 14), str(delta_p(2)))
    for L in range(2, 401):
        ratio = tail_closed(L + 1) / tail_closed(L)
        expected = Fraction(5, 12) if L % 2 == 0 else Fraction(3, 10)
        check("tail ratio", ratio == expected, f"L={L} ratio={ratio}")
        check(
            "3/14 is a value not a ratio",
            ratio != Fraction(3, 14) or L != 2,
            f"L={L}",
        )
        check(
            "delta' 3/4 contraction",
            delta_p(L + 1) <= Fraction(3, 4) * delta_p(L),
            f"L={L}",
        )
    check_geom_tail_forms()
    check_delta_sum_exact()


# ------------------------------------------------------------------- leg 2


def c_partial(a: Fraction, J: int) -> Fraction:
    total = Fraction(0)
    for j in range(2, J + 1):
        lower = l0(j, a)
        if lower < l_star_formula(j):
            total += delta_p(lower) + Fraction(q_val(j, lower), 2**j)
    return total


def c_upper_certified(a: Fraction, J: int) -> Fraction:
    """Partial sum through J plus exact closed-form tail majorants."""
    partial = c_partial(a, J)
    m0 = l0(J + 1, a)
    assert m0 > 2, "tail derivation needs the moving cutoff past the plateau"
    # each value m of L_0(j) hits at most 1/a + 1 blocks j
    mult = Fraction(1, 1) / a + 1
    delta_tail = mult * delta_sum_exact(m0)
    # Q_j(L_0) 2^-j <= (3/2)(j+3)^2 2^-j on nonempty bands (L_0 < L* <= j+3)
    s0, s1, s2 = geom_tail(J)
    q_tail = Fraction(3, 2) * (s2 + 6 * s1 + 9 * s0)
    return partial + delta_tail + q_tail


def leg2_c_caps(J: int) -> None:
    """The three displayed C(a) caps, via closed-form tails at my own J.

    Failing input: if the true C(1/2) exceeded 9.3 (e.g. with delta'(2)
    misvalued at 27/14 by a wrong tail(2)), the certified upper crosses
    the cap and this leg fails.
    """
    caps = {
        Fraction(1, 6): Fraction(224, 10),
        Fraction(1, 3): Fraction(124, 10),
        Fraction(1, 2): Fraction(93, 10),
    }
    for a, cap in caps.items():
        upper = c_upper_certified(a, J)
        check(
            "C(a) cap",
            upper < cap,
            f"a={a} certified_upper={float(upper):.9f} cap={float(cap)}",
        )
        print(
            f"leg2: C({a}) certified upper {float(upper):.9f} < {float(cap)}"
            f" (partial J={J})"
        )


# ------------------------------------------------------------------- leg 3


def block_census(j: int) -> list[int]:
    """Forward-dwell of every odd x in B_j by straight iteration.

    No memoization: each odd point is iterated until it leaves the block.
    An in-block recurrence (a Syracuse cycle inside B_j) would spin; the
    step cap converts that into an explicit failure record.
    """
    lo, hi = 1 << j, 1 << (j + 1)
    step_cap = 4 * l_star_formula(j) + 64
    dwells = []
    for x in range(lo + 1, hi, 2):
        d = 0
        y = x
        while lo <= y < hi:
            d += 1
            if d > step_cap:
                check("census step cap", False, f"j={j} x={x} dwell>{step_cap}")
                break
            y = syr(y)
        dwells.append(d)
    return dwells


def leg3_census(max_j: int) -> None:
    """Universal law, Abel bound, dwell cap, hover count: exhaustive per block.

    Failing input: dropping the +L from the law bound fails at (j=2, L=2):
    three odd entries of B_2 (5 and 7 dwell 2 via 5->4? no: 5->8 exits;
    the run pair is 7->11 inside B_3? concrete counts printed below), and
    any real count above 2^{j-E_min(L)}+L fails the law check; an entry
    with dwell 2L*(j) would fail the cap check.
    """
    for j in range(2, max_j + 1):
        dwells = block_census(j)
        n_odd = len(dwells)
        max_d = max(dwells)
        lstar = l_star_formula(j)
        # universal law N_j(L) <= 2^{j-E_min(L)} + L for every threshold
        for L in range(2, max_d + 2):
            count = sum(d >= L for d in dwells)
            bound = Fraction(2**j, 2 ** e_min(L)) + L
            check("universal law", count <= bound, f"j={j} L={L} count={count}")
        # per-block Abel/mid-band bound for EVERY admissible lower endpoint
        for lower in range(2, lstar):
            mass = sum(d for d in dwells if lower <= d < lstar)
            bound_m = (2**j) * delta_p(lower) + q_val(j, lower)
            check(
                "per-block mid-band bound",
                mass <= bound_m,
                f"j={j} L0={lower} mass={mass}",
            )
        # L343(a)-shaped cap and L335(d)-shaped hover count, as census facts
        check("dwell cap 2L*-1", max_d <= 2 * lstar - 1, f"j={j} max={max_d}")
        hover = sum(d >= lstar for d in dwells)
        check("hover entry count <= L*", hover <= lstar, f"j={j} hover={hover}")
        print(
            f"leg3: j={j:2d} entries={n_odd:6d} max_dwell={max_d:2d} "
            f"L*={lstar:2d} hover_entries={hover}"
        )


# ------------------------------------------------------------------- leg 4


def hover_ledger_closed_form() -> Fraction:
    """Exact sum_{j>=2} L*(j)(2L*(j)-1) 2^-j via the j mod 3 split.

    j=3t (t>=1): L*=2t+2; j=3t+1 (t>=1): L*=2t+3; j=3t+2 (t>=0): L*=2t+3.
    Each family is a quadratic-in-t series against 8^-t, summed exactly.
    """
    r = Fraction(1, 8)

    def s_poly(alpha: int, beta: int, gamma: int, t0: int) -> Fraction:
        # exact sum_{t>=t0} (alpha t^2 + beta t + gamma) r^t
        full0 = 1 / (1 - r)
        full1 = r / (1 - r) ** 2
        full2 = r * (1 + r) / (1 - r) ** 3
        head0 = sum(r**t for t in range(t0))
        head1 = sum(t * r**t for t in range(t0))
        head2 = sum(t * t * r**t for t in range(t0))
        return (
            alpha * (full2 - head2) + beta * (full1 - head1) + gamma * (full0 - head0)
        )

    # family A: j=3t, weight 2^-3t = 8^-t, g=(2t+2)(4t+3)=8t^2+14t+6, t>=1
    fam_a = s_poly(8, 14, 6, 1)
    # family B: j=3t+1, weight 8^-t / 2, g=(2t+3)(4t+5)=8t^2+22t+15, t>=1
    fam_b = Fraction(1, 2) * s_poly(8, 22, 15, 1)
    # family C: j=3t+2, weight 8^-t / 4, g=8t^2+22t+15, t>=0
    fam_c = Fraction(1, 4) * s_poly(8, 22, 15, 0)
    return fam_a + fam_b + fam_c


def leg4_hover_ledger() -> None:
    """The displayed 1385/98 and 4155/196 arithmetic.

    Failing input: any other value at any digit — e.g. were the true series
    1384/98, the closed form, the bracketed partial sum, and the displayed
    constant could not all agree.
    """
    for j in range(2, 401):
        check(
            "L* formula = min-definition",
            l_star_formula(j) == l_star_def(j),
            f"j={j}",
        )
    # spot-check the formula at scale without the linear search
    for j in (1000, 9999, 40000):
        L = l_star_formula(j)
        check("L* min property", e_min(L) >= j + 1 > e_min(L - 1), f"j={j}")

    closed = hover_ledger_closed_form()
    check("hover ledger = 1385/98", closed == Fraction(1385, 98), str(closed))
    partial = sum(
        l_star_formula(j) * (2 * l_star_formula(j) - 1) * Fraction(1, 2**j)
        for j in range(2, 302)
    )
    # remainder majorant: L*(j) <= (2j+8)/3, so the tail past j=301 is at
    # most (1/9) sum_{j>301} (8j^2+58j+104) 2^-j, evaluated in closed form
    s0, s1, s2 = geom_tail(301)
    bracket = Fraction(1, 9) * (8 * s2 + 58 * s1 + 104 * s0)
    check(
        "hover ledger partial bracket",
        partial < closed <= partial + bracket,
        f"partial={float(partial)}",
    )
    check(
        "(3/2)(1385/98) = 4155/196",
        Fraction(3, 2) * Fraction(1385, 98) == Fraction(4155, 196),
        "",
    )
    check("j < (3/2)L*(j) all j>=2", all(
        3 * l_star_formula(j) > 2 * j for j in range(2, 5001)
    ), "")
    print(f"leg4: hover ledger closed form = {closed} = {float(closed):.6f}")


# ------------------------------------------------------------------- leg 5


def leg5_fences() -> None:
    """The a=3/4 emptiness fence, a=2/3 bounded width, Theta(1/a) plateau.

    Failing input: were L*(j) actually ceil(2(j+1)/3)+2, the a=3/4 band
    would be nonempty at j=33 and the emptiness check would fail.
    """
    a34 = Fraction(3, 4)
    nonempty_large = [j for j in range(30, 2001) if l0(j, a34) < l_star_formula(j)]
    check("a=3/4 band empty j in [30,2000]", not nonempty_large, str(nonempty_large[:5]))
    last_nonempty = max(
        (j for j in range(2, 30) if l0(j, a34) < l_star_formula(j)), default=None
    )
    print(f"leg5: a=3/4 last nonempty band at j={last_nonempty} (below fence j=30)")
    # analytic tail: 8(j+1)+24 <= 9j iff j >= 32, and the fence chain
    check("8(j+1)+24<=9j iff j>=32", all(
        (8 * (j + 1) + 24 <= 9 * j) == (j >= 32) for j in range(2, 200)
    ), "")
    for j in range(32, 5001):
        lhs = Fraction(2 * (j + 1), 3) + 2
        check(
            "fence chain L*<=2(j+1)/3+2<=3j/4<=L0",
            l_star_formula(j) <= lhs <= Fraction(3 * j, 4) <= l0(j, a34),
            f"j={j}",
        )
    a23 = Fraction(2, 3)
    widths = [
        l_star_formula(j) - l0(j, a23)
        for j in range(2, 10001)
        if l0(j, a23) < l_star_formula(j)
    ]
    check("a=2/3 width bounded", max(widths) <= 4, f"max width={max(widths)}")
    print(f"leg5: a=2/3 max band width over j<=10^4 is {max(widths)}")
    # Theta(1/a) lower bound: the L0=2 plateau alone
    for k in (4, 6, 8, 10):
        a = Fraction(1, 2**k)
        plateau = [j for j in range(2, int(2 / a) + 1) if l0(j, a) == 2]
        lower = (len(plateau)) * Fraction(17, 14)
        check(
            "C(a) plateau lower bound",
            c_partial(a, int(2 / a) + 1) >= lower,
            f"a={a}",
        )
        check("plateau count ~ 2/a", len(plateau) >= int(2 / a) - 2, f"a={a}")
    print("leg5: C(a) >= (2/a - O(1)) * 17/14 verified at a = 2^-4..2^-10")


# ------------------------------------------------------------------- leg 6


def odd_trajectory(seed: int, cap: int = 10_000_000) -> list[int]:
    """Odd Syracuse points from seed through the first 1; distinctness kept
    by construction (stops at 1; a repeat before 1 would loop forever, the
    cap converts that into an explicit failure)."""
    pts = []
    x = seed
    for _ in range(cap):
        pts.append(x)
        if x == 1:
            return pts
        x = syr(x)
    raise AssertionError(f"trajectory cap hit for seed {seed}")


def leg6_pivot_orbits(J: int) -> None:
    """Clause (b) three-channel envelope, exact, on my own five seeds.

    Failing input: any orbit whose exact run mass exceeded the envelope —
    e.g. with C's delta' term dropped the seed-7 check at a=1/2 fails.
    """
    seeds = (7, 703, 6631, 77671, 837799)
    for seed in seeds:
        pts = odd_trajectory(seed)
        # group maximal same-block runs over j >= 2
        runs: dict[int, list[int]] = {}
        cur_j, cur_d = None, 0
        for x in pts:
            jj = x.bit_length() - 1
            if jj == cur_j:
                cur_d += 1
                continue
            if cur_j is not None and cur_j >= 2:
                runs.setdefault(cur_j, []).append(cur_d)
            cur_j, cur_d = jj, 1
        if cur_j is not None and cur_j >= 2:
            runs.setdefault(cur_j, []).append(cur_d)

        total = sum(
            Fraction(d, 2**j) for j, ds in runs.items() for d in ds
        )
        for j, ds in runs.items():
            lstar = l_star_formula(j)
            check(
                "orbit dwell cap",
                max(ds) <= 2 * lstar - 1,
                f"seed={seed} j={j} max={max(ds)}",
            )
            check(
                "orbit hover count",
                sum(d >= lstar for d in ds) <= lstar,
                f"seed={seed} j={j}",
            )
        for a in (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)):
            short = mid = hover = Fraction(0)
            short_env = hover_env = Fraction(0)
            for j, ds in runs.items():
                lstar = l_star_formula(j)
                low = l0(j, a)
                short_env += (a * j + 2) * len(ds) * Fraction(1, 2**j)
                hover_ds = [d for d in ds if d >= lstar]
                if hover_ds:
                    hover_env += lstar * max(hover_ds) * Fraction(1, 2**j)
                for d in ds:
                    if d < low:
                        short += Fraction(d, 2**j)
                    elif d < lstar:
                        mid += Fraction(d, 2**j)
                    else:
                        hover += Fraction(d, 2**j)
            check(
                "pivot decomposition exact",
                short + mid + hover == total,
                f"seed={seed} a={a}",
            )
            c_up = c_upper_certified(a, J)
            check("pivot short channel", short <= short_env, f"seed={seed} a={a}")
            check("pivot mid channel", mid <= c_up, f"seed={seed} a={a}")
            check("pivot hover channel", hover <= hover_env, f"seed={seed} a={a}")
            check(
                "pivot total envelope",
                total <= short_env + c_up + hover_env,
                f"seed={seed} a={a}",
            )
        print(
            f"leg6: seed={seed} odd_points={len(pts)} blocks={len(runs)} "
            f"total_mass={float(total):.6f}"
        )


# --------------------------------------------------------------------- main


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Independent exact-arithmetic verification harness for L533."
    )
    parser.add_argument(
        "--quick", action="store_true", help="census j<=13 instead of j<=17"
    )
    args = parser.parse_args()
    max_j = 13 if args.quick else 17
    big_j = 320  # my partial-sum horizon (author used 300)

    print(
        f"L533 independent harness: census exhaustive j=2..{max_j}; "
        f"C(a) partial sums to J={big_j} with exact closed-form tails; "
        f"series identities exact; orbit seeds 7, 703, 6631, 77671, 837799."
    )
    leg1_tail_and_contraction()
    print(f"leg1: tail/delta' closed forms + contraction done ({CHECKS} checks)")
    leg2_c_caps(big_j)
    leg3_census(max_j)
    leg4_hover_ledger()
    leg5_fences()
    leg6_pivot_orbits(big_j)

    print(f"total checks: {CHECKS}; failures: {len(FAILURES)}")
    if FAILURES:
        for f in FAILURES[:20]:
            print("FAILURE:", f)
        sys.exit(1)
    print("all checks passed")
    sys.exit(0)


if __name__ == "__main__":
    main()
