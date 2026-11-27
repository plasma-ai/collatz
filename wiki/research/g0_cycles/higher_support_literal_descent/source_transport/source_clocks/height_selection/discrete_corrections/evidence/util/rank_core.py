"""Exact greatest feasible drop under rank and adjacent-edge constraints.

The modular admission condition is intentionally not part of this closure.
It is checked separately, including a concrete empty intersection example.
"""

import json
from fractions import Fraction
from itertools import product

from sympy import Matrix

from check_arithmetic import cycle, need
from lattice_envelope import actual_word
from integral_relaxation import binary_corners, weights

from output_paths import OUTPUT_DIR as OUT


def context(e, m, b, p):
    k = len(e)
    L = Matrix.zeros(k, k)
    for i, a in enumerate(e):
        L[i, i] -= m
        L[i, (i + 1) % k] += 2**a
    G = b * L.inv()
    gg = [[Fraction(G[i, j]) for j in range(k)] for i in range(k)]
    need(all(a > 0 for row in gg for a in row), 'positive Green inverse')
    return {
        'k': k,
        'e': e,
        'm': m,
        'b': b,
        'p': p,
        'G': gg,
        'M': max(cycle(e, m, b)),
        'v0': [e[i] + p[(i + 1) % k] - p[i] for i in range(k)],
    }


def margins(ctx, t):
    k, p, G, M = ctx['k'], ctx['p'], ctx['G'], ctx['M']
    q = [Fraction(2) ** (p[i] - t[i]) for i in range(k)]
    R = [sum(G[i][j] * q[j] for j in range(k)) for i in range(k)]
    return [M * q[i] - R[i] for i in range(k)]


def feasible(ctx, t):
    k, v0 = ctx['k'], ctx['v0']
    return (
        all(v0[i] + t[i] - t[(i + 1) % k] >= 1 for i in range(k))
        and min(margins(ctx, t)) > 0
    )


def greatest(ctx, cap):
    u, trace = list(cap), []
    k, v0 = ctx['k'], ctx['v0']
    while True:
        changed = False
        for i in range(k):
            j = (i + 1) % k
            ceiling = v0[i] + u[i] - 1
            if u[j] > ceiling:
                trace.append(
                    {
                        'reason': 'edge',
                        'from': i,
                        'coordinate': j,
                        'old': u[j],
                        'new': ceiling,
                    }
                )
                u[j] = ceiling
                if u[j] < 0:
                    return None, trace
                changed = True
                break
        if changed:
            continue
        mm = margins(ctx, u)
        bad = next((i for i, margin in enumerate(mm) if margin <= 0), None)
        if bad is None:
            need(feasible(ctx, u), 'greatest fixed point is feasible')
            return tuple(u), trace
        trace.append(
            {
                'reason': 'rank',
                'coordinate': bad,
                'old': u[bad],
                'new': u[bad] - 1,
                'margin': str(mm[bad]),
            }
        )
        u[bad] -= 1
        if u[bad] < 0:
            return None, trace


def audit_small(e, m, b, p, width):
    ctx = context(e, m, b, p)
    drops = list(product(range(width + 1), repeat=len(e)))
    good = [t for t in drops if feasible(ctx, t)]
    checked = 0
    for cap in drops:
        candidates = [t for t in good if all(a <= z for a, z in zip(t, cap))]
        got, _ = greatest(ctx, cap)
        if candidates:
            want = tuple(max(t[i] for t in candidates) for i in range(len(e)))
            need(want in candidates and got == want, 'complete greatest-core audit')
        else:
            need(got is None, 'complete empty-core audit')
        checked += 1
    return {
        'source': e,
        'm': m,
        'b': b,
        'base': p,
        'width': width,
        'candidate_drops': len(drops),
        'feasible_drops': len(good),
        'all_caps_checked': checked,
    }


def main():
    audits = [
        audit_small((1, 3, 3), 5, 1, (2, 3, 2), 2),
        audit_small((1, 1, 5), 5, 1, (2, 3, 4), 2),
        audit_small((1, 2), 3, -1, (2, 2), 2),
        audit_small((1, 2, 1, 2, 1, 3), 3, 59, (1,) * 6, 1),
    ]
    e = actual_word(347, 3, 5)
    hard = []
    for width in (1, 2, 3):
        ctx = context(e, 3, 5, (width,) * len(e))
        got, trace = greatest(ctx, (width,) * len(e))
        hard.append(
            {
                'width': width,
                'greatest_drop': got,
                'trace': trace,
                'rank_margins': None
                if got is None
                else list(map(str, margins(ctx, got))),
            }
        )
    # Complete endpoint-rank counterexample: the rank/edge family is closed
    # under coordinatewise maximum, but admission misses it entirely.
    ctx = context((1, 3, 3), 5, 1, (2, 3, 2))
    valid = [t for t in product((0, 1), repeat=3) if feasible(ctx, t)]
    admissions = binary_corners((1, 3, 3), 5, 1, (2, 3, 2))['admitted_corners']
    need(
        all(tuple(r['drop']) not in valid for r in admissions),
        'rank-admission disjointness',
    )
    for t in valid:
        for s in valid:
            need(
                tuple(max(a, b) for a, b in zip(t, s)) in valid,
                'rank family maximum closure',
            )
    # The accepted two-level records supply endpoint-free replays of all
    # intermediate min paths. This test reads outputs but regenerates values.
    path_records = []
    for rec in json.loads((OUT / 'coupled_levels.json').read_text()):
        if 'rank' not in rec:
            continue
        ctx = context(tuple(rec['source']), rec['m'], rec['b'], tuple(rec['base']))
        t = rec['drop']
        base_margins = margins(ctx, [0] * len(t))
        # The theorem assumes both endpoints satisfy the strict rank guard.
        if min(base_margins) <= 0:
            continue
        rows = []
        for level in (0, 1, 2):
            drop = tuple(max(a - level, 0) for a in t)
            need(feasible(ctx, drop), 'rank-preserving tropical minimum path')
            qq = [Fraction(2) ** (ctx['p'][i] - drop[i]) for i in range(len(t))]
            W = weights(ctx['e'], ctx['m'])
            mm = margins(ctx, drop)
            rows.append(
                {
                    'level': level,
                    'drop': drop,
                    'minimum_margin': str(min(mm)),
                    'maximum': str(
                        max(ctx['M'] - mm[i] / qq[i] for i in range(len(t)))
                    ),
                    'carry_residue': str(
                        sum(W[i] * qq[i] for i in range(len(t))) % rec['modulus']
                    ),
                }
            )
        path_records.append({'name': rec['name'], 'path': rows})
    out = {
        'complete_small_audits': audits,
        'native_source_cores': hard,
        'least_five_rank_family': valid,
        'least_five_admitted_masks': [r['drop'] for r in admissions],
        'strict_endpoint_min_paths': path_records,
    }
    (OUT / 'rank_core.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        json.dumps(
            {
                'audits': audits,
                'native_core_widths': [r['width'] for r in hard],
                'least_five_rank_family': valid,
                'min_paths': len(path_records),
            },
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
