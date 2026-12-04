"""Exact word, polynomial, lattice and canonical-cost calculations."""
import json
from collections import defaultdict
from fractions import Fraction
from math import gcd

import sympy as sp
from flint import ctx, fmpq_poly, fmpz_poly, fmpz_mat

ctx.threads = 1

def need(condition, detail):
    if not condition:
        raise RuntimeError(detail)

def necklaces(p, k):
    bits = [0] * (p + 1)

    def rec(j, period, weight):
        if weight > k or weight + p - j + 1 < k:
            return
        if j > p:
            if p % period == 0 and weight == k:
                yield ''.join(map(str, bits[1:]))
            return
        bits[j] = bits[j - period]
        yield from rec(j + 1, period, weight + bits[j])
        if bits[j - period] == 0:
            bits[j] = 1
            yield from rec(j + 1, j, weight + 1)

    yield from rec(1, 1, 0)

def poly(w, p=None, k=None):
    p = len(w) if p is None else p
    k = w.count('1') if k is None else k
    K = w.count('1')
    powers = [p * (K - 1 - j) + k * s
              for j, s in enumerate(i for i, c in enumerate(w) if c == '1')]
    low = min(powers)
    out = [0] * (max(powers) - low + 1)
    for e in powers:
        out[e - low] += 1
    return fmpz_poly(out)

def F(w):
    return fmpz_poly([1 << j for j, c in enumerate(w) if c == '1'][::-1])

def affine(w, m=3):
    a, s, q = 1, 0, 1
    for c in w:
        if c == '1':
            a, s = m * a, m * s + q
        q *= 2
    return a, s, q

def phases(w, m=3, d=1):
    a, s, q = affine(w, m)
    x = Fraction(d * s, q - a)
    out = []
    for c in w:
        out.append(x)
        x = (m * x + d) / 2 if c == '1' else x / 2
    need(x == out[0], ('closure', w))
    return out

def native(w, m, d):
    xs = phases(w, m, d)
    return all(x.denominator == 1 and x > 0 and int(x) % 2 == int(c)
               for x, c in zip(xs, w))

def strip23(n):
    n = abs(int(n))
    for q in (2, 3):
        while n and n % q == 0:
            n //= q
    return n

def ratio_allowed(a, b, relation, modulus=None):
    g, inv, _ = fmpq_poly(a).xgcd(fmpq_poly(relation))
    need(g == 1, ('inverse', a))
    z = (inv * fmpq_poly(b)) % fmpq_poly(relation)
    denoms = [int(c.denominator) for c in z]
    good = (all(strip23(n) == 1 for n in denoms) if modulus is None
            else all(gcd(n, modulus) == 1 for n in denoms))
    return good, [str(c) for c in z]

def twist():
    results = []
    for p, k in ((13, 8), (15, 8)):
        relation = fmpz_poly([-(1 << p)] + [0] * (k - 1) + [1])
        ws = list(necklaces(p, k))
        pols = {w: F(w) for w in ws}
        groups = defaultdict(list)
        for w in ws:
            n = abs(int(pols[w].resultant(relation)))
            # Every complex embedding has this same norm. A twist cannot
            # enlarge the norm-equality prefilter.
            groups[strip23(n)].append(w)
        pairs = sum(len(g) * (len(g) - 1) // 2 for g in groups.values())
        hits = []
        false_transfers = []
        for group in groups.values():
            for a in group:
                pa = fmpz_poly([(-1) ** i * c for i, c in enumerate(pols[a])])
                for b in group:
                    if a == b:
                        continue
                    good, ratio = ratio_allowed(pa, pols[b], relation)
                    if not good or not ratio_allowed(pols[b], pa, relation)[0]:
                        continue
                    A, S, Q = affine(a)
                    d = (Q - A) // gcd(Q - A, S)
                    need(native(a, 3, d), ('source native', a, d))
                    target = native(b, 3, d)
                    row = dict(source=a, target=b, offset=d, target_native=target,
                               ratio=ratio)
                    hits.append(row)
                    if not target:
                        false_transfers.append(row)
        row = dict(p=p, k=k, necklaces=len(ws), norm_pairs=pairs,
                   sign_twisted_pairs=len(hits),
                   false_transfer_count=len(false_transfers),
                   examples=hits[:3], false_examples=false_transfers[:2])
        results.append(row)
        print(json.dumps(row), flush=True)
    return results

def power_carrier():
    p, k = 12, 7
    source = '000011111101'
    t = sp.Symbol('t')
    sw = poly(source)
    factors = sp.factor_list(sum(int(c) * t**i for i, c in enumerate(sw)))[1]
    nf = [f for f, _ in factors if not sp.Poly(f, t).is_cyclotomic]
    need(len(nf) == 1, ('noncyclotomic factors', factors))
    h = fmpz_poly([int(c) for c in sp.Poly(nf[0], t).all_coeffs()[::-1]])
    siblings = [w for w in necklaces(p, k) if not (poly(w) % h)]
    need(siblings == [source], ('isolated source', siblings))
    H = (1 << p) + 3**k
    total = carried = squares = paid = paid_non_square = 0
    ex_carried = []
    ex_paid = []
    for w in necklaces(2 * p, 2 * k):
        total += 1
        if poly(w, p, k) % h:
            continue
        carried += 1
        sq = w[:p] == w[p:]
        squares += sq
        _, S, _ = affine(w)
        hp = S % H == 0
        paid += hp
        paid_non_square += hp and not sq
        row = dict(word=w, H_residue=S % H, square=sq)
        if not sq and len(ex_carried) < 3:
            ex_carried.append(row)
        if hp and not sq and len(ex_paid) < 3:
            ex_paid.append(row)
    # Exhaustive enumeration modulo cyclic rotation; the divisibility
    # predicates are unchanged by rotation up to units.
    row = dict(p=p, k=k, source=source, carrier=list(map(int, h)),
               necklaces=total, carried=carried, squares=squares,
               H_paid=paid, H_paid_non_square=paid_non_square,
               carried_examples=ex_carried, paid_examples=ex_paid)
    print(json.dumps(row), flush=True)
    return row

def mulmatrix(v, p, k):
    Q = 1 << p
    return [[int(v[(i-j) % k]) * (Q if i < j else 1)
             for j in range(k)] for i in range(k)]

def local_certificate(w, g, N, multiplier=3):
    """All integer pairs B,C with B*F_g = C*F_w in Z[beta].

    The zero rows of a unimodular HNF transformation give the full integer
    kernel, not just rational nullspace vectors with independently cleared
    denominators. A returned B has B(3) coprime to N.
    """
    p, k = len(w), w.count('1')
    Mw, Mg = mulmatrix(F(w), p, k), mulmatrix(F(g), p, k)
    mat = fmpz_mat([[Mg[i][j] for i in range(k)] for j in range(k)] +
                   [[-Mw[i][j] for i in range(k)] for j in range(k)])
    H, T = mat.hnf(transform=True)
    need(H == T*mat and abs(int(T.det())) == 1,
         ('unimodular kernel construction',w,g))
    basis = []
    for i in range(2*k):
        if all(H[i,j] == 0 for j in range(k)):
            basis.append([int(T[i,j]) for j in range(2*k)])
    need(len(basis) >= k, ('kernel dimension', w, g))
    values = [sum(row[j] * multiplier**j for j in range(k)) for row in basis]
    # Bezout in Z: combine all evaluation values with N to get gcd.
    coeffs = [0] * len(basis)
    d = N
    for i, value in enumerate(values):
        a, b, dd = sp.gcdex(d, value)
        a, b, dd = int(a), int(b), int(dd)
        coeffs = [a * c for c in coeffs]
        coeffs[i] += b
        d = dd
    if d != 1:
        return None
    row = [sum(c * v[j] for c, v in zip(coeffs, basis)) for j in range(2*k)]
    B, C = fmpz_poly(row[:k]), fmpz_poly(row[k:])
    relation = fmpz_poly([-(1 << p)] + [0] * (k-1) + [1])
    need((B*F(g)-C*F(w)) % relation == 0, ('local identity', w, g))
    need(gcd(int(B(multiplier)), N) == 1, ('local unit', w, g))
    return dict(B=list(map(int, B)), C=list(map(int, C)),
                B_at_multiplier=int(B(multiplier)),
                C_at_multiplier=int(C(multiplier)))

def cycle_word(start, m, d):
    x = start
    w = ''
    for _ in range(1000):
        w += str(x % 2)
        x = (m*x+d)//2 if x % 2 else x//2
        if x == start:
            return min(w[i:] + w[:i] for i in range(len(w)))
    raise RuntimeError(('cycle did not close', start,m,d))

def controls():
    rows = []
    cases = [('terminal',3,1,1),('minus5',3,-1,5),('minus17',3,-1,17),
             ('five13',5,1,13),('five17',5,1,17),('offset233_least',3,233,1907)]
    for name,m,d,start in cases:
        w = cycle_word(start,m,d)
        p,k = len(w),w.count('1')
        D = 2**p-m**k
        N = abs(D)//gcd(abs(D),abs(d))
        oldmax = max(phases(w,m,d))
        accepted = []
        for g in necklaces(p,k):
            if g == w:
                continue
            cert = local_certificate(w,g,N,m)
            if cert is None:
                continue
            need(native(g,m,d), ('control false certificate',name,g,cert))
            accepted.append(dict(word=g,maximum=str(max(phases(g,m,d))),
                                 smaller=max(phases(g,m,d))<oldmax))
        rows.append(dict(control=name,source=w,source_max=str(oldmax),N=N,
                         accepted=accepted))
    need(all(not r['accepted'] for r in rows[:3]), 'terminal or minus control')
    need(not native('11100',3,1) and not native('1100',3,1), 'rational controls')
    print(json.dumps(rows),flush=True)
    return rows

def seed_cost(U,d):
    A,S,Q = affine(U)
    k = U.count('1')
    period = 2*3**(k-1)
    residue = (d*S)%A
    e = next(i for i in range(period) if pow(2,i,A)==residue)
    while e<len(U) or 2**e<=A+d*S:
        e += period
    y=(2**e-d*S)//A
    need(y>1 and A*y+d*S==2**e,'seed integrality')
    x=y
    candidates=[]
    for j in range(len(U)+1):
        a,s,q=affine(U[:j])
        candidates.append((x,j,a,d*(A*s-a*S),A*q))
        if j<len(U):
            need(x%2==int(U[j]),('seed native parity',d,j))
            x=(3*x+d)//2 if U[j]=='1' else x//2
    need(x==2**(e-len(U)),'power endpoint')
    _,j,coef,const,den=max(candidates)
    return dict(offset=d,e=e,word_length=len(U),A=A,dS=d*S,
                endpoint_exponent=e-len(U),max_prefix=j,
                maximum=dict(power_coefficient=coef,power_exponent=e,
                             constant=const,denominator=den))

def witness():
    w,g='0011001101111','0101011011011'
    p,k=13,8
    D=2**p-3**k
    B=fmpz_poly([2048,0,256,-128,0,0,0,1]); C=fmpz_poly([2048])
    relation=fmpz_poly([-8192]+[0]*7+[1])
    quotient,rem=divmod(B*F(g)-C*F(w),relation)
    need(not rem and gcd(int(B(3)),D)==1,'full unit transfer')
    hf=fmpz_poly([1,0,-1,0,0,0,1])
    tt=sp.Symbol('t')
    need(sp.Poly(tt**6-tt**2+1,tt,modulus=3).is_irreducible,
         'carrier irreducibility modulo 3')
    need([v for v in necklaces(p,k) if not(poly(v)%hf)]==[w],
         'noncyclotomic carrier isolation')
    rednorm=strip23(F(w).resultant(relation))
    same_norm=[v for v in necklaces(p,k)
               if v!=w and strip23(F(v).resultant(relation))==rednorm]
    need(all(not(ratio_allowed(F(w),F(v),relation)[0] and
                 ratio_allowed(F(v),F(w),relation)[0]) for v in same_norm),
         'S-unit isolation')
    h=poly(w).gcd(poly(g)); cofactor=poly(w)//h
    need(gcd(int(cofactor(3)),7)==7,'C2 failure at actual tau')
    need(not ratio_allowed(F(w),F(g),relation,7)[0],
         'constant denominator localization failure')
    d=233
    need(native(w,3,d) and native(g,3,d),'native words')
    xs=phases(w,3,d); ys=phases(g,3,d)
    M=int(max(xs)); z=int(min(ys)); cut=ys.index(z)
    target=g[cut:]+g[:cut]
    need(target[-1]=='0','minimum predecessor')
    U=target[:-1]; R='0'; m=M; n=M//2
    A,S,Q=affine(U); Delta=2*Q-A; J=Q*m-A*n-d*S
    need(J%Delta==0,'splice full modulus')
    h=J//Delta
    rows=[]
    for V,start,slope in [(U,n,1),(R,m,2)]:
        for j in range(len(V)):
            aj,sj,qj=affine(V[:j])
            cc=Fraction(aj*start+d*sj,qj); bb=Fraction(aj*slope,qj)
            rows.append((cc,bb))
    low=max((cc-M)/bb for cc,bb in rows); high=min(cc/bb for cc,bb in rows)
    need(low<h<high,'full phase interval')
    need([cc-bb*h for cc,bb in rows]==phases(target,3,d),'all decoded phases')
    need(max(ys)<M,'strict maximum descent')
    costs=[seed_cost(U,d),seed_cost(U,1)]
    result=dict(source=w,target=g,B=list(map(int,B)),C=list(map(int,C)),
                relation_quotient=list(map(int,quotient)),B3=int(B(3)),
                full_D=D,gcd_B3_D=gcd(int(B(3)),D),
                native_offset=d,source_phases=list(map(str,xs)),
                target_phases=list(map(str,ys)),noncyclotomic_carrier=list(map(int,hf)),
                S_unit_norm_candidates=same_norm,
                splice=dict(U=U,R=R,m=m,n=n,z=z,A=A,S=S,Q=Q,Delta=Delta,J=J,h=h,
                            lower=str(low),upper=str(high)),seed_costs=costs)
    print(json.dumps(result),flush=True)
    return result

def foundations():
    # The r=1 bound and the monotone divisor formulas in attack.md exclude
    # every r>=1; this finite code is a check of their exact inputs.
    fixtures=[('minus5',8,9,2,3,-4),('minus17',2048,2187,2,3,-2224),
              ('five13',128,125,32,25,36),('five17',128,125,32,25,48),
              ('rational19/5',32,27,4,3,14),('rational5/7',16,9,4,3,-2)]
    exclusions=[]
    for name,Q,A,q,a,num in fixtures:
        first=q*Q-a*A
        need(abs(first)>abs(num),('all-r first bound',name))
        need((q>a and Q>A) or (a>q and A>Q),('all-r monotonicity',name))
        exclusions.append(dict(control=name,first_divisor=first,numerator=num))
    source=[893,1457,2303,3572,1786]
    w='11100'; d=235
    need(phases(w,3,d)==list(map(Fraction,source)),'offset235 source')
    budget=5*(893-235)
    candidates=[]; hits=[]; r=1
    while 4**r*32-3**r*27<=budget:
        Dr=4**r*32-3**r*27
        candidates.append(r)
        if budget%Dr==0: hits.append(r)
        r+=1
    target=phases(w+'10',3,d)
    need(candidates==[1,2,3] and hits==[1],'complete offset235 r range')
    need(target==list(map(Fraction,[445,785,1295,2060,1030,515,890])),
         'offset235 target')
    # Theorem S needs coprime type, or the full quotient algebra rather
    # than just its positive real component.
    need(native('1010',3,1) and not native('1100',3,1),'S noncoprime control')
    need(F('1010')(4)==8 and F('1100')(4)==6,'S-unit ratio in wrong component')
    old_seed=seed_cost('11011010',1)
    need(old_seed['e']==158 and old_seed['endpoint_exponent']==150,
         'retained 151-bit seed control')
    # Smith-normal-form coordinate checks. In these examples some primes
    # dividing gcd(p,k) also divide D, so those primes cannot be inverted.
    rings=[]
    for p,k in ((4,2),(10,6),(25,15)):
        gg=gcd(p,k); p0=p//gg; k0=k//gg
        aa,bb,one=sp.gcdex(k0,p0); aa,bb=int(aa),int(bb)
        need(one==1,'Bezout')
        D=2**p-3**k
        tau=pow(2,aa,D)*pow(3,bb,D)%D
        z=pow(2,p0,D)*pow(3,-k0,D)%D
        need(pow(z,gg,D)==1 and pow(tau,k0,D)*pow(z,bb,D)%D==2
             and pow(tau,p0,D)*pow(z,-aa,D)%D==3,'torsion-ring evaluation')
        rings.append(dict(p=p,k=k,D=D,tau=tau,zeta=z,gcd_D_g=gcd(D,gg)))
    result=dict(all_r_exclusions=exclusions,offset235_r_range=candidates,
                offset235_hits=hits,offset235_target=list(map(str,target)),
                torsion_examples=rings,S_noncoprime_counterexample={
                    'source':'1010','target':'1100','beta':4,'ratio':'3/4',
                    'target_unit_phases':list(map(str,phases('1100')))},
                retained_151_bit_seed=old_seed)
    print(json.dumps(result),flush=True)
    return result
