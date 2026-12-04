"""Exact affine words, native cycles and block formulas."""
from fractions import Fraction as F
from math import gcd
from itertools import product

def step(x, d=1, a=3):
    return (a * x + d) // 2 if x % 2 else x // 2

def data(w, a=3):
    A, S, Q = (1, 0, 1)
    for b in w:
        if b == '1':
            A, S, Q = (a * A, a * S + Q, 2 * Q)
        else:
            Q = 2 * Q
    return (A, S, Q)

def phases(w, d=1, a=3):
    A, S, Q = data(w, a)
    z = F(d * S, Q - A)
    out = [z]
    for b in w[:-1]:
        z = (a * z + d) / 2 if b == '1' else z / 2
        out.append(z)
    return out

def word_of(c):
    return ''.join((str(t % 2) for t in c))

def blocks(w):
    """For each odd position r of the cyclic word w: (r, B_r) where B_r runs
    from r through the k-th odd letter (inclusive)."""
    p, k = (len(w), w.count('1'))
    out = []
    for r in range(p):
        if w[r] != '1':
            continue
        seen, i = (0, r)
        B = []
        while True:
            B.append(w[i % p])
            if w[i % p] == '1':
                seen += 1
                if seen == k:
                    break
            i += 1
        out.append((r, ''.join(B)))
    return out

def lemma_g(w, phs, choice, ms, a=3, d=1):
    """Return (W, z0 from formula, z0 from direct fixed point)."""
    p, k = (len(w), w.count('1'))
    Q, A = (2 ** p, a ** k)
    j = len(choice)
    bl = dict(blocks(w))
    W = ''.join((bl[r] + '0' * m for r, m in zip(choice, ms)))
    require(len(W) == j * p, 'len(W) == j * p')
    Hj = sum((Q ** i * A ** (j - 1 - i) for i in range(j)))
    lam, num = (0, 0)
    for c, (r, m) in enumerate(zip(choice, ms)):
        num += A ** (j - 1 - c) * 2 ** lam * phs[r]
        lam += len(bl[r]) + m
    zf = F(num) / Hj
    AW, SW, QW = data(W, a)
    require(QW - AW == (Q - A) * Hj, 'QW - AW == (Q - A) * Hj')
    zd = F(d * SW, QW - AW)
    return (W, zf, zd)

def target_stats(W, z0, d, a):
    vals = [z0]
    z = z0
    for b in W[:-1]:
        z = (a * z + d) / 2 if b == '1' else z / 2
        vals.append(z)
    return (min(vals), max(vals), vals)

def j2_family(w, phs, a=3, d=1, include_trivial=False, only_integral=False):
    """All j=2 block copies (r,s,m0,m1).  Yields (r,s,m0,m1,W,z0)."""
    p = len(w)
    bl = blocks(w)
    Q, A = (2 ** p, a ** w.count('1'))
    H = Q + A
    for (r, Br), (s, Bs) in product(bl, bl):
        spare = 2 * p - len(Br) - len(Bs)
        xr, xs = (phs[r], phs[s])
        for m0 in range(spare + 1):
            num = A * xr + 2 ** (len(Br) + m0) * xs
            if only_integral and (F(num) / H).denominator != 1:
                continue
            m1 = spare - m0
            W = Br + '0' * m0 + Bs + '0' * m1
            if not include_trivial and W == (w[r:] + w[:r]) * 2:
                continue
            yield (r, s, m0, m1, W, F(num) / H)

def is_power_of_rotation(W, w):
    p = len(w)
    return any((W == (w[r:] + w[:r]) * (len(W) // p) for r in range(p))) if len(W) % p == 0 else False

def primitive_root_word(W):
    n = len(W)
    for L in range(1, n + 1):
        if n % L == 0 and W[:L] * (n // L) == W:
            return W[:L]

def native_cycles(d, bound, a=3, maxsteps=4000, vcap=10 ** 15):
    res, seen = ([], set())
    for x0 in range(1, bound + 1, 2):
        x = x0
        for _ in range(maxsteps):
            x = step(x, d, a)
            if x == x0:
                c = cycle(x0, d, a)
                if min(c) == x0 and x0 not in seen:
                    seen.add(x0)
                    res.append(c)
                break
            if x < x0 or x > vcap:
                break
    return res

def cycle(x, d=1, a=3, cap=10 ** 6):
    out = [x]
    seen = {x}
    y = step(x, d, a)
    while y != x:
        require(y not in seen, 'input does not lie on the claimed cycle')
        require(y > 0, 'positive native cycle')
        out.append(y)
        seen.add(y)
        y = step(y, d, a)
        if len(out) > cap:
            raise ValueError('no cycle')
    return out

def splice(d, src, ell, U, y=None, a=3):
    """src: source cycle list starting at n; P=w[:ell], R=w[ell:]."""
    w = word_of(src)
    n = src[0]
    m = src[ell]
    R = w[ell:]
    ar, sr, qr = data(R, a)
    A, S, Q = data(U, a)
    require(qr * n == ar * m + d * sr, 'qr * n == ar * m + d * sr')
    Delta = qr * Q - ar * A
    J = Q * m - A * n - d * S
    At, St, Qt = data(U + R, a)
    require(Delta == Qt - At, 'Delta == Qt - At')
    require(Delta * n - ar * J == d * St, 'Delta * n - ar * J == d * St')
    M = max(src)
    rec = dict(d=d, n=n, m=m, U=U, R=R, Delta=Delta, J=J, intrinsic_D=Qt - At, dS=d * St)
    lo, hi = (None, None)
    pref = ''
    for j in range(len(U)):
        Aj, Sj, Qj = data(U[:j], a)
        C = F(Aj * n + d * Sj, Qj)
        B = F(Aj * ar, Qj)
        lo = max(lo, (C - M) / B) if lo is not None else (C - M) / B
        hi = min(hi, C / B) if hi is not None else C / B
    for j in range(len(R)):
        Aj, Sj, Qj = data(R[:j], a)
        C = F(Aj * m + d * Sj, Qj)
        B = F(Aj * qr, Qj)
        lo = max(lo, (C - M) / B)
        hi = min(hi, C / B)
    rec['interval'] = (lo, hi)
    if J % Delta == 0:
        h = J // Delta
        Z = n - ar * h
        tgt = phases(U + R, d, a)
        require(tgt[0] == Z and all((v.denominator == 1 for v in tgt)), 'tgt[0] == Z and all((v.denominator == 1 for v in tgt))')
        rec.update(h=h, Z=Z, target=[int(v) for v in tgt], tmax=int(max(tgt)), smax=M, in_interval=lo < h < hi)
        values = rec['target']
        require(word_of(values) == U + R, 'every native target parity')
        require(all((step(v, d, a) == values[(i + 1) % len(values)] for i, v in enumerate(values))), 'every native target edge and closure')
    if y is not None:
        cc = F(A * y + d * S, Q)
        require(cc.denominator == 1, 'cc.denominator == 1')
        c = int(cc)
        E = qr * (n - y) - ar * (m - c)
        require(Q * E == Delta * (n - y) - ar * J, 'Q * E == Delta * (n - y) - ar * J')
        rec.update(y=y, c=c, E=E, E_div=E % Delta == 0)
        if 'Z' in rec:
            require(Q * (E // Delta) == rec['Z'] - y, "Q * (E // Delta) == rec['Z'] - y")
            rec['t'] = E // Delta
    return rec

def canonical_seed(U, d=1, a=3):
    """L9605: least t>=L, 2^t = dS mod a^k, 2^t > a^k + dS."""
    A, S, Q = data(U, a)
    L = len(U)
    mod = A
    t = L
    while True:
        if (pow(2, t, mod) - d * S) % mod == 0 and 2 ** t > A + d * S:
            y = (2 ** t - d * S) // A
            return (t, y, 2 ** (t - L))
        t += 1

def require(condition, label='required mathematical check'):
    if not condition:
        raise ValueError(label)
