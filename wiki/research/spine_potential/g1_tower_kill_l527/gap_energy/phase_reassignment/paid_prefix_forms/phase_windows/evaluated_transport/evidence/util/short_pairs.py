"""Two-phase weighted image, first-three-vector determinant repair.

Every candidate is lifted to the exact cancellation lattice, then priced on
one original source with both endpoints and both residuals. This is a finite
test of a successive-minimum supplier, not its asymptotic proof.
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import math
import sys
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import stair_phase_pair as sp

sl, pc = sp.sl, sp.pc


def run(n, r, m, q=3, sign=1, h=16):
    powers, basis, _ = sl.kernel(m, r, n, q=q)
    t, z = F(2, q), 2*F(2, q)**h
    Qs = [[t**powers[j]*int(basis[i, j]) for j in range(n+1)]
          for i in range(basis.nrows())]
    N = m+r
    rows = pc.rows_for_depths([h+i//2 for i in range(N+3)], [1]*(N+2), q=q, sign=sign)
    vals = []
    for Q in Qs:
        P = sp.P_for(Q, m, q)
        x0, y0 = pc.ev(Q, z), pc.ev(P, z)
        x1, y1 = pc.ev(Q, t*z), pc.ev(P, t*z)
        vals.append([q**h*x0, sign*y0, q**h*x1, sign*((1+z)*x1+t*z*z*y1)])
    D = math.lcm(*(x.denominator for row in vals for x in row))
    A = fmpz_mat([[int(D*x) for x in row] for row in vals])
    H, U = A.hnf(transform=True)
    nz = [i for i in range(H.nrows()) if any(H[i, j] for j in range(4))]
    sl.need(len(nz) == 4, 'full four-dimensional image in this sample')
    G = [math.gcd(*(int(H[i, j]) for i in nz for j in (2*p, 2*p+1))) for p in (0, 1)]
    B = fmpz_mat([[H[i, j]//G[j//2] for j in range(4)] for i in nz])
    nu = []
    for p in (0, 1):
        NN = N+2*p
        K = sl.exponent(NN)+(h+1)*NN
        f = sum((t**sl.exponent(i)*z**i for i in range(NN)), F(0))/q**h
        vv = []
        for row in vals:
            a, b = row[2*p:2*p+2]
            end = K+pc.v2(a) if a else None
            res = pc.valuation_or_none(sign*a*f-b)
            raw = pc.min_finite(end, res)
            if raw is not None:
                vv.append(raw+pc.v2(D)-pc.v2(G[p]))
        nu.append(min(vv))
    vmax = max(nu)
    weights = [vmax-v for v in nu]
    BB = fmpz_mat([[B[i, j]*(1<<weights[j//2]) for j in range(4)] for i in range(4)])
    red, T = BB.lll(transform=True)
    lifts = T*fmpz_mat([[U[i, j] for j in range(U.ncols())] for i in nz])
    expect = fmpz_mat([[int(red[i, j])*G[j//2]//(1<<weights[j//2]) for j in range(4)] for i in range(4)])
    sl.need(lifts*A == expect, 'every image vector has an exact original kernel lift')
    order = sorted(range(4), key=lambda i: max(abs(int(red[i, j])) for j in range(4)))
    first = order[:3]
    candidates = [(i,) for i in first]+list(itertools.combinations(first, 2))
    priced = []
    for combo in candidates:
        vv = [sum(int(red[i, j]) for i in combo) for j in range(4)]
        if vv[0]*vv[3] == vv[1]*vv[2]:
            continue
        lift = [sum(int(lifts[i, j]) for i in combo) for j in range(lifts.ncols())]
        Q = [sum((v*qq[k] for v, qq in zip(lift, Qs)), F(0)) for k in range(n+1)]
        got = sp.price(Q, m, r, rows, h, q, sign)
        sl.need(got['nonzero_determinant'], 'primitive phase rescaling preserves the determinant')
        bound = vmax-math.log2(max(map(abs, vv)))
        sl.need(min(f['gain'] for f in got['forms']) >= bound-1e-8, 'same weighted norm and full refund')
        priced.append(dict(combo=combo, bound=bound, gains=[f['gain'] for f in got['forms']],
                           valuations=[f['V'] for f in got['forms']], determinant=got['determinant']))
    sl.need(priced, 'three independent 2 by 2 matrices cannot span only singular matrices')
    h3 = max(max(abs(int(red[i, j])) for j in range(4)) for i in first)
    certified_gain = vmax-(2*h3).bit_length()
    sl.need(2*h3 < 1 << (vmax-certified_gain), 'exact strict first-three-vector gain')
    det = abs(int(BB.det()))
    result = dict(n=n, r=r, m=m, h=h, q=q, sign=sign, rank=4, nu=nu, weights=weights,
                  basis_max_bits=[max(abs(int(red[i, j])) for j in range(4)).bit_length() for i in order],
                  determinant_bits=math.log2(det), determinant=str(det),
                  volume_only_gain=vmax-math.log2(det)/4,
                  three_vector_guaranteed_gain=vmax-math.log2(h3)-1,
                  certified_three_vector_gain=certified_gain, third_vector_norm=str(h3),
                  candidates=priced,
                  best_gain=max(min(p['gains']) for p in priced))
    print(json.dumps({k:v for k,v in result.items() if k not in ('candidates','determinant')}), flush=True)
    return result


if __name__ == '__main__':
    out = []
    for n,r,m,q,s in [(12,8,12,3,1),(24,16,24,3,1),(36,24,36,3,1),
                       (48,32,48,3,1),(24,16,24,3,-1),(24,16,24,5,1)]:
        out.append(run(n,r,m,q=q,sign=s))
        floors = [174,432,746,1112,432,407]
        need(out[-1]['certified_three_vector_gain'] >= floors[len(out)-1],
             'retained strict three-vector bound')
        (OUTPUT / 'short_pairs.json').write_text(json.dumps(out,indent=2)+'\n')
