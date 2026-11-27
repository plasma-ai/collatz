"""Exact checks: source hypotheses, weighted cuts, and return windows.

No finite check verifies the ineffective Corvaja--Zannier inequality.
All fixtures retain one ordinary root and its original parameter.
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, isqrt
from pathlib import Path
import importlib.util
import json
import sys

BASE = Path(__file__).resolve().parents[5]
spec = importlib.util.spec_from_file_location('boundary_literal_cuts', BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py')
cuts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cuts)


def need(value, msg):
    if not value:
        raise ArithmeticError(msg)


def v2(n):
    need(n != 0, 'nonzero valuation input')
    return (abs(n) & -abs(n)).bit_length()-1


def data(word, base=3, sign=1):
    t = o = e = 0
    for d in word:
        e = base**d*e + sign*(1 << (t+d))
        t += d+1
        o += d
    return t, o, e


def in_d(z):
    return z > 0 and z % 16 in (4, 8, 12)


def future(z, cap=40, base=3, sign=1):
    word, anchors = [], [z]
    while len(word) < cap and in_d(z):
        d = v2(z)
        y = (base**d*z + sign*(1 << d)) >> (d+1)
        if not in_d(y):
            return tuple(word), anchors, (d, y)
        word.append(d)
        anchors.append(y)
        z = y
    return tuple(word), anchors, None


def exponent_valuation(a, k, h, bits=1024):
    value = (a*pow(3, k, 1 << bits)+h) % (1 << bits)
    need(value != 0, 'sufficient modular precision')
    return v2(value)


def xgcd(a, b):
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r//r
        old_r, r = r, old_r-q*r
        old_s, s = s, old_s-q*s
        old_t, t = t, old_t-q*t
    return (old_r,old_s,old_t) if old_r >= 0 else (-old_r,-old_s,-old_t)


def row_hnf(rows):
    a, b = rows[0]
    vertical = 0
    for x, y in rows[1:]:
        g, u, v = xgcd(a, x)
        vertical = gcd(vertical, (a*y-x*b)//g)
        b = u*b+v*y
        a = g
        if vertical:
            b %= vertical
    need(vertical > 0, 'rank two')
    need(all(x % a == 0 and (y-(x//a)*b) % vertical == 0 for x,y in rows), 'HNF contains all rows')
    return (a,b), (0,vertical)


def nearest(num, den):
    return (2*num+den)//(2*den)


def gauss(u, v):
    while True:
        nu, nv = sum(x*x for x in u), sum(x*x for x in v)
        if nu > nv:
            u, v = v, u
            nu, nv = nv, nu
        m = nearest(sum(x*y for x,y in zip(u,v)), nu)
        if m == 0:
            return u, v
        v = tuple(y-m*x for x,y in zip(u,v))


def tracked_reduction(rows):
    size = len(rows)
    a,b = rows[0]
    uc = [1]+[0]*(size-1)
    vc = [0]*size
    vertical = 0
    largest = 1
    def track(*vectors):
        nonlocal largest
        largest = max(largest,*(abs(x).bit_length() for v in vectors for x in v))
    for i,(x,y) in enumerate(rows[1:],1):
        ei = [0]*size
        ei[i] = 1
        g,s,t = xgcd(a,x)
        cand = [(a//g)*e-(x//g)*u for e,u in zip(ei,uc)]
        candvalue = (a*y-x*b)//g
        newvert,s2,t2 = xgcd(vertical,candvalue)
        newvc = [s2*v+t2*c for v,c in zip(vc,cand)]
        newuc = [s*u+t*e for u,e in zip(uc,ei)]
        a,b = g,s*b+t*y
        vertical,vc,uc = newvert,newvc,newuc
        if vertical:
            m,b = divmod(b,vertical)
            uc = [u-m*v for u,v in zip(uc,vc)]
        track(uc,vc)
    u,v = (a,b),(0,vertical)
    while True:
        nu,nv = sum(x*x for x in u),sum(x*x for x in v)
        if nu > nv:
            u,v,uc,vc = v,u,vc,uc
            nu,nv = nv,nu
        m = nearest(sum(x*y for x,y in zip(u,v)),nu)
        if not m:
            break
        v = tuple(y-m*x for x,y in zip(u,v))
        vc = [y-m*x for x,y in zip(uc,vc)]
        track(uc,vc)
    for vector,coefs in ((u,uc),(v,vc)):
        need(tuple(sum(c*r[j] for c,r in zip(coefs,rows)) for j in (0,1)) == vector,
             'all reduction coefficients reproduce the power-bearing row combination')
    return u,v,largest


def multiplicative_certificate(residue, bits):
    """Convergents certify absence of |A D| below a threshold < modulus/2.

    D=A*residue-modulus*B. Legendre's criterion applies if the product
    is below modulus/2. The report does not label the unrestricted best
    product an exact minimum when the criterion is not in its range.
    """
    modulus = 1 << bits
    x,y = residue % modulus,modulus
    qm2,qm1 = 1,0
    sign = 1
    best_tuple = None
    count = 0
    lower_product_bits = bits*2
    while y:
        a = x//y
        q = a*qm1+qm2
        next_x,next_y = y,x-a*y
        # The convergent error is the signed next Euclidean remainder.
        D = sign*next_y
        if q and D:
            lb = q.bit_length()+abs(D).bit_length()-2
            lower_product_bits = min(lower_product_bits,lb)
            if best_tuple is None or lb <= best_tuple[0].bit_length():
                candidate = (abs(q*D),q,D)
                if best_tuple is None or candidate < best_tuple:
                    best_tuple = candidate
            count += 1
        qm2,qm1 = qm1,q
        sign = -sign
        x,y = next_x,next_y
    best,A,D = best_tuple
    threshold = 1 << (9*bits//10)
    need(threshold < modulus//2,'Legendre range for the tested threshold')
    witness = [A,D] if bits <= 512 else dict(A_bits=A.bit_length(),D_bits=abs(D).bit_length(),product_bits=best.bit_length())
    return dict(bits=bits,best_convergent=witness,convergents_checked=count,
                every_product_at_least_power_of_two=lower_product_bits,
                product_over_modulus=float(F(best,modulus)),
                threshold_bits=9*bits//10,
                no_nonzero_product_below_threshold=best >= threshold,
                source_odd_coefficient=A % 2 == 1)


def cut_lattice(word, lam, coef, gamma, original_mod, base=3, sign=1):
    if not word:
        return dict(rank=1, reason='no accepted future block')
    n, _, _ = data(word, base, sign)
    rows = []
    for i in range(len(word)+1):
        t,o,e = data(word[:i], base, sign)
        rows.append((coef*base**o*(1 << (n-t)), (lam*e-gamma*base**o)*(1 << (n-t))))
    h0,h1 = row_hnf(rows)
    expected = abs(coef*lam)*(1 << (n+min(word)))
    actual = h0[0]*h1[1]
    need(actual == expected, 'weighted-cut covolume')
    need(h0[0] == abs(coef), 'full coefficient gcd retained')
    short, other = gauss(h0,h1)
    tracked_short,tracked_other,coef_bits = tracked_reduction(rows)
    need((short,other) == (tracked_short,tracked_other),'tracked and untracked reductions agree')
    need(abs(short[0]*other[1]-short[1]*other[0]) == actual, 'reduced basis determinant')
    precision = n+2+v2(lam)
    p = original_mod(precision)
    for A,D in (short, other):
        need((A*p+D) % (1 << precision) == 0, 'same original power or nonpower retained by reduced basis')
    # A bounded lattice minimum cannot be asserted from a short basis alone.
    # If both basis vectors have Euclidean length squared > 2B^2,
    # Gauss reduction certifies there is no nonzero vector in [-B,B]^2.
    B = isqrt(1 << (9*n//10))
    lower_cert = sum(x*x for x in short) > 2*B*B
    return dict(time=n, blocks=len(word), index_over_2n=actual//(1 << n),
                basis=[list(short),list(other)],
                largest_reduction_coefficient_bits=coef_bits,
                min_norm2_over_index=float(F(sum(x*x for x in short),actual)),
                tested_box_bits=9*n//20, no_vector_in_tested_box=lower_cert,
                product_certificate=multiplicative_certificate(p,precision) if p % 2 and precision >= 20 else None)


def power_checks():
    out, decompositions = [], 0
    for a in (40806,1778076,83595597297259039846):
        k = 3*a+2
        bits = 512
        p = pow(3,k,22*(1 << bits))
        z = (7*(p-1)//22) % (1 << bits)
        w, _, _ = future(z, cap=80)
        for i in range(len(w)):
            T0,O0,E0 = data(w[:i])
            for ell in range(1,len(w)-i+1):
                u = w[i:i+ell]
                m = 1
                while w[i+m*ell:i+(m+1)*ell] == u:
                    m += 1
                t,o,E = data(u)
                Q = 3**o-(1 << t)
                H = Q*(22*E0-7*3**O0)+22*(1 << T0)*E
                K = k+O0
                N = exponent_valuation(7*Q,K,H)
                need(9*Q*3**O0 <= H <= 81*Q*3**O0, 'full bank bounds')
                need(H % 2 == 1, 'odd nonzero bank')
                need(N >= T0+m*t+1, 'ordinary repeated endpoint precision')
                need((7*Q*pow(3,K,11)+H) % 11 == 0, 'missing odd cofactor for the size hypothesis')
                need(81 < 70*3**20, 'uniform size argument at k >= 20')
                need(N >= 1, 'rational noninteger, hence non-pseudo-Pisot')
                decompositions += 1
        latt = cut_lattice(w,22,7,7,lambda b,k=k: pow(3,k,1 << b))
        out.append(dict(a=a,k=k,word=''.join(map(str,w)),lattice=latt))
    print(json.dumps(dict(power_fixtures=out, actual_repetition_decompositions=decompositions)),flush=True)


def periodic_checks():
    out, counts = [], dict(zero_bank=0,small_precision=0,source_hypotheses=0,actual_repetitions=0)
    for p,n,C in (((2,3),58,68),((2,3),59,76),((2,2,3),151,268),
                  ((2,2,3),149,352),((2,3,3),33,2512),((2,3,3),37,2044)):
        fixture = cuts.periodic_fixture(p,n,C)
        need(fixture is not None,'literal primitive past and first-boundary guard')
        rec,z = fixture
        tp,op,Ep = data(p)
        Qp = 3**op-(1 << tp)
        w,_,_ = future(z)
        s = v2(C)
        cases = []
        # Include all short formal targets, but credit actual repetitions separately.
        targets = [q for length in range(1,5) for q in product((2,3),repeat=length)]
        for i in range(len(w)+1):
            T0,O0,E0 = data(w[:i])
            for u in targets:
                t,o,E = data(u)
                Q = 3**o-(1 << t)
                H = Q*(Qp*E0-Ep*3**O0)+Qp*(1 << T0)*E
                e = n*op+O0
                A = C*Q*3**e
                need(A+H > 0 and (A+H) % Qp == 0,'positive exact numerator and odd divisor')
                need(abs(H) < 4*Qp*Q*3**O0,'moving past bank height')
                need(abs(H)*C < 4*A,'uniform ratio |H|/A < 4/C')
                N = v2(A+H)
                m = 0
                while w[i+m*len(u):i+(m+1)*len(u)] == u:
                    m += 1
                if m:
                    need(N >= T0+m*t,'literal endpoint precision after one fixed past')
                    counts['actual_repetitions'] += 1
                if H == 0:
                    need(N == s,'zero bank has exactly the coefficient valuation')
                    counts['zero_bank'] += 1
                elif N <= s+3:
                    counts['small_precision'] += 1
                else:
                    need(H % (1 << s) == 0,'high precision forces H divisible by 2^s')
                    q0,nu,h = (C >> s)*Q,N-s,H >> s
                    x = F(8*q0*3**e,1 << nu)
                    need(x > 1 and x.denominator > 1,'fixed delta=8 source size and non-Pisot hypotheses')
                    distance = min(x-x.numerator//x.denominator, 1-(x-x.numerator//x.denominator))
                    need(0 < distance <= F(8*abs(h),1 << nu),'positive nearest integer distance bound')
                    counts['source_hypotheses'] += 1
        lattice = cut_lattice(w,Qp,C,Ep,lambda b,e=n*op:pow(3,e,1 << b))
        out.append(dict(past=''.join(map(str,p)),n=n,C=C,slope=[tp,op],
                        guard=[rec[x] for x in ('s','d','kappa','delta','e')],
                        future=''.join(map(str,w)),lattice=lattice))
    print(json.dumps(dict(periodic_fixtures=out,cases=counts)),flush=True)


def triple_window_checks():
    words = [tuple(map(int,'2322232332232332322232222323232')),
             tuple(map(int,'3232')),tuple(map(int,'2232232'))]
    total = nonoverlap = 0
    for word in words:
        for ell in range(1,5):
            for P in set(word[i:i+ell] for i in range(len(word)-ell+1)):
                places = [i for i in range(len(word)-ell+1) if word[i:i+ell] == P]
                TP,OP,_ = data(P)
                for i,j,k in combinations(places,3):
                    r1,r2 = word[i:j],word[j:k]
                    t1,o1,E1 = data(r1)
                    t2,o2,E2 = data(r2)
                    p1,p2,q1,q2 = 3**o1,3**o2,1 << t1,1 << t2
                    Q1,Q2 = p1-q1,p2-q2
                    g = gcd(Q1,Q2)
                    coeff = (p1*Q2//g,-(p1*p2-q1*q2)//g,q2*Q1//g)
                    need(gcd(gcd(*coeff[:2]),coeff[2]) == 1,'primitive three-return relation')
                    need(sum(coeff) == 0,'common phase eliminated')
                    need(coeff[0]+F(p1,q1)*coeff[1]+F(p1*p2,q1*q2)*coeff[2] == 0,'original root eliminated')
                    # Independently evaluate the affine return on arbitrary formal z.
                    z0 = F(7,11)
                    z1 = F(p1*z0+E1,q1)
                    z2 = F(p2*z1+E2,q2)
                    value = coeff[0]*z0+coeff[1]*z1+coeff[2]*z2
                    need(value == F(Q1*E2-Q2*E1,g),'exact bank commutator after elimination')
                    if j-i >= ell:
                        need(-coeff[1] >= 3**OP,'no width improvement after charging the gcd')
                        nonoverlap += 1
                    total += 1
    # A strict scope check: finite real lemma fails at an exit endpoint.
    C0 = F(4)+F(12,11)
    C1 = F(9,8)*C0
    need(C1 == F(5)+F(8,11),'literal exit counterexample')
    need(5 % 4 != 0,'finite lemma cannot include this terminal endpoint')
    # The quinary hull is NOT its real IFS attractor.
    lo,hi = F(8,109),F(4,17)
    i3hi = (16*hi+8)/125
    i2lo = (8*lo+4)/25
    need(i3hi == F(8,85) and i2lo == F(20,109) and i3hi < i2lo,'quinary real-attractor gap')
    print(json.dumps(dict(three_return_relations=total,nonoverlap_width_checks=nonoverlap,
                         finite_exit=dict(z0=4,z1=5,C0=str(C0),C1=str(C1)),
                         quinary_hull=[str(lo),str(hi)], quinary_gap=[str(i3hi),str(i2lo)])),flush=True)


def controls():
    out = []
    for name in ('weak_fake.json','strong_fake.json'):
        raw = json.loads((BASE / 'terminal_bank/evidence/assets' / name).read_text())
        U = int(raw['U_hex'],16)
        z,rem = divmod(7*(U-1),22)
        need(rem == 0,'ordinary nonpower root')
        w,_,_ = future(z,cap=80)
        out.append(dict(control=name,blocks_checked=len(w),lattice=cut_lattice(w,22,7,7,lambda b,U=U:U % (1 << b))))
    for base,sign,z,w in ((3,-1,4,(2,)*5),(5,1,14743768,(3,3,2,2,2,3))):
        z0 = z
        for d in w:
            need(v2(z) == d,'literal signed/quinary departure')
            z = (base**d*z+sign*(1 << d)) >> (d+1)
            need(in_d(z),'literal signed/quinary terminal guard')
        # Here P=z0, lambda=c=1, gamma=0; this tests the algebra only.
        out.append(dict(control=[base,sign],start=z0,end=z,lattice=cut_lattice(w,1,1,0,lambda b,z0=z0:z0 % (1 << b),base,sign)))
    print(json.dumps(dict(control_lattices=out)),flush=True)


def small_independent_checks():
    lattice_cases = cf_cases = 0
    for ell in range(1,8):
        for word in product((2,3),repeat=ell):
            N,_,_ = data(word)
            rows = []
            for i in range(ell+1):
                t,o,e = data(word[:i])
                rows.append((7*3**o*(1 << (N-t)),(22*e-7*3**o)*(1 << (N-t))))
            u,v = row_hnf(rows)
            # An independent full-minor gcd, rather than the claimed formula.
            minor_gcd = 0
            for x,y in combinations(rows,2):
                minor_gcd = gcd(minor_gcd,x[0]*y[1]-x[1]*y[0])
            need(u[0]*v[1] == minor_gcd == 154*(1 << (N+min(word))),'independent lattice index check')
            lattice_cases += 1
    for bits in range(5,13):
        modulus = 1 << bits
        for residue in {pow(3,k,modulus) for k in range(1,30)}:
            # Reconstruct all convergents and independently enumerate all A.
            x,y = residue,modulus
            pm2,pm1,qm2,qm1 = 0,1,1,0
            products = []
            while y:
                a = x//y
                p,q = a*pm1+pm2,a*qm1+qm2
                D = q*residue-modulus*p
                if q and D:
                    products.append(abs(q*D))
                pm2,pm1,qm2,qm1 = pm1,p,qm1,q
                x,y = y,x-a*y
            brute = min(A*min(A*residue % modulus,modulus-(A*residue % modulus))
                        for A in range(1,modulus))
            if min(products) < modulus//2:
                need(min(products) == brute,'Legendre-based minimum against exhaustive enumeration')
            cf_cases += 1
    need(9**22 > 104*8**21,'certified raw-bank vacuity threshold T >= 63')
    print(json.dumps(dict(independent_lattice_cases=lattice_cases,
                         exhaustive_continued_fraction_cases=cf_cases,
                         raw_bank_vacuity_time=63)),flush=True)


def full_nonpower_checks():
    for name,expected in (('weak_fake.json',4786),('strong_fake.json',163224)):
        raw = json.loads((BASE / 'terminal_bank/evidence/assets' / name).read_text())
        U = int(raw['U_hex'],16)
        z,rem = divmod(7*(U-1),22)
        need(rem == 0,'ordinary nonpower root')
        time = blocks = 0
        while in_d(z):
            d = v2(z)
            y = (3**d*z+(1 << d)) >> (d+1)
            if not in_d(y):
                break
            time += d+1
            blocks += 1
            z = y
            need(time <= expected,'bounded full nonpower replay')
        need(time == expected,'full actual nonpower future, including terminal guards')
        certificate = multiplicative_certificate(U,time+3)
        need(certificate['no_nonzero_product_below_threshold'],'full-horizon nonpower refutes word-only tenth-bit saving')
        print(json.dumps(dict(control=name,k_scale=raw['k_scale'],time=time,blocks=blocks,
                              full_horizon_product_certificate=certificate)),flush=True)


def pd_cone_checks():
    # This is a 2-adic language test, not an ordinary infinite orbit.
    depth,bits,horizon = 2,18,9
    union_tail = F(1,8)*F(5,6)
    need(union_tail == F(5,48),'infinite pd-cone union bound')
    rows = []
    for base,sign in ((3,1),(3,-1),(5,1)):
        total = good = 0
        for initial in range(4,1 << bits,8):
            total += 1
            z = initial
            passed = True
            for time in range(horizon+1):
                forbidden_depth = depth+(2*time)//3+1
                need(forbidden_depth <= bits-time,'enough input bits for every finite cone guard')
                if z % (1 << forbidden_depth) == 0:
                    passed = False
                    break
                z = base*z//2 if z % 2 == 0 else (z+sign)//2
            good += passed
        need(F(good,total) >= F(43,48),'finite checks retain the proved infinite lower bound')
        rows.append(dict(base=base,sign=sign,initial_depth=depth,bits=bits,
                         cone_time=horizon,good=good,total=total,ratio=str(F(good,total))))
    print(json.dumps(dict(pd_cone_checks=rows,
                         proved_unconditional_pd_depth_two_mass='43/384',
                         ordinary_divergence_claimed=False)),flush=True)


if __name__ == '__main__':
    if '--full-nonpowers' in sys.argv:
        full_nonpower_checks()
    else:
        power_checks()
        periodic_checks()
        triple_window_checks()
        controls()
        small_independent_checks()
        pd_cone_checks()
