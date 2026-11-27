"""Joint refinement on full actual pd masks; all arithmetic is exact.

This tests a mixed-refinement lattice before choosing targets.  It does not
infer an infinite H2 source from any of these completed finite trajectories.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

from flint import fmpz_mat
from literal_banks import Orb, innovation_rows, need, report, v2


def saturated_kernel(rows, n):
    M = fmpz_mat([[r[j] for r in rows] for j in range(n)])
    _, U = M.hnf(transform=True)
    return [[int(U[i, j]) for j in range(n)] for i in range(M.rank(), n)]


def bank_image(ob, lo, hi, hs, m):
    columns = []
    for t in ob.pd:
        if lo <= t <= hi:
            for h in hs:
                W = ob.window(t, h, m + 1)
                if W is not None:
                    columns.append((t, h, W, ob.col(t, h)))
    if not columns:
        return dict(empty=True, hs=hs, m=m)
    T = max(c[0] for c in columns)
    n = len(columns)
    rows = innovation_rows([c[2] for c in columns], m)
    basis = saturated_kernel(rows, n)
    sources = [c[3]['A'] * 2 ** (T - c[0]) for c in columns]
    constants = [c[3]['B'] * 2 ** (T - c[0]) for c in columns]
    values = [c[3]['u'] for c in columns]
    im = []
    for g in basis:
        A = sum(x * y for x, y in zip(g, sources))
        N = sum(x * y for x, y in zip(g, values))
        need(N % 2**m == 0, 'joint innovation divisibility')
        im.append([A, N // 2**m])
    ans = dict(seed_bits=ob.x0.bit_length(), lo=lo, hi=hi, hs=hs, m=m,
               T=T, columns=n, starts=len(set(c[0] for c in columns)),
               depth_max=max(v2(ob.z[c[0]]) for c in columns),
               rank_innovations=n-len(basis))
    if not im:
        ans['rank_image'] = 0
        return ans
    I = fmpz_mat(im)
    H, U = I.hnf(transform=True)
    rank = I.rank()
    ans['rank_image'] = rank
    hs2 = [[int(H[i,j]) for j in range(2)] for i in range(rank)]
    ans['image_basis_AR'] = [[str(x) for x in r] for r in hs2]
    ans['min_eval_v2'] = min((v2(r[1]) for r in im if r[1]), default=None)
    ans['odd_A_and_R'] = any((x % 2 and y % 2) for x,y in im) or any(
        ((x1+x2)%2 and (y1+y2)%2) for x1,y1 in im for x2,y2 in im)
    if rank < 2:
        return ans
    (d,e), (_,f) = hs2
    index = d*f
    ans['index'] = str(index)
    ans['index_v2'] = v2(index)
    # Construct an actual lift of a chosen primitive ordinary-prefix pair.
    # Odd index makes this possible by an odd multiple, preserving the pair.
    if index % 2:
        nu = T + m
        V = 2**nu
        a0 = V // (ob.z0+1)
        candidates = [a for a in range(max(1,a0-3), a0+5) if a%2]
        a = min(candidates, key=lambda a: max(abs(a),abs(V-ob.z0*a)))
        b = V-ob.z0*a
        xx = Fraction(a,d)
        yy = (1-e*xx)/f
        D = math.lcm(xx.denominator, yy.denominator)
        need(D%2 == 1, 'prefix lift denominator odd')
        coeffs = [int(D*xx),int(D*yy)]
        g = [sum(coeffs[i]*int(U[i,k])*basis[k][j]
                 for i in range(2) for k in range(len(basis))) for j in range(n)]
        A = sum(x*y for x,y in zip(g,sources))
        B = sum(x*y for x,y in zip(g,constants))
        N = sum(x*y for x,y in zip(g,values))
        need((A,B,N) == (D*a,D*b,D*2**m), 'full original pair and target')
        need(math.gcd(A,B)==D, 'complete content of joint prefix lift')
        for r in rows:
            need(sum(x*y for x,y in zip(g,r))==0, 'same joint selector')
        weights = sum(Fraction(abs(gj)*(abs(c['A'])+abs(c['B'])),2**t)
                      for gj,(t,h,W,c) in zip(g,columns))
        ans['selected'] = dict(precision=nu, primitive=[str(a),str(b)],
                    raw_content=str(D), log2_l1=math.log2(sum(map(abs,g))),
                    log2_weight=math.log2(weights.numerator)-math.log2(weights.denominator),
                    support=sum(x!=0 for x in g), summary=report(ob,A,B))
        # The determinant of two joint images eliminates the seed but retains
        # exactly the prefix determinant; compare with the full raw pairs.
    Deltas = []
    for ii in range(min(8,len(im))):
        for jj in range(ii):
            ai,ri=im[ii]; aj,rj=im[jj]
            bi=2**(T+m)*ri-ob.z0*ai
            bj=2**(T+m)*rj-ob.z0*aj
            det=ai*bj-aj*bi
            need(det==2**(T+m)*(ai*rj-aj*ri), 'joint determinant price')
            if det:
                Deltas.append(v2(det)-(T+m))
    ans['sample_determinant_extra_v2'] = sorted(set(Deltas))
    return ans


def run():
    settings=[(27,3,80),(8**150-5,150,249),(10**120+7,220,310),
              (2**200-1,107,167),(2**200-1,185,255)]
    out=[]
    for x,lo,hi in settings:
        ob=Orb(x)
        for m in (4,8):
            for hs in ((0,),(1,),(0,1)):
                r=bank_image(ob,lo,hi,hs,m)
                out.append(r)
                print(json.dumps({k:v for k,v in r.items() if k not in ('image_basis_AR','index','selected')},default=str),flush=True)
    return out
