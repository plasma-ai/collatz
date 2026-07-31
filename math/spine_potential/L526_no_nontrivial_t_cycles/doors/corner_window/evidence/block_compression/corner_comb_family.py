#!/usr/bin/env python3
"""CONVERGE 2.11 new work, part 2: measure the cell occupancy AT THE CORNER CELL.

Lemma A collapses the corner residual to 184 integers, so the class can be
sampled at the corner itself instead of extrapolated from analogue cells.  This
builds an explicit descending-comb sub-family of the m=92 class,

    blocks j = 1..91:  (k_j, e_j) in {5,6} x {1,2}      (two knob bits each)
    block  92:         k_92 = K - sum k_j,  e_92 = (A-K) - sum e_j,

every member of which is a legal m=92 block word of the corner cell (positive
runs, correct weights -- closure of the excess walk is automatic).  For each
member the initial residual is evaluated by Lemma A in the log coordinate

    H_0 = sum_j c_j 2^{psi_j} + delta,   c_j = 3(1 - (2/3)^{k_j}),
    psi_1 = -log2 3,  psi_{j+1} = psi_j + e_j - (log2 3 - 1) k_j,

with the free tail (blocks beyond the knob depth, all fixed at (5,1)) summed in
closed form as a geometric series.  Cell index = floor((H_0 - 1)/(4 delta)),
the grid of Lemma C.  Reported: how many members land in the band, and how many
distinct 4*delta cells they occupy -- a lower bound on N_occ measured at the
corner cell.
"""

from __future__ import annotations

import json
import pathlib
import sys
from decimal import Decimal, localcontext

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
XSTAR_CORNER = 17233559145553948757361
KNOB_DEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 10
ALPHABET = sys.argv[3] if len(sys.argv) > 3 else "basic"
if ALPHABET == "basic":
    CHOICES = ((5, 1), (5, 2), (6, 1), (6, 2))
else:  # richer alphabet: more block shapes per knob, same descending regime
    CHOICES = tuple(
        (k, e)
        for k in range(5, 13)
        for e in (1, 2, 3)
        if 0.5 < 0.5849625007 * k - e < 4.0
    )
TAIL_CHOICE = (5, 1)

with localcontext() as ctx:
    ctx.prec = 80
    LN2 = Decimal(2).ln()
    LOG2_3 = Decimal(3).ln() / LN2
    LAMBDA = LOG2_3 - 1
    THETA = Decimal(A_CORNER) - Decimal(K_CORNER) * LOG2_3
    DELTA = (THETA * LN2).exp() - 1
    GAP = 4 * DELTA
    T_CORNER = 1 / DELTA
    BAND_TOP = Decimal(XSTAR_CORNER + 1) / T_CORNER

    def two_pow(exponent: Decimal) -> Decimal:
        return (exponent * LN2).exp()

    C = {k: 3 * (1 - (Decimal(2) / 3) ** k) for k in range(1, 14)}
    # tail: all remaining blocks fixed at (5,1); descent b* = lambda*5 - 1
    B_STAR = LAMBDA * 5 - 1
    TAIL_FACTOR = C[5] / (1 - two_pow(-B_STAR))

    print(f"corner comb family: knob depth={KNOB_DEPTH}, "
          f"members={len(CHOICES) ** KNOB_DEPTH}")
    print(f"  4*delta = {GAP:.6E}; band top H0 = {BAND_TOP}")

    cells: set[int] = set()
    band_values: list[Decimal] = []
    in_band = 0
    members = 0
    sigma_min = None
    sigma_max = None

    def walk(depth: int, psi: Decimal, partial: Decimal) -> None:
        """DFS over knob choices; O(1) Decimal work per node."""
        global in_band, members, sigma_min, sigma_max
        if depth == KNOB_DEPTH:
            members += 1
            sigma = partial + TAIL_FACTOR * two_pow(psi) + DELTA
            if sigma_min is None or sigma < sigma_min:
                sigma_min = sigma
            if sigma_max is None or sigma > sigma_max:
                sigma_max = sigma
            if 1 < sigma <= BAND_TOP:
                in_band += 1
                band_values.append(sigma)
                cells.add(int((sigma - 1) / GAP))
            return
        for k, e in CHOICES:
            walk(
                depth + 1,
                psi + e - LAMBDA * k,
                partial + C[k] * two_pow(psi),
            )

    sys.setrecursionlimit(10000)
    walk(0, -LOG2_3, Decimal(0))

    print(f"  members={members} in_band={in_band} "
          f"({100 * in_band / members:.1f}%) distinct cells={len(cells)}")
    print(f"  H_0 range over the family: [{sigma_min:.12f}, {sigma_max:.12f}]")
    if in_band:
        print(f"  cells per in-band member = {len(cells) / in_band:.4f} "
              f"(1.0 means every member sits in its own cell)")
        band_values.sort()
        min_gap = min(
            (b - a for a, b in zip(band_values, band_values[1:])),
            default=None,
        )
        print(f"  minimum gap between in-band residuals = {min_gap:.6E} "
              f"= {min_gap / GAP:.4f} x 4*delta")
        max_gap = max(b - a for a, b in zip(band_values, band_values[1:]))
        print(f"  MAXIMUM gap between in-band residuals = {max_gap:.6E} "
              f"(interval attractor => shrinks geometrically; Cantor set => "
              f"stalls at a positive limit)")

    # How deep can knobs go before their effect drops below the lattice gap?
    # effect at block n ~ c* 2^{psi_n}; require > 4 delta.
    depth_limits = {}
    for label, b in (("all (5,1) descents", LAMBDA * 5 - 1),
                     ("all (6,2) descents", LAMBDA * 6 - 2)):
        n = 0
        psi = -LOG2_3
        while C[5] * two_pow(psi) > GAP:
            psi -= b
            n += 1
        depth_limits[label] = n
    print(f"  resolvable knob depth (effect > 4*delta): {depth_limits}")

    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    (out / f"corner_comb_depth{KNOB_DEPTH}.json").write_text(
        json.dumps(
            {
                "knob_depth": KNOB_DEPTH,
                "members": members,
                "in_band": in_band,
                "distinct_cells": len(cells),
                "band_top": str(BAND_TOP),
                "gap_4delta": str(GAP),
                "sigma_min": str(sigma_min),
                "sigma_max": str(sigma_max),
                "resolvable_knob_depth": depth_limits,
            },
            indent=2,
        )
        + "\n"
    )
