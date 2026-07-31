#!/usr/bin/env python3
"""Exact-Fraction attack on Lemma D and a corrected finite-net bound."""

from __future__ import annotations

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction


T0 = 11235001691093021257301
XSTAR = 17233559145553948757361
K = 205632218873398596256
E = 120287136981023372109
ALPHABET = ((5, 1), (5, 2), (6, 1), (6, 2))
EXPECTED_LO = Fraction(1995, 601)
EXPECTED_HI = Fraction(633, 115)


def affine_map(k: int, e: int, mutate: bool = False) -> tuple[Fraction, Fraction]:
    c = 3 * (1 - Fraction(2**k, 3**k))
    r = Fraction(2 ** (k + e), 3**k)
    if mutate and (k, e) == (6, 1):
        c += Fraction(1, 100)
    return c, r


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def decimal_t(precision: int) -> Decimal:
    """Reproduce the frozen engines' cancellation-sensitive computation."""
    with localcontext() as ctx:
        ctx.prec = precision
        ln2 = Decimal(2).ln()
        log2_3 = Decimal(3).ln() / ln2
        delta = ((Decimal(E + K) - Decimal(K) * log2_3) * ln2).exp() - 1
        return Decimal(1) / delta


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate-map", action="store_true")
    parser.add_argument("--mutate-endpoint", action="store_true")
    parser.add_argument("--mutate-net-bound", action="store_true")
    args = parser.parse_args()

    maps = {
        letter: affine_map(*letter, mutate=args.mutate_map) for letter in ALPHABET
    }
    fixed = {letter: c / (1 - r) for letter, (c, r) in maps.items()}
    lo = min(fixed.values())
    hi = max(fixed.values())
    want_lo = EXPECTED_LO + (Fraction(1, 1000) if args.mutate_endpoint else 0)
    if (lo, hi) != (want_lo, EXPECTED_HI):
        raise AssertionError(
            f"endpoint mismatch: got {(lo, hi)}, expected {(want_lo, EXPECTED_HI)}"
        )

    images = sorted(
        ((c + r * lo, c + r * hi, letter) for letter, (c, r) in maps.items()),
        key=lambda row: row[0],
    )
    if images[0][0] != lo or images[-1][1] != hi:
        raise AssertionError("images do not meet both hull endpoints")
    covered_to = lo
    margins: list[Fraction] = []
    for left, right, _ in images:
        if left > covered_to:
            raise AssertionError(f"exact IFS gap: ({covered_to}, {left})")
        if covered_to != lo:
            margins.append(covered_to - left)
        covered_to = max(covered_to, right)
    if covered_to != hi or any(margin <= 0 for margin in margins):
        raise AssertionError("exact IFS cover or overlap-margin check failed")

    # Literal Lemma-D problem: the actual m=92 corner family has at most 4^91
    # residuals, hence its topological closure is finite, not [lo,hi].
    if not EXPECTED_LO < EXPECTED_HI:
        raise AssertionError("the advertised interval degenerated")
    finite_members = 4**91

    # The page's r_max^91*|I| truncation bound is false for the actual absorbing
    # block.  For the all-(5,2) prefix, the target is hi and the actual tail
    # c_{k92}<3<lo, so its distance is strictly larger than r_max^91*(hi-lo).
    r_max = max(r for _, r in maps.values())
    k92 = K - 91 * 5
    e92 = E - 91 * 2
    if min(k92, e92) < 1 or not Fraction(3) < lo:
        raise AssertionError("corner absorbing-block witness is malformed")
    author_bound = r_max**91 * (hi - lo)
    strict_lower_on_actual_error = r_max**91 * (hi - 3)
    if not strict_lower_on_actual_error > author_bound:
        raise AssertionError("claimed truncation-bound refutation did not separate")

    # A coarser correct bound still salvages the 5a scale.  In H coordinates,
    # |target-actual| < r_max^91*hi/3.  Since T<T0+1, 4/T > 4/(T0+1);
    # require the net error to be below half a cell by exact cross multiplication.
    safe_error = r_max**91 * hi / 3
    if args.mutate_net_bound:
        safe_error *= 1 << 20
    if not safe_error < Fraction(2, T0 + 1):
        raise AssertionError("finite corner family is not certified below half-cell")

    # The frozen occupancy engines use precision 60 for a subtraction leaving
    # a ~2^-73 residual.  Reproduce that route and compare it with the
    # independently certified floor T0.  The 60-digit result lies thousands
    # below floor(T), while precision 80 is back inside the certified unit
    # interval.  Hence the frozen 60-digit integer cell count is not exact.
    t60 = decimal_t(60)
    t80 = decimal_t(80)
    if not t60 < T0 - 48_000:
        raise AssertionError("precision-60 cancellation witness disappeared")
    if not Decimal(T0) < t80 < Decimal(T0 + 1):
        raise AssertionError("precision-80 comparison misses certified T interval")

    # J=(I/3+delta) intersect band has length/h =
    # X*/4 - lo*T/12.  T<T0+1 gives an exact lower bound.  A grid of cell
    # midpoints contributes at least floor(length/h)-1 points.
    length_cells_lower = Fraction(XSTAR, 4) - lo * (T0 + 1) / 12
    n_safe = floor_fraction(length_cells_lower) - 1
    if n_safe <= 0:
        raise AssertionError("corrected occupancy lower bound is empty")
    # Exact versions of n_safe >= 2^70.02 and ceil(n_safe/2)>2^64.44.
    if not n_safe**50 >= 2**3501:
        raise AssertionError("corrected N_occ bound misses 2^70.02")
    leaf_floor = (n_safe + 1) // 2
    if not leaf_floor**25 > 2**1611:
        raise AssertionError("corrected leaf floor misses 2^64.44")

    hardened = []
    for k1, e1 in ((20, 9), (21, 10), (22, 11)):
        c1, r1 = affine_map(k1, e1)
        base_left = (c1 + r1 * lo) / 3
        base_right = (c1 + r1 * hi) / 3
        if not base_left > 1:
            raise AssertionError(f"hardened interval k1={k1} crosses the floor")
        if not base_right < Fraction(XSTAR, T0 + 1):
            raise AssertionError(f"hardened interval k1={k1} lacks band margin")
        hard_error = r1 * r_max**90 * hi / 3
        if not hard_error < Fraction(2, T0 + 1):
            raise AssertionError(f"hardened finite net k1={k1} misses half-cell")
        hard_cells = floor_fraction(r1 * (hi - lo) * T0 / 12) - 1
        hard_leaves = (hard_cells + 1) // 2
        if k1 == 20 and not hard_leaves**100 > 2**6709:
            raise AssertionError("depth-20 corrected leaf floor misses 2^67.09")
        hardened.append((k1, e1, hard_cells, hard_leaves))

    margin_text = ",".join(f"{m.numerator}/{m.denominator}" for m in margins)
    print(
        "PASS ifs_exact_cover "
        f"I=[{lo},{hi}] margins=[{margin_text}] maps={len(images)}"
    )
    print(
        "FINDING finite_closure "
        f"actual_corner_family_at_most={finite_members} points, so closure is "
        "finite and cannot equal the nondegenerate interval I"
    )
    print(
        "FINDING truncation_bound "
        "all-(5,2) prefix has c_k92<3<lo, hence actual error exceeds "
        "r_max^91*|I| exactly"
    )
    print(
        "PASS corrected_finite_net "
        f"N_occ>={n_safe} leaves>={leaf_floor}; half-cell error proved with "
        "Fractions and T<T0+1"
    )
    print(
        "FINDING decimal_precision "
        f"T60-T0={t60 - Decimal(T0)} while "
        f"T80-T0={t80 - Decimal(T0)}; the frozen precision-60 cell count "
        "is not an exact integer bound"
    )
    print(f"PASS corrected_depth20_nets rows={hardened}")


if __name__ == "__main__":
    main()
