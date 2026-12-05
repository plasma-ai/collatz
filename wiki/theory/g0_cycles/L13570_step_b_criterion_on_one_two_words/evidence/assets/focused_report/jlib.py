"""Judge library: exact objects for map steps B and C (own code, exact integers)."""
from math import gcd

ALPHA = 1.584962500721156  # log2 3, float only for guidance / pruning thresholds never used in certificates


def wd(e):
    """Exact word data for an exponent word e (tuple of positive ints)."""
    e = tuple(e)
    K = len(e)
    A = sum(e)
    D = (1 << A) - 3 ** K
    E = [0] * (K + 1)
    for i in range(K):
        E[i + 1] = E[i] + e[i]
    rho = sum(3 ** (K - 1 - i) * (1 << E[i]) for i in range(K))
    r = [rho]
    for i in range(K - 1):
        num = 3 * r[-1] + D
        assert num % (1 << e[i]) == 0
        r.append(num >> e[i])
    # closing edge identity
    assert (1 << e[K - 1]) * r[0] - 3 * r[K - 1] == D
    g = gcd(D, rho) if D != 0 else rho
    return dict(e=e, K=K, A=A, D=D, E=E, rho=rho, r=r, g=g, q=(abs(D) // g if D else None))


def vvec(w):
    """v_i = 2^{E_i} 3^{-i} mod Delta (Delta > 0 odd)."""
    D = w['D']
    K = w['K']
    if D == 1:
        return [0] * K
    inv3 = pow(3, -1, D)
    return [(pow(2, w['E'][i], D) * pow(inv3, i, D)) % D for i in range(K)]


def J_num(w, v, t):
    """Delta * J(t) = sum_i (t v_i mod Delta)."""
    D = w['D']
    return sum((t * vi) % D for vi in v)


def brute_minJ(w, chunk=1 << 22):
    """Brute force over all classes t in (0,Delta): returns (min Delta*J, argmin t, number of t with Delta*J < Delta).
    numpy int64 is used for the scan (requires Delta^2 < 2^63); the minimiser is rechecked exactly."""
    import numpy as np
    D = w['D']
    v = vvec(w)
    assert D > 1 and D < 3_000_000_000
    best = None
    bt = None
    cnt = 0
    start = 1
    while start < D:
        stop = min(D, start + chunk)
        t = np.arange(start, stop, dtype=np.int64)
        acc = np.zeros(stop - start, dtype=np.int64)
        for vi in v:
            acc += (t * vi) % D
        k = int(np.argmin(acc))
        if best is None or int(acc[k]) < best:
            best = int(acc[k])
            bt = start + k
        cnt += int(np.count_nonzero(acc < D))
        start = stop
    assert J_num(w, v, bt) == best  # exact recheck
    return best, bt, cnt


def bdecide(w, want_all=False, limit=None):
    """Exact B decider by depth-first search over forcing prefixes (judge's own design).
    Variable t = Delta*lambda_0 (integer at closure).  With m_1..m_s fixed,
    Delta*3^i*lambda_i = 2^{E_i} t - Delta*B_i, B_0 = 0, B_{i+1} = 2^{e_i} B_i + 3^i m_{i+1}.
    Constraints: 0 < lambda_i < 1 and partial sums < 1.  Closure: t = 2^{e_{K-1}} B_{K-1} + 3^{K-1} m_0.
    Returns (holds, min N, count, witnesses) with N = Delta*sum(lambda) = r.m."""
    e = w['e']
    K = w['K']
    D = w['D']
    E = w['E']
    assert D > 0
    if D == 1:
        return (False, None, 0, [])
    p3 = [3 ** i for i in range(K + 1)]
    out = []
    best = [None]
    cnt = [0]

    def fl(a, b):  # floor(a/b), b>0
        return a // b

    def ce(a, b):
        return -((-a) // b)

    # iterative DFS: stack of (s, B_s, P_s, Q_s, tlo, thi, negmass, poswt_num(over 2^?) , mlist)
    # positive weighted mass tracked as Fraction-free: sum m_j 2^{-e_{j-1}} < 1 -> keep numerator over 2^{emax}
    emax = max(e)
    den = 1 << emax
    # root: s = 0, B_0 = 0, P_0 = 2^{E_0} = 1, Q_0 = 0, t in [1, D-1]
    stack = [(0, 0, 1, 0, 1, D - 1, 0, 0, ())]
    while stack:
        s, Bs, Ps, Qs, tlo, thi, neg, posw, ms = stack.pop()
        if tlo > thi:
            continue
        if s == K - 1:
            # closure: choose m_0
            base = (1 << e[K - 1]) * Bs
            m0lo = ce(tlo - base, p3[K - 1])
            m0hi = fl(thi - base, p3[K - 1])
            for m0 in range(m0lo, m0hi + 1):
                neg2 = neg + (-m0 if m0 < 0 else 0)
                if neg2 > 2:
                    continue
                posw2 = posw + (m0 * (den >> e[K - 1]) if m0 > 0 else 0)
                if posw2 >= den:
                    continue
                t = base + p3[K - 1] * m0
                if not (tlo <= t <= thi):
                    continue
                Nnum = t * Ps - D * Qs
                assert Nnum % p3[K - 1] == 0
                N = Nnum // p3[K - 1]
                assert 0 < N < D
                cnt[0] += 1
                if best[0] is None or N < best[0]:
                    best[0] = N
                if want_all or len(out) < 1:
                    out.append((t, N, (m0,) + ms))
                if limit is not None and cnt[0] >= limit:
                    return (True, best[0], cnt[0], out)
            continue
        # choose m_{s+1}
        es = e[s]
        Es1 = E[s + 1]
        Bbase = (1 << es) * Bs
        # B_{s+1} in ( 2^{E_{s+1}} t/D - 3^{s+1}, 2^{E_{s+1}} t/D )
        lo_num = (1 << Es1) * tlo - D * (p3[s + 1] + Bbase)
        mlo = fl(lo_num, D * p3[s]) + 1
        hi_num = (1 << Es1) * thi - D * Bbase
        mhi = ce(hi_num, D * p3[s]) - 1
        if mlo < -2:
            mlo = -2
        for m in range(mlo, mhi + 1):
            neg2 = neg + (-m if m < 0 else 0)
            if neg2 > 2:
                continue
            posw2 = posw + (m * (den >> es) if m > 0 else 0)
            if posw2 >= den:
                continue
            B1 = Bbase + p3[s] * m
            # 0 < lambda_{s+1} < 1:  D*B1 < 2^{E_{s+1}} t < D*(B1 + 3^{s+1})
            nlo = max(tlo, fl(D * B1, 1 << Es1) + 1)
            nhi = min(thi, ce(D * (B1 + p3[s + 1]), 1 << Es1) - 1)
            if nlo > nhi:
                continue
            P1 = 3 * Ps + (1 << Es1)
            Q1 = 3 * Qs + B1
            # partial sum < 1: t*P1 - D*Q1 < D*3^{s+1}
            nhi = min(nhi, ce(D * (p3[s + 1] + Q1), P1) - 1)
            if nlo > nhi:
                continue
            stack.append((s + 1, B1, P1, Q1, nlo, nhi, neg2, posw2, ms + (m,)))
    return (cnt[0] > 0, best[0], cnt[0], out)


def lam_from_m(w, m):
    """lambda = L^{-T} m exactly, as integer vector u = Delta*lambda (u_i = sum_j m_j (Delta L^{-1})_{j,i})."""
    e, K, D, E = w['e'], w['K'], w['D'], w['E']
    A = w['A']
    u = [0] * K
    for j in range(K):
        if m[j] == 0:
            continue
        for d in range(K):
            i = (j + d) % K
            # E(j -> j+d)
            Ejd = (E[j + d] - E[j]) if j + d <= K else (A - E[j] + E[j + d - K])
            u[i] += m[j] * 3 ** (K - 1 - d) * (1 << Ejd)
    return u


def m_from_lam(w, u):
    """m = L^T lambda with u = Delta*lambda; returns list or None if not integral."""
    e, K, D = w['e'], w['K'], w['D']
    m = []
    for j in range(K):
        num = (1 << e[(j - 1) % K]) * u[(j - 1) % K] - 3 * u[j]
        if num % D:
            return None
        m.append(num // D)
    return m


def necklaces(K, A, alphabet_max=None, primitive_only=True):
    """FKM generation of necklaces (lexicographically least rotation) of length K over positive
    integers with sum A.  Yields tuples.  primitive_only -> Lyndon words only."""
    if alphabet_max is None:
        alphabet_max = A - (K - 1)
    a = [0] * (K + 1)
    a[0] = 1  # sentinel not used in comparisons beyond FKM rule
    res = []

    def gen(t, p, ssum):
        if t > K:
            if ssum == A and (K % p == 0) and (not primitive_only or p == K):
                res.append(tuple(a[1:K + 1]))
            return
        rem = K - t  # positions after t
        start = a[t - p] if t - p >= 1 else 1
        for j in range(start, alphabet_max + 1):
            ns = ssum + j
            if ns + rem > A:
                break
            if ns + rem * alphabet_max < A:
                continue
            a[t] = j
            if j == start and t - p >= 1:
                gen(t + 1, p, ns)
            else:
                gen(t + 1, t, ns)
    # FKM with a[0] handled: standard form gen(1,1)
    def gen0():
        # t = 1: a[1] ranges over all values; p = 1
        for j in range(1, alphabet_max + 1):
            if j + (K - 1) > A:
                break
            if j + (K - 1) * alphabet_max < A:
                continue
            a[1] = j
            gen(2, 1, j)
    if K == 1:
        if A >= 1 and A <= alphabet_max:
            res.append((A,))
        return res
    gen0()
    return res


def canon(e):
    e = tuple(e)
    return min(e[i:] + e[:i] for i in range(len(e)))


def is_primitive(e):
    e = tuple(e)
    K = len(e)
    for p in range(1, K):
        if K % p == 0 and e == e[p:] + e[:p]:
            return False
    return True


# ---------------- binary form ----------------

def to_binary(e):
    return ''.join('1' + '0' * (x - 1) for x in e)


def col(b):
    """(D,S) of a binary word b (string of '0'/'1')."""
    N = len(b)
    k = b.count('1')
    D = (1 << N) - 3 ** k
    S = 0
    ones_after = k
    for i, ch in enumerate(b):
        if ch == '1':
            ones_after -= 1
            S += (1 << i) * 3 ** ones_after
    return D, S


def sf6(x):
    x = abs(x)
    assert x != 0
    while x % 2 == 0:
        x //= 2
    while x % 3 == 0:
        x //= 3
    return x


def v2(x):
    x = abs(x)
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def v3(x):
    x = abs(x)
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c
