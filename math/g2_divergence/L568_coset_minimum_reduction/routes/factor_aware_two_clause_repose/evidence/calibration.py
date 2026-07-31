# Exact-arithmetic calibration of the factor-aware order import.
# All integers exact; sympy for factoring/orders. Run: venv/bin/python calib.py
from sympy import factorint, n_order, totient, primitive_root
from math import gcd, prod, lcm
import sys

def Phi_homog(e, X, Y):
    # homogenized cyclotomic Phi_e(X,Y) = Y^phi(e) * Phi_e(X/Y), exact via poly division of (X^e-Y^e) by prod of lower
    # simpler: Phi_e(X,Y) = prod_{k|e} (X^{e/k} - Y^{e/k})^{mu(k)} -- use Moebius
    from sympy import mobius, divisors
    num, den = 1, 1
    for k in divisors(e):
        t = X**(e//k) - Y**(e//k)
        m = mobius(k)
        if m == 1: num *= t
        elif m == -1: den *= t
    assert num % den == 0
    return num // den

def ordmod(a, n):
    if n == 1: return 1
    return n_order(a, n)

def ord3r_B(S, r):
    # ord_{3^r}(2^S), classical ord_{3^r}(2)=2*3^(r-1) for r>=1
    if r == 0: return 1
    o2 = 2 * 3**(r-1)
    return o2 // gcd(S, o2)

def count_star(M, r, D, S):
    # exact count side: min_k 2^{kD} * ceil(M*3^r / 2^{kS})
    q = M * 3**r
    best = None; bestk = None
    kmax = (q.bit_length() // S) + 2
    for k in range(1, kmax+1):
        c = (2**(k*D)) * ((q + 2**(k*S) - 1) // 2**(k*S))
        if best is None or c < best: best, bestk = c, k
    return best, bestk

def analyze(name, D, S, Gs, page_index=None):
    d = gcd(D, S); a, b = D//d, S//d
    F = 3**D - 2**S
    assert F > 0
    print(f"\n=== {name}: Delta={D} S={S} d={d} (a,b)=({a},{b}) F=3^{D}-2^{S}={F}")
    from sympy import divisors
    facs = {}
    for e in divisors(d):
        Fe = Phi_homog(e, 3**a, 2**b)
        facs[e] = Fe
        print(f"  Phi_{e}(3^{a},2^{b}) = {Fe} = {factorint(Fe)}")
    assert prod(facs.values()) == F, "cyclotomic product identity"
    # pairwise gcds of factors
    es = sorted(facs)
    for i in range(len(es)):
        for j in range(i+1, len(es)):
            g = gcd(facs[es[i]], facs[es[j]])
            print(f"  gcd(Phi_{es[i]},Phi_{es[j]}) = {g}")
    # per-prime data on full F
    fF = factorint(F)
    rho_num, rho_den = 3**a, 2**b
    prime_rows = []
    for p, v in sorted(fF.items()):
        rho = (rho_num * pow(rho_den, -1, p)) % p
        e_p = ordmod(rho, p)          # which Phi_e it belongs to (primitive), or intrinsic marker
        o2 = ordmod(2, p); o3 = ordmod(3, p); oB = ordmod(pow(2, S, p), p)
        idx = (p-1)//oB
        prime_rows.append((p, v, e_p, o2, o3, oB, idx))
        print(f"  p={p}^{v}: e(p)={e_p} ord2={o2} ord3={o3} ordB={oB} (p-1)/ordB={idx} v3(ordB)={v3(oB)}")
    for G in Gs:
        M = F // G
        assert F % G == 0
        # split M into factor parts by e(p)
        parts = {}
        for p, v, e_p, o2, o3, oB, idx in prime_rows:
            vp = v
            # remove G's share
            gv = 0; g = G
            while g % p == 0: gv += 1; g //= p
            vp = v - gv
            if vp > 0: parts.setdefault(e_p, []).append((p, vp))
        Mparts = {e: prod(p**v for p, v in ps) for e, ps in parts.items()}
        assert prod(Mparts.values()) == M
        omegas = {e: ordmod(pow(2, S, Me) if Me > 1 else 0, Me) if Me > 1 else 1 for e, Me in Mparts.items()}
        # recompute honestly
        omegas = {}
        for e, Me in Mparts.items():
            omegas[e] = 1 if Me == 1 else ordmod(pow(2, S, Me), Me)
        omega = 1
        for w in omegas.values(): omega = lcm(omega, w)
        phiM = int(totient(M))
        index_full = phiM // omega
        coll = prod(omegas.values()) // omega if omegas else 1
        print(f"  -- G={G}: M={M}")
        for e in sorted(Mparts):
            Me = Mparts[e]; we = omegas[e]
            phie = int(totient(Me)) if Me > 1 else 1
            print(f"     M^({e})={Me}  omega_{e}=ord(2^S)={we}  phi={phie}  index_e={phie//we if we else '-'}  v3(omega_{e})={v3(we)}  ord3(mod part)={1 if Me==1 else ordmod(3%Me if Me>3 else 3, Me) if Me>1 else 1}")
        print(f"     full: ord_M(2^S)={omega} phi(M)={phiM} index={index_full} (page: {page_index})  lcm-collision prod(w_e)/lcm={coll}  v3(omega)={v3(omega)}")
        # STAR margins over r
        sigma = v3(S); a3 = v3(omega)
        # r0 per section 7
        r0 = None
        r = 1 + sigma + a3
        while True:
            if 2**(D*S) * (M * 3**r)**D < (omega * 3**(r-1-sigma-a3))**S:
                r0 = r; break
            r += 1
        failing = []
        rows = []
        for r in range(0, r0):
            N, k = count_star(M, r, D, S)
            om_r = lcm(omega, ord3r_B(S, r))
            ok = N < om_r
            if not ok: failing.append(r)
            rows.append((r, N, k, om_r, ok))
        print(f"     sigma={sigma} a=v3(omega)={a3} r0={r0} failing r (STAR fails) = {failing}")
        for r, N, k, om_r, ok in rows:
            if not ok or r <= 2 or r in (failing[0]-1 if failing else -1, (failing[-1]+1) if failing else -1):
                print(f"       r={r}: count={N} (k={k}) ord={om_r} {'PASS' if ok else 'FAIL deficit={:.1f}x'.format(N/om_r)}")
        # per-factor-subset STAR: which subsets E of factor parts suffice at which r
        import itertools
        Es = [tuple(sorted(sub)) for n in range(1, len(Mparts)+1) for sub in itertools.combinations(sorted(Mparts), n)]
        for E in Es:
            wE = 1
            for e in E: wE = lcm(wE, omegas[e])
            fail_E = [r for r in range(0, r0) if count_star(M, r, D, S)[0] >= lcm(wE, ord3r_B(S, r))]
            print(f"     subset E={E}: lcm omega_E={wE}  failing r={fail_E if len(fail_E)<25 else str(fail_E[:6])+'...'+str(fail_E[-3:])+f' ({len(fail_E)} total)'}")
    return F, facs, prime_rows

def v3(n):
    c = 0
    while n % 3 == 0 and n > 0: n //= 3; c += 1
    return c

# tooth: verify C_pi recursion against the page's period-8 example (1,1,2,2,2,2,2,2)
def C_pi(pattern):
    Cv = 0; s = 0
    ss = []
    for dd in pattern:
        e = 1 + dd
        s_next = s + e
        Cv = 3**dd * Cv + 2**s_next
        s = s_next
    return Cv
pat = (1,1,2,2,2,2,2,2)
D8, L8 = sum(pat), len(pat); S8 = L8 + D8
F8 = 3**D8 - 2**S8
C8 = C_pi(pat)
print(f"TOOTH period-8 (1,1,2,2,2,2,2,2): Delta={D8} S={S8} F={F8} C_pi={C8} gcd={gcd(C8,F8)} C/F = {C8}/{F8} -> {C8//gcd(C8,F8)}/{F8//gcd(C8,F8)}")
assert F8 == 588665 and gcd(C8, F8) == 7 and C8 // 7 == 7050052 and F8 // 7 == 84095, "page example must reproduce"
print("TOOTH PASS: page reduction 49350364/588665 = 7050052/84095 reproduced" if C8 == 49350364 else f"NOTE: C_pi={C8} (page shows 49350364)")

# The calibration classes
analyze("period-8 residual (d=2)", 14, 22, [1, 7])
analyze("period-12 residual (d=2)", 22, 34, [1, 5])
analyze("period-14 residual (d=2)", 24, 38, [131, 23])
analyze("period-15 K=12 (d=3)", 27, 42, [1, 61], page_index=190080)
# d=1 controls
analyze("period-11 residual (d=1)", 19, 30, [1], page_index=600)
analyze("period-15 K=11 (d=1)", 26, 41, [1], page_index=1248)
# tower cross-checks: quotient conductors
print("\n=== TOWER: quotient conductors as old classes")
for (aa, bb, tag) in [(7,11,"Phi_1 of period-8 F"), (11,17,"Phi_1 of period-12 F = period-6 class 46075"), (12,19,"Phi_1 of period-14 F = period-7 class 7153"), (9,14,"Phi_1 of period-15 d=3 F = (1,2,2,2,2) class 3299")]:
    Fq = 3**aa - 2**bb
    print(f"  3^{aa}-2^{bb} = {Fq} = {factorint(Fq)}  ({tag})  ord(2^{bb}) mod = {ordmod(pow(2,bb,Fq),Fq) if Fq>1 else 1}")

# TWIN data: T_minus cycles at 1, 5, 17
print("\n=== TWIN realized cycles (T_minus)")
def twin_cycle(seed):
    x = seed; hops = []  # halvings per odd hop
    seen = []
    while True:
        assert x % 2 == 1
        y = 3*x - 1
        v = 0
        while y % 2 == 0: y //= 2; v += 1
        hops.append(v)
        x = y
        if x == seed: break
    return hops
for seed in (1, 5, 17):
    hops = twin_cycle(seed)
    L = len(hops); Ssum = sum(hops); Dt = L  # triplings = number of odd hops
    F_t = 3**Dt - 2**Ssum
    # affine numerator from cycle identity: x*(3^L - 2^S) = C_minus = sum 3^{L-1-i} 2^{s_i}, s_i = hops[0..i-1] partial sums
    s = 0; C = 0
    for i, e in enumerate(hops):
        C += 3**(L-1-i) * 2**s * 1  # minus map: constant is -1 per odd step -> C sign: x*F = C with C = sum 3^{L-1-i}2^{s_i}
        s += e
    G_t = gcd(abs(C), abs(F_t)) if F_t != 0 else abs(C)
    M_t = abs(F_t)//G_t if F_t != 0 else 0
    freebits = Ssum - L
    print(f"  seed {seed}: halving word e={tuple(hops)} L(triplings)={L} S(halvings)={Ssum} F=3^{L}-2^{Ssum}={F_t} C^-={C} check x*F=C: {seed*F_t==C}  G=gcd={G_t} M=|F|/G={M_t} window free bits Delta_w={freebits} |Q|=2^{freebits}={2**freebits}")
    if abs(F_t) > 1:
        oB = ordmod(pow(2, Ssum, abs(F_t)), abs(F_t))
        cnt = (2**freebits) * ((abs(F_t) + 2**Ssum - 1)//2**Ssum)
        print(f"    RAW-factor draft at |F|={abs(F_t)}: ord_F(2^{Ssum})={oB} vs count(k=1)={cnt} -> raw draft {'would FALSE-KILL the realized cycle' if oB > cnt else 'fails (ord<=count)'}")
        print(f"    C-reduced draft at M={M_t}: ord=1 vs count>=1 -> correctly abstains (total cancellation G=|F|)" if M_t == 1 else f"    C-reduced M={M_t}")
print("done")
