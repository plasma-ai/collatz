"""Exact local arithmetic; all obligations survive optimized Python."""

import random

import flint

flint.ctx.threads = 1
Q = flint.fmpq


def require(condition, detail="exact obligation"):
    if not condition:
        raise ValueError(detail)


def v(x, p):
    x = abs(int(x))
    if x == 0:
        return None
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def vq(x, p):
    a = v(x.p, p)
    b = v(x.q, p)
    return None if a is None else a - b


def tm(L):
    return [bin(i).count("1") % 2 for i in range(L)]


def periodic(s, L):
    return [int(s[i % len(s)]) for i in range(L)]


def setup(word, n):
    M = 18 * n
    C = [0]
    for b in word[: M + 4 * n + 5]:
        C.append(C[-1] + b)
    u = lambda h: h * (h - 1) // 2 + C[M + h] - C[M]
    bb = (n + 1) // 2
    c = n - bb + 1
    cols = list(range(c, 2 * n + 1))
    return (M, C, u, cols)


def rows_int(n, u, cols, irange):
    R = []
    for i in irange:
        es = [u(i - k) for k in cols]
        D = max(es)
        R.append([8**e * 9 ** (D - e) for e in es])
    return R


def pair(r, cols, M, C, n):
    q = Q(8, 9)
    z = Q(128, 243)
    t = q**M * z
    f = lambda j: q ** (j * (j - 1) // 2 + C[j])
    acc = Q(0)
    pref = {}
    for j in range(0, M + 1):
        acc += f(j) * z**j
        pref[j] = acc
    P = sum((rk * t**k * pref[M - k] for rk, k in zip(r, cols) if rk), Q(0))
    Bq = sum((rk * t**k for rk, k in zip(r, cols) if rk), Q(0))
    return (P, Bq)


def head(r, cols, u, J):
    es = [u(J - k) for k in cols]
    D = max(es)
    val = sum((rk * 8**e * 9 ** (D - e) for rk, e in zip(r, es)))
    trop = (
        min((v(rk, 3) - 2 * e for rk, e in zip(r, cols) if rk))
        if False
        else min((v(rk, 3) - 2 * u(J - k) for rk, k in zip(r, cols) if rk))
    )
    mins = [k for rk, k in zip(r, cols) if rk and v(rk, 3) - 2 * u(J - k) == trop]
    return (None if val == 0 else v(val, 3) - 2 * D, trop, len(mins))


def data(name, n):
    rng = random.Random(1709)
    length = 25 * n + 20
    if name == "tm":
        return tm(length)
    if name == "p10":
        return periodic("1010010101", length)
    if name == "zero":
        return [0] * length
    if name == "one":
        return [1] * length
    return [rng.randrange(2) for _ in range(length)]


def details(r, cols, word, n):
    M, C, u, _ = setup(word, n)
    J = 0
    while J + 2 * n <= M - 2:
        value, tropical, ties = head(r, cols, u, -J)
        if value is not None:
            break
        J += 1
    else:
        raise ValueError("No complete live head row")
    delta = value - tropical
    margin = 2 * M + 3 - 2 * J - 4 * n
    A, B = pair(r, cols, M, C, n)
    ratio = vq(A, 3) - vq(B, 3) if A and B else None
    if delta < margin:
        require(A, "A")
        if B:
            kq = min(
                (k for k, x in zip(cols, r) if x),
                key=lambda k: v(r[cols.index(k)], 3) - k * (2 * M + 5),
            )
            K = J + kq
            bound = delta - (M - K) ** 2 - 4 * (M - K) - 2 * C[M - K]
            require(ratio <= bound < 0, "ratio <= bound < 0")
    return dict(
        J=J,
        delta=delta,
        margin=margin,
        v3ratio=ratio,
        pair_zero=not A and (not B),
        bits=max((abs(x) for x in r)).bit_length(),
        paid=max((abs(x) for x in r)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n),
    )


def det_poly(U):
    P = flint.fmpz_poly
    A = [[P([0] * e + [1]) for e in row] for row in U]
    prev = P([1])
    sign = 1
    size = len(A)
    for k in range(size - 1):
        if not A[k][k]:
            j = next((j for j in range(k + 1, size) if A[j][k]), None)
            if j is None:
                return P([])
            A[k], A[j] = (A[j], A[k])
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = A[i][j] * pivot - A[i][k] * A[k][j]
                quotient, remainder = divmod(numerator, prev)
                require(not remainder, "not remainder")
                A[i][j] = quotient
            A[i][k] = P([])
        prev = pivot
    return sign * A[-1][-1]


def pair_columns(word, n, cols):
    M, C, u, _ = setup(word, n)
    E = 328 * n * n + 106 * n
    p2 = 3 * M + 7
    p3 = 2 * M + 5
    nums = []
    dens = []
    num = 0
    old = 0
    for j in range(M + 1):
        d = j * j + 4 * j + 2 * C[j]
        a = 3 * j * (j - 1) // 2 + 3 * C[j] + 7 * j
        num = num * 3 ** (d - old) + 2**a
        nums.append(num)
        dens.append(d)
        old = d
    A = [2 ** (k * p2) * nums[M - k] * 3 ** (E - k * p3 - dens[M - k]) for k in cols]
    B = [2 ** (k * p2) * 3 ** (E - k * p3) for k in cols]
    return (A, B, E)


def tail(r, cols, u, i):
    exp = [u(i - k) for k in cols]
    D = max(exp)
    raw = sum((x * 8**e * 9 ** (D - e) for x, e in zip(r, exp)))
    alpha = min((v(x, 2) + 3 * e for x, e in zip(r, exp) if x))
    return (v(raw, 2) if raw else None, alpha)


def gcd_test(r, word, n, p):
    M, C, u, _ = setup(word, n)
    q = 8 * pow(9, -1, p) % p
    coeff = [x % p for x in r]
    f = [pow(q, (j * (j - 1) // 2 + C[j] - M * j) % (p - 1), p) for j in range(M + 1)]
    numerator = [
        sum((coeff[k] * f[j - k] for k in range(min(j, len(r) - 1) + 1))) % p
        for j in range(M + 1)
    ]
    R = flint.nmod_poly(coeff, p)
    P = flint.nmod_poly(numerator, p)
    require(
        R.degree() == max((k for k, x in enumerate(r) if x)),
        "R.degree() == max((k for k, x in enumerate(r) if x))",
    )
    return int(R.gcd(P).degree())
