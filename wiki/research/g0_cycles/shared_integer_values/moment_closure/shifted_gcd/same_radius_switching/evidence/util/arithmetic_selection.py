"""Exact offset, selected-residue and feasible-profile checks for L11913-L11915.

The certificate verifier uses only integers. SymPy supplies exact integer
resultants on the declared finite subcollection, never a primality premise.
"""
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import json

import sympy as sp

from .checks import require
from .global_references import A, B, C, data


def inputs():
    asset = Path(__file__).resolve().parents[1] / 'assets' / 'selection_witnesses.json'
    return json.loads(asset.read_text())


def certified_factors(witness):
    certs = witness['prime_certificates']
    proved = {2}

    def verify(p):
        if p in proved:
            return
        require(p > 2 and str(p) in certs, 'prime certificate is present')
        row = certs[str(p)]
        factors = {int(q): e for q, e in row['factors'].items()}
        require(all(2 <= q < p and isinstance(e, int) and e > 0
                    for q, e in factors.items()), 'recursive prime factors decrease')
        require(prod(q**e for q, e in factors.items()) == p-1, 'complete p-minus-one factorization')
        for q in factors:
            verify(q)
        g = row['base']
        require(1 < g < p and pow(g, p-1, p) == 1, 'Lucas full exponent')
        for q in factors:
            require(gcd(pow(g, (p-1)//q, p)-1, p) == 1, 'Lucas full multiplicity')
        proved.add(p)

    primes = witness['C_factors']
    require(len(primes) == len(set(primes)) == 5, 'five distinct offset factors')
    require(prod(primes) == C, 'actual offset factor product')
    for p in primes:
        verify(p)
    require(len(proved)-1 == len(certs) == 48, 'all retained certificate nodes checked')
    return primes


def affine_power(slope, n, modulus):
    f, result = (slope, 1), (1, 0)
    while n:
        if n & 1:
            result = (f[0]*result[0] % modulus,
                      (f[0]*result[1]+f[1]) % modulus)
        f = (f[0]*f[0] % modulus, (f[0]*f[1]+f[1]) % modulus)
        n //= 2
    return result


def joint_prime_control(witness, primes):
    exponent = lcm(*(p*(p-1) for p in primes))
    require(exponent == witness['joint_prime_exponent'], 'whole-word exponent')
    require(exponent.bit_length() == 445, 'compressed exponent domain')
    for p in primes:
        modulus = p**3
        alpha = pow(3, 266, modulus)*pow(2, -422, modulus) % modulus
        beta = pow(3, 267, modulus)*pow(2, -423, modulus) % modulus
        f = affine_power(alpha, exponent, modulus)
        g = affine_power(beta, exponent, modulus)
        d_over_q = (1-f[0]*g[0]) % modulus
        s_over_q = (g[0]*f[1]+g[1]) % modulus
        require(d_over_q % (p*p) == 0 and d_over_q != 0, 'exact valuation of complete D is two')
        require(s_over_q % (p*p) == 0 and s_over_q != 0, 'exact valuation of complete S is two')
    require(3*B < 4*A and 5*A < 4*B, 'alpha enclosure')
    require(9*2*B < 8*3*A and 5*3*A < 6*2*B, 'beta enclosure')
    require(25*3*A*A < 24*2*B*B, 'positive closing product enclosure')
    require(317*C < 512*C < B, 'nonordinary phase size')


def wrong_prime_predicate(primes):
    p = primes[0]
    require(p == 6216499, 'selected prime input')
    require(pow(2, 645707, p) == 3, 'discrete logarithm witness')
    factors = {int(q) for q in inputs()['prime_certificates'][str(p)]['factors']}
    require(all(pow(2, (p-1)//q, p) != 1 for q in factors), 'two is primitive modulo selected prime')
    aa, bb = (422-266*645707) % (p-1), (1-645707) % (p-1)
    require((aa, bb) == (2304304, 5570792), 'count congruence coefficients')
    require(not any((aa*m+bb*n) % (p-1) == 0
                    for m in range(1,41) for n in range(m+1)), 'short count filter is empty')
    m, n = 2376, 1557
    require((aa*m+bb*n) % (p-1) == 0, 'nonempty repaired count input')
    require(3**(266*m+n) < 2**(422*m+n), 'repaired count closes positively')
    for word, expected_s in [('0'*819+'1'*1557, 5963909),
                             ('0'*818+'10'+'1'*1556, 1310784)]:
        pp = qq = 1
        ss = 0
        modulus = p*p
        for bit in map(int, word):
            a, b = pow(3,266+bit,modulus), pow(2,422+bit,modulus)
            pp, qq, ss = a*pp % modulus, b*qq % modulus, (a*ss+b*qq) % modulus
        require((qq-pp) % modulus == 26294162047262, 'exact first-order D valuation')
        require(ss % p == expected_s != 0, 'ordering changes numerator but not paid first valuation')
        require(C*ss % p == 0, 'offset already pays the prime')


def profile(word):
    m, n = len(word), sum(word)
    f, t = [], 0
    for x in word:
        t += n-m*x
        f.append(t)
    low = min(f)
    k = [None]*m
    for value in f:
        level, residue = divmod(value-low, m)
        require(k[residue] is None, 'distinct discrepancy residues')
        k[residue] = level
    require(None not in k and k[0] == 0, 'normalized complete profile')
    require(feasible(m,n,k), 'binary feasibility')
    extended = k+[-1]
    jumps = [extended[r-1]-extended[r] for r in range(1,m+1)
             if extended[r-1] != extended[r]]
    return k, jumps, [value-low for value in f]


def feasible(m,n,k):
    return all(k[(r+n) % m]-k[r] in ((0,-1) if r+n < m else (0,1))
               for r in range(m))


def reconstruct(m,n,k):
    word, r = [], 0
    for _ in range(m):
        dest = (r+n) % m
        bit = (r+n)//m+k[r]-k[dest]
        require(bit in (0,1), 'reconstruction is binary')
        word.append(bit)
        r = dest
    require(sum(word) == n and profile(word)[0] == k, 'complete profile reconstruction')
    return word


def selected_tau(d,m,n):
    # r*n+s*m=1, with n invertible modulo m.
    r = pow(n,-1,m)
    s = (1-r*n)//m
    u = B*pow(A,-1,d) % d
    lam = 3*pow(2,-1,d) % d
    tau = pow(u,r,d)*pow(lam,s,d) % d
    require(pow(tau,n,d) == u and pow(tau,m,d) == lam, 'selected residue retains full divisor')
    return tau


def profile_checks():
    checked = 0
    for m in range(2,17):
        for w in product((0,1), repeat=m):
            n = sum(w)
            if not n or gcd(m,n) != 1:
                continue
            k,jumps,_ = profile(w)
            checked += 1
            require(len(jumps) != 2, 'no feasible two-jump profile')
            if len(jumps) == 1:
                require(not any(k), 'one-jump classification')
            if len(jumps) == 3:
                support = [r for r,v in enumerate(k) if v]
                h,ell = min(support),max(support)+1
                require(k == [int(h <= r < ell) for r in range(m)]
                        and 1 <= h < ell <= min(n,m-n), 'three-jump classification')
    require(checked == 66126, 'complete binary profile coverage through sixteen')
    intervals = 0
    for m in range(3,61):
        for n in range(1,m):
            if gcd(m,n) != 1:
                continue
            for h in range(1,m):
                for ell in range(h+1,m):
                    k = [int(h <= r < ell) for r in range(m)]
                    require(feasible(m,n,k) == (ell <= min(n,m-n)), 'interval feasibility iff endpoints')
                    intervals += 1
    require(intervals == 933614, 'full declared interval domain')


def selected_gcd_checks():
    rows = resultants = 0
    x = sp.Symbol('X')
    for m in range(5,41):
        for n in range(2,m-1):
            if gcd(m,n) != 1:
                continue
            h,ell = 1,min(n,m-n)
            if ell < 2:
                continue
            w = reconstruct(m,n,[int(h <= r < ell) for r in range(m)])
            p,q,s = data(w)
            d = q-p
            if d <= 0:
                continue
            tau = selected_tau(d,m,n)
            _,_,f = profile(w)
            value = sum(pow(tau,t,d) for t in f) % d
            residual = (1-pow(tau,h,d)+pow(tau,ell,d)) % d
            require((2*(tau-1)*value-residual) % d == 0, 'exact Abel residual identity')
            require(gcd(tau-1,d) == 1, 'selected residue minus one is a unit')
            require(gcd(d,s) == gcd(d,value) == gcd(d,residual), 'full selected gcd equality')
            rows += 1
            if m <= 17:
                resultant = int(sp.resultant(2*x**m-3,1-x**h+x**ell,x))
                require(resultant != 0 and abs(resultant) < 5**m, 'exact small resultant bound')
                require(resultant % gcd(d,s) == 0, 'resultant contains full selected gcd')
                resultants += 1
    require(rows == 293 and resultants == 47, 'declared full-divisor and resultant coverage')
    for n in (2,4,10,100,1000):
        m = 2*n+1
        w = [0]*(n+1)+[1]*n
        k,jumps,f = profile(w)
        require(max(map(abs,jumps)) == 1 and max(k) == n//2, 'unbounded levels with unit jumps')
        require(max(f) == n*(n+1), 'complete two-run discrepancy range')
    p,q,_ = data([0,0,0,0,1,1])
    d = q-p
    tau = B*pow(A,-1,d) % d
    require(d.bit_length() == 2534 and (2*pow(tau,3,d)-3) % d != 0,
            'primitive noncoprime word resists reduced-count root')
    p = q = 1
    s = 0
    for bit in (0,0,1):
        a,b = 5**(1+bit),2**(3+bit)
        p,q,s = a*p,b*q,a*s+b*q
    require(q-p == 399 and gcd(q-p,s) == 3, 'five-multiplier balanced unit control')


def check_all():
    witness = inputs()
    primes = certified_factors(witness)
    joint_prime_control(witness,primes)
    wrong_prime_predicate(primes)
    profile_checks()
    selected_gcd_checks()
