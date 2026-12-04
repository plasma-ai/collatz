"""Exact full-box residue Poisson equation on the fixed A=512 sources."""

from __future__ import annotations

import bisect
import json
from collections import Counter, defaultdict
from pathlib import Path

import sympy as sp
from util import complete_pairs as cp

OUT = Path(__file__).resolve().parents[1] / 'output' / 'residue'
OUT.mkdir(parents=True, exist_ok=True)
A, B = 512, 1024


def need(test, why):
    if not test:
        raise ValueError(why)


def operators(c, d):
    M = 3**d
    E = sp.zeros(M)
    O = sp.zeros(M)
    inv2 = pow(2, -1, M)
    for r in range(M):
        E[r, r * inv2 % M] = 1
        O[r, (3 * r + c) * inv2 % M] = 1
    K = (2 * E + O) / 3
    eq = K.T - sp.eye(M)
    eq[M - 1, :] = sp.ones(1, M)
    rhs = sp.zeros(M, 1)
    rhs[M - 1] = 1
    pi = eq.inv() * rhs
    need(sp.zeros(1, M) == (pi.T * K - pi.T), 'stationarity')
    need(sum(pi) == 1 and min(pi) >= 0, 'stationary probability')
    return M, E, O, K, pi


ops = {(c, d): operators(c, d) for c in (1, -1) for d in (1, 2, 3)}
reports = []
for q, c in [(3, 1), (3, -1)]:
    records, done, _, peak = cp.trajectories(q, c)
    top = 1 << peak.bit_length()

    def label(n, H):
        k = bisect.bisect_left(records[n], H)
        if k < len(records[n]):
            return records[n][k]
        need(done[n], ('unresolved', n, H))
        return 0

    report = dict(q=q, c=c, operators=[], levels=[])
    for d in (1, 2, 3):
        M, E, O, K, pi = ops[c, d]
        report['operators'].append(
            dict(d=d, M=M, max_density=str(M * max(pi)), pi=[str(x) for x in pi])
        )
    max_ratio = {d: sp.Rational(0) for d in (1, 2, 3)}
    all_terms = {d: [0.0, 0.0, 0.0] for d in (1, 2, 3)}
    for j in range((top // B).bit_length()):
        H = B * 2**j
        atoms = defaultdict(list)
        for n in range(1, B):
            e = label(n, H)
            if e:
                atoms[e].append(n)
        largest = max(atoms, key=lambda e: len(atoms[e]), default=None)
        hubs = []
        for e, members in atoms.items():
            for d in (1, 2, 3):
                M, E, O, K, pi = ops[c, d]
                C = Counter(n % M for n in members)
                L = Counter(n % M for n in members if n < A)
                fine = Counter(n % (3 * M) for n in members)
                beta = Counter(
                    n % M for n in members if n % 2 and (3 * n + c) // 2 >= B
                )
                x = sp.Matrix([C[r] for r in range(M)])
                ell = sp.Matrix([L[r] for r in range(M)])
                b = sp.Matrix([beta[r] for r in range(M)])
                eta = sp.Matrix(
                    [
                        sp.Rational(fine[((3 * r + c) * pow(2, -1, 3 * M)) % (3 * M)])
                        - sp.Rational(C[((3 * r + c) * pow(2, -1, M)) % M], 3)
                        for r in range(M)
                    ]
                )
                v = 2 * x - 3 * ell
                forcing = b + eta - E * v / 3
                need(
                    (sp.eye(M) - K) * x == forcing, ('Poisson identity', q, c, j, e, M)
                )
                need((pi.T * forcing)[0] == 0, 'forcing compatibility')
                osc = lambda z: max(z) - min(z)
                need(osc(x) <= 3 * d * osc(forcing), ('resolvent bound', q, c, j, e, M))
                if osc(forcing):
                    max_ratio[d] = max(max_ratio[d], osc(x) / osc(forcing))
                u = sum(v)
                v0 = v - sp.ones(M, 1) * sp.Rational(u, M)
                parts = [
                    3 * M * (pi.T * b)[0],
                    3 * M * (pi.T * eta)[0],
                    -M * (pi.T * E * v0)[0],
                ]
                need(sum(parts) == u, 'exact mean discrepancy decomposition')
                for k, part in enumerate(parts):
                    all_terms[d][k] += (10 / 21) ** j * abs(float(part)) ** (5 / 3) / A
                if e == largest and j < 3:
                    hubs.append(
                        dict(
                            d=d,
                            M=M,
                            exit=e,
                            mass=len(members),
                            u=int(u),
                            pi_boundary_plus_refinement=str((pi.T * (b + eta))[0]),
                            parts=[str(v) for v in parts],
                            parts_decimal=[float(v) for v in parts],
                            osc_x=str(osc(x)),
                            osc_forcing=str(osc(forcing)),
                        )
                    )
        if hubs:
            report['levels'].append(dict(j=j, H=H, hubs=hubs))
    report['max_resolvent_ratio'] = {d: str(v) for d, v in max_ratio.items()}
    report['separate_projected_prices_over_A'] = all_terms
    (OUT / f'residue_poisson_{q}_{c}.json').write_text(
        json.dumps(report, indent=2) + '\n'
    )
    print(
        'MAP',
        q,
        c,
        'max density',
        [(r['M'], r['max_density']) for r in report['operators']],
        'max resolvent ratio',
        report['max_resolvent_ratio'],
        flush=True,
    )
    for level in report['levels']:
        for hub in level['hubs']:
            if hub['M'] in (9, 27):
                print(level['j'], hub, flush=True)
    print('separate prices', all_terms, flush=True)
    reports.append(report)
