#!/usr/bin/env python3
"""Independent census + the vacuity/null control for the coverage predicate.

Written from the stated rules, not from the attack driver.  Two jobs:

1.  Rebuild the A,K <= 12 census independently (conductors, <2>-coset minima,
    the 8mI < D target set, the grave's disclosed planted box) and confirm the
    baseline numbers 144 / 136 / 1126 / 317 / 27 and the first witness.

2.  Run the control the coverage claim needs.  The claim's
    "covered" predicate is: the target minimum m lies in the SAME <2,3>-coset
    as some defect-word residue rho(w') (or its negative).  The number of
    <2,3>-cosets of units mod D is J = phi(D)/|<2,3>|, and J is small at many
    grid conductors (J = 2 at five of the 27 unplanted conductors).  So the
    predicate may be satisfied for *every* unit residue mod D, in which case it
    says nothing about minimality.  The control measures exactly that:

    * how many of the J cosets the depth-<=n formal supply occupies (plus,
      twin, pooled);
    * the coverage rate on the target set (small minima, 8mI < D) versus the
      coverage rate on the COMPLEMENT (nonprincipal <2>-coset minima with
      8mI >= D) and versus a deterministic sample of arbitrary unit residues.

    If the rates agree, the "classification" does not discriminate small coset
    minima from arbitrary residues, and the finite cover carries no information
    about the windowed minimum.

Exit code reports only internal consistency; every number is printed.
"""

from __future__ import annotations

import argparse
import json
import math

from itertools import combinations, product
from pathlib import Path

PLANT_V_MAX, PLANT_A_MAX, PLANT_B_MAX = 24, 40, 26


def planted_box() -> set[int]:
    """{3^v |2^a - 3^b|} over the grave's disclosed exponent box."""
    out: set[int] = set()
    for a in range(PLANT_A_MAX + 1):
        for b in range(PLANT_B_MAX + 1):
            base = abs(2**a - 3**b)
            if base == 0:
                continue
            for v in range(PLANT_V_MAX + 1):
                out.add(base * 3**v)
    return out


def lower_mechanical(a: int, k: int) -> tuple[int, ...]:
    """K letters summing to A: e_i = floor((i+1)A/K) - floor(iA/K)."""
    return tuple((i + 1) * a // k - i * a // k for i in range(k))


def rho(word: tuple[int, ...], d: int) -> int:
    """rho(w) = sum_i 3^(q-1-i) 2^(h_i), h_i the i-th prefix height, mod d.

    Negative prefix heights use the modular inverse of 2 (d is odd), which is
    exactly the formal-Laurent reading, scope "formal".
    """
    q = len(word)
    inv2 = pow(2, -1, d)
    total = 0
    height = 0
    for i, letter in enumerate(word):
        two = pow(2, height, d) if height >= 0 else pow(inv2, -height, d)
        total = (total + pow(3, q - 1 - i, d) * two) % d
        height += letter
    return total


def two_coset_minima(d: int) -> tuple[list[int], int, int]:
    """Least element of every <2>-coset of units mod d; also phi and ord_d(2)."""
    order = 1
    value = 2 % d
    while value != 1:
        value = value * 2 % d
        order += 1
    seen = bytearray(d)
    minima = []
    phi = 0
    for x in range(1, d):
        if math.gcd(x, d) != 1:
            continue
        phi += 1
        if seen[x]:
            continue
        minima.append(x)
        v = x
        for _ in range(order):
            seen[v] = 1
            v = v * 2 % d
    assert phi % order == 0
    assert len(minima) == phi // order
    return minima, phi, order


def u_coset_labels(d: int) -> tuple[list[int], int]:
    """Label every unit residue by its <2,3>-coset; return labels array, J.

    labels[x] = canonical (least) representative of x*<2,3>; 0 for non-units.
    """
    labels = [0] * d
    j = 0
    # Generate <2,3> once by closure under multiplication by 2 and 3.
    group = {1}
    frontier = [1]
    while frontier:
        nxt = []
        for g in frontier:
            for gen in (2, 3):
                h = g * gen % d
                if h not in group:
                    group.add(h)
                    nxt.append(h)
        frontier = nxt
    for seed in range(1, d):
        if math.gcd(seed, d) != 1 or labels[seed]:
            continue
        j += 1
        for g in group:
            labels[seed * g % d] = seed
    return labels, j


def supply_by_depth(cells, d, max_defects=3):
    """{n: set of <2,3>-coset labels hit} for the plus lane, and for twin.

    Formal scope: every signed seam configuration on every rotation of the
    lower mechanical word, rho evaluated in Z/dZ (negative heights via inv2).
    """
    labels, j = u_coset_labels(d)
    plus = {n: set() for n in range(max_defects + 1)}
    twin = {n: set() for n in range(max_defects + 1)}
    for a, k in cells:
        base = lower_mechanical(a, k)
        assert len(base) == k and sum(base) == a
        for n in range(min(max_defects, k) + 1):
            for seams in combinations(range(k), n):
                for signs in product((-1, 1), repeat=n):
                    word = list(base)
                    for s, sg in zip(seams, signs, strict=True):
                        word[(s - 1) % k] += sg
                        word[s] -= sg
                    for rot in range(k):
                        w = tuple(word[rot:] + word[:rot])
                        r = rho(w, d)
                        if math.gcd(r, d) != 1:
                            continue
                        plus[n].add(labels[r])
                        twin[n].add(labels[(-r) % d])
    # Cumulative: depth <= n.
    for n in range(1, max_defects + 1):
        plus[n] |= plus[n - 1]
        twin[n] |= twin[n - 1]
    return labels, j, plus, twin


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=12)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    box = planted_box()
    by_d: dict[int, list[tuple[int, int]]] = {}
    for a in range(1, args.limit + 1):
        for k in range(1, args.limit + 1):
            by_d.setdefault(abs(2**a - 3**k), []).append((a, k))

    # --- leg 1: independent baseline -------------------------------------
    all_targets = 0
    unplanted = 0
    unplanted_ds: set[int] = set()
    first_unplanted = None
    per_d: dict[int, dict] = {}
    for d in sorted(x for x in by_d if x > 1):
        assert math.gcd(d, 6) == 1, d
        minima, phi, ord2 = two_coset_minima(d)
        index = phi // ord2
        targets = [m for m in minima if m != 1 and 8 * m * index < d]
        others = [m for m in minima if m != 1 and 8 * m * index >= d]
        all_targets += len(targets)
        unp = [m for m in targets if m not in box]
        unplanted += len(unp)
        if unp:
            unplanted_ds.add(d)
        per_d[d] = {
            "cells": by_d[d],
            "phi": phi,
            "ord2": ord2,
            "I": index,
            "targets": targets,
            "nontargets": others,
            "unplanted": unp,
        }
    for d in sorted(unplanted_ds):
        for m in per_d[d]["unplanted"]:
            if first_unplanted is None or (m, d) < first_unplanted:
                first_unplanted = (m, d)
    baseline = {
        "ordered_pairs": args.limit**2,
        "unique_d_gt_1": sum(1 for x in by_d if x > 1),
        "d1_pairs": by_d.get(1, []),
        "target_events": all_targets,
        "box_unplanted_events": unplanted,
        "box_unplanted_conductors": len(unplanted_ds),
        "first_box_unplanted": (
            {"minimum": first_unplanted[0], "D": first_unplanted[1],
             "I": per_d[first_unplanted[1]]["I"]}
            if first_unplanted else None
        ),
    }
    print("== leg 1: independent baseline ==")
    print(json.dumps(baseline, sort_keys=True))

    # --- leg 2: vacuity + null control -----------------------------------
    print()
    print("== leg 2: vacuity of the <2,3>-coset coverage predicate ==")
    print(
        f"{'D':>8} {'I':>5} {'J':>5} "
        f"{'occ+<=3':>8} {'occT<=3':>8} {'occPool':>8} {'J==pool':>8} "
        f"{'tgt':>4} {'tgtCov':>7} {'oth':>5} {'othCov':>7} "
        f"{'unp':>4} {'unpCov':>7}"
    )
    rows = []
    for d in sorted(unplanted_ds):
        info = per_d[d]
        labels, j, plus, twin = supply_by_depth(info["cells"], d)
        pool = plus[3] | twin[3]
        cov_t = sum(1 for m in info["targets"] if labels[m] in pool)
        cov_o = sum(1 for m in info["nontargets"] if labels[m] in pool)
        cov_u = sum(1 for m in info["unplanted"] if labels[m] in pool)
        row = {
            "D": d,
            "cells": info["cells"],
            "I": info["I"],
            "J_u_cosets": j,
            "occupied_plus_le3": len(plus[3]),
            "occupied_twin_le3": len(twin[3]),
            "occupied_pooled_le3": len(pool),
            "pooled_is_everything": len(pool) == j,
            "targets": len(info["targets"]),
            "targets_covered": cov_t,
            "nontargets": len(info["nontargets"]),
            "nontargets_covered": cov_o,
            "unplanted": len(info["unplanted"]),
            "unplanted_covered": cov_u,
        }
        rows.append(row)
        print(
            f"{d:>8} {info['I']:>5} {j:>5} "
            f"{len(plus[3]):>8} {len(twin[3]):>8} {len(pool):>8} "
            f"{str(len(pool) == j):>8} "
            f"{len(info['targets']):>4} {cov_t:>7} "
            f"{len(info['nontargets']):>5} {cov_o:>7} "
            f"{len(info['unplanted']):>4} {cov_u:>7}"
        )

    tot_t = sum(r["targets"] for r in rows)
    tot_tc = sum(r["targets_covered"] for r in rows)
    tot_o = sum(r["nontargets"] for r in rows)
    tot_oc = sum(r["nontargets_covered"] for r in rows)
    tot_u = sum(r["unplanted"] for r in rows)
    tot_uc = sum(r["unplanted_covered"] for r in rows)
    vac = sum(1 for r in rows if r["pooled_is_everything"])
    print()
    print(f"conductors where pooled depth<=3 supply occupies ALL J cosets: "
          f"{vac}/{len(rows)}")
    print(f"small targets (8mI<D)      covered: {tot_tc}/{tot_t} "
          f"= {tot_tc / tot_t:.4f}")
    print(f"non-targets (8mI>=D)       covered: {tot_oc}/{tot_o} "
          f"= {tot_oc / tot_o:.4f}")
    print(f"box-unplanted small minima covered: {tot_uc}/{tot_u} "
          f"= {tot_uc / tot_u:.4f}")
    print()
    print("READ: if the non-target rate matches the target rate, the predicate")
    print("does not discriminate small coset minima from arbitrary residues.")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(
            {"baseline": baseline, "vacuity_rows": rows,
             "totals": {
                 "conductors": len(rows),
                 "all_cosets_occupied_conductors": vac,
                 "targets": tot_t, "targets_covered": tot_tc,
                 "nontargets": tot_o, "nontargets_covered": tot_oc,
                 "unplanted": tot_u, "unplanted_covered": tot_uc,
             }},
            indent=2, sort_keys=True,
        )
        + "\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
