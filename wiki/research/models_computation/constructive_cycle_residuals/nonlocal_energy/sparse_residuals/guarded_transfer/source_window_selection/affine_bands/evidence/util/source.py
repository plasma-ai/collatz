"""Original numerators, native coordinates and rational affine intervals."""

import json
from pathlib import Path
import gmpy2
from gmpy2 import mpz, mpq

EVIDENCE = Path(__file__).resolve().parents[1]
OWNER = EVIDENCE.parent
WINDOW = OWNER.parent
GUARDED = WINDOW.parent
SPARSE = GUARDED.parent
ASSETS = EVIDENCE / 'assets'


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def load(path, K=None):
    d = json.loads(Path(path).read_text())
    if isinstance(d, dict):
        return list(d['word'])
    if isinstance(d, list) and d and isinstance(d[0], dict):
        for x in d:
            if K is None or len(x['word']) == K:
                return list(x['word'])
    return list(d)


def primitive(w):
    K = len(w)
    return all(K % d or w != w[:d] * (K // d) for d in range(1, K))


def numerators(w, p=3, c=1):
    need(bool(w) and all(type(e) is int and e > 0 for e in w), 'positive exponent word')
    A = sum(w)
    K = len(w)
    D = (mpz(1) << A) - mpz(p) ** K
    E = 0
    n = mpz(0)
    for e in w:
        n = p * n + (mpz(1) << E)
        E += e
    n = c * n
    out = []
    n0 = n
    for e in w:
        out.append(n)
        z = p * n + c * D
        need(z % (mpz(1) << e) == 0, 'transfer')
        n = z >> e
    need(n == n0, 'closure')
    return D, out


def block_len(w, s):
    K = len(w)
    need(w[(s - 1) % K] != 1, 'not a block start')
    k = 1
    while w[(s + k - 1) % K] == 1:
        k += 1
    return k


def affine(w):
    K = len(w)
    D, ns = numerators(w)
    istar = min(range(K), key=lambda i: ns[i])
    al = [None] * K
    be = [None] * K
    E = 0
    c = mpz(0)
    for m in range(K):
        j = (istar + m) % K
        al[j] = mpq(mpz(3) ** m, mpz(2) ** E)
        be[j] = mpq(c, mpz(2) ** E)
        c = 3 * c + (mpz(1) << E)
        E += w[j]
    xs = mpq(ns[istar], D)
    return K, D, ns, istar, al, be, xs


def exact_profile(w, radius):
    """H=log2(2K), so all decisions and endpoints are rational."""
    k = len(w)
    d, ns = numerators(w)
    ee = 0
    pp = mpz(1)
    low_sum = mpq(0)
    low = []
    for j, e in enumerate(w):
        # 2^S_j=3^j/2^E_j; low iff 2^S_j<=2K.
        if pp <= 2 * k * (mpz(1) << ee):
            low.append(j)
            low_sum += mpq(mpz(1) << ee, pp)
        pp *= 3
        ee += e
    denominator = mpq(3 * d, mpz(3) ** k)
    left = low_sum / denominator
    right = (low_sum + mpq(k - len(low), 2 * k)) / denominator
    need(left <= mpq(ns[0], d) <= right, 'profile interval')
    coeff = {0: (mpq(1), mpq(0))}
    a, b = mpq(1), mpq(0)
    for t in range(radius):
        a, b = 3 * a / (1 << w[t]), (3 * b + 1) / (1 << w[t])
        coeff[t + 1] = (a, b)
    a, b = mpq(1), mpq(0)
    for t in range(1, radius + 1):
        e = w[-t]
        a, b = a * (1 << e) / 3, (b * (1 << e) - 1) / 3
        coeff[-t] = (a, b)
    return d, ns, left, right, coeff, low


def check_germ(w, n, radius):
    d, ns, left, right, coeff, low = exact_profile(w, radius)
    anchor = {t: a * n + b for t, (a, b) in coeff.items()}
    integral = [
        t for t, x in anchor.items() if x.denominator != 1 or x.numerator % 2 != 1
    ]
    return dict(
        n=n,
        radius=radius,
        minimum=int(min(range(len(w)), key=lambda i: ns[i])),
        n_inside=bool(left <= n <= right),
        bad_anchor_positions=sorted(integral),
        distinct_anchor=len(set(anchor.values())) == len(anchor),
        positive_anchor=all(x > 0 for x in anchor.values()),
        minimum_anchor=all(x >= n for x in anchor.values()),
        low_count=len(low),
        interval=[float(left), float(right)],
        x0=float(mpq(ns[0], d)),
    )


def coordinates(w):
    d, ns = numerators(w)
    rows = [(('x', j), n) for j, n in enumerate(ns)]
    for j in range(len(w)):
        if w[(j - 1) % len(w)] != 1:
            kk = block_len(w, j)
            need((ns[j] + d) % (1 << kk) == 0, 'quotient numerator integral')
            q = (ns[j] + d) >> kk
            need(q % 2 == 1, 'quotient odd numerator')
            rows.append((('q', j), q))
    return d, rows


def smooth(n):
    z, t2 = gmpy2.remove(abs(n), 2)
    z, t3 = gmpy2.remove(z, 3)
    return z, int(t2), int(t3)


def coeffs(w):
    k = len(w)
    _, _, _, r, al, be, _ = affine(w)
    a, b = mpq(1), mpq(0)
    for t in range(1, k // 2 + 1):
        j = (r - t) % k
        a, b = a * (1 << w[j]) / 3, (b * (1 << w[j]) - 1) / 3
        al[j], be[j] = a, b
    out = {('x', j): (al[j], be[j]) for j in range(k)}
    for j in range(k):
        if w[(j - 1) % k] != 1:
            kk = block_len(w, j)
            out[('q', j)] = (al[j] / (1 << kk), (be[j] + 1) / (1 << kk))
    return out


import itertools


def phi_fwd(w, a, b, cap=None):
    """Exact v_2(x_a-x_b), or a value >= cap when it reaches cap."""
    K = len(w)
    E = 0
    l = 0
    while l < K and w[(a + l) % K] == w[(b + l) % K]:
        E += w[(a + l) % K]
        l += 1
        if cap is not None and E >= cap:
            return E
    need(l < K, 'nonprimitive pair')
    return E + min(w[(a + l) % K], w[(b + l) % K])


def lam_back(w, a, b, cap=None):
    K = len(w)
    l = 0
    cap = K if cap is None else min(cap, K)
    while l < cap and w[(a - 1 - l) % K] == w[(b - 1 - l) % K]:
        l += 1
    return l


def full_B(w):
    """All K(K-1)/2 pairs; exact phi, maximal backward context, no truncation.

    Uses the stronger rational record cap U=K*2^A/(3D) at the actual
    minimum, and exact forward affine coefficients. This excludes every
    pair excluded by the displayed B cap but can be stronger.
    """
    k = len(w)
    d, ns = numerators(w)
    r = min(range(k), key=lambda i: ns[i])
    w2 = w[r:] + w[:r]
    # Exact bound x_min < K*2^A/(3D); apply actual affine recurrences.
    u = mpq(k * (mpz(1) << sum(w)), 3 * d)
    caps = []
    c = mpz(0)
    e = 0
    p = mpz(1)
    for letter in w2:
        caps.append((p * u + c) / (mpz(1) << e))
        c = 3 * c + (mpz(1) << e)
        p *= 3
        e += letter
    best = None
    fires = 0
    exact_best = None
    for a, b in itertools.combinations(range(k), 2):
        phi = phi_fwd(w2, a, b)
        lam = lam_back(w2, a, b)
        m = (mpz(1) << phi) * mpz(3) ** lam
        ratio = max(caps[a], caps[b]) / m
        if best is None or ratio < best[0]:
            best = ratio, (a + r) % k, (b + r) % k, phi, lam
        fires += ratio <= 1
        z = abs(ns[(a + r) % k] - ns[(b + r) % k])
        smooth = (mpz(1) << int(gmpy2.remove(z, 2)[1])) * mpz(3) ** int(
            gmpy2.remove(z, 3)[1]
        )
        ex = mpq(z, d * smooth)
        if exact_best is None or ex < exact_best[0]:
            exact_best = ex, (a + r) % k, (b + r) % k
    return dict(
        fires=fires,
        min_bound_ratio=float(best[0]),
        best_pair=list(best[1:]),
        exact_pair_min=float(exact_best[0]),
        exact_pair_at=list(exact_best[1:]),
    )
