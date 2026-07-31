#!/usr/bin/env python3
"""CONVERGE 2.11 new work, part 3: the comb family's residual set is an INTERVAL.

By Lemma A, a comb member's residual is
    H_0 = (1/3) * sum_j c_{k_j} prod_{l<j} r_{(k_l,e_l)} + delta,
    c_k = 3(1-(2/3)^k),  r_{(k,e)} = 2^{-(lambda k - e)},  lambda = log2 3 - 1,
which is exactly the IFS coding map of the affine system f_i(x) = c_i + r_i x.
So the closure of the family's residual set is (1/3) V + delta, V the attractor.

Hutchinson: V is the unique nonempty compact set with V = union f_i(V).  Hence if
the images of I = [min V, max V] COVER I, then I is invariant and V = I -- the
attractor is a full interval, and the family is dense in it.  That is a finite
check, run here with wide margins.

Consequence (Lemma D in CONVERGENCE.md): every 4*delta cell of the in-band part
of (1/3)I carries a family point, so N_occ >= that cell count, and Lemma C's
floor on interval-closure certificates becomes unconditional.
"""

from __future__ import annotations

import json
import pathlib
import sys
from decimal import Decimal, localcontext

K_CORNER = 205632218873398596256
A_CORNER = 325919355854421968365
XSTAR_CORNER = 17233559145553948757361
ALPHABET = ((5, 1), (5, 2), (6, 1), (6, 2))

with localcontext() as ctx:
    ctx.prec = 60
    LN2 = Decimal(2).ln()
    LOG2_3 = Decimal(3).ln() / LN2
    LAMBDA = LOG2_3 - 1
    THETA = Decimal(A_CORNER) - Decimal(K_CORNER) * LOG2_3
    DELTA = (THETA * LN2).exp() - 1
    GAP = 4 * DELTA
    BAND_TOP = Decimal(XSTAR_CORNER + 1) * DELTA

    def two_pow(exponent: Decimal) -> Decimal:
        return (exponent * LN2).exp()

    maps = []
    for k, e in ALPHABET:
        c = 3 * (1 - (Decimal(2) / 3) ** k)
        b = LAMBDA * k - e
        maps.append({"k": k, "e": e, "c": c, "b": b, "r": two_pow(-b)})
        print(f"  letter (k={k}, e={e}): c={c:.10f}, descent b={b:.10f}, "
              f"r=2^-b={maps[-1]['r']:.10f}")

    # min V and max V are the fixed points of the extreme branches (each f_i is
    # increasing, so min V = min_i f_i(min V) and max V = max_i f_i(max V)).
    lo = min(m["c"] / (1 - m["r"]) for m in maps)
    hi = max(m["c"] / (1 - m["r"]) for m in maps)
    for _ in range(200):  # converges geometrically; 200 iterations is ample
        lo = min(m["c"] + m["r"] * lo for m in maps)
        hi = max(m["c"] + m["r"] * hi for m in maps)
    print(f"  attractor hull I = [{lo:.12f}, {hi:.12f}], width {hi - lo:.12f}")
    print(f"  residual hull (1/3)I = [{lo / 3:.12f}, {hi / 3:.12f}]")

    # The covering check: sort the images and verify they tile I with no gap.
    images = sorted(
        ((m["c"] + m["r"] * lo, m["c"] + m["r"] * hi, m) for m in maps),
        key=lambda row: row[0],
    )
    print("  images of I, sorted by left endpoint:")
    for left, right, m in images:
        print(f"    (k={m['k']},e={m['e']}): [{left:.12f}, {right:.12f}]")
    covered_to = images[0][0]
    gaps = []
    if covered_to > lo:
        gaps.append(("left end", str(lo), str(covered_to)))
    for left, right, _ in images:
        if left > covered_to:
            gaps.append(("gap", str(covered_to), str(left)))
        covered_to = max(covered_to, right)
    if covered_to < hi:
        gaps.append(("right end", str(covered_to), str(hi)))
    margins = []
    running = images[0][1]
    for left, right, _ in images[1:]:
        margins.append(running - left)  # positive = overlap margin
        running = max(running, right)
    covers = not gaps
    print(f"  COVERING CHECK: {'PASS -- V = I, an interval' if covers else 'FAIL'}"
          f"   gaps={gaps}")
    print(f"  overlap margins between consecutive images: "
          f"{[f'{m:.6f}' for m in margins]} (all must be > 0; smallest "
          f"{min(margins):.6f} dwarfs the 1e-58 arithmetic slack)")

    # Cell count in the in-band part of the residual hull.
    band_lo = lo / 3
    band_hi = min(hi / 3, BAND_TOP)
    cells = int((band_hi - band_lo) / GAP)
    depth_error = (max(m["r"] for m in maps) ** 91) * (hi - lo)
    print()
    print(f"  in-band residual range: ({band_lo:.12f}, {band_hi:.12f}]")
    print(f"  4*delta = {GAP:.6E}")
    print(f"  N_occ >= cells in that range = {cells} = 2^"
          f"{(Decimal(cells).ln() / LN2):.4f}")
    print(f"  depth-91 approximation error = {depth_error:.6E} = 2^"
          f"{(depth_error.ln() / LN2):.2f}  (must be << 4*delta)")
    print(f"  Lemma C floor on leaves = N_occ/2 = 2^"
          f"{(Decimal(cells // 2).ln() / LN2):.4f}  vs door ceiling 2^64.44")

    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    out.mkdir(parents=True, exist_ok=True)
    (out / "ifs_interval.json").write_text(
        json.dumps(
            {
                "alphabet": [f"k={m['k']},e={m['e']}" for m in maps],
                "hull": [str(lo), str(hi)],
                "covers": covers,
                "gaps": gaps,
                "overlap_margins": [str(m) for m in margins],
                "band_range": [str(band_lo), str(band_hi)],
                "gap_4delta": str(GAP),
                "N_occ_lower_bound": str(cells),
                "log2_N_occ": str(Decimal(cells).ln() / LN2),
                "depth91_error": str(depth_error),
            },
            indent=2,
        )
        + "\n"
    )
    # exit-determining quoted rows: the covering verdict AND the page's
    # occupancy count (the depth-91 error row is the REFUTED absorbing-tail
    # bound -- printed for the record, deliberately NOT a passing gate; see
    # the page's Lemma D verdict block)
    quoted_ok = (cells == 1200537821090292886602)
    if not quoted_ok:
        print(f"  QUOTED-ROW CHECK: FAIL -- cells {cells} != page's "
              f"1200537821090292886602")
    sys.exit(0 if (covers and quoted_ok) else 1)
