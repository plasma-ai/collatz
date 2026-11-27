"""First test of two/three-event elimination with the complete original pair."""

from __future__ import annotations

from itertools import combinations
from math import gcd

from util.finite_shadows import complete, need, tail, v2


def run(seed):
    ob = complete(seed)
    out = []
    for h in (0, 3, 6):
        events = []
        selected_N = None
        for N in list(range(16, len(ob['z']) - 7, 16)) + [len(ob['z']) - 7]:
            candidate = []
            for t in range(N):
                J = ob['ell'][t] - h
                if J < 1:
                    continue
                M = 3**J
                f = tail(ob, t, N)
                k = M - ob['z'][t] % M
                if not k <= f < M:
                    continue
                q = (ob['z'][t] + k) // M
                A = 3 ** (ob['O'][t] - J)
                B = (ob['E'][t] + 2**t * k) // M
                need(A * ob['z'][0] + B == 2**t * q, 'complete boundary certificate')
                need(A > 0 and B > 0, 'boundary certificate positive coefficients')
                g = gcd(A, B)
                candidate.append(
                    dict(t=t, J=J, k=k, f=f, q=q, A=A, B=B, primitive=(A // g, B // g))
                )
            if len(candidate) > len(events):
                events = candidate[:40]
                selected_N = N
            if len(events) >= 12:
                break
        checked = equal = 0
        triple = None
        for a, b in combinations(events, 2):
            D = b['t'] - a['t']
            dO = ob['O'][b['t']] - ob['O'][a['t']]
            left = 2**D * b['q'] * 3 ** b['J'] - 3 ** (dO + a['J']) * a['q']
            right = 3**dO * (a['f'] - a['k']) - 2**D * (b['f'] - b['k'])
            need(left == right, 'two-event relation')
            determinant = a['A'] * b['B'] - b['A'] * a['B']
            need(
                (left == 0) == (determinant == 0),
                'same cluster iff complete pairs proportional',
            )
            if left == 0:
                need(a['q'] % 2**D == 0, 'cluster divisibility')
                need(
                    a['primitive'] == b['primitive'],
                    'one primitive boundary pair per cluster',
                )
                need(
                    a['t'] + v2(a['q']) == b['t'] + v2(b['q']),
                    'one primitive precision per boundary cluster',
                )
                AA = 2**D * a['A'] - b['A']
                BB = 2**D * (a['B'] - 2 ** a['t']) - (b['B'] - 2 ** b['t'])
                need(2**D * a['B'] - b['B'] == BB, 'sum-zero boundary offsets cancel')
                need(AA != 0, 'distinct cluster starts give a sourceful difference')
                gg = gcd(AA, BB)
                pp = (AA // gg, BB // gg)
                need(
                    pp == a['primitive'] or tuple(-v for v in pp) == a['primitive'],
                    'full original quotient pair keeps exactly the cluster primitive image',
                )
                equal += 1
            else:
                need(
                    3 ** min(b['J'], dO + a['J']) <= abs(right),
                    'nonzero 3-adic separation',
                )
            checked += 1
        for rows in combinations(events[:40], 3):
            coeff = []
            for i, j in ((1, 2), (2, 0), (0, 1)):
                coeff.append(rows[i]['A'] * rows[j]['B'] - rows[j]['A'] * rows[i]['B'])
            if not any(coeff):
                continue
            need(
                sum((c * r['A'] for c, r in zip(coeff, rows))) == 0,
                'three-event source eliminated',
            )
            need(
                sum((c * r['B'] for c, r in zip(coeff, rows))) == 0,
                'three-event constant also eliminated',
            )
            need(
                sum((c * 2 ** r['t'] * r['q'] for c, r in zip(coeff, rows))) == 0,
                'same-index evaluation is zero',
            )
            gg = gcd(*coeff)
            triple = dict(
                times=[r['t'] for r in rows],
                pairs=[[str(r['A']), str(r['B'])] for r in rows],
                relation=[str(c // gg) for c in coeff],
                full_pair=[0, 0],
            )
            break
        out.append(
            dict(
                refinement=h,
                horizon=selected_N,
                events=len(events),
                pairs_checked=checked,
                equal_primitive_pairs=equal,
                zero_pair_triple=triple,
            )
        )
    return dict(seed=str(seed), cases=out)
