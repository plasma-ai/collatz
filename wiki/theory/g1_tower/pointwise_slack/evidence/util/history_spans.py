"""Exact owned arithmetic checks; finite scope is stated on the evidence page."""

from __future__ import annotations

import json
import math

import gmpy2 as gp
from gmpy2 import mpz

from .history_common import ASSETS, lg, out23, v2
from .history_pairs import prefix_data
from .history_support import check as _check


def score(terms):
    _check(sum(terms) == 0, 'history_spans: sum(terms) == 0')
    if any((t == 0 for t in terms)):
        return dict(zero=True)
    div = gp.gcd(gp.gcd(terms[0], terms[1]), terms[2])
    z = [t // div for t in terms]
    H = max((abs(t) for t in z))
    Qall = math.prod((out23(t) for t in z))
    apos = False if Qall >= H else bool(H**99 > Qall**100)
    vals = [v2(t) for t in z]
    s = max(vals)
    omit = vals.index(s)
    rest = [t for k, t in enumerate(z) if k != omit]
    Q = math.prod((out23(t) for t in rest))
    Hdy = max((abs(t) for t in rest))
    dpos = False if Q >= mpz(1) << s else bool(mpz(1) << 100 * s > Q**100 * Hdy)
    return dict(
        zero=False,
        all_gain=0.99 * lg(H) - lg(Qall),
        all_positive=apos,
        dyadic_gain=s - lg(Q) - 0.01 * lg(Hdy),
        dyadic_positive=dpos,
        log_gcd=lg(div),
        logH=lg(H),
        logQall=lg(Qall),
    )


def coarse_cycles():
    raw = json.loads((ASSETS / 'floor_cycle_controls.json').read_text())
    for x in raw:
        m = mpz(x['start_bank'])
        edges = []
        for D, K in x['edges_D_K']:
            num = mpz(3) ** D * m
            nxt = num + (mpz(1) << K) - 1 >> K
            C = (nxt << K) - num
            _check(
                C > 0 and C**1000 <= mpz(1) << 951 * K,
                'history_spans: C > 0 and C ** 1000 <= mpz(1) << 951 * K',
            )
            edges.append((D, K, C))
            m = nxt
        _check(m == x['start_bank'], "history_spans: m == x['start_bank']")
        yield ('cycle_' + str(x['minimum_K']), mpz(x['start_bank']), edges)


def analyse(name, M, edges):
    m, B, E, p = prefix_data(M, edges)
    n = len(edges)
    levels = [
        None if j == 0 or m[j] == M else B[j] + v2(m[j] - M) for j in range(n + 1)
    ]
    collisions = [
        (i, j)
        for i in range(1, n)
        for j in range(i + 1, n + 1)
        if levels[i] is not None and levels[i] == levels[j]
    ]
    reversals = [
        (i, i + 1)
        for i in range(1, n)
        if levels[i] is not None
        and levels[i + 1] is not None
        and (levels[i] > levels[i + 1])
    ]
    for i, j in collisions + reversals:
        _check(
            B[j] - B[i] <= v2(m[i] - M) - 1,
            'history_spans: B[j] - B[i] <= v2(m[i] - M) - 1',
        )
        _check(
            mpz(1) << B[j] - B[i] + 1 <= abs(m[i] - M),
            'history_spans: mpz(1) << B[j] - B[i] + 1 <= abs(m[i] - M)',
        )
    triples = {(i, i + 1, i + 2) for i in range(1, n - 1)}
    triples |= {(1, j, j + 1) for j in range(2, n)}
    chain_rows = []
    pairs = set(collisions + reversals)
    for scale in (2, 4, 16, 60):
        chain = [1]
        for j in range(2, n + 1):
            if B[j] >= scale * B[chain[-1]]:
                chain.append(j)
        if chain[-1] != n:
            chain.append(n)
        pairs |= set(zip(chain, chain[1:]))
        triples |= set(zip(chain, chain[1:], chain[2:]))
        chain_rows.append(dict(scale=scale, cuts=chain))
    cache = {}

    def joining(i, j):
        if (i, j) not in cache:
            ai, aj = (p[i], p[j])
            u = ai['qr'] * (aj['n'] << B[j] - B[i])
            v = -aj['qr'] * ai['n']
            J = u + v
            _check(
                ai['qr'] * aj['pr'] - ai['pr'] * aj['qr'] == J << B[i],
                "history_spans: ai['qr'] * aj['pr'] - ai['pr'] * aj['qr'] == J << B[i]",
            )
            cache[i, j] = (J, score([u, v, -J]))
        return cache[i, j]

    pair_rows = [dict(i=i, j=j, **joining(i, j)[1]) for i, j in sorted(pairs)]
    triple_rows = []
    for i, j, k in sorted(triples):
        Jij, _ = joining(i, j)
        Jik, _ = joining(i, k)
        Jjk, _ = joining(j, k)
        coeffs = [Jjk << B[j] - B[i], -Jik, Jij]
        gcoef = gp.gcd(gp.gcd(coeffs[0], coeffs[1]), coeffs[2])
        coef_height = max((abs(a // gcoef) for a in coeffs)) if gcoef else mpz(1)
        one = dict(
            i=i,
            j=j,
            k=k,
            log_coefficient_height=lg(coef_height),
            zero_coefficients=sum((a == 0 for a in coeffs)),
        )
        for coord in ('qr', 'pr'):
            one[coord] = score(
                [coeffs[t] * p[h][coord] for t, h in enumerate((i, j, k))]
            )
        one['source_projection'] = score(
            [Jjk * p[i]['n'], -Jik * p[j]['n'], Jij * p[k]['n'] << B[k] - B[j]]
        )
        triple_rows.append(one)
    for chain in chain_rows:
        rows = [joining(i, j)[1] for i, j in zip(chain['cuts'], chain['cuts'][1:])]
        chain['zero'] = sum((r['zero'] for r in rows))
        chain['optimistic_dyadic_gain'] = sum((r.get('dyadic_gain', 0) for r in rows))
        chain['optimistic_all_gain'] = sum((r.get('all_gain', 0) for r in rows))
        chain['unpaid_zero_branches'] = [
            list(pair)
            for pair, r in zip(zip(chain['cuts'], chain['cuts'][1:]), rows)
            if r['zero']
        ]
    outputs = [
        (r['i'], r['j'], r['k'], coord, r[coord])
        for r in triple_rows
        for coord in ('qr', 'pr', 'source_projection')
        if not r[coord]['zero']
    ]
    return dict(
        name=name,
        edges=n,
        N=B[-1],
        E=E[-1],
        zero_banks=[j for j in range(1, n + 1) if m[j] == M],
        tied_spans=collisions,
        adjacent_down_levels=reversals,
        level_min=min((a for a in levels[1:] if a is not None), default=None),
        chains=chain_rows,
        pairs=pair_rows,
        triples=triple_rows,
        triple_count=len(triple_rows),
        nonzero_coordinate_relations=len(outputs),
        optimistic_positive=sum(
            (r[4]['all_positive'] or r[4]['dyadic_positive'] for r in outputs)
        ),
        best_all=max(outputs, key=lambda r: r[4]['all_gain']) if outputs else None,
        best_dyadic=max(outputs, key=lambda r: r[4]['dyadic_gain'])
        if outputs
        else None,
        coefficient_log_sum=sum((r['log_coefficient_height'] for r in triple_rows)),
        original_toll_log_sum=sum((lg(c) for _, _, c in edges)),
    )
