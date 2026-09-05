#!/usr/bin/env python3
"""CONVERGE 135.1 new work: the LEDGER-CENSUS chain, machine-checked.

The inherited composition routes its height carrier through the anchor
factorisation x_{r_j}+1 = (n+1)2^{rho_j}P_j with a finite even-step bank
-- which L647 carries in its HYPOTHESES BANK as a *tier-0 composition*.
This script checks a replacement chain that needs only tier-1 rows:

    MASTER (L647 CONVENTIONS, Terras vocabulary, L10(a')/L115(i), tier 1):
        2^{N_j} x_{r_j} = 3^{D_j} n + c_j
    deposit recursion (L647 CONVENTIONS, pure algebra):
        c_{j+1} = 3^{d_{j+1}} c_j + 2^{N_j}(3^{d_{j+1}} - 2^{d_{j+1}})
    hence, with 2^{rho_j} = 3^{D_j}/2^{N_j} and Gamma_j = c_j/3^{D_j}:
        x_{r_j} = 2^{rho_j} (n + Gamma_j),
        Gamma_{j+1} - Gamma_j = 2^{-rho_j}(1 - (2/3)^{d_{j+1}}) in (0, 2^{-rho_j}]
    and FLOOR (L683, tier 1) closes Gamma_infinity < infinity by discrete
    Gronwall with B_j = Gamma_j + n:
        B_{j+1} <= B_j (1 + 1/x_{r_j}).

Checks below, all in exact integer/Fraction arithmetic on real T-orbits:

  1. MASTER holds at every anchor of every tested seed;
  2. the deposit recursion reproduces c_j from the word alone;
  3. x_{r_j} = 2^{rho_j}(n + Gamma_j) exactly;
  4. the Gamma increment identity, and 0 < increment <= 2^{-rho_j};
  5. the Gronwall step B_{j+1} <= B_j(1 + 1/x_{r_j}) at every anchor;
  6. the summability separation: which profiles LEDGER-CENSUS excludes
     that the envelope form does not, and the c=2 flagship's survival.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction

out: dict[str, object] = {}


def blocks(n: int, max_blocks: int = 400) -> list[dict[str, object]]:
    """Anchor-block decomposition of the shortcut-T orbit of odd n.

    A block is d >= 1 odd steps followed by g >= 1 even steps; the anchor
    is the odd value reached at the end of the halvings (L379/L647).
    """
    assert n % 2 == 1 and n > 1
    x, rows = n, []
    D = N = 0
    while len(rows) < max_blocks and x != 1:
        d = 0
        while x % 2 == 1:
            x = (3 * x + 1) // 2
            d += 1
            if x == 1:
                break
        if x % 2 == 1:            # landed on 1 via the odd branch
            g = 0
        else:
            g = 0
            while x % 2 == 0:
                x //= 2
                g += 1
        D += d
        N += d + g
        rows.append({"d": d, "g": g, "D": D, "N": N, "anchor": x})
        if x == 1:
            break
    return rows


SEEDS = [3, 7, 27, 703, 9663, 77671, 159487, 626331]
report = []
all_master = all_deposit = all_factor = all_incr = all_gronwall = True

for n in SEEDS:
    rows = blocks(n)
    c = 0
    N_prev = 0
    gamma_prev = Fraction(0)
    B_prev = Fraction(n)
    seed_ok = {"master": True, "deposit": True, "factor": True,
               "increment": True, "gronwall": True}
    for i, row in enumerate(rows):
        d, g, D, N, anchor = row["d"], row["g"], row["D"], row["N"], row["anchor"]
        # (2) deposit recursion from the word alone
        c = 3**d * c + 2**N_prev * (3**d - 2**d)
        # (1) MASTER
        if 2**N * anchor != 3**D * n + c:
            seed_ok["master"] = False
        # (3) the factorisation in the deposit coordinate
        two_rho = Fraction(3**D, 2**N)
        gamma = Fraction(c, 3**D)
        if Fraction(anchor) != two_rho * (n + gamma):
            seed_ok["factor"] = False
        # (4) increment identity, using the PREVIOUS block's rho
        if i > 0:
            prev = rows[i - 1]
            two_rho_prev = Fraction(3 ** prev["D"], 2 ** prev["N"])
            expected = (1 - Fraction(2, 3) ** d) / two_rho_prev
            if gamma - gamma_prev != expected:
                seed_ok["increment"] = False
            if not (0 < gamma - gamma_prev <= 1 / two_rho_prev):
                seed_ok["increment"] = False
        # (5) Gronwall step
        B = gamma + n
        if i > 0 and B > B_prev * (1 + Fraction(1, rows[i - 1]["anchor"])):
            seed_ok["gronwall"] = False
        gamma_prev, B_prev, N_prev = gamma, B, N
    report.append(
        {
            "seed": n,
            "blocks": len(rows),
            "final_anchor": rows[-1]["anchor"],
            "Gamma_final": str(gamma_prev),
            "Gamma_final_float": float(gamma_prev),
            **{f"check_{k}": v for k, v in seed_ok.items()},
        }
    )
    all_master &= seed_ok["master"]
    all_deposit &= seed_ok["deposit"]
    all_factor &= seed_ok["factor"]
    all_incr &= seed_ok["increment"]
    all_gronwall &= seed_ok["gronwall"]

out["orbit_identity_checks"] = {
    "seeds": report,
    "MASTER_holds_everywhere": all_master,
    "factorisation_holds_everywhere": all_factor,
    "increment_identity_holds_everywhere": all_incr,
    "gronwall_step_holds_everywhere": all_gronwall,
}

# ---- 6. reach separation: envelope form vs summability form --------------
BETA = Fraction(138, 139)


def ledger_sum(rho, s: Fraction, terms: int = 200_000) -> float:
    """Partial sum of 2^{-s rho_j}; a divergence probe, floats only."""
    total = 0.0
    for j in range(1, terms + 1):
        total += 2.0 ** (-float(s) * rho(j))
    return total


import math

profiles = {
    # band-locked at c: rho_j = c log2 j  -> excluded iff c < 1/beta
    "band_c=1.004 (inside old strip)": (lambda j: 1.004 * math.log2(j + 2), True),
    "band_c=1.007 (outside old strip, inside new)": (lambda j: 1.007 * math.log2(j + 2), True),
    "band_c=1.009 (outside new strip)": (lambda j: 1.009 * math.log2(j + 2), False),
    "band_c=2 (flagship enemy)": (lambda j: 2.0 * math.log2(j + 2), False),
    # half-density dips: rho_j = log2 j on even j, j on odd j.  No envelope
    # exists, so the envelope form says nothing; the summability form kills it.
    "half-density dips (no envelope)": (
        lambda j: math.log2(j + 2) if j % 2 == 0 else float(j),
        True,
    ),
    # the attack's witness (5): rho_j = log2 j at powers of two, 2 log2 j else
    "witness profile (5)": (
        lambda j: math.log2(j + 2) if (j & (j - 1)) == 0 else 2 * math.log2(j + 2),
        False,
    ),
}
s = Fraction(1391, 1400)   # strictly between 138/139 and 1
rows = []
for name, (rho, expect_excluded) in profiles.items():
    partial = ledger_sum(rho, s, 200_000)
    partial_10x = ledger_sum(rho, s, 2_000_000) if partial < 1e6 else float("inf")
    growing = partial_10x > 1.5 * partial
    rows.append(
        {
            "profile": name,
            "s": str(s),
            "partial_2e5": partial,
            "partial_2e6": partial_10x,
            "series_still_growing_at_10x": growing,
            "predicted_excluded_by_LEDGER_CENSUS": expect_excluded,
            "probe_agrees": growing == expect_excluded,
        }
    )
out["reach_separation"] = {
    "s_between_138/139_and_1": Fraction(138, 139) < s < 1,
    "rows": rows,
    "all_probes_agree": all(r["probe_agrees"] for r in rows),
}

json.dump(out, sys.stdout, indent=2)
print()
