"""Recompute all twelve threshold sets and fourteen rational certificates."""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from util.graph import component_at, graph, test as graph_test

P = Path(__file__).resolve().parents[1] / 'assets'


def graph_compare():
    count = 0
    for d in (4, 8, 16):
        vs, es = graph(d)
        M = 12 * d
        for h in vs:
            direct = {}
            for v in vs:
                if h == v:
                    continue
                for e in range(1, 2 * (4 * d - 5)):
                    if (e == 1) != (v > h):
                        continue
                    if ((1 << e) * v - 3 * h - 1) % M == 0:
                        direct[v] = e
                        break
            if not es[h] == direct:
                raise ValueError('Exact check: es[h] == direct')
            count += len(vs) - 1
    return count


def full_duals():
    certs = json.loads((P / 'dual_certificates.json').read_text())
    rows = [graph_test(1 << j, False) for j in range(12)]
    covered = {r['d']: set() for r in rows}
    for rec in certs:
        d = rec['d']
        vs, es = graph(d)
        p = {h: F(v) for h, v in rec['potential']}
        S = set(p)
        if not S == component_at(vs, es, rec['L']):
            raise ValueError("Exact check: S == component_at(vs, es, rec['L'])")
        beta = F(rec['beta'])
        if not beta >= 0:
            raise ValueError('Exact check: beta >= 0')
        rho = {h: F(0) for h in S}
        for h in S:
            for v, e in es[h].items():
                if v not in S:
                    continue
                w = F(e) - F(8, 5) - F(1, 2 * h)
                rho[h] = max(rho[h], 1 - beta * w + p[h] - p[v])
        U = sum(rho.values(), F(0))
        if not (U == F(rec['exact_upper']) and U < F(1, 4000)):
            raise ValueError(
                "Exact check: U == F(rec['exact_upper']) and U < F(1, 4000)"
            )
        for L in rec['covered_thresholds']:
            if not component_at(vs, es, L) <= S:
                raise ValueError('Exact check: component_at(vs, es, L) <= S')
            covered[d].add(L)
    for row in rows:
        if not set(row['unit_thresholds']) == covered[row['d']]:
            raise ValueError(
                "Exact check: set(row['unit_thresholds']) == covered[row['d']]"
            )
    old_vs, old_es = graph(4)
    new_vs, new_es = graph(8)
    if not new_es[43][65] == 1:
        raise ValueError('Exact check: new_es[43][65] == 1')
    if not 17 not in old_es[43]:
        raise ValueError('Exact check: 17 not in old_es[43]')
    return dict(
        certificates=len(certs),
        thresholds=sum(map(len, covered.values())),
        ds=sorted(covered),
        U_bound='1/4000',
        failed_projection=dict(new_edge=[43, 65, 1], old_residues=[43, 17]),
    )
