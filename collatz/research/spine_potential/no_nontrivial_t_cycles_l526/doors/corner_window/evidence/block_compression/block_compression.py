#!/usr/bin/env python3
"""CONVERGE 2.11 new work: the m-block compression of the corner residual, the
certificate-size floor for interval closure, and the integral-fixed-point census
at analogue cells.

Three results are checked here (statements and proofs in CONVERGENCE.md):

* LEMMA A (block compression).  For a cycle word of m blocks (odd run k_j, even
  run e_j), the initial residual is the EXACT m-term sum
      H_0 = 3 * sum_j 2^{P_j} / 3^{I_j} * (1 - (2/3)^{k_j})  +  delta,
  with P_j = sum_{l<j}(k_l+e_l), I_j = 1 + sum_{l<j} k_l.  This is the
  92-variable reduction `design_dossier.md` section 3 declares NOT obtained.
* LEMMA C (certificate floor).  Any RC92 certificate whose leaves all close by
  lattice-disjointness needs >= N_occ/2 leaves, N_occ = number of 4*delta cells
  in the band carrying a language point.
* CENSUS.  At analogue cells with Delta > 0, how many m-block words have an
  INTEGRAL affine fixed point inside the band -- i.e. how often the target
  theorem's conclusion fails for the reason that has nothing to do with
  realisability.

All deciding arithmetic is exact integer/Fraction.  Decimal appears only for the
corner-scale bit counts, at two precisions.
"""

from __future__ import annotations

import json
import pathlib
import sys
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
T0_CORNER = 11235001691093021257301
XSTAR_CORNER = 17233559145553948757361
DOOR_CEILING_LOG2 = Fraction(6444, 100)  # 2^64.44 census finishing ceiling

FAILURES: list[str] = []


def report(name: str, ok: bool, detail: str = "") -> None:
    if not ok:
        FAILURES.append(name)
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


def bits_of_blocks(blocks: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    """Parity word 1^{k_1} 0^{e_1} ... 1^{k_m} 0^{e_m}."""
    out: list[int] = []
    for k, e in blocks:
        out.extend([1] * k)
        out.extend([0] * e)
    return tuple(out)


def budget_direct(bits: tuple[int, ...]) -> Fraction:
    """B_A = sum_{j: eps_j = 0} 2^j / 3^{f_j}, straight from the definition."""
    f = 0
    total = Fraction(0)
    for j, eps in enumerate(bits):
        if eps:
            f += 1
        else:
            total += Fraction(1 << j, 3**f)
    return total


def budget_blocks(blocks: tuple[tuple[int, int], ...]) -> Fraction:
    """LEMMA A: the same quantity as an m-term closed form."""
    total = Fraction(0)
    p = 0  # P_j = sum_{l<j} (k_l + e_l)
    i = 1  # I_j = 1 + sum_{l<j} k_l
    for k, e in blocks:
        total += (
            Fraction(3 * (1 << p), 3**i)
            * (1 - Fraction(1 << k, 3**k))
        )
        p += k + e
        i += k
    a = sum(k + e for k, e in blocks)
    kk = sum(k for k, _ in blocks)
    return total + Fraction((1 << a) - 3**kk, 3**kk)


def carry_s(bits: tuple[int, ...]) -> int:
    """Boehm--Sontacchi carry: S = sum_j 3^{K-1-j} 2^{p_j} over odd positions."""
    positions = [i for i, bit in enumerate(bits) if bit]
    k = len(positions)
    return sum(3 ** (k - 1 - j) * (1 << p) for j, p in enumerate(positions))


def compositions(total: int, parts: int):
    if parts == 1:
        yield (total,)
        return
    for cuts in combinations(range(1, total), parts - 1):
        previous = 0
        row = []
        for cut in cuts + (total,):
            row.append(cut - previous)
            previous = cut
        yield tuple(row)


def shortcut_step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else x // 2


# ----------------------------------------------------------------------
# LEMMA A: exact agreement of the m-term closed form with the definition.
# ----------------------------------------------------------------------
bad_closed = 0
cases = 0
for m in (1, 2, 3, 4):
    for ks in compositions(2 * m + 3, m):
        for es in compositions(m + 2, m):
            blocks = tuple(zip(ks, es))
            bits = bits_of_blocks(blocks)
            if (1 << len(bits)) == 3 ** sum(ks):
                continue
            cases += 1
            if budget_direct(bits) != budget_blocks(blocks):
                bad_closed += 1
report("LEMMA A: m-term block closed form equals the defining sum, exactly",
       bad_closed == 0, f"{cases} block configurations, bad={bad_closed}")

# the closed form also reproduces B_A = delta*(x+1) at the rational fixed point
bad_fixed = 0
for m in (2, 3):
    for ks in compositions(3 * m, m):
        for es in compositions(2 * m, m):
            blocks = tuple(zip(ks, es))
            bits = bits_of_blocks(blocks)
            a, k = len(bits), sum(ks)
            d = (1 << a) - 3**k
            if d == 0:
                continue
            x = Fraction(carry_s(bits), d)
            if budget_blocks(blocks) != Fraction(d, 3**k) * (x + 1):
                bad_fixed += 1
report("LEMMA A: closed form equals delta*(x+1) at the rational fixed point",
       bad_fixed == 0, f"bad={bad_fixed}")

# ----------------------------------------------------------------------
# Corner-scale numbers for LEMMA C's pricing statement.
# ----------------------------------------------------------------------
corner: dict[str, str] = {}
for precision in (200, 400):
    with localcontext() as ctx:
        ctx.prec = precision
        ln2 = Decimal(2).ln()
        theta = Decimal(A_CORNER) - Decimal(K_CORNER) * (Decimal(3).ln() / ln2)
        delta = (theta * ln2).exp() - 1
        t = 1 / delta
        band_top = Decimal(XSTAR_CORNER + 1) / t
        cells = (Decimal(XSTAR_CORNER) - Decimal(T0_CORNER)) / 4
        corner = {
            "precision": str(precision),
            "log2_T": str(+(t.ln() / ln2))[:22],
            "band_top_H0": str(+band_top)[:22],
            "log2_band_top": str(+(band_top.ln() / ln2))[:22],
            "lattice_gap_4delta_log2": str(+((4 * delta).ln() / ln2))[:22],
            "N_cells_log2": str(+(cells.ln() / ln2))[:22],
        }
        print(f"  corner scale @prec {precision}: {json.dumps(corner)}")

n_cells = (XSTAR_CORNER - T0_CORNER) // 4
report("N_cells = (X* - t0)/4 is 2^70.35, above the door's 2^64.44 ceiling",
       n_cells.bit_length() - 1 == 70,
       f"N_cells={n_cells} ~ 2^{n_cells.bit_length() - 1}")
# occupancy threshold: intervals beat the ceiling only if N_occ < 2*2^64.44
threshold = 2 * 2**Fraction(6444, 100).__float__()
print(f"  interval closure beats the ceiling only if N_occ < 2*2^64.44 "
      f"= {threshold:.4e}, i.e. occupancy < {threshold / n_cells * 100:.3f}% "
      f"of the {n_cells} cells")

# ----------------------------------------------------------------------
# CENSUS at analogue cells: integral affine fixed points inside the band.
# ----------------------------------------------------------------------
def census(k_total: int, a_total: int, m_values: tuple[int, ...]) -> dict:
    """Count m-block words whose rational fixed point is an integer in the band."""
    delta = (1 << a_total) - 3**k_total
    assert delta > 0
    three_k = 3**k_total
    rows = []
    for m in m_values:
        e_total = a_total - k_total
        if m > k_total or m > e_total:
            continue
        words = integral = in_band = in_band_integral = realised = 0
        witnesses = []
        for ks in compositions(k_total, m):
            for es in compositions(e_total, m):
                blocks = tuple(zip(ks, es))
                bits = bits_of_blocks(blocks)
                s = carry_s(bits)
                words += 1
                # band: H_0 = delta*(x+1)/3^K in (1,2)  <=>  3^K < s + delta < 2*3^K
                band = three_k < s + delta < 2 * three_k
                integral_here = s % delta == 0
                in_band += int(band)
                integral += int(integral_here)
                if band and integral_here:
                    in_band_integral += 1
                    x = s // delta
                    # is the word realised by the integer's own orbit?
                    y, actual = x, []
                    for _ in range(a_total):
                        actual.append(y % 2)
                        y = shortcut_step(y)
                    hit = tuple(actual) == bits and y == x
                    realised += int(hit)
                    if len(witnesses) < 6:
                        witnesses.append(
                            {"blocks": blocks, "x": x, "realised": hit}
                        )
        rows.append(
            {
                "m": m,
                "words": words,
                "in_band": in_band,
                "integral": integral,
                "in_band_integral": in_band_integral,
                "realised": realised,
                "witnesses": witnesses,
            }
        )
        print(f"  cell (K,A)=({k_total},{a_total}) m={m}: words={words}, "
              f"in_band={in_band}, integral={integral}, "
              f"in_band_and_integral={in_band_integral}, realised={realised}")
    return {"K": k_total, "A": a_total, "delta": delta, "rows": rows}


print()
print("integral-affine-fixed-point census at analogue cells (Delta > 0):")
cell_58 = census(5, 8, (1, 2, 3))
cell_4165 = census(41, 65, (1, 2, 3))
cell_306 = census(306, 485, (1, 2))

# ----------------------------------------------------------------------
# Occupancy of the delta-lattice cells by in-band language points.
# ----------------------------------------------------------------------
def occupancy(k_total: int, a_total: int, m: int) -> dict:
    """How many 4*delta cells of the band carry at least one language point."""
    delta = (1 << a_total) - 3**k_total
    three_k = 3**k_total
    e_total = a_total - k_total
    # cell index of a language point: floor((H_0 - 1) / (4*delta/3^K * 3^K))
    # H_0 = (s + delta)/3^K, lattice gap 4*delta/3^K -> index = (s+delta-3^K)//(4*delta)
    hit = set()
    points = 0
    for ks in compositions(k_total, m):
        for es in compositions(e_total, m):
            bits = bits_of_blocks(tuple(zip(ks, es)))
            s = carry_s(bits)
            value = s + delta
            if three_k < value < 2 * three_k:
                points += 1
                hit.add((value - three_k) // (4 * delta))
    total_cells = three_k // (4 * delta) + 1
    print(f"  cell ({k_total},{a_total}) m={m}: in-band points={points}, "
          f"cells hit={len(hit)}, cells available={total_cells}, "
          f"occupancy={len(hit) / total_cells * 100:.2f}%")
    return {
        "K": k_total,
        "A": a_total,
        "m": m,
        "points": points,
        "cells_hit": len(hit),
        "cells_available": total_cells,
    }


print()
print("occupancy of the 4*delta lattice cells by in-band language points:")
occ_rows = [
    occupancy(41, 65, 2),
    occupancy(41, 65, 3),
    occupancy(306, 485, 2),
]

out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
out.mkdir(parents=True, exist_ok=True)
(out / "block_compression.json").write_text(
    json.dumps(
        {
            "failures": FAILURES,
            "corner_scale": corner,
            "n_cells": str(n_cells),
            "census": [cell_58, cell_4165, cell_306],
            "occupancy": occ_rows,
        },
        indent=2,
        default=str,
    )
    + "\n"
)
print()
print(f"BLOCK COMPRESSION {'PASS' if not FAILURES else 'FAIL'}: "
      f"{len(FAILURES)} failures")
sys.exit(1 if FAILURES else 0)
