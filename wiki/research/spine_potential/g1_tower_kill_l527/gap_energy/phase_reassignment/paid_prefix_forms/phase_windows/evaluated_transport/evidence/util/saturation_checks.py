"""Paid odd saturation and the maximal evaluated two-window image.

All rational lifts are replayed against the original finite integer source.
No asymptotic height estimate is inferred from the finite lattice reductions.
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import math
import sys

from flint import fmpq_mat, fmpz_mat

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import word_forms
import stair_phase_pair as sp

pc = word_forms.pc


def rational(x):
    return F(str(x))


def lattice_candidates(B):
    red = B.lll()
    order = sorted(range(red.nrows()), key=lambda i: max(abs(int(red[i,j])) for j in range(4)))[:3]
    h3 = max(abs(int(red[i,j])) for i in order for j in range(4))
    out = []
    for combo in [(i,) for i in order]+list(itertools.combinations(order, 2)):
        v = [sum(int(red[i,j]) for i in combo) for j in range(4)]
        if v[0]*v[3] != v[1]*v[2]:
            out.append(v)
    need((out), 'check: out')
    return h3, out, red


def run(name, rows, n, r, m, q=3, sign=1, offset=2):
    N = m+r
    need((m >= n and len(rows) >= N+offset), 'check: m >= n and len(rows) >= N + offset')
    u0 = int(rows[0]['u'])
    Ps, Ks, Cs = [0], [0], [0]
    for i, row in enumerate(rows):
        u, v, C = int(row['u']), int(row['v']), int(row['C'])
        need((q**row['D']*u+sign*C == (1 << row['k'])*v), "check: q ** row['D'] * u + sign * C == (1 << row['k']) * v")
        need((u > 0 and v > 0 and u % 2 == v % 2 == 1), 'check: u > 0 and v > 0 and (u % 2 == v % 2 == 1)')
        if i:
            need((u == int(rows[i-1]['v'])), "check: u == int(rows[i - 1]['v'])")
        Ps.append(Ps[-1]+row['D'])
        Cs.append(q**row['D']*Cs[-1]+sign*C*(1 << Ks[-1]))
        Ks.append(Ks[-1]+row['k'])
        need((q**Ps[-1]*u0+Cs[-1] == (1 << Ks[-1])*v), 'check: q ** Ps[-1] * u0 + Cs[-1] == (1 << Ks[-1]) * v')
        if q == 5:
            need(((u << row['depth']) % 3 == (v << row['next_depth']) % 3 == 1), "check: (u << row['depth']) % 3 == (v << row['next_depth']) % 3 == 1")
    h0 = min(min(x['D'], x['k']-1) for x in rows[:N+offset])-1
    need((h0 >= 0), 'check: h0 >= 0')
    cfgs = []
    for j, off in enumerate((0, offset)):
        h = h0+j
        z = F(1 << (h+1), q**h)
        c = []
        for i, row in enumerate(rows[off:off+N]):
            c.append(int(row['C'])*F(2)**(Ks[off+i]-Ks[off]-i*(h+1))
                     *F(q)**((i+1)*h-Ps[off+i+1]+Ps[off]))
        cfgs.append(dict(h=h,z=z,c=c,off=off,end=off+N))

    constraints = []
    for cfg in cfgs:
        for s in range(m,N):
            row = [cfg['c'][s-j] for j in range(n+1)]
            den = math.lcm(*(x.denominator for x in row))
            ints = [int(den*x) for x in row]
            g = math.gcd(*ints)
            constraints.append([x//g for x in ints])
    Cmat = fmpz_mat(constraints)
    H, U = Cmat.transpose().hnf(transform=True)
    zero = [i for i in range(n+1) if not any(H[i,j] for j in range(2*r))]
    basis = fmpz_mat([[U[i,j] for j in range(n+1)] for i in zero]).lll()
    need((basis*Cmat.transpose() == fmpz_mat(basis.nrows(),2*r)), 'check: basis * Cmat.transpose() == fmpz_mat(basis.nrows(), 2 * r)')
    Qs = [[F(int(basis[i,j])) for j in range(n+1)] for i in range(basis.nrows())]

    def image(Q):
        result = []
        for cfg in cfgs:
            off,z,h,c,end = (cfg[k] for k in ('off','z','h','c','end'))
            conv = lambda s: sum((Q[j]*c[s-j] for j in range(min(s,n)+1)),F(0))
            need((all(conv(s) == 0 for s in range(m,N))), 'check: all((conv(s) == 0 for s in range(m, N)))')
            p = [conv(s) for s in range(m)]
            qv,pv = pc.ev(Q,z),pc.ev(p,z)
            a = q**h*qv
            b = a*F(Cs[off],q**Ps[off])+sign*F(1 << Ks[off],q**Ps[off])*pv
            # New exact column formula retains each complete original prefix.
            direct_b = sum((q**h*Q[j]*z**j*F(Cs[off+m-j],q**Ps[off+m-j])
                            for j in range(n+1)),F(0))
            need((b == direct_b), 'check: b == direct_b')
            E = a*F((1 << Ks[end])*int(rows[end-1]['v']),q**Ps[end])
            R = a*F(Cs[end],q**Ps[end])-b
            need((a*u0+b == E-R), 'check: a * u0 + b == E - R')
            result.append((a,b,E,R))
        return result

    images = [image(Q) for Q in Qs]
    den = math.lcm(*(x.denominator for im in images for phase in im for x in phase[:2]))
    A = fmpz_mat([[int(den*x) for phase in im for x in phase[:2]] for im in images])
    H,U = A.hnf(transform=True)
    nz = [i for i in range(H.nrows()) if any(H[i,j] for j in range(4))]
    need((len(nz) == 4), 'check: len(nz) == 4')
    HB = fmpz_mat([[H[i,j] for j in range(4)] for i in nz])
    UB = fmpz_mat([[U[i,j] for j in range(U.ncols())] for i in nz])
    inverse = fmpq_mat(HB).inv()
    need((HB == UB*A), 'check: HB == UB * A')

    def lift(v):
        cs = (den*fmpq_mat([[str(x) for x in v]])*inverse)*fmpq_mat(UB)
        Q = [sum((rational(cs[0,i])*Qs[i][j] for i in range(len(Qs))),F(0)) for j in range(n+1)]
        im = image(Q)
        need(([x for phase in im for x in phase[:2]] == list(map(F,v))), 'check: [x for phase in im for x in phase[:2]] == list(map(F, v))')
        return Q,im

    G = [math.gcd(*(int(HB[i,j]) for i in range(4) for j in (2*p,2*p+1))) for p in (0,1)]
    nu = [min(pc.min_finite(pc.valuation_or_none(im[p][2]),pc.valuation_or_none(im[p][3]))
              +pc.v2(den)-pc.v2(G[p]) for im in images if any(im[p])) for p in (0,1)]
    vmax = max(nu)
    weights = [vmax-v for v in nu]
    B = fmpz_mat([[int(HB[i,j])//G[j//2]*(1 << weights[j//2]) for j in range(4)] for i in range(4)])
    determinant = abs(int(B.det()))
    e = pc.v2(determinant)
    odd = determinant >> e
    # Lambda + 2^e Z^4 is its odd saturation; every lift denominator is odd.
    Sat,_ = fmpz_mat([[int(B[i,j]) for j in range(4)] for i in range(4)]
                    +[[int(i==j)*(1 << e) for j in range(4)] for i in range(4)]).hnf(transform=True)
    Sat = fmpz_mat([[Sat[i,j] for j in range(4)] for i in range(4)])
    need((abs(int(Sat.det())) == 1 << e), 'check: abs(int(Sat.det())) == 1 << e')
    sat_lift = fmpq_mat(Sat)*fmpq_mat(B).inv()
    need((all(rational(sat_lift[i,j]).denominator % 2 for i in range(4) for j in range(4))), 'check: all((rational(sat_lift[i, j]).denominator % 2 for i in range(4) for j in range(4)))')
    output = []
    for label,lat in [('integer_image',B),('odd_saturation',Sat)]:
        h3,candidates,_ = lattice_candidates(lat)
        got = []
        for v in candidates:
            # Undo phase normalization before lifting; reapply it in the price.
            target = [F(v[j]*G[j//2],den*(1 << weights[j//2])) for j in range(4)]
            Q,im = lift(target)
            priced = [sp.primitive_form(a,b,E,R,u0) for a,b,E,R in im]
            need((min(f['gain'] for f in priced) >= vmax-math.log2(max(map(abs,v)))-1e-8), "check: min((f['gain'] for f in priced)) >= vmax - math.log2(max(map(abs, v))) - 1e-08")
            got.append(min(f['gain'] for f in priced))
        output.append(dict(kind=label,nu=nu,determinant_v2=e,determinant_odd_bits=odd.bit_length(),
                           certified_gain=vmax-(2*h3).bit_length(),best_gain=max(got)))

    clocks = [Ks[cfg['end']] for cfg in cfgs]
    V = max(clocks)
    full = []
    residues = []
    for p,cfg in enumerate(cfgs):
        end = cfg['end']; K = clocks[p]
        residue = (-Cs[end]*pow(q**Ps[end],-1,1 << K)) % (1 << K)
        need((residue == u0 % (1 << K)), 'check: residue == u0 % (1 << K)')
        residues.append(residue)
        w = 1 << (V-K)
        for local in ([w,-w*residue],[0,1 << V]):
            full.append(local+[0,0] if p == 0 else [0,0]+local)
    Full = fmpz_mat(full)
    h3,candidates,_ = lattice_candidates(Full)
    got = []
    for v in candidates:
        Q,im = lift(v)
        priced = [sp.primitive_form(a,b,E,R,u0) for a,b,E,R in im]
        need((all(pc.min_finite(pc.valuation_or_none(E),pc.valuation_or_none(R)) >= V
                   for a,b,E,R in im)), 'check: all((pc.min_finite(pc.valuation_or_none(E), pc.valuation_or_none(R)) >= V for a, b, E, R in im))')
        need((min(f['gain'] for f in priced) >= V-math.log2(max(map(abs,v)))-1e-8), "check: min((f['gain'] for f in priced)) >= V - math.log2(max(map(abs, v))) - 1e-08")
        got.append(dict(gain=min(f['gain'] for f in priced),Q=list(map(str,Q)),
                        forms=priced))
    best = max(got,key=lambda x:x['gain'])
    output.append(dict(kind='maximal_paid_image',clocks=clocks,nu=V,
                       certified_gain=V-(2*h3).bit_length(),best_gain=best['gain'],
                       lift_max_denominator_bits=max(F(x).denominator.bit_length() for x in best['Q'])))
    ans = dict(name=name,n=n,m=m,r=r,q=q,sign=sign,h0=h0,kernel_dimension=len(Qs),image_rank=4,
               source_bits=u0.bit_length(),results=output,best_maximal_lift=best)
    print(json.dumps({k:v for k,v in ans.items() if k!='best_maximal_lift'}),flush=True)
    return ans


if __name__ == '__main__':
    fixtures = json.loads(FIXTURES.read_text())
    out = []
    for name,n,r,m,q,sign in [('deep',7,2,7,3,1),('stair14',7,2,7,3,1),
                             ('stair8_q3_s-1',5,1,5,3,-1),('stair8_q5_s1',5,1,5,5,1)]:
        out.append(run(name,fixtures[name],n,r,m,q,sign))
        (OUTPUT / 'saturation_checks.json').write_text(json.dumps(out,indent=2)+'\n')
