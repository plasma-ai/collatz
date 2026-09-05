#!/usr/bin/env python3
"""The rung-domain occupancy probe: the coverage predicate at the actual L568 rungs.

The kill of the defect-supply classification (see the obstruction draft) leaves
exactly one fundable version of the B-DOMAIN question:

    On L568's RECURSIVE DOMAIN -- the rung conductors themselves, not the
    all-cell calibration grid -- is the bounded-defect supply NON-surjective on
    the <2>-coset class space?  Only there can a coverage statement carry
    information.

This probe answers it at every rung whose conductor is small enough to partition
exactly.  For each rung (A,K) with D = |2^A - 3^K|:

  * I  = number of <2>-cosets of units mod D  (= phi(D)/ord_D(2));
  * the depth-n formal defect supply on the RUNG word (seam moves on all
    rotations of w(A,K)), n = 0..3, and how many of the I classes it occupies,
    per sign lane and pooled;
  * the first depth at which the pooled supply becomes surjective;
  * coverage of the coset minima below D/(8I) versus the non-target minima --
    the same null control that killed the grid claim.

Exit 0 reports internal consistency only; every count is printed.
"""

from __future__ import annotations

import argparse
import json
import math

from itertools import combinations, product
from pathlib import Path

RUNGS = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]


def lower_mech(a, k):
    return tuple((i + 1) * a // k - i * a // k for i in range(k))


def factorise(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def rho_mod(word, d, inv2):
    q = len(word)
    h = 0
    out = 0
    for i, e in enumerate(word):
        two = pow(2, h, d) if h >= 0 else pow(inv2, -h, d)
        out = (out + pow(3, q - 1 - i, d) * two) % d
        h += e
    return out


def two_coset_structure(d):
    """labels[x] = least element of x<2>; also minima list, phi, ord_d(2)."""
    ord2 = 1
    v = 2 % d
    while v != 1:
        v = v * 2 % d
        ord2 += 1
    phi = 1
    for p, e in factorise(d).items():
        phi *= (p - 1) * p ** (e - 1)
    labels = {}
    minima = []
    seen = bytearray(d)
    for x in range(1, d):
        if seen[x] or math.gcd(x, d) != 1:
            continue
        minima.append(x)
        y = x
        for _ in range(ord2):
            seen[y] = 1
            labels[y] = x
            y = y * 2 % d
    assert phi == len(minima) * ord2, (d, phi, len(minima), ord2)
    return labels, minima, phi, ord2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-modulus", type=int, default=10**7)
    ap.add_argument("--max-defects", type=int, default=3)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    rows = []
    print(f"{'rung':>11} {'D':>10} {'I':>6} {'-1inH':>6} "
          f"{'occ n=0':>8} {'occ n=1':>8} {'occ n=2':>8} {'occ n=3':>8} "
          f"{'surj@':>6} {'tgt':>4} {'tCov':>5} {'oth':>6} {'oCov':>6}")
    for a, k in RUNGS:
        d = abs(2**a - 3**k)
        if d <= 1:
            print(f"{str((a,k)):>11} {d:>10}   -- degenerate conductor, skipped")
            rows.append({"rung": [a, k], "D": d, "skipped": "D<=1"})
            continue
        if d > args.max_modulus:
            print(f"{str((a,k)):>11} {d:>10}   -- modulus too large to "
                  f"partition exactly, NOT TESTED")
            rows.append({"rung": [a, k], "D": d, "skipped": "modulus too large"})
            continue
        assert math.gcd(d, 6) == 1
        inv2 = pow(2, -1, d)
        labels, minima, phi, ord2 = two_coset_structure(d)
        index = len(minima)
        base = lower_mech(a, k)
        occ_plus = {n: set() for n in range(args.max_defects + 1)}
        occ_twin = {n: set() for n in range(args.max_defects + 1)}
        for n in range(min(args.max_defects, k) + 1):
            for seams in combinations(range(k), n):
                for signs in product((-1, 1), repeat=n):
                    word = list(base)
                    for s, sg in zip(seams, signs, strict=True):
                        word[(s - 1) % k] += sg
                        word[s] -= sg
                    for rot in range(k):
                        w = tuple(word[rot:] + word[:rot])
                        r = rho_mod(w, d, inv2)
                        if math.gcd(r, d) != 1:
                            continue
                        occ_plus[n].add(labels[r])
                        occ_twin[n].add(labels[(-r) % d])
        for n in range(1, args.max_defects + 1):
            occ_plus[n] |= occ_plus[n - 1]
            occ_twin[n] |= occ_twin[n - 1]
        pooled = {n: occ_plus[n] | occ_twin[n] for n in occ_plus}
        surj_at = next((n for n in sorted(pooled) if len(pooled[n]) == index), None)
        targets = [m for m in minima if m != 1 and 8 * m * index < d]
        others = [m for m in minima if m != 1 and 8 * m * index >= d]
        top = pooled[args.max_defects]
        t_cov = sum(1 for m in targets if labels[m] in top)
        o_cov = sum(1 for m in others if labels[m] in top)
        minus_in_h = labels.get(d - 1) == 1
        row = {"rung": [a, k], "D": d, "phi": phi, "ord2": ord2, "I": index,
               "minus_one_in_H": minus_in_h,
               "occupied_pooled": {n: len(pooled[n]) for n in pooled},
               "occupied_plus": {n: len(occ_plus[n]) for n in occ_plus},
               "occupied_twin": {n: len(occ_twin[n]) for n in occ_twin},
               "surjective_at_depth": surj_at,
               "targets": len(targets), "targets_covered": t_cov,
               "nontargets": len(others), "nontargets_covered": o_cov}
        rows.append(row)
        print(f"{str((a,k)):>11} {d:>10} {index:>6} {str(minus_in_h):>6} "
              f"{len(pooled[0]):>8} {len(pooled[1]):>8} {len(pooled[2]):>8} "
              f"{len(pooled[3]):>8} {str(surj_at):>6} "
              f"{len(targets):>4} {t_cov:>5} {len(others):>6} {o_cov:>6}")

    tested = [r for r in rows if "skipped" not in r]
    print()
    print(f"rungs tested exactly: {len(tested)}/{len(RUNGS)}; "
          f"not tested (modulus too large): "
          f"{sum(1 for r in rows if r.get('skipped') == 'modulus too large')}; "
          f"degenerate: {sum(1 for r in rows if r.get('skipped') == 'D<=1')}")
    surj = [r for r in tested if r["surjective_at_depth"] is not None]
    print(f"rungs where the pooled depth<=3 supply is SURJECTIVE on the "
          f"<2>-coset space: {len(surj)}/{len(tested)}")
    for r in surj:
        print(f"    {tuple(r['rung'])}: surjective already at depth "
              f"{r['surjective_at_depth']} (I = {r['I']})")
    ns = [r for r in tested if r["surjective_at_depth"] is None]
    if ns:
        print(f"rungs where it is NOT surjective (a coverage statement could "
              f"carry information):")
        for r in ns:
            print(f"    {tuple(r['rung'])}: I = {r['I']}, occupied "
                  f"{r['occupied_pooled'][max(r['occupied_pooled'])]}; "
                  f"targets {r['targets_covered']}/{r['targets']}, "
                  f"non-targets {r['nontargets_covered']}/{r['nontargets']}")
    else:
        print("VERDICT: no tested rung leaves the predicate any discriminating")
        print("power -- the reframed B-DOMAIN dies on the same mechanism as the")
        print("grid claim, at the recursive domain itself.")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps({"rows": rows}, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
