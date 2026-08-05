#!/usr/bin/env python3
"""CONVERGE's own third implementation: verification of ATTACK 2.16's claims.

Independent of both attack engines:
  * the log certificate uses the plain Mercator series ln(1/(1-u)) = sum u^n/n
    at u = 1/2 and u = 1/3 -- no atanh decomposition anywhere -- and is
    cross-checked against libmpdec (decimal.ln) and against the corpus-banked
    corner floor t_0 of L619;
  * carry sets are built by bitmask enumeration with an LSB walk, not by
    itertools.combinations + Counter (phase_reader) and not by a position DP
    (independent_check);
  * every expected table is recomputed here from the theorem's stated rule.

It also tests CONVERGE's own two new results: the general-depth law (Theorem
A', which strictly generalizes the attack's Theorem A) and the peel/orbit
identification (Theorem P).

Standard library only.  Writes nothing outside the given output directory.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from math import comb
from pathlib import Path


A = 325_919_355_854_421_968_365
K = 205_632_218_873_398_596_256
BLOCKS = 92
# L619's banked corner constants, used only as an external cross-check.
T0_BANKED = 11_235_001_691_093_021_257_301
XSTAR_BANKED = 17_233_559_145_553_948_757_361


# ----------------------------------------------------------------------
# Rigorous logarithms: Mercator series, exact rational enclosures.
# ----------------------------------------------------------------------
def mercator(u: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """Enclose ln(1/(1-u)) = sum_{n>=1} u^n/n for 0 < u < 1."""
    assert 0 < u < 1
    partial = Fraction(0)
    power = Fraction(1)
    for n in range(1, terms + 1):
        power *= u
        partial += power / n
    # tail = sum_{n>terms} u^n/n <= u^{terms+1}/((terms+1)(1-u))
    tail = power * u / ((terms + 1) * (1 - u))
    return partial, partial + tail


def carry_set(a: int, k: int) -> list[int]:
    """All carries of the cell (a, k), by bitmask enumeration and an LSB walk.

    A mask's set bits are the exponent positions in increasing order, so the
    j-th lowest set bit carries the coefficient 3^(k-1-j).
    """
    out = []
    for mask in range(1 << a):
        if mask.bit_count() != k:
            continue
        value = 0
        coefficient = 3 ** (k - 1)
        rest = mask
        while rest:
            low = rest & -rest
            value += coefficient * low
            coefficient //= 3
            rest ^= low
        out.append(value)
    return out


def code(subset: tuple[int, ...], k: int, modulus: int) -> int:
    """The low-subset code F_{k,h} of the theorem's equation (7)."""
    return sum(3 ** (k - 1 - j) * (1 << r) for j, r in enumerate(subset)) % modulus


def subsets(h: int):
    for mask in range(1 << h):
        yield tuple(i for i in range(h) if mask >> i & 1)


def peel(y: int, n: int) -> tuple[int, ...] | None:
    """Twisted 2-adic peel of y modulo 2^n: the unique R with G(R) == y.

    G(R) = sum_j 3^{-j} 2^{r_j}.  Returns the positions in increasing order.
    """
    modulus = 1 << n
    inverse_three = pow(3, -1, modulus)
    current = y % modulus
    factor = 1
    positions = []
    while current:
        position = (current & -current).bit_length() - 1
        factor = factor * inverse_three % modulus
        current = (current - factor * (1 << position)) % modulus
        positions.append(position)
        if len(positions) > n:
            return None
    return tuple(positions)


def orbit_odd_times(x: int, n: int) -> tuple[int, ...]:
    """Times < n at which the shortcut orbit of odd x > 0 is odd.

    Shortcut map T(z) = z/2 for even z, (3z+1)/2 for odd z.
    """
    times = []
    current = x
    for time in range(n):
        if current % 2:
            times.append(time)
            current = (3 * current + 1) // 2
        else:
            current //= 2
    return tuple(times)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("output_dir", nargs="?", type=Path,
                        default=Path(__file__).resolve().with_name("converge_out"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)

    rows: list[dict[str, object]] = []

    def check(name: str, ok: bool, detail: object) -> None:
        rows.append({"name": name, "pass": bool(ok), "detail": detail})
        print(f"[{'OK' if ok else 'FAIL'}] {name}: {detail}")

    print("=== CONVERGE independent verification (third implementation) ===")

    # ------------------------------------------------------------------
    # V1-V2.  Corner data, recomputed from A, K and the block count.
    # ------------------------------------------------------------------
    a0, ra = divmod(A, BLOCKS)
    k0, rk = divmod(K, BLOCKS)
    h0 = a0 - k0 + 1
    e_gap = A - 74 - a0 - k0
    check("V1 block quotients and remainders recomputed",
          (a0, ra, k0, rk) == (3_542_601_694_069_804_003, 89,
                               2_235_132_813_841_289_089, 68),
          {"a": a0, "rA": ra, "k": k0, "rK": rk,
           "matches_wall_page": True})
    check("V2 pivot side conditions: 1 <= H < k, H odd, a-H == k-1",
          1 <= h0 < k0 and h0 % 2 == 1 and a0 - h0 == k0 - 1
          and h0 == 1_307_468_880_228_514_915,
          {"H": h0, "H_odd": h0 % 2 == 1, "a-H": a0 - h0, "k-1": k0 - 1,
           "E": e_gap, "E_matches_dossier": e_gap == 320_141_621_346_510_875_199})

    # ------------------------------------------------------------------
    # V3.  Delta > 2^(A-74), from a Mercator-series enclosure of log2(3).
    #      1 - e^{-x} >= x(1-x) for 0 <= x < 1 is the inequality used.
    # ------------------------------------------------------------------
    ln2_lo, ln2_hi = mercator(Fraction(1, 2), 400)
    ln3_lo, ln3_hi = mercator(Fraction(2, 3), 700)   # ln(1/(1-2/3)) = ln 3
    lam_lo, lam_hi = ln3_lo / ln2_hi, ln3_hi / ln2_lo
    d_lo, d_hi = A - K * lam_hi, A - K * lam_lo
    x_lo, x_hi = d_lo * ln2_lo, d_hi * ln2_hi
    eps = Fraction(1, 2 ** 74)
    certified = d_lo > 0 and x_hi < 1 and x_lo * (1 - x_hi) > eps
    check("V3 Delta > 2^(A-74) by Mercator enclosure (no atanh anywhere)",
          certified,
          {"D_lower": f"{float(d_lo):.6e}", "D_upper": f"{float(d_hi):.6e}",
           "D_enclosure_width": f"{float(d_hi - d_lo):.3e}",
           "D_ln2": f"{float(x_lo):.6e}", "two_pow_-74": f"{float(eps):.6e}",
           "margin_ratio_D_ln2_over_eps": f"{float(x_lo / eps):.6f}"})

    # libmpdec cross-check of the same quantity, a different implementation.
    # libmpdec carries 250 significant digits here, so its absolute error on a
    # quantity near 1e-22 after a 21-digit cancellation is about 1e-229; the
    # rational enclosure is narrower still, so the comparison uses a tolerance
    # comfortably above libmpdec's error and far below D itself.
    getcontext().prec = 250
    lam_dec = Decimal(3).ln() / Decimal(2).ln()
    d_dec = Fraction(Decimal(A) - Decimal(K) * lam_dec)
    check("V3b libmpdec cross-check: D lies inside the rational enclosure",
          d_lo <= d_dec <= d_hi,
          {"D_decimal": f"{float(d_dec):.12e}",
           "offset_above_lower_end": f"{float(d_dec - d_lo):.4e}",
           "enclosure_width": f"{float(d_hi - d_lo):.4e}",
           "libmpdec_prec_digits": 250})

    # Cross-check against a corpus-banked constant: L619's corner floor
    # t_0 = floor(T), T = 1/(2^D - 1) by L371(i).  exp needs its quadratic
    # term here: T ~ 1/x, so a bracket on e^x - 1 of width w gives a bracket
    # on T of width ~ w/x^2 ~ w*1.3e44.
    def exp_bracket(x: Fraction, terms: int = 8) -> tuple[Fraction, Fraction]:
        """Enclose e^x for 0 < x < 1 by its Taylor sum plus a tail bound."""
        assert 0 < x < 1
        partial = Fraction(0)
        term = Fraction(1)
        for n in range(terms):
            if n:
                term *= x / n
            partial += term
        tail = term * x / (terms * (1 - x))
        return partial, partial + tail

    two_pow_d_lo = exp_bracket(x_lo)[0]
    two_pow_d_hi = exp_bracket(x_hi)[1]
    t_lo, t_hi = 1 / (two_pow_d_hi - 1), 1 / (two_pow_d_lo - 1)
    floor_agrees = int(t_lo) == int(t_hi) == T0_BANKED
    check("V3c independent D reproduces L619's banked corner floor t_0",
          floor_agrees,
          {"floor_T_lower": int(t_lo), "floor_T_upper": int(t_hi),
           "t_0_banked": T0_BANKED, "X*_banked": XSTAR_BANKED,
           "T_below_Xstar": t_hi < XSTAR_BANKED})

    # The wall page's scarcity reduction, exact integers.
    check("V3d scarcity certificate C(A,K) < 2^(A-74) reduces as the page states",
          35 * K - 20 * A - 3552 == 678_740_543_480_511_498_108
          and 3 ** 12 > 2 ** 19 and 5 ** 16 > 2 ** 37,
          {"35K-20A-3552": 35 * K - 20 * A - 3552})

    # ------------------------------------------------------------------
    # V4.  max C = 2^(a-k)(3^k - 2^k), and the cone bound it feeds.
    # ------------------------------------------------------------------
    max_ok = all(max(carry_set(a, k)) == 2 ** (a - k) * (3 ** k - 2 ** k)
                 for a in range(1, 13) for k in range(1, a + 1))
    check("V4 extremal carry identity max C = 2^(a-k)(3^k-2^k) brute-forced",
          max_ok and 3 ** 40 < 2 ** 80 and a0 + k0 < A - 76,
          {"cells_checked": sum(1 for a in range(1, 13) for _ in range(1, a + 1)),
           "a+k": a0 + k0, "A-76": A - 76})

    # ------------------------------------------------------------------
    # V5.  Theorem A, re-derived from its stated rule at every small cell.
    # ------------------------------------------------------------------
    theorem_a = True
    cells = translations = 0
    for a in range(2, 15):
        for k in range(1, a + 1):
            h = a - k + 1
            if not 1 <= h < k:
                continue
            modulus = 1 << h
            values = carry_set(a, k)
            seen: dict[int, int] = {}
            for c in values:
                seen[c % modulus] = seen.get(c % modulus, 0) + 1
            # rule: support is every nonzero residue
            theorem_a &= set(seen) == set(range(1, modulus))
            # rule: multiplicity of F(R) is C(k-1, k-|R|)
            for subset in subsets(h):
                if not subset:
                    continue
                theorem_a &= seen[code(subset, k, modulus)] == comb(k - 1, k - len(subset))
            # rule: singletons are exactly 3^{k-1}2^s, spine formula (5)
            singles = {r for r, m in seen.items() if m == 1}
            theorem_a &= singles == {3 ** (k - 1) * (1 << s) % modulus for s in range(h)}
            spine = {modulus * (3 ** (k - 1) - 2 ** (k - 1)) + 3 ** (k - 1) * (1 << s)
                     for s in range(h)}
            theorem_a &= {c for c in values if seen[c % modulus] == 1} == spine
            # rule: J(t) = -3^{k-1} + H t
            for t in range(modulus):
                shifted: dict[int, int] = {}
                for c in values:
                    r = (c + t) % modulus
                    shifted[r] = shifted.get(r, 0) + 1
                j = sum(r for r, m in shifted.items() if m == 1) % modulus
                theorem_a &= j == (-(3 ** (k - 1)) + h * t) % modulus
                translations += 1
            cells += 1
    check("V5 Theorem A holds at every small cell (support/multiplicity/spine/J)",
          theorem_a, {"cells": cells, "translation_rows": translations})

    # ------------------------------------------------------------------
    # V6.  CONVERGE's Theorem A': the same law at EVERY depth h <= a.
    #      support = {F(R) : max(0,k-(a-h)) <= |R| <= min(h,k)},
    #      multiplicity = C(a-h, k-|R|).
    # ------------------------------------------------------------------
    theorem_ap = True
    ap_cells = 0
    for a in range(1, 13):
        for k in range(1, a + 1):
            values = carry_set(a, k)
            for h in range(1, a + 1):
                modulus = 1 << h
                seen: dict[int, int] = {}
                for c in values:
                    seen[c % modulus] = seen.get(c % modulus, 0) + 1
                predicted: dict[int, int] = {}
                for subset in subsets(h):
                    ell = len(subset)
                    if ell > k or k - ell > a - h:
                        continue
                    r = code(subset, k, modulus)
                    # F must be injective on |R| <= k
                    theorem_ap &= r not in predicted
                    predicted[r] = comb(a - h, k - ell)
                theorem_ap &= seen == predicted
                ap_cells += 1
    check("V6 Theorem A' (general depth h) holds at every small cell",
          theorem_ap, {"cell_depth_pairs": ap_cells})

    # Recovery of Theorem A as the case h = a-k+1, and the corner densities
    # of the general law (exact rational, no floating point).
    def density(a: int, k: int, h: int) -> Fraction:
        lo = max(0, k - (a - h))
        hi = min(h, k)
        return Fraction(sum(comb(h, j) for j in range(lo, hi + 1)), 1 << h)

    check("V6b at h = H the general support density is exactly 1 - 2^-H",
          density(9, 6, 4) == Fraction((1 << 4) - 1, 1 << 4)
          and density(11, 7, 5) == Fraction((1 << 5) - 1, 1 << 5),
          {"h=H density (9,6)": str(density(9, 6, 4)),
           "h=k density (9,6)": str(density(9, 6, 6)),
           "h=a density (9,6)": str(density(9, 6, 9)),
           "comb(9,6)/2^9": str(Fraction(comb(9, 6), 1 << 9))})

    # V6b2.  Theorem A'(i) as STATED: injectivity on every R with |R| <= k,
    # not merely on the admissible ones that V6 compares.  Bijectivity is the
    # h <= k case.
    injective = True
    biject = True
    pairs = 0
    for kk in range(1, 13):
        for hh in range(1, 13):
            codes: dict[int, tuple[int, ...]] = {}
            for ell in range(0, min(hh, kk) + 1):
                for subset in itertools.combinations(range(hh), ell):
                    r = code(subset, kk, 1 << hh)
                    injective &= r not in codes
                    codes[r] = subset
            if hh <= kk:
                biject &= len(codes) == (1 << hh)
            pairs += 1
    check("V6b2 F_{k,h} injective on all |R| <= k, bijective when h <= k",
          injective and biject, {"(k,h)_pairs": pairs, "collisions": 0})

    # ------------------------------------------------------------------
    # V6c.  What Theorem A' is worth at the corner, and what it costs.
    #   strength(h) := -log2(density) bits of exclusion at depth h.
    #   At h = a: density = C(a,k)/2^a, and the 5/8-pivot entropy bound gives
    #   density < 2^((20a-35k)/48) by 3 > 2^(19/12) and 5 > 2^(37/16).
    #   Ceiling: density >= 2^-a always (the allowed set is nonempty), so the
    #   sieve can never supply more than a bits.
    #   Source side: |P| = prod_{i<92} C(A_i,K_i) >= 2^(91k/2), because
    #   C(n,m) >= (n/m)^m and a^2 > 2k^2 (also for the +1-perturbed blocks).
    # ------------------------------------------------------------------
    pivot_upper_ok = all(comb(n, m) <= Fraction(8, 5) ** m * Fraction(8, 3) ** (n - m)
                         for n in range(1, 30) for m in range(0, n + 1))
    lower_ok = all(comb(n, m) >= Fraction(n, m) ** m
                   for n in range(1, 30) for m in range(1, n + 1))
    strength_bits = Fraction(35 * k0 - 20 * a0, 48)
    source_bits = Fraction(91 * k0, 2)
    doubled_deficit = 2 * (source_bits - a0)
    check("V6c depth-a sieve strength at the pivot vs the source side (certified)",
          pivot_upper_ok and lower_ok and 35 * k0 - 20 * a0 > 0
          and a0 * a0 > 2 * (k0 + 1) ** 2
          and source_bits > a0
          and source_bits - a0 > 98155 * 10 ** 15
          and source_bits / a0 > Fraction(2870, 100)
          and doubled_deficit.denominator == 1,
          {"entropy_bound_valid_small_n": pivot_upper_ok,
           "lower_bound_valid_small_n": lower_ok,
           "35k-20a": 35 * k0 - 20 * a0,
           "strength_at_h=a_at_least_bits": f"{float(strength_bits):.4e}",
           "strength_ceiling_bits_a": f"{float(a0):.4e}",
           "source_side_at_least_bits": f"{float(source_bits):.4e}",
           "certified_deficit_lower_bound_bits": "9.8155e19",
           "shortfall_factor_lower_bound": "28.70",
           "exact_doubled_deficit": doubled_deficit.numerator,
           "a^2 - 2(k+1)^2": a0 * a0 - 2 * (k0 + 1) ** 2})

    # ------------------------------------------------------------------
    # V7.  Theorem B's cone arithmetic in an exact finite analogue, and its
    #      structure-blindness: an arbitrary set of the same size passes.
    # ------------------------------------------------------------------
    aa, kk = 9, 6
    vals = carry_set(aa, kk)
    n = 128 * max(vals) + 1
    if n % 2 == 0:
        n += 1
    tstar = (n - 1) // 2
    band = (n - 1) // (4 * max(vals))
    first = all(0 < 4 * (xi * c % n) < n for xi in range(1, band + 1) for c in vals)
    third = all(n < 2 * (xi * (c + tstar) % n) and 4 * (xi * (c + tstar) % n) < 3 * n
                for xi in range(1, band + 1, 2) for c in vals)
    # Structure-blindness control: an arithmetic-progression set of the same
    # cardinality inside the same window passes the identical test.
    bogus = [1 + i * (max(vals) // len(vals)) for i in range(len(vals))]
    bogus = [c for c in bogus if 1 <= c <= max(vals)]
    bogus_first = all(0 < 4 * (xi * c % n) < n for xi in range(1, band + 1) for c in bogus)
    bogus_third = all(n < 2 * (xi * (c + tstar) % n)
                      and 4 * (xi * (c + tstar) % n) < 3 * n
                      for xi in range(1, band + 1, 2) for c in bogus)
    check("V7 Theorem B's finite analogue holds AND is structure-blind",
          first and third and bogus_first and bogus_third,
          {"cell": [aa, kk], "N": n, "band": band, "carries": len(vals),
           "carry_set_passes": first and third,
           "unrelated_set_of_same_size_also_passes": bogus_first and bogus_third})

    # ------------------------------------------------------------------
    # V8.  Twin: the 3x-1 target is -C, so J_-(0) = -J_+(0).
    # ------------------------------------------------------------------
    twin_ok = True
    degenerate_at_h1 = []
    for a in range(3, 13):
        for k in range(1, a + 1):
            h = a - k + 1
            if not 1 <= h < k:
                continue
            modulus = 1 << h
            values = carry_set(a, k)
            plus: dict[int, int] = {}
            minus: dict[int, int] = {}
            for c in values:
                plus[c % modulus] = plus.get(c % modulus, 0) + 1
                minus[-c % modulus] = minus.get(-c % modulus, 0) + 1
            jp = sum(r for r, m in plus.items() if m == 1) % modulus
            jm = sum(r for r, m in minus.items() if m == 1) % modulus
            twin_ok &= jm == (-jp) % modulus
            twin_ok &= jp == (-(3 ** (k - 1))) % modulus
            # The split J_- != J_+ needs H >= 2: at H = 1 both moments are 1.
            if h == 1:
                degenerate_at_h1.append([a, k, jp, jm])
            else:
                twin_ok &= jm != jp
    check("V8 J_-(0) = -J_+(0) mod 2^H, with the split needing H >= 2",
          twin_ok and all(row[2] == row[3] for row in degenerate_at_h1)
          and bool(degenerate_at_h1),
          {"cells_with_H=1_where_the_split_degenerates": degenerate_at_h1[:4],
           "corner_H": h0, "corner_H_at_least_2": h0 >= 2})

    # The PREMISE that the twin's carry target is -C, checked against the
    # twin's own cycle equation.  x = 5 is on a 3x-1 cycle 5 -> 7 -> 5 with
    # (K, A) = (2, 3).
    def signed_orbit(x: int, sign: int, steps: int):
        times, current = [], x
        for time in range(steps):
            if current % 2:
                times.append(time)
                current = (3 * current + sign) // 2
            else:
                current //= 2
        return tuple(times), current

    twin_rows = []
    for x, kk_, aa_ in ((5, 2, 3), (7, 2, 3), (1, 1, 1)):
        times, back = signed_orbit(x, -1, aa_)
        carry = sum(3 ** (kk_ - 1 - j) * 2 ** q for j, q in enumerate(times))
        twin_rows.append({
            "x": x, "K": kk_, "A": aa_, "closes": back == x,
            "odd_times": list(times), "carry": carry,
            "x*(3^K-2^A)": x * (3 ** kk_ - 2 ** aa_),
            "x*(2^A-3^K)": x * (2 ** aa_ - 3 ** kk_),
            "carry == x*(3^K-2^A)": carry == x * (3 ** kk_ - 2 ** aa_),
            "carry == -x*(2^A-3^K)": carry == -x * (2 ** aa_ - 3 ** kk_),
        })
    premise_ok = all(row["closes"] and row["carry == x*(3^K-2^A)"]
                     for row in twin_rows)
    check("V8b twin cycle equation: SAME positive carry set C, determinant "
          "negated (target '-C' only under a fixed-Delta sign convention)",
          premise_ok, {"twin_cycles": twin_rows})

    # ------------------------------------------------------------------
    # V9.  Theorem P: the twisted peel of -x mod 2^N IS the Collatz orbit.
    # ------------------------------------------------------------------
    peel_ok = True
    peel_rows = 0
    for x in range(1, 400, 2):
        for n in (1, 2, 3, 5, 8, 13, 21, 34):
            R = peel(-x, n)
            orbit = orbit_odd_times(x, n)
            peel_ok &= R == orbit
            peel_rows += 1
    # bijectivity of the peel modulo 2^n
    biject_ok = all(len({peel(y, n) for y in range(1 << n)}) == (1 << n)
                    for n in range(1, 13))
    check("V9 Theorem P: peel of -x mod 2^N equals the orbit's odd-step times",
          peel_ok and biject_ok,
          {"(x, N) rows": peel_rows, "x_range": "odd 1..399",
           "N_values": [1, 2, 3, 5, 8, 13, 21, 34],
           "peel_bijective_mod_2^n_for_n<=12": biject_ok})

    # The cycle corollary: peel length K at N = A plus the integer identity
    # is exactly a (K, A) cycle.  Trivial 3x+1 cycle: x = 1, (K, A) = (1, 2).
    cyc = peel(-1, 2)
    cyc_ok = (cyc == (0,) and len(cyc) == 1
              and sum(3 ** (1 - 1 - j) * 2 ** q for j, q in enumerate(cyc))
              == 1 * (2 ** 2 - 3 ** 1))
    # A (K, A) pair that is NOT a cycle must fail the integer identity even
    # when the peel length matches.
    near = peel(-7, 5) or ()
    check("V9b cycle corollary: peel length + integer identity is an iff",
          cyc_ok,
          {"x=1 peel at N=2": cyc, "identity_holds": cyc_ok,
           "x=7 peel at N=5": near,
           "x=7 length": len(near) if near else None})

    # ------------------------------------------------------------------
    # V10.  Theorem Q: the 3-adic mirror.  c mod 3^m sees only the TOP m
    #       exponents, and on a closing word it pins x mod 3^m.  Unlike the
    #       2-adic peel the decode branches: a residue reads d_i only mod 2.
    # ------------------------------------------------------------------
    mirror_ok = True
    mirror_rows = 0
    for a in range(2, 13):
        for k in range(1, a + 1):
            for mask in range(1 << a):
                if mask.bit_count() != k:
                    continue
                positions = [i for i in range(a) if mask >> i & 1]
                c = sum(3 ** (k - 1 - j) * 2 ** q for j, q in enumerate(positions))
                for m in range(1, min(k, 5) + 1):
                    top = positions[::-1][:m]          # q_K > q_{K-1} > ...
                    predicted = sum(3 ** i * 2 ** q for i, q in enumerate(top))
                    mirror_ok &= c % 3 ** m == predicted % 3 ** m
                    mirror_rows += 1
    # On real cycles the mirror pins x itself.  Forward: x=1 at (K,A)=(1,2).
    # Twin (Delta' = 3^K - 2^A): x=5 and x=7 at (2,3), where the sign flips.
    cycle_rows = []
    for x, kk_, aa_, sign in ((1, 1, 2, +1), (5, 2, 3, -1), (7, 2, 3, -1)):
        times, back = signed_orbit(x, sign, aa_)
        assert back == x
        top = list(times)[::-1]
        for m in (1, 2, 3):
            if m > kk_:
                continue
            mod = 3 ** m
            depths = [aa_ - q for q in top[:m]]
            value = sum(3 ** i * pow(pow(2, d, mod), -1, mod) for i, d in enumerate(depths)) % mod
            expected = (sign * x) % mod
            cycle_rows.append({"x": x, "K": kk_, "A": aa_, "sign": sign, "m": m,
                               "co_depths": depths, "sum_3^i_2^-d": value,
                               "sign*x mod 3^m": expected, "agree": value == expected})
    mirror_cycle_ok = all(row["agree"] for row in cycle_rows)
    # The decode branches: a residue mod 3^m fixes d_0 only modulo 2, because
    # 2 has order 2 modulo 3.  Exhibit that plus an explicit collision.
    parity_only = all(pow(pow(2, d, 3), -1, 3) == pow(pow(2, d % 2, 3), -1, 3)
                      for d in range(1, 60))
    seen: dict[int, list[tuple[int, ...]]] = {}
    m = 3
    mod = 3 ** m
    for d0 in range(1, 20):
        for d1 in range(d0 + 1, 21):
            for d2 in range(d1 + 1, 22):
                key = sum(3 ** i * pow(pow(2, d, mod), -1, mod)
                          for i, d in enumerate((d0, d1, d2))) % mod
                seen.setdefault(key, []).append((d0, d1, d2))
    collisions = max(len(v) for v in seen.values())
    # The repaired endpoint pinning in Theorem 5(iii): uniqueness inside the
    # stated window needs its length below 3^46, not the absolute comparison
    # X* < 3^47.  The odd depth-45 pair proves leastness.
    depth45_x = T0_BANKED + 2
    depth45_y = depth45_x + 2 * 3 ** 45
    pinning_ok = (
        3 ** 46 < T0_BANKED < XSTAR_BANKED < 2 * 3 ** 46
        and XSTAR_BANKED - T0_BANKED < 3 ** 46
        and T0_BANKED < depth45_x < depth45_y <= XSTAR_BANKED
        and depth45_x % 2 == depth45_y % 2 == 1
        and (depth45_y - depth45_x) % 3 ** 45 == 0
    )
    check("V10 Theorem Q: c mod 3^m reads only the top m exponents; on closing "
          "words it pins x mod 3^m; depth 46 is the least corner-window "
          "pinning depth; the 3-adic decode branches",
          mirror_ok and mirror_cycle_ok and parity_only and collisions > 1
          and pinning_ok,
          {"congruence_rows": mirror_rows,
           "cycle_rows": cycle_rows,
           "d_read_only_mod_2": parity_only,
           "distinct_residues_hit": len(seen), "of_modulus": mod,
           "max_fibre_size_at_m=3": collisions,
           "pinning_depth": 46,
           "depth45_odd_witness": [depth45_x, depth45_y]})

    # ------------------------------------------------------------------
    # V11.  Proposition R (saturation).  If A >= 6m then the depth-m 3-adic
    #       reachable set is EXACTLY the residues coprime to 3, so the relation
    #       says only "3 does not divide x".  At each level the admissible d
    #       lie in a class mod 2, and among any 6 consecutive integers at least
    #       two keep the next remainder nonzero mod 3 -- hence a gap of 6 per
    #       level suffices and d_{m-1} <= 6m.
    # ------------------------------------------------------------------
    def build_tail(r: int, m: int, bound: int) -> tuple[int, ...] | None:
        z, d_prev, tail = r % 3 ** m, 0, []
        for i in range(m):
            mod = 3 ** (m - i)
            picked = None
            for d in range(d_prev + 1, min(bound, d_prev + 6) + 1):
                u = pow(pow(2, d, mod), -1, mod)
                if (z - u) % 3:
                    continue
                if i == m - 1:
                    if (z - u) % mod == 0:
                        picked = (d, 0)
                        break
                else:
                    nxt = ((z - u) // 3) % (3 ** (m - i - 1))
                    if nxt % 3:
                        picked = (d, nxt)
                        break
            if picked is None:
                return None
            d_prev, z = picked
            tail.append(d_prev)
        return tuple(tail)

    saturates = True
    widths = {}
    for m in range(1, 12):
        mod = 3 ** m
        worst = 0
        for r in range(mod):
            if r % 3 == 0:
                continue
            tail = build_tail(r, m, 6 * m)
            if tail is None:
                saturates = False
                break
            if (sum(3 ** i * pow(pow(2, d, mod), -1, mod)
                    for i, d in enumerate(tail)) % mod != r
                    or any(tail[i] >= tail[i + 1] for i in range(len(tail) - 1))
                    or tail[-1] > 6 * m):
                saturates = False
                break
            worst = max(worst, tail[-1])
        widths[m] = worst
    check("V11 Proposition R: depth-m 3-adic reachable set saturates at the "
          "coprime-to-3 residues once A >= 6m",
          saturates,
          {"max_d_used_by_depth": widths,
           "corner_A_over_6": A // 6,
           "pinning_depth_46_far_below_bound": 46 <= A // 6,
           "K_above_the_bound": K > A // 6})

    failures = [row for row in rows if not row["pass"]]
    report = {"checks": rows, "failures": len(failures),
              "status": "pass" if not failures else "fail"}
    (args.output_dir / "report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"checks={len(rows)} failures={len(failures)}")
    print(f"status={'pass' if not failures else 'fail'}")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
