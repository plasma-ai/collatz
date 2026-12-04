"""Exact finite tests of current/next-depth weight cones.

No stochastic model is used: these are rational maxima over explicitly
specified positive weights. The coefficient tables are actual full futures.
"""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import json

from locations import OUTPUT as HERE


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def collect(obj, ell):
    cells = defaultdict(dict)
    for prefix, r, d, w, *a in obj['profiles'][ell]['phase_rows']:
        if r in (8, 12):
            cells[prefix][r, d] = (w, a)
    return {p: c for p, c in cells.items() if any(w * a[0] for w, a in c.values())}


def bound(c, h, current_kappa, next_kappa):
    """Sharp ratio max over the closed product cone, by its vertices."""
    need(set(c) == set(product((8, 12), (2, 3))), 'four populated states')
    parent = {r: c[r, 2][1][0] for r in (8, 12)}
    need(all(c[r, 2][1][0] == c[r, 3][1][0] for r in (8, 12)), 'parent phase')
    candidates = []
    for t, v8, v12 in product(
        (1 / current_kappa, current_kappa),
        (1 / (1 + next_kappa), next_kappa / (1 + next_kappa)),
        (1 / (1 + next_kappa), next_kappa / (1 + next_kappa)),
    ):
        denom = t * parent[8] + parent[12]
        if denom == 0:
            continue
        num = t * (v8 * c[8, 2][1][h] + (1 - v8) * c[8, 3][1][h])
        num += v12 * c[12, 2][1][h] + (1 - v12) * c[12, 3][1][h]
        candidates.append((num / denom, [str(x) for x in (t, v8, v12)]))
    return max(candidates)


def actual(c):
    currents = {r: c[r, 2][0] + c[r, 3][0] for r in (8, 12)}
    return (
        Q(currents[8], currents[12]),
        Q(c[8, 2][0], c[8, 3][0]),
        Q(c[12, 2][0], c[12, 3][0]),
    )


objects = [json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)]
out = []
for kappa, nxt in ((Q(2), Q(3)), (Q(3, 2), Q(5, 2)), (Q(2), Q(5, 2)), (Q(3), Q(3))):
    tests = failures = outside = 0
    first = None
    worst = (Q(0), {})
    for ell in range(12):
        cs = [collect(o, ell) for o in objects]
        for ap, ac in cs[0].items():
            for bp, bc in cs[1].items():
                tests += 1
                limits = [bound(c, 3, kappa, nxt) for c in (ac, bc)]
                ratio = 27 * limits[0][0] * limits[1][0]
                vals = [actual(c) for c in (ac, bc)]
                inside = all(
                    1 / kappa <= v[0] <= kappa
                    and all(1 / nxt <= w <= nxt for w in v[1:])
                    for v in vals
                )
                outside += not inside
                witness = dict(
                    ell=ell,
                    prefixes=[ap, bp],
                    ratio=str(ratio),
                    actual=[[str(v) for v in row] for row in vals],
                    extremizers=[v[1] for v in limits],
                    actual_in_cone=inside,
                )
                if ratio > worst[0]:
                    worst = (ratio, witness)
                if ratio > 1:
                    failures += 1
                    if first is None:
                        first = witness
    out.append(
        dict(
            current_kappa=str(kappa),
            next_kappa=str(nxt),
            tests=tests,
            failures=failures,
            actual_outside_cone=outside,
            first_failure=first,
            worst=worst[1],
        )
    )
(HERE / 'weight_cone_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
