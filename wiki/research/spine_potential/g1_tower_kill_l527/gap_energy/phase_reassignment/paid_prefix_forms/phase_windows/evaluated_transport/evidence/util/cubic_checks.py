"""Cubic two-phase normal form on complete original prefixes.

The image is exactly Q^4. All retained gains use the full integer coefficient
norm and exact endpoint/residual valuations. Eligibility uses positive integer
sources, rather than asserting irrationality of a formal or 2-adic series.
"""
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import math
import random
import sys

from flint import fmpq_mat, fmpz_mat

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0,str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import word_forms
import stair_phase_pair as sp

pc = word_forms.pc


def factor_ledger(value,q):
    value=F(value)
    if not value:
        return dict(sign=0,v2=None,vq=None,outside_num='0',outside_den='1')
    aa,bb=abs(value.numerator),value.denominator
    vtwo=vodd=0
    while aa % 2 == 0: aa//=2; vtwo+=1
    while bb % 2 == 0: bb//=2; vtwo-=1
    while aa % q == 0: aa//=q; vodd+=1
    while bb % q == 0: bb//=q; vodd-=1
    sgn=1 if value > 0 else -1
    need((sgn*F(2)**vtwo*F(q)**vodd*F(aa,bb) == value), 'check: sgn * F(2) ** vtwo * F(q) ** vodd * F(aa, bb) == value')
    return dict(sign=sgn,v2=vtwo,vq=vodd,outside_num=str(aa),outside_den=str(bb))


def eligible(a,b):
    """True iff this nonzero form has no zero in the positive integers."""
    need((a or b), 'check: a or b')
    return not (a and (-b) % a == 0 and (-b)//a > 0)


def prefix_candidate(K,residue):
    """A form nonzero on every positive integer in this whole residue class."""
    modulus=1 << K
    need((0 < residue < modulus), 'check: 0 < residue < modulus')
    radius=1 << ((K+1)//2)
    if residue <= radius:
        a=modulus//residue
        b=modulus-a*residue
        need((a > 0 and b >= 0), 'check: a > 0 and b >= 0')
        need((max(a,b)*residue <= 2*modulus), 'check: max(a, b) * residue <= 2 * modulus')
        reason='both coefficients nonnegative'
    else:
        old,cur=modulus,residue
        old_a,cur_a=0,1
        while cur > radius:
            quotient=old//cur
            old,cur=cur,old-quotient*cur
            old_a,cur_a=cur_a,old_a-quotient*cur_a
        a,b=cur_a,-cur
        need((a and max(abs(a),abs(b)) <= radius < residue), 'check: a and max(abs(a), abs(b)) <= radius < residue')
        # If its root is a positive integer, it is less than the least
        # positive source in the known residue class, so it is still excluded.
        need((eligible(a,b) or 0 < (-b)//a < residue), 'check: eligible(a, b) or 0 < -b // a < residue')
        reason='any positive integer root is below the prefix residue'
    need(((a*residue+b) % modulus == 0), 'check: (a * residue + b) % modulus == 0')
    need((all(a*(residue+j*modulus)+b != 0 for j in range(3))), 'check: all((a * (residue + j * modulus) + b != 0 for j in range(3)))')
    return a,b,reason


def prefixes(rows,q,sign):
    P,K,C = [0],[0],[0]
    u0 = int(rows[0]['u'])
    for i,row in enumerate(rows):
        u,v,A = int(row['u']),int(row['v']),int(row['C'])
        need((A > 0 and A % 2 and row['k'] >= 2), "check: A > 0 and A % 2 and (row['k'] >= 2)")
        need((u > 0 and v > 0 and u % 2 == v % 2 == 1), 'check: u > 0 and v > 0 and (u % 2 == v % 2 == 1)')
        need((q**row['D']*u+sign*A == (1 << row['k'])*v), "check: q ** row['D'] * u + sign * A == (1 << row['k']) * v")
        if i:
            need((u == int(rows[i-1]['v'])), "check: u == int(rows[i - 1]['v'])")
        if q == 5:
            need(((u << row['depth']) % 3 == (v << row['next_depth']) % 3 == 1), "check: (u << row['depth']) % 3 == (v << row['next_depth']) % 3 == 1")
        P.append(P[-1]+row['D'])
        C.append(q**row['D']*C[-1]+sign*A*(1 << K[-1]))
        K.append(K[-1]+row['k'])
        need((q**P[-1]*u0+C[-1] == (1 << K[-1])*v), 'check: q ** P[-1] * u0 + C[-1] == (1 << K[-1]) * v')
    S = [F(c,q**p) for c,p in zip(C,P)]
    return P,K,C,S


def run(name,rows,q=3,sign=1,h=0,retain_lifts=True):
    N=len(rows)
    need((N >= 3), 'check: N >= 3')
    u0=int(rows[0]['u'])
    P,K,C,S=prefixes(rows,q,sign)
    t=F(2,q); z=2*t**h
    ss=[S[N-j] for j in range(4)]
    A=(ss[0]-ss[1])*(ss[2]-ss[3])
    B=(ss[0]-ss[2])*(ss[1]-ss[3])
    core=t*(t-1)**2*(A*(t+1)**2-B*t)
    need((pc.v2(A*(t+1)**2) == K[N-1]+K[N-3]), 'check: pc.v2(A * (t + 1) ** 2) == K[N - 1] + K[N - 3]')
    need((pc.v2(B*t) == K[N-2]+K[N-3]+1), 'check: pc.v2(B * t) == K[N - 2] + K[N - 3] + 1')
    need((pc.v2(core) == K[N-2]+K[N-3]+2), 'check: pc.v2(core) == K[N - 2] + K[N - 3] + 2')
    mat = fmpq_mat([[str(q**h*z**j),str(q**h*z**j*ss[j]),
                    str(q**(h+1)*(t*z)**j),str(q**(h+1)*(t*z)**j*ss[j])]
                   for j in range(4)])
    det=F(str(mat.det()))
    need((det == q**(4*h+2)*z**6*core), 'check: det == q ** (4 * h + 2) * z ** 6 * core')
    need((pc.v2(det) == 6*(h+1)+K[N-2]+K[N-3]+2), 'check: pc.v2(det) == 6 * (h + 1) + K[N - 2] + K[N - 3] + 2')
    inverse=mat.inv()

    def lift(v):
        qs=fmpq_mat([[str(x) for x in v]])*inverse
        Q=[F(str(qs[0,j])) for j in range(4)]
        out=[]
        for hh in (h,h+1):
            zz=2*t**hh
            c=[int(rows[i]['C'])*F(2)**(K[i]-i*(hh+1))*F(q)**((i+1)*hh-P[i+1]) for i in range(N)]
            coeff=[sum((Q[j]*c[s-j] for j in range(min(s,3)+1)),F(0)) for s in range(N)]
            qv,pv=pc.ev(Q,zz),pc.ev(coeff,zz)
            a=q**hh*qv; b=sign*pv
            need((b == sum((q**hh*Q[j]*zz**j*S[N-j] for j in range(4)),F(0))), 'check: b == sum((q ** hh * Q[j] * zz ** j * S[N - j] for j in range(4)), F(0))')
            E=a*F((1 << K[N])*int(rows[-1]['v']),q**P[N])
            R=sign*(qv*pc.ev(c,zz)-pv)
            need((R == a*S[N]-b and a*u0+b == E-R), 'check: R == a * S[N] - b and a * u0 + b == E - R')
            out.append((a,b,E,R))
        need(([x for phase in out for x in phase[:2]] == list(map(F,v))), 'check: [x for phase in out for x in phase[:2]] == list(map(F, v))')
        return Q,out

    modulus=1 << K[N]
    residue=(-C[N]*pow(q**P[N],-1,modulus)) % modulus
    need((residue == u0 % modulus), 'check: residue == u0 % modulus')
    Gamma=fmpz_mat([[1,-residue],[0,modulus]])
    reduced=Gamma.lll()
    vv=[[int(reduced[i,j]) for j in range(2)] for i in range(2)]
    need((abs(vv[0][0]*vv[1][1]-vv[0][1]*vv[1][0]) == modulus), 'check: abs(vv[0][0] * vv[1][1] - vv[0][1] * vv[1][0]) == modulus')
    candidates=vv+[[vv[0][j]+sgn*vv[1][j] for j in range(2)] for sgn in (-1,1)]
    single=[]
    for a,b in candidates:
        g=math.gcd(a,b); aa,bb=a//g,b//g
        bound=K[N]-pc.v2(g)-math.log2(max(abs(aa),abs(bb)))
        is_eligible=eligible(aa,bb)
        need(((a*u0+b) % modulus == 0), 'check: (a * u0 + b) % modulus == 0')
        if is_eligible:
            need((a*u0+b != 0), 'check: a * u0 + b != 0')
            need((bound <= math.log2(u0+1)+1e-8), 'check: bound <= math.log2(u0 + 1) + 1e-08')
            need((1 << (K[N]-pc.v2(g)) <= max(abs(aa),abs(bb))*(u0+1)), 'check: 1 << K[N] - pc.v2(g) <= max(abs(aa), abs(bb)) * (u0 + 1)')
        single.append(dict(a=str(aa),b=str(bb),V=K[N]-pc.v2(g),gain=bound,eligible=is_eligible,
                           certified_gain=K[N]-pc.v2(g)-max(abs(aa),abs(bb)).bit_length()))
    # Both independent forms are carried by ONE cubic at the two phases.
    target=vv[0]+vv[1]
    Q,forms=lift(target)
    priced=[sp.primitive_form(a,b,E,R,u0) for a,b,E,R in forms]
    for price in priced:
        price['endpoint_ledger']=factor_ledger(price['endpoint'],q)
        price['residual_ledger']=factor_ledger(price['residual'],q)
        price['certified_gain']=price['V']-max(abs(int(price['a'])),abs(int(price['b']))).bit_length()
    need((all(min(pc.v2(E) if E else K[N],pc.v2(R) if R else K[N]) >= K[N] for a,b,E,R in forms)), 'check: all((min(pc.v2(E) if E else K[N], pc.v2(R) if R else K[N]) >= K[N] for a, b, E, R in forms))')
    need((int(priced[0]['a'])*int(priced[1]['b']) != int(priced[0]['b'])*int(priced[1]['a'])), "check: int(priced[0]['a']) * int(priced[1]['b']) != int(priced[0]['b']) * int(priced[1]['a'])")
    ca,cb,reason=prefix_candidate(K[N],residue)
    universal_Q,universal_forms=lift([ca,cb,ca,cb])
    universal_prices=[sp.primitive_form(a,b,E,R,u0) for a,b,E,R in universal_forms]
    for price in universal_prices:
        price['endpoint_ledger']=factor_ledger(price['endpoint'],q)
        price['residual_ledger']=factor_ledger(price['residual'],q)
        price['certified_gain']=price['V']-max(abs(int(price['a'])),abs(int(price['b']))).bit_length()
        need((int(price['linear_form']) != 0), "check: int(price['linear_form']) != 0")
    need((min(x['gain'] for x in universal_prices) >= min(math.log2(residue)-1,K[N]//2)-1e-8), "check: min((x['gain'] for x in universal_prices)) >= min(math.log2(residue) - 1, K[N] // 2) - 1e-08")
    eligible_indices=[i for i,x in enumerate(single) if x['eligible']]
    eligible_witness=None
    if eligible_indices:
        best_i=max(eligible_indices,key=lambda i:single[i]['gain'])
        ca,cb=candidates[best_i]
        eq,ef=lift([ca,cb,ca,cb])
        ep=[sp.primitive_form(a,b,E,R,u0) for a,b,E,R in ef]
        for price in ep:
            price['endpoint_ledger']=factor_ledger(price['endpoint'],q)
            price['residual_ledger']=factor_ledger(price['residual'],q)
            price['certified_gain']=price['V']-max(abs(int(price['a'])),abs(int(price['b']))).bit_length()
            need((eligible(int(price['a']),int(price['b'])) and int(price['linear_form']) != 0), "check: eligible(int(price['a']), int(price['b'])) and int(price['linear_form']) != 0")
            need((price['gain'] >= single[best_i]['gain']-1e-8), "check: price['gain'] >= single[best_i]['gain'] - 1e-08")
        eligible_witness=dict(Q=list(map(str,eq)),forms=ep)
    ans=dict(name=name,N=N,q=q,sign=sign,h=h,K=K[N],P=P[N],source_bits=u0.bit_length(),
             determinant_v2=pc.v2(det),pair_gain=min(x['gain'] for x in priced),
             tested_eligible_gain=max((x['gain'] for x in single if x['eligible']),default=None),
             pair_certified_gain=min(x['certified_gain'] for x in priced),
             eligible_certified_gain=max((x['certified_gain'] for x in single if x['eligible']),default=None),
             prefix_certified_gain=min(x['certified_gain'] for x in universal_prices),
             prefix_gain=min(x['gain'] for x in universal_prices),residue_bits=residue.bit_length(),
             reduced_forms=single,phase_lift_denominator_bits=max(x.denominator.bit_length() for x in Q))
    if retain_lifts:
        ans['Q']=list(map(str,Q));ans['forms']=priced
        ans['prefix_form']=dict(Q=list(map(str,universal_Q)),forms=universal_prices,reason=reason)
        ans['eligible_form']=eligible_witness
    print(json.dumps({k:v for k,v in ans.items() if k not in ('Q','forms','reduced_forms','prefix_form','eligible_form')}),flush=True)
    return ans


def determinant_census():
    rng=random.Random(3876)
    count=0
    for q,sign in ((3,1),(3,-1),(5,1)):
        for _ in range(16):
            N=rng.randrange(3,11)
            ds=[rng.randrange(2,25) for _ in range(N+1)]
            gs=[rng.randrange(1,5) for _ in range(N)]
            rows=pc.rows_for_depths(ds,gs,q,sign)
            P,K,C,S=prefixes(rows,q,sign)
            ss=[S[N-j] for j in range(4)];t=F(2,q)
            M=fmpq_mat([[1,str(v),str(t**j),str(t**j*v)] for j,v in enumerate(ss)])
            A=(ss[0]-ss[1])*(ss[2]-ss[3]);B=(ss[0]-ss[2])*(ss[1]-ss[3])
            need((F(str(M.det())) == t*(t-1)**2*(A*(t+1)**2-B*t)), 'check: F(str(M.det())) == t * (t - 1) ** 2 * (A * (t + 1) ** 2 - B * t)')
            need((pc.v2(F(str(M.det()))) == K[N-2]+K[N-3]+2), 'check: pc.v2(F(str(M.det()))) == K[N - 2] + K[N - 3] + 2')
            count+=1
    return count


def prefix_census():
    rng=random.Random(3877)
    count=0
    for K in range(2,65):
        modulus=1 << K
        for residue in [1,modulus-1,modulus//2+1]+[rng.randrange(1,modulus,2) for _ in range(8)]:
            a,b,_=prefix_candidate(K,residue)
            g=math.gcd(a,b);aa,bb=a//g,b//g
            V=K-pc.v2(g);norm=max(abs(aa),abs(bb))
            need((abs(aa*residue+bb) >= 1 << V), 'check: abs(aa * residue + bb) >= 1 << V')
            need((abs(aa*residue+bb) <= norm*(residue+1)), 'check: abs(aa * residue + bb) <= norm * (residue + 1)')
            need((V-math.log2(norm) >= min(math.log2(residue)-1,K//2)-1e-8), 'check: V - math.log2(norm) >= min(math.log2(residue) - 1, K // 2) - 1e-08')
            count+=1
    return count


if __name__=='__main__':
    fixtures=json.loads(FIXTURES.read_text())
    out=[]
    for name,q,s in [('deep',3,1),('stair14',3,1),('stair8_q3_s-1',3,-1),('stair8_q5_s1',5,1)]:
        out.append(run(name,fixtures[name],q,s))
        pair_floors = [4885,142,73,75]
        single_floors = [4886,144,78,76]
        need(out[-1]['pair_certified_gain'] >= pair_floors[len(out)-1], 'retained full-prefix pair bound')
        need(out[-1]['eligible_certified_gain'] >= single_floors[len(out)-1], 'retained integer-eligible bound')
    for q,s,d,N in [(3,1,3,12),(3,1,3,24),(3,1,1,12),(3,-1,2,12),(3,-1,2,24),(5,1,3,12)]:
        rows=pc.rows_for_depths([d]*(N+1),[1]*N,q,s)
        rec=run('plateau',rows,q,s)
        a,b=q**d-(1 << (d+1)),s
        modulus=1 << rec['K']; u0=int(rows[0]['u'])
        need(((a*u0+b) % modulus == 0), 'check: (a * u0 + b) % modulus == 0')
        rec['plateau']=dict(d=d,a=a,b=b,eligible=eligible(a,b),
                            pair_gain_upper=math.log2(abs(a)+1),
                            direct_gain=rec['K']-math.log2(max(abs(a),1)))
        need((rec['pair_gain'] <= rec['plateau']['pair_gain_upper']+1e-8), "check: rec['pair_gain'] <= rec['plateau']['pair_gain_upper'] + 1e-08")
        if eligible(a,b):
            need((a*u0+b != 0), 'check: a * u0 + b != 0')
        if (q,s,d) in ((3,1,1),(3,-1,2)):
            need(u0 == 1 and rec['prefix_gain'] == 0, 'cycle source and zero prefix gain')
        out.append(rec)
    need((F(9*(7-7),4096) == 0), 'check: F(9 * (7 - 7), 4096) == 0')
    (OUTPUT / 'cubic_checks.json').write_text(json.dumps(dict(census=determinant_census(),prefix_census=prefix_census(),cases=out),indent=2)+'\n')
