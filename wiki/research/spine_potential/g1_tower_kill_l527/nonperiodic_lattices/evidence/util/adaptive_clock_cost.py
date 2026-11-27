"""Exact first test of the least convex coefficient clock and its full cost."""

import json

from flint import fmpq

from . import nonperiodic_content as core


def run():
    bits, depths, S, T, E = core.coordinates(core.build_beta(160))
    reports = []
    for n in (2, 4, 6, 8, 10, 12):
        for shape in ('least', 'extra_curvature'):
            Z = [j*(j-1)//2 + (max(0, j-n+1)**2 if shape == 'extra_curvature' else 0)
                 for j in range(2*n-1)]
            W = [T[j]+Z[j] for j in range(2*n-1)]
            core.ck(all(Z[j+1]-2*Z[j]+Z[j-1] >= 1 for j in range(1,2*n-2)),
                    'convex coefficient clock')
            core.ck(all(W[j+1]-2*W[j]+W[j-1] >= 1 for j in range(1,2*n-2)),
                    'convex evaluation clock')
            aa = [fmpq(3**S[j])*fmpq(2)**Z[j] for j in range(2*n-1)]
            bb = [fmpq(E[j])*fmpq(2)**Z[j] for j in range(2*n-1)]
            p, cs, den, content = core.polynomial(aa, bb, n)
            core.ck(core.vp(content, 2)-core.vp(den, 2) == n*Z[n-1],
                    'complete dyadic normalization')
            V = n*T[n-1]
            rho = core.seed_mod(S,T,V+50)
            value = core.evaluate(cs,rho,1 << (V+50))
            core.ck(value != 0 and core.vp(value,2) == V,'primitive exact evaluation')
            delta = sum(Z[2*i] for i in range(n))-n*Z[n-1]
            floor = n*(n*n-1)//6
            core.ck(delta >= floor,'unavoidable convexity cost')
            if shape == 'least':
                core.ck(delta == floor,'least clock attains the curvature bound')
            odd = content >> core.vp(content,2)
            norm = sum(abs(c) for c in cs)
            target = 2**delta*3**sum(S[2*i] for i in range(n))
            core.ck(norm*odd*3**n >= target,'full primitive norm lower bound')
            core.ck(norm*odd <= 2**n*target,'full primitive norm upper bound')
            report=dict(n=n,shape=shape,V=V,H=norm.bit_length(),
                        curvature_cost=delta,odd_content=str(odd),
                        v3_content=core.vp(content,3))
            reports.append(report)
            print(json.dumps(report),flush=True)
    return dict(checks=core.CHECKS, results=reports)
