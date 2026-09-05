#!/usr/bin/env python3
"""CONVERGE 133.3 new work: what section C's collapse actually consumes.

Section C of the MCLD door page states the zero-one collapse as

    if L'_r(x) >= 46^r and r >= r_2 then N_{L'_r}(t) in {0,1},

and the bar's clause 1 discharges itself at r >= r_2 by citing it.  But
section R's scope line records that the pointwise scale `L'_r >= 46^r` "is not
proved; the start-side moment is a statement in the mean", and section C's own
proof (page lines 287-292) needs only the weaker EXACT PER-PREFIX criterion

    L'_r(x) * 2^{D_r(x)} * 3^{S_r(x)} >= 2^{2A-K},   D_r = sum d_nu, S_r = sum s_nu.

This script measures, exactly, on the two toy cells:

  P_r  = #{x : L'_r(x) < 46^r}/|X_r|          -- failures of the STATED hypothesis
  C_r  = #{x : exact criterion fails}/|X_r|   -- failures of the PROOF's hypothesis
  M_r  = 46^r E[1/L'_r]                        -- the Markov bound clause 2 supplies

Same rule and windows as `converge_independent_moment.py`, which reproduces
the attack's census exactly.  Exact arithmetic only.
"""

from __future__ import annotations

import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from math import lcm

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

WINDOW = 8192
CELLS = ((41, 65), (306, 485))
# the corner cell, for the r_2 cross-check (page: K = 2*floor(K/2))
CORNER_K = 205632218873398596256
CORNER_A = 325919355854421968365
FAILS: list[str] = []


def sig(q, p: int = 12) -> str:
    with localcontext() as ctx:
        ctx.prec = p
        return str(Decimal(q.numerator) / Decimal(q.denominator))


def check(name: str, ok: bool, detail: str = "") -> None:
    print(f"CHECK {name}: {'PASS' if ok else 'FAIL'} {detail}")
    if not ok:
        FAILS.append(name)


def three_free(n: int) -> int:
    while n % 3 == 0:
        n //= 3
    return n


def r2_of(K: int, A: int) -> int:
    return -(-(2 * A - K) // 8)


def census(K: int, A: int) -> dict[int, list[tuple[int, int, int]]]:
    floor = Fraction(3**K - 2**K, 2**A - 3**K)
    start = -(-floor.numerator // floor.denominator)
    if start % 2 == 0:
        start += 1
    out: dict[int, list[tuple[int, int, int]]] = {}
    for x in range(start, start + 2 * WINDOW, 2):
        cur, letters, ones, drops, conds = x, 0, 0, 0, []
        for depth in range(1, K + 1):
            if cur <= 1:
                break
            s = (cur + 1 & -(cur + 1)).bit_length() - 1
            u = (cur + 1) >> s
            y = 3**s * u - 1
            d = (y & -y).bit_length() - 1
            cur = y >> d
            conds.append(three_free(u))
            letters += s + d
            ones += s
            drops += d
            if K - ones < 1 or A - letters < K - ones:
                break
            if cur == 1:
                break
            out.setdefault(depth, []).append((lcm(*conds), drops, ones))
    return out


def main() -> int:
    # --- 0. the r_2 formula, cross-checked against the page's corner value ---
    check("r2_formula_reproduces_page_corner_value",
          r2_of(CORNER_K, CORNER_A) == 55775811604430667560,
          f"computed={r2_of(CORNER_K, CORNER_A)} page=55775811604430667560")
    check("corner_2A_minus_K_matches_page",
          2 * CORNER_A - CORNER_K == 446206492835445340474, "")

    tables = {}
    for K, A in CELLS:
        rows = census(K, A)
        twoAK = 2 * A - K
        r2 = r2_of(K, A)
        print(f"\n== cell (K,A)=({K},{A})  2A-K={twoAK}  r_2=ceil({twoAK}/8)={r2} ==")
        print(f"{'r':>3} {'|X_r|':>7} {'P_r (scale fails)':>19} "
              f"{'C_r (criterion fails)':>22} {'Markov 46^r E[1/L]':>20} "
              f"{'Markov/P_r':>12}")
        tab = {}
        for r in sorted(rows):
            data = rows[r]
            n = len(data)
            thr = 46**r
            nP = sum(1 for L, _, _ in data if L < thr)
            nC = sum(1 for L, D, S in data if L * 2**D * 3**S < 2**twoAK)
            P, C = Fraction(nP, n), Fraction(nC, n)
            mk = (sum((Fraction(1, L) for L, _, _ in data), Fraction(0)) / n) * thr
            tab[r] = (n, nP, nC, P, C, mk)
            loss = "n/a" if P == 0 else sig(mk / P, 6)
            print(f"{r:>3} {n:>7} {sig(P,8):>19} {sig(C,8):>22} "
                  f"{sig(mk,8):>20} {loss:>12}")
        tables[(K, A)] = (tab, r2, twoAK)

    # --- 1. r_2 is sharp in the one toy cell whose horizon reaches it ---
    tab, r2, _ = tables[(41, 65)]
    horizon = max(tab)
    check("cell_41_65_horizon_reaches_r2", horizon > r2,
          f"horizon={horizon} > r_2={r2}")
    above = [r for r in tab if r > r2]
    check("cell_41_65_criterion_universal_above_r2",
          all(tab[r][2] == 0 for r in above),
          f"criterion failures at every r in {min(above)}..{horizon}: "
          f"{[tab[r][2] for r in above]}")
    check("cell_41_65_criterion_nearly_holds_AT_r2",
          0 < tab[r2][2] <= 10,
          f"at r=r_2={r2}: {tab[r2][2]}/{tab[r2][0]} starts fail "
          f"= {sig(tab[r2][4])} -- threshold sharp to one band")

    # --- 2. the stated hypothesis is far stronger than the proof's criterion ---
    for r in (r2, r2 + 1):
        n, nP, nC, P, C, _ = tab[r]
        sep = "infinite" if nC == 0 else f"{nP / nC:.1f}x"
        check(f"cell_41_65_scale_much_stronger_than_criterion_r{r}", nP > nC,
              f"r={r}: pointwise scale fails for {nP}/{n} ({sig(P,4)}), "
              f"exact criterion fails for {nC}/{n} ({sig(C,4)}) -- separation {sep}")

    # --- 3. clause 2's Markov route is lossy and mostly vacuous ---
    for (K, A), (tab_, r2_, _) in tables.items():
        vac = [r for r in sorted(tab_) if tab_[r][5] > 1]
        losses = [tab_[r][5] / tab_[r][3] for r in sorted(tab_) if tab_[r][3] > 0]
        check(f"cell_{A}_{K}_markov_vacuous_from_small_r",
              min(vac) <= 4,
              f"46^r E[1/L'_r] > 1 (no information) from r={min(vac)} onward")
        # the loss is smallest at r=1 and grows without bound with depth
        check(f"cell_{A}_{K}_markov_loss_grows_past_1e6",
              min(losses) > 5 and max(losses) > 10**6,
              f"loss factor 46^r E[1/L'_r] / P_r ranges "
              f"{sig(min(losses),6)}x (at r=1) .. {sig(max(losses),6)}x")

    # --- 4. the page's own heuristic band fraction, re-derived exactly ---
    # criterion first holds at r > (2A-K)/(rho + dbar + lambda log2 3)
    from decimal import getcontext
    getcontext().prec = 40
    import math
    l2_3 = Decimal(math.log2(3))
    lam = Decimal(2)                                   # lambda = ones per crossing
    dbar = lam * (l2_3 - 1)                            # the cell's tie dbar/sbar
    rho = Decimal(math.log2(46))                       # P2's minimum lcm rate
    r_first = Decimal(2 * CORNER_A - CORNER_K) / (rho + dbar + lam * l2_3)
    r_total = Decimal(CORNER_K) / lam
    frac = 1 - r_first / r_total
    check("page_heuristic_56_percent_band_fraction",
          abs(frac - Decimal("0.5600")) < Decimal("0.0001"),
          f"top band fraction at lambda=2, rho=log2(46): {frac:.6f} "
          f"(page states 56.00%)")

    print(f"\nRESULT: {'PASS' if not FAILS else 'FAIL'} ({len(FAILS)} failures)")
    if FAILS:
        print("FAILED: " + ", ".join(FAILS))
    return 1 if FAILS else 0


if __name__ == "__main__":
    raise SystemExit(main())
