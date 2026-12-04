"""Calibrated branching heuristic for NW32 violations (a model, not a native count).
N_1 ~ Poisson(2^(h-1)*a1*2^(-I h)); each depth-j survivor survives the next block
independently with p_j = kappa_j 2^(-I h); weights i.i.d. 1+Exp(m).  NW32 is
violated at h if W_(j+1) > c_h W_j for some 1<=j<=31, c_h=(7/3)(29/30)^h."""
import numpy as np, sys, math
rng = np.random.default_rng(20261028)
I = 0.050044472811
a1 = 0.2
kap = [0.41, 0.51, 0.54, 0.57, 0.59, 0.62, 0.65] + [float(sys.argv[1])] * 40
m = float(sys.argv[2])
trials = int(sys.argv[3])
H = range(71, int(sys.argv[4]))

def wsum(n):
    if n > 200000:
        return n * (1 + m) + rng.normal(0, math.sqrt(n) * m)
    return float(n + rng.exponential(m, size=n).sum())
tot = 0.0
anyv = 0
first = []
for t in range(trials):
    v = 0
    for h in H:
        c = 7 / 3 * (29 / 30) ** h
        q = 2 ** (-I * h)
        lam = 2.0 ** (h - 1) * a1 * q
        N = rng.poisson(lam) if lam < 1000000000000.0 else lam
        W = wsum(N) if N < 1000000000000.0 else N * (1 + m)
        for j in range(1, 32):
            if N == 0:
                break
            pj = min(1.0, kap[j - 1] * q)
            N2 = rng.binomial(int(N), pj) if N < 1000000000000.0 else N * pj if N * pj >= 1000000000000.0 else int(rng.poisson(N * pj))
            W2 = wsum(N2) if N2 < 1000000000000.0 else N2 * (1 + m)
            if W2 > c * W:
                v += 1
                first.append(h)
                break
            N, W = (N2, W2)
    tot += v
    anyv += v > 0
print(f'kappa_inf={sys.argv[1]} m={m} heights 71..{int(sys.argv[4]) - 1}: mean violating heights {tot / trials:.2f}, P(any)={anyv / trials:.3f}, median first {(sorted(first)[len(first) // 2] if first else None)}')
