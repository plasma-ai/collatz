# Exact check of the zero-deposit window lemma on an actual integer prefix.
# c_j = 2^E_j - 2^E_(j-1) indexed by odd steps; Z_j = Y + sum_{l<=j} c_l (2/3)^l.
# If c vanishes on (n-i1, N-i0), every P supported on [i0,i1] lies in K_(n,N) and
# pi_n(P) = 3^n P(2/3) * (1, Z_(n-i1) - Y); ell_Y(pi_n(P)) = 3^n Z P(2/3).
from fractions import Fraction as F
import random
def orbit_c(M, nodd):
    x = M; E = 0; c = []; Eprev = 0
    while len(c) < nodd:
        if x % 2 == 1:
            c.append(2**E - 2**Eprev); Eprev = E; x = (3*x+1)//2
        else:
            E += 1; x //= 2
    return c
def check(M, nodd=400, trials=40):
    Y = M + 1; c = orbit_c(M, nodd); th = F(2,3)
    Z = []; s = F(Y)
    for l, cl in enumerate(c):
        s += cl * th**l; Z.append(s)
    # find long zero blocks of c
    blocks = []; j = 1
    while j < len(c):
        if c[j] == 0:
            a = j
            while j < len(c) and c[j] == 0: j += 1
            blocks.append((a, j-1))
        else: j += 1
    good = 0; tested = 0
    for (a, b) in blocks:
        L = b - a + 1
        if L < 6: continue
        # choose n,N,i0,i1 with (n-i1, N-i0) inside [a,b]: n-i1 >= a-1, N-i0-1 <= b
        for _ in range(trials):
            w = random.randint(1, max(1, (L-2)//2)); i0 = random.randint(0, 3); i1 = i0 + w
            n = a - 1 + i1  # so n-i1 = a-1, i.e. zero block starts at n-i1+1
            N = b + 1 + i0  # so N-i0-1 = b
            if N <= n + 1 or n >= len(c): continue
            p = [0]*(n+1)
            for i in range(i0, i1+1): p[i] = random.randint(-5, 5)
            if all(v == 0 for v in p): continue
            # kernel condition
            inK = all(sum(p[i]*c[k-i] for i in range(n+1) if 0 <= k-i < len(c)) == 0 for k in range(n+1, N))
            P23 = sum(F(p[i])*th**i for i in range(n+1))
            B23 = sum(sum(p[i]*c[m-i] for i in range(m+1)) * th**m for m in range(n+1))
            z1 = 3**n * P23; z2 = 3**n * B23
            ok = inK and z2 == z1*(Z[n-i1] - Y) and (Y*z1 + z2) == 3**n*Z[n-i1]*P23
            tested += 1; good += ok
    return tested, good

def run():
    random.seed(5)
    total=0
    for seed in (27,63728127,7887663552367,2**40-1,3**25):
        tested,good=check(seed)
        if tested!=good:
            raise ArithmeticError('zero-deposit identity failed')
        total+=tested
    if total!=716:
        raise ArithmeticError('zero-deposit domain changed')
    return total
