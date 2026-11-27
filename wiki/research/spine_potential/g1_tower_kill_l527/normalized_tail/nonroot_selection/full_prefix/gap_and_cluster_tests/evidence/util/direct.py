"""Full convex progression minima and balanced determinant first tests.

No level cap or omitted partial carry prime powers in complete_best().
Formal-word tests check source classes only and assert no integer realization.
"""
from tools import Checker
CHECKER = Checker(quiet=True)

def check(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise AssertionError(message)
from fractions import Fraction as F
from math import gcd, isqrt, log2
from pathlib import Path
import json
import random
import sys
from sympy import divisors
from sympy.ntheory import sqrt_mod
from inputs import content, climbs_of_seed, norm1, adaptive_D
from gaps import paired_word, alternating_word

def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def v(x, p):
    if not x:
        raise ValueError('valuation at zero')
    r = 0
    while x % p == 0:
        x //= p
        r += 1
    return r

def progression(a, b, q, D, r=0, m=1):
    H = lambda j: norm1(a, b, q, r + m * j, D)
    delta = lambda j: H(j + 1) - H(j)
    lo, hi = (-1, 1)
    while delta(lo) >= 0:
        lo = 2 * lo
    while delta(hi) < 0:
        hi = 2 * hi
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if delta(mid) < 0:
            lo = mid
        else:
            hi = mid
    k = r + m * hi
    check(norm1(a, b, q, k, D) <= min(norm1(a, b, q, k - m, D), norm1(a, b, q, k + m, D)), 'norm1(a,b,q,k,D)<=min(norm1(a,b,q,k-m,D),norm1(a,b,q,k+m,D))')
    return (norm1(a, b, q, k, D), k)

def roots3(D, L):
    if not L:
        return [0]
    roots = [1, 2]
    m = 3
    for _ in range(1, L):
        roots = [r + t * m for r in roots for t in range(3) if ((r + t * m) ** 2 + D) % (3 * m) == 0]
        m *= 3
    check(len(roots) == 2 and all(((r * r + D) % m == 0 for r in roots)), 'len(roots)==2 and all((r*r+D)%m==0 for r in roots)')
    return roots

def complete_best(a, b, q, N, C, D, sigma):
    best = None
    d_roots = []
    for d in divisors(C):
        d = int(d)
        roots = [0] if d == 1 else list(map(int, sqrt_mod(-D, d, all_roots=True)))
        d_roots += [(d, r) for r in roots]
    for L in range(sigma + 1):
        m3 = 3 ** L
        rootset = [0] if not L else [(r - q * pow(b, -1, m3)) % m3 for r in roots3(D, L)]
        for r3 in rootset:
            for d, rd in d_roots:
                r = r3 + m3 * ((rd - r3) * pow(m3, -1, d) % d) if d > 1 else r3
                m = m3 * d
                for p in (0, 1):
                    rr = r + m * ((p - r) % 2)
                    H, k = progression(a, b, q, D, rr, 2 * m)
                    ratio = F(2 ** (2 * N + p) * m3 * d, H)
                    if best is None or ratio > best[0]:
                        best = (ratio, k, L, d)
    ratio, k, L, d = best
    T, coeff = content(a, b, q, k, D)
    exact = F(2 ** (2 * N + k % 2) * (T >> v(T, 2)), sum((abs(z) for z in coeff)))
    check(exact == ratio, 'exact==ratio')
    return dict(E=str(ratio), logE=lg(ratio), k=k, L=L, carry=d, D=D)

def balanced(C):
    t = 3 if C % 4 == 1 else 9
    s = isqrt(t * C - 1)
    while gcd(s, 6 * C) != 1:
        s -= 1
    check(s >= 1, 's>=1')
    D = t * C - s * s
    check(D > 0 and D % 4 == D % 3 == 2 and (gcd(D, C) == 1), 'D>0 and D%4==D%3==2 and gcd(D,C)==1')
    check((s * s + D) % C == 0, '(s*s+D)%C==0')
    return (D, s, t)

def checks():
    a, b, N, C, D = (9, 5, 3, 211, 2)
    q = 2 ** N * C
    H, k = progression(a, b, q, D)
    check(k == 0 and F(q, a + b) == F(844, 7), 'k==0 and F(q,a+b)==F(844,7)')
    print(json.dumps(dict(test='centre_control', seed=27, time=N, a=a, b=b, C=C, k=k, H=H, nominal=str(-F(q, a + b)))), flush=True)
    rng = random.Random(1102)
    cases = 0
    for _ in range(300):
        a, b, q, D = [rng.randint(1, 25) for _ in range(4)]
        m = rng.randint(1, 16)
        r = rng.randrange(m)
        H, k = progression(a, b, q, D, r, m)
        brute = min((norm1(a, b, q, r + m * j, D) for j in range(-100, 101)))
        check(H == brute, 'H==brute')
        cases += 1
    print(json.dumps(dict(test='progression_audit', cases=cases)), flush=True)
    total = 0
    for M in (27, 97, 871, 6171):
        for n, a, b, N, sigma, d in climbs_of_seed(M, 2000):
            C = 3 ** d - 2 ** d
            q = 2 ** N * C
            for D in set((2, 14, 26, adaptive_D(C), balanced(C)[0])):
                if gcd(D, C) != 1:
                    continue
                for k in (-7, -1, 0, 1, 9, rng.randrange(-1000, 1000)):
                    T, co = content(a, b, q, k, D)
                    Q = (k * n + C) ** 2 + D * n * n
                    L = min(sigma, v(Q, 3))
                    carry = gcd(C, k * k + D)
                    check(T == 2 ** (1 - k % 2) * 3 ** L * carry, 'T==2**(1-k%2)*3**L*carry')
                    G = [x // T for x in co]
                    val = G[0] * M * M + G[1] * M + G[2]
                    E = F(2 ** v(val, 2), sum((abs(x) for x in G)))
                    bound = F(M * M * 2 ** (k % 2) * 3 ** L * carry, Q)
                    check(E <= bound <= F(2 * M * M * 3 ** L * carry, D * n * n), 'E<=bound<=F(2*M*M*3**L*carry,D*n*n)')
                    if D == adaptive_D(C):
                        check(E <= F(M * M * 3 ** L, n * n), 'E<=F(M*M*3**L,n*n)')
                    total += 1
    print(json.dumps(dict(test='state_bound_and_adaptive_price', cases=total)), flush=True)

def actual():
    selected = []
    for M in (27, 97):
        selected.extend([(M, row) for row in climbs_of_seed(M, 2000)[:2]])
    for M, (n, a, b, N, sigma, depth) in selected:
        C = 3 ** depth - 2 ** depth
        q = 2 ** N * C
        D, s, t = balanced(C)
        for name, D0 in [('fixed', 2), ('linear', adaptive_D(C)), ('balanced', D)]:
            row = complete_best(a, b, q, N, C, D0, sigma)
            T, co = content(a, b, q, row['k'], D0)
            G = [z // T for z in co]
            value = G[0] * M * M + G[1] * M + G[2]
            check(value > 0, 'positive selected actual value')
            actual_ratio = F(2 ** v(value, 2), sum(abs(z) for z in G))
            check(actual_ratio == F(row['E']), 'selected original-bank value has the stated exact ratio')
            row.update(content=T, coefficients_descending=G, value=value, value_v2=v(value, 2))
            check(F(row['E']) <= M * M, "F(row['E'])<=M*M")
            print(json.dumps(dict(test='complete_actual', seed=M, time=N, depth=depth, state=n, sigma=sigma, C=C, kind=name, s=s, t=t, **row)), flush=True)

def formal():
    for name, maker in [('paired', paired_word), ('alternating', alternating_word)]:
        word = maker(180)[0]
        a, b, t, sigma = (1, 0, 0, 0)
        anchor = 0
        while t < len(word):
            if word[t] and (not t or not word[t - 1]):
                d = 0
                while t + d < len(word) and word[t + d]:
                    d += 1
                if d >= 2 and sigma:
                    anchor += 1
                    C = 3 ** d - 2 ** d
                    q = 2 ** t * C
                    L = 0
                    while 3 ** L * 2 * C <= 2 * (2 ** d - 1) ** 2:
                        L += 1
                    L = min(L, sigma)
                    mod = 3 ** L
                    eprev = 2 if name == 'paired' or anchor % 2 == 1 else 3
                    check((b * pow(2 ** t, -1, mod) + pow(2, -(eprev + 2), mod)) % mod == 0, '(b*pow(2**t,-1,mod)+pow(2, -(eprev+2),mod))%mod==0')
                    check((q * pow(b, -1, mod) - pow(2, d + eprev + 2, mod)) % mod == 0, '(q*pow(b,-1,mod)-pow(2,d+eprev+2,mod))%mod==0')
                    H0, k0 = progression(a, b, q, 2)
                    candidate = [progression(a, b, q, 2, (r - q * pow(b, -1, mod)) % mod, mod) for r in roots3(2, L)]
                    H, k = min(candidate)
                    print(json.dumps(dict(test='formal_required_class', name=name, anchor=anchor, depth=d, L=L, modulus=mod, ordinary_k=k0, class_k=k, distance=abs(k - k0), relative_distance=str(F(abs(k - k0), mod)), norm_penalty=str(F(H, H0)), log_penalty=lg(F(H, H0)))), flush=True)
            if word[t]:
                a, b, sigma = (3 * a, 3 * b + 2 ** t, sigma + 1)
            t += 1

def controls():
    cases = 0
    for M, p, eta in [(27, 3, 1), (17, 3, -1), (7, 5, 1)]:
        n, a, b, N, sigma = (M, 1, 0, 0, 0)
        for _ in range(180):
            if n % 2 and N and (p - 2) * n + eta:
                depth = v((p - 2) * n + eta, 2)
                if depth >= 2:
                    C = eta * (p ** depth - 2 ** depth) // (p - 2)
                    check((p - 2) * C == eta * (p ** depth - 2 ** depth), '(p-2)*C==eta*(p**depth-2**depth)')
                    absC = abs(C)
                    t = p if p * absC % 4 == 3 else 3 * p
                    s = isqrt(t * absC - 1)
                    while gcd(s, 2 * p * absC) != 1:
                        s -= 1
                    D = t * absC - s * s
                    check(D > 0 and D % 4 == 2 and D % p and (gcd(D, C) == 1), 'D>0 and D%4==2 and D%p and gcd(D,C)==1')
                    q = 2 ** N * C
                    check(a * M + b == 2 ** N * n, 'a*M+b==2**N*n')
                    for k in (-17, -1, 0, 1, 29):
                        T, co = content(a, b, q, k, D)
                        stateQ = (k * n + C) ** 2 + D * n * n
                        L = min(sigma, v(stateQ, p))
                        carry = gcd(absC, k * k + D)
                        check(T == 2 ** (1 - k % 2) * p ** L * carry, 'T==2**(1-k%2)*p**L*carry')
                        G = [x // T for x in co]
                        val = G[0] * M * M + G[1] * M + G[2]
                        E = F(2 ** v(val, 2), sum((abs(z) for z in G)))
                        check(E <= F(2 * M * M * p ** L * carry, D * n * n), 'E<=F(2*M*M*p**L*carry,D*n*n)')
                        cases += 1
            if n % 2:
                n, a, b, sigma = ((p * n + eta) // 2, p * a, p * b + eta * 2 ** N, sigma + 1)
            else:
                n //= 2
            N += 1
    print(json.dumps(dict(test='both_controls_full_content_and_state_bound', cases=cases)), flush=True)
if __name__ == '__main__':
    {'checks': checks, 'actual': actual, 'formal': formal, 'controls': controls}[sys.argv[1]]()
