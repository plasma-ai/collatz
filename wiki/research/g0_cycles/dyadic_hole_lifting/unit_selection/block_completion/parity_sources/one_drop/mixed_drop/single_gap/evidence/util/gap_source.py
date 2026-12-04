from bootstrap import OUTPUT

"""Corrected SGR diagnostic, with safe valuation-invariance cutoffs.

All numerical scores use realized size and are diagnostics, not conditional
probability certificates. Two-responsive joint scores use lower endpoints of
each split bin. Finite checks do not supply a uniform theorem.

Single-gap response (SGR) first test on literal mixed one-drop sources.

For a zero-sum integer form T on labels of a literal positive rational cycle
and a cyclic gap G from label l to the next label f, the exact identity is

    D*T = A_G * gamma_G + B_G,

with gamma_G the integer affine constant of the arc l -> f, A_G an integer
fixed by the complementary arc W, and B_G = D*T - A_G*gamma_G. With all block
types fixed, gamma_G mod 2^u depends only on the permutations of G's first
blocks and gamma_G mod 3^u only on its last blocks. This script checks the
identity, the two injectivity claims, and computes per-form certificates.
Finite checks only; no asymptotic inference.
"""
from itertools import combinations, product
from collections import Counter
from math import gcd
from math import log2 as flog2
import json
import random
import sys
import gmpy2 as g
from gmpy2 import mpz
BLOCKS = ((1, 1, 1, 3), (1, 1, 3, 1), (1, 3, 1, 1), (3, 1, 1, 1))
L3 = flog2(3)

def log2(n):
    return float(g.log2(g.mpfr(abs(mpz(n)))))

def require(ok, msg):
    if not ok:
        raise AssertionError(msg)

def val(n, p):
    require(n, 'valuation of zero')
    return int(g.remove(abs(mpz(n)), p)[1])

def strip(n):
    n = abs(mpz(n))
    if n:
        n = g.remove(n, 2)[0]
        n = g.remove(n, 3)[0]
    return n

def mixed_word(seed):
    K, E = (15601, 24727)
    ell = K % 4 or 4
    M = (K - ell) // 4
    k0 = E - 6 * M - (ell - 1)
    rng = random.Random(seed)
    word, toggles = ([], [])
    for _ in range(M):
        t = rng.randrange(2)
        toggles.append(t)
        word.extend((1, 1, 1, 1) if t else BLOCKS[rng.randrange(4)])
    word += [1] * (ell - 1) + [k0 + 2 * sum(toggles)]
    return (word, toggles)

def literal(word):
    K, E = (len(word), sum(word))
    D = (mpz(1) << E) - mpz(3) ** K
    require(D > 0, 'positive denominator')
    n0, S = (mpz(0), 0)
    for i, e in enumerate(word):
        n0 += mpz(3) ** (K - 1 - i) << S
        S += e
    n = [n0]
    for i in range(K - 1):
        z = 3 * n[-1] + D
        require(z % (mpz(1) << word[i]) == 0 and (z >> word[i]) % 2, 'exact exponent')
        n.append(z >> word[i])
    require(3 * n[-1] + D >> word[-1] == n0, 'closure')
    h = []
    for x in n:
        require(x >= D, 'states at least one')
        t = x.bit_length() - D.bit_length()
        if x < D << t:
            t -= 1
        h.append(t)
    P = [0]
    for e in word:
        P.append(P[-1] + e)
    byh = {}
    for i, t in enumerate(h):
        byh.setdefault(t, []).append(i)
    return dict(K=K, E=E, D=D, n=n, h=h, P=P, byh=byh, w=word)

def canonical(src, labels):
    hs, nums = (src['h'], src['n'])
    hh = max((hs[t] for t in labels))
    labs = sorted(labels, key=lambda t: (nums[t] << hh - hs[t], t))
    ls = [mpz(1) << hh - hs[t] for t in labs]
    cc = [ls[1] - ls[2], ls[2] - ls[0], ls[0] - ls[1]]
    if not any(cc):
        cc = [mpz(1), mpz(-2), mpz(1)]
    gg = g.gcd(g.gcd(cc[0], cc[1]), cc[2])
    return {t: c // gg for t, c in zip(labs, cc)}

def bounded(tri, pair, p, q):
    cs = {t: q * c for t, c in tri.items()}
    cs[pair[0]] = cs.get(pair[0], mpz(0)) + p
    cs[pair[1]] = cs.get(pair[1], mpz(0)) - p
    gg = mpz(0)
    for c in cs.values():
        gg = g.gcd(gg, c)
    if gg:
        cs = {t: c // gg for t, c in cs.items()}
    return {t: c for t, c in cs.items() if c}

def esum(src, a, b):
    """Exponent sum of steps a, a+1, ..., b-1 taken cyclically."""
    K, P = (src['K'], src['P'])
    if a <= b:
        return P[b] - P[a]
    return P[K] - P[a] + P[b]

def sgr(src, T, l, f):
    K, D, n, E = (src['K'], src['D'], src['n'], src['E'])
    gsteps = (f - l) % K or K
    FG = esum(src, l, f)
    FW = E - FG
    num = (mpz(1) << FG) * n[f] - mpz(3) ** gsteps * n[l]
    require(num % D == 0, 'integral gap constant')
    gamma = num // D
    A = mpz(0)
    for m, c in T.items():
        nu = (m - f) % K
        Phi = esum(src, f, m) if m != f else 0
        require(Phi <= FW, 'label inside complementary arc')
        A += c * mpz(3) ** nu << FW - Phi
    DT = sum((c * n[m] for m, c in T.items()))
    B = DT - A * gamma
    return dict(A=A, B=B, gamma=gamma, DT=DT, steps=gsteps, FG=FG)

def regions(src, tau, l, f):
    """Free (type-0) blocks lying wholly inside G = steps l..f-1, cached.

    Returns (fwdS, bwdD, same): fwdS sorted exponent offsets from l of free
    blocks before the closing step; bwdD sorted step distances to f of free
    blocks after the closing step (all blocks when G does not contain it, in
    which case same=True and both lists describe one set of blocks)."""
    cache = src.setdefault('_reg', {})
    key = (l, f)
    if key in cache:
        return cache[key]
    K, P = (src['K'], src['P'])
    glen = (f - l) % K or K
    fwdS, bwdD = ([], [])
    closing_in = (K - 1 - l) % K < glen
    for j, t in enumerate(tau):
        if t:
            continue
        st = 4 * j
        t0 = (st - l) % K
        if t0 + 3 >= glen:
            continue
        fwdS.append(esum(src, l, st) if st != l else 0)
        bwdD.append(glen - t0)
    fwdS.sort()
    bwdD.sort()
    cache[key] = (fwdS, bwdD, not closing_in)
    return cache[key]

def certificate(src, tau, T, J):
    """Per-form prime-split and single-gap certificates, in free blocks."""
    labs = sorted(T)
    K = src['K']
    DT = sum((c * src['n'][m] for m, c in T.items()))
    if DT == 0:
        return None
    Lam = log2(abs(DT)) - log2(src['D'])
    gaps = []
    for idx, l in enumerate(labs):
        f = labs[(idx + 1) % len(labs)]
        r = sgr(src, T, l, f)
        require(r['A'] * r['gamma'] + r['B'] == r['DT'], 'SGR identity')
        A, B = (r['A'], r['B'])
        if A == 0:
            gaps.append(dict(l=l, f=f, steps=r['steps'], zero_slope=True))
            continue
        s2, s3 = (val(A, 2), val(A, 3))
        b2 = val(B, 2) if B else 10 ** 9
        b3 = val(B, 3) if B else 10 ** 9
        gaps.append(dict(l=l, f=f, steps=r['steps'], s2=s2, s3=s3, resp2=b2 >= s2, resp3=b3 >= s3, det2=None if b2 >= s2 else b2, det3=None if b3 >= s3 else b3, fwd=regions(src, tau, l, f)))
    from bisect import bisect_right

    def U2(G, u):
        return bisect_right(G['fwd'][0], u - 6) if u >= 6 else 0

    def U3(G, u):
        return bisect_right(G['fwd'][1], u - 2) if u >= 2 else 0

    def Ujoint(G, u2, u3):
        a = U2(G, u2) if G['resp2'] else 0
        b = U3(G, u3) if G['resp3'] else 0
        return min(a + b, len(G['fwd'][0]))
    live = [G for G in gaps if not G.get('zero_slope')]
    best_split = (-1, None)
    grid = [i / 40 for i in range(41)]
    for lam in grid:
        X = lam * Lam
        Y = (1 - lam) * Lam / L3
        b = max([U2(G, X - G['s2']) for G in live if G['resp2']] or [0])
        t = max([U3(G, Y - G['s3']) for G in live if G['resp3']] or [0])
        c = min(b, t)
        if c > best_split[0]:
            best_split = (c, lam)
    best_joint = (-1, None)
    for G in live:
        base2 = G['s2'] if G['resp2'] else G['det2']
        base3 = G['s3'] if G['resp3'] else G['det3']
        deficit = Lam - base2 - L3 * base3
        if deficit <= 0:
            worst = 0
        elif not G['resp2'] and (not G['resp3']):
            worst = 0
        else:
            lams = grid if G['resp2'] and G['resp3'] else [1.0] if G['resp2'] else [0.0]
            worst = min((Ujoint(G, lam * deficit, max(0.0, 1 - lam - (0.025 if len(lams) > 1 else 0.0)) * deficit / L3) for lam in lams))
        if worst > best_joint[0]:
            best_joint = (worst, G['l'])
    v2r, v3r = (val(DT, 2), val(DT, 3))
    best_cond = (-1, None)
    for G in live:
        fS, bD = (G['fwd'][0], G['fwd'][1])
        Sff = fS[0] if fS else 10 ** 9
        Dff = bD[0] if bD else 10 ** 9
        if v2r < G['s2'] + Sff + 1 and G['resp3']:
            need = (Lam - v2r) / L3 - G['s3']
            c = U3(G, need) if need > 0 else 0
            if c > best_cond[0]:
                best_cond = (c, ('t', G['l']))
        if v3r < G['s3'] + Dff - 3 and G['resp2']:
            need = Lam - L3 * v3r - G['s2']
            c = U2(G, need) if need > 0 else 0
            if c > best_cond[0]:
                best_cond = (c, ('b', G['l']))
    return dict(J=J, Lam=Lam, v2=val(DT, 2), v3=val(DT, 3), strict=bool(strip(DT) < src['D']), cond=best_cond[0], cond_at=best_cond[1], split=best_split[0], split_lam=best_split[1], joint=best_joint[0], gaps=[{k: v for k, v in G.items() if k != 'fwd'} | dict(nfwd=len(G['fwd'][0]) if 'fwd' in G else 0, nbwd=len(G['fwd'][1]) if 'fwd' in G else 0) for G in gaps])

def injectivity(src, word, tau, l, f):
    """Permute G's first forward and last backward free blocks; check residues.

    Claims: the four permutations of the first block give four classes of
    gamma mod 2^(S0+6) and leave gamma mod 3^(dist+2) of the LAST block
    unchanged; the last block's permutations give distinct classes mod
    3^(dist+2) and leave gamma mod 2^(S0+6) unchanged."""
    K = src['K']
    free = [j for j, t in enumerate(tau) if not t and (4 * j - l) % K + 3 < (f - l) % K]
    j1 = min(free, key=lambda j: (4 * j - l) % K)
    j2 = max(free, key=lambda j: (4 * j - l) % K)
    S0 = esum(src, l, 4 * j1)
    dist = (f - l) % K - (4 * j2 - l) % K
    require(j1 != j2, 'distinct test blocks')
    m2 = mpz(1) << S0 + 6
    m3 = mpz(3) ** (dist + 2)
    out = {}
    for name, j in (('first', j1), ('last', j2)):
        gam = []
        for choice in range(4):
            w2 = list(word)
            w2[4 * j:4 * j + 4] = BLOCKS[choice]
            s2 = literal(w2)
            gam.append(sgr(s2, {l: 1, f: -1}, l, f)['gamma'])
        out[name] = dict(block=j, mod2_classes=len({x % m2 for x in gam}), mod3_classes=len({x % m3 for x in gam}), mod2_bits=S0 + 6, mod3_digits=dist + 2)
    require(out['first']['mod2_classes'] == 4 and out['first']['mod3_classes'] == 1, 'start block: binary only')
    require(out['last']['mod3_classes'] == 4 and out['last']['mod2_classes'] == 1, 'end block: ternary only')
    return out

def ba_fiber():
    word, tau = mixed_word(10)
    src = literal(word)
    K = src['K']
    w = word
    a = next((i for i in range(K - 800, K - 400) if w[i:i + 2] == [1, 1] and src['h'][i + 2] - src['h'][i] == 1))
    b = a + 2
    c = next((i for i in range(20) if w[i] == 1 and src['h'][i] == src['h'][i + 1]))
    width = src['h'][b] - src['h'][c]
    tri = {a: -(mpz(1) << width) + 1, b: (mpz(1) << width) - 2, c: mpz(1)}
    T = bounded(tri, (c + 1, c), -2, 1)
    J = max((src['h'][m] for m in T))
    cert = certificate(src, tau, T, J)
    inj = injectivity(src, word, tau, c + 1, a)
    return dict(labels=[a, b, c, c + 1], heights=[src['h'][m] for m in (a, b, c, c + 1)], coefficients={str(m): str(v) for m, v in T.items()}, certificate=cert, injectivity=inj)

def sample(seed, radius=6, extra=200):
    word, tau = mixed_word(seed)
    src = literal(word)
    K = src['K']
    rng = random.Random(1000 + seed)
    pq = [(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1]
    base = list(range(K - radius, K)) + list(range(radius))
    triples = [t for t in combinations(base, 3) if not (all((x > K // 2 for x in t)) or all((x <= K // 2 for x in t)))]
    for _ in range(extra):
        triples.append(tuple(sorted(rng.sample(range(K - 1), 3))))
    for d in (1, 3, 9, 27, 81, 243, 729, 2187):
        for _ in range(6):
            p0 = rng.randrange(K - 1)
            d2 = rng.choice((1, 2, 3, 5, 8, d))
            t = sorted({p0, (p0 + d) % K, (p0 + d + d2) % K})
            if len(t) == 3:
                triples.append(tuple(t))
    stats = Counter()
    weakkinds = Counter()
    worst = []
    rows = []
    for labs in triples:
        tri = canonical(src, labs)
        forms = [({m: c for m, c in tri.items() if c}, None)]
        for t in labs:
            for s in src['byh'][src['h'][t]]:
                if s == t:
                    continue
                for p, q in pq:
                    forms.append((bounded(tri, (s, t), p, q), (s, t, p, q)))
        for T, tag in forms:
            if len(T) < 2:
                stats['degenerate'] += 1
                continue
            J = max((src['h'][m] for m in T))
            cert = certificate(src, tau, T, J)
            if cert is None:
                stats['zero'] += 1
                continue
            stats['forms'] += 1
            stats['strict'] += cert['strict']
            scale = max(cert['Lam'], 1.0)
            ratio = min(cert['split'], 10 ** 6) / scale
            jr = cert['joint'] / scale
            cr = cert['cond'] / scale
            best = max(ratio, jr, cr)
            stats['best_lt_0.02J' if best < 0.02 else 'best_ok'] += 1
            stats['cond_lt_0.02J' if cr < 0.02 else 'cond_ok'] += 1
            if cert['strict']:
                stats['strict_best_lt_0.02J' if best < 0.02 else 'strict_best_ok'] += 1
            if best < 0.02:
                kind = ('canon' if tag is None else 'bounded', min(J // 100, 60), int(cert['Lam']) // 10, cert['split'], cert['joint'], cert['cond'])
                weakkinds[kind] += 1
            rows.append((ratio, jr))
            key = 'split_lt_0.02J' if ratio < 0.02 else 'split_ok'
            stats[key] += 1
            stats['joint_lt_0.02J' if jr < 0.02 else 'joint_ok'] += 1
            if best < 0.02:
                stats['all_weak'] += 1
                if True:
                    worst.append(dict(labels=[int(m) for m in T], heights=[src['h'][m] for m in T], coefficients=[str(T[m]) for m in T], tag=tag, J=J, Lam=cert['Lam'], split=cert['split'], joint=cert['joint'], cond=cert['cond'], v2=cert['v2'], v3=cert['v3'], gaps=cert['gaps']))
    rows.sort()
    q = lambda xs, a: xs[int(a * (len(xs) - 1))] if xs else None
    sr = sorted((r for r, _ in rows))
    jr = sorted((j for _, j in rows))
    return dict(seed=seed, stats=dict(stats), split_ratio_quantiles=[q(sr, a) for a in (0, 0.01, 0.1, 0.5)], joint_ratio_quantiles=[q(jr, a) for a in (0, 0.01, 0.1, 0.5)], weak_kinds=[[list(k), v] for k, v in weakkinds.most_common(40)], weakest=worst)
