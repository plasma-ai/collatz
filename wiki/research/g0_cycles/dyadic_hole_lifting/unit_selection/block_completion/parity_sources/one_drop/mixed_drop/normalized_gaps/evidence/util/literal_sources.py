"""Exact check of the block-response linearization (BRL-1) on literal mixed-drop words.
Word: M blocks (type0: permutation of 1113, type1: 1111), ell-1 ones, closing k.
States x_0..x_{K-1}, x_{j+1}=(3x_j+1)/2^{e_j}; x_0=sum_j 3^(K-1-j)2^(E_<j)/D."""
from support import require, OUTPUT
import random, itertools, sys
from fractions import Fraction as Fr
PERMS = [(3, 1, 1, 1), (1, 3, 1, 1), (1, 1, 3, 1), (1, 1, 1, 3)]

def cB(p):
    e1, e2, e3, _ = p
    return 27 + 9 * 2 ** e1 + 3 * 2 ** (e1 + e2) + 2 ** (e1 + e2 + e3)

def word(types, perm, ell, k):
    w = []
    for t, p in zip(types, perm):
        w += list(PERMS[p]) if t == 0 else [1, 1, 1, 1]
    w += [1] * (ell - 1) + [k]
    return w

def states(w):
    K = len(w)
    E = sum(w)
    D = 2 ** E - 3 ** K
    require(D > 0, 'literal_sources: D > 0')
    num = 0
    Ep = 0
    for j, e in enumerate(w):
        num += 3 ** (K - 1 - j) * 2 ** Ep
        Ep += e
    x = [Fr(num, D)]
    for e in w[:-1]:
        x.append((3 * x[-1] + 1) / 2 ** e)
    require((3 * x[-1] + 1) / 2 ** w[-1] == x[0], 'literal_sources: (3 * x[-1] + 1) / 2 ** w[-1] == x[0]')
    return (x, K, E, D)

def check(seed, M=14, ell=3):
    rnd = random.Random(seed)
    types = [rnd.randrange(2) for _ in range(M)]
    perm = [rnd.randrange(4) for _ in range(M)]
    K = 4 * M + ell
    Eb = sum((6 if t == 0 else 4 for t in types)) + ell - 1
    k = 1
    while 2 ** (Eb + k) <= 3 ** K:
        k += 1
    w = word(types, perm, ell, k)
    x, K, E, D = states(w)
    rho = Fr(3 ** K, 2 ** E)
    labels = sorted(rnd.sample([4 * i for i in range(M + 1)], 6))
    coef = [Fr(rnd.randrange(-50, 51), 2 ** rnd.randrange(4) * 3 ** rnd.randrange(3)) or Fr(1) for _ in labels]
    Ecum = [0]
    for e in w:
        Ecum.append(Ecum[-1] + e)
    mu = [Fr(3 ** p, 2 ** Ecum[p]) for p in labels]
    Lam = sum((c * m for c, m in zip(coef, mu)))
    Z = lambda xs: sum((c * xs[p] for c, p in zip(coef, labels)))
    Z0 = Z(x)
    bad = 0
    tested = 0
    for b in range(M):
        if types[b]:
            continue
        q = 4 * b
        nu = Fr(2 ** Ecum[q], 3 ** (q + 4))
        Lle = sum((c * m for c, m, p in zip(coef, mu, labels) if p <= q))
        R = Lam / (1 - rho) - Lle
        for p2 in range(4):
            if p2 == perm[b]:
                continue
            pp = list(perm)
            pp[b] = p2
            x2, _, _, _ = states(word(types, pp, ell, k))
            dZ = Z(x2) - Z0
            pred = nu * R * (cB(PERMS[p2]) - cB(PERMS[perm[b]]))
            tested += 1
            bad += dZ != pred
    fb = [b for b in range(M) if types[b] == 0]
    lin_bad = 0
    if len(fb) >= 2:
        b1, b2 = (fb[0], fb[-1])
        pp = list(perm)
        pp[b1] = (pp[b1] + 1) % 4
        pp[b2] = (pp[b2] + 2) % 4
        a = list(perm)
        a[b1] = pp[b1]
        c = list(perm)
        c[b2] = pp[b2]
        Za = Z(states(word(types, a, ell, k))[0])
        Zc = Z(states(word(types, c, ell, k))[0])
        Zb = Z(states(word(types, pp, ell, k))[0])
        lin_bad = Zb - Z0 != Za - Z0 + (Zc - Z0)
    return (tested, bad, lin_bad)

def lo_sep(n=6, ratio=Fr(81, 64) ** 8):
    vals = [65, 89, 125, 179]
    ws = [ratio ** (-j) for j in range(n)]
    sums = sorted((sum((w * v for w, v in zip(ws, ch))) for ch in itertools.product(vals, repeat=n)))
    return min((b - a for a, b in zip(sums, sums[1:]))) / ws[-1]
if __name__ == '__main__':
    T = B = L = 0
    for s in range(40):
        t, b, l = check(s)
        T += t
        B += b
        L += l
    print('BRL-1 single-block predictions', T, 'mismatches', B, 'joint-linearity failures', L)
    for r in (6, 7, 8):
        print('LO min separation / smallest weight, block stride', r, ':', float(lo_sep(5, Fr(81, 64) ** r)))
