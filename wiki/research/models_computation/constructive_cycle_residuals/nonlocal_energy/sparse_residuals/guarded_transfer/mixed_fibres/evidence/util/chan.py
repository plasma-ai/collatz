"""Guarded channels of a complete source; exact band visits via balanced 3-adic digits.
Channel (N,eps): B=N-eps*D=2^b 3^s H, M=2|H|, orbit h_j = centered(D*3^-j mod M).
Visit at depth j iff |h_j|<D.  For D<M/2: h_j=(D+M t_j)/3^j with t_j the balanced
residue of z=-D/M mod 3^j, so visit iff |D+M t_j| < 3^j D, which forces a run of
>= log3(|H|/D)-2 zero balanced digits just below j."""

from common import HERE, ROOT, WORD, require

import gmpy2, numpy as np, math, sys
from gmpy2 import mpz

sys.set_int_max_str_digits(0)


def stream(w):
    """yield (label, N) for every list coordinate, with D; exact."""
    K = len(w)
    A = sum(w)
    D = mpz(2) ** A - mpz(3) ** K
    r = mpz(0)
    S = 0
    for e in w:
        r = 3 * r + (mpz(1) << S)
        S += e
    rho = r
    for i in range(K):
        yield ('x%d' % i, rho)
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % K] == 1:
                k += 1
            q = rho + D
            require('chan: q % (mpz(1) << k) == 0', q % (mpz(1) << k) == 0)
            yield ('q%d' % i, q >> k)
        e = w[i]
        nxt = 3 * rho + D
        require('chan: nxt % (mpz(1) << e) == 0', nxt % (mpz(1) << e) == 0)
        rho = nxt >> e
    require('chan: rho == r', rho == r)
    return


def channels(N, D):
    for eps in (1, -1):
        B = N - eps * D
        if B == 0:
            yield (eps, None, 0, 0)
            continue
        Bo, b = gmpy2.remove(abs(B), 2)
        H, s = gmpy2.remove(Bo, 3)
        if B < 0:
            H = -H
        yield (eps, H, b, s)


def centered(n, m):
    r = n % m
    return r if 2 * r <= m else r - m


def brute_visits(D, H, J):
    M = 2 * abs(H)
    h = centered(D, M)
    out = []
    inv3 = pow(3, -1, M)
    for j in range(J + 1):
        if abs(h) < D:
            out.append(j)
        h = centered(h * inv3, M)
    return out


def exact_visits(D, H, J, P3=None, slack=2):
    """all depths 0<=j<=J with |h_j|<D (requires D odd prime to 3, gcd irrelevant)."""
    D = mpz(D)
    M = 2 * abs(mpz(H))
    if 2 * D >= M:
        return brute_visits(int(D), int(H), J)
    if P3 is None:
        P3 = mpz(3) ** J
    if M >= (P3 + 1) * D:
        return []
    z = -D * gmpy2.invert(M, P3) % P3
    w = (z + (P3 - 1) // 2) % P3
    s = gmpy2.digits(w, 3)
    d = np.frombuffer(s.encode(), dtype=np.uint8)[::-1]
    dig = np.zeros(J, dtype=np.uint8)
    dig[: len(d)] = d - 48
    zero = dig == 1
    L = max(
        0,
        int(
            math.floor(
                (gmpy2.bit_length(abs(mpz(H))) - gmpy2.bit_length(D) - 1)
                * math.log(2)
                / math.log(3)
            )
        )
        - slack,
    )
    out = []
    idx = np.arange(J)
    last_nz = np.maximum.accumulate(np.where(zero, -1, idx))
    run = idx - last_nz
    cand = np.nonzero(run >= L)[0] + 1 if L > 0 else np.arange(1, J + 1)
    for j in cand.tolist():
        if j > J:
            continue
        pj = mpz(3) ** j
        t = z % pj
        if 2 * t > pj:
            t -= pj
        if abs(D + M * t) < pj * D:
            out.append(j)
    return out
