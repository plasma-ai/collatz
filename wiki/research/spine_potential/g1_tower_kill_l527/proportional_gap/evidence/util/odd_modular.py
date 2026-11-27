"""Independent bounded-modulus source reconstruction for odd-place factorial tests."""

from __future__ import annotations

import time

from flint import fmpz_mod_poly_ctx

from .exact import require
from .odd_bank import odd_bank

E = [0, 3, 8, 11, 15, 16]
PI = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def sources(h, p, accuracy, a=3, eta=1):
    mod = p**accuracy
    ctx = fmpz_mod_poly_ctx(mod)
    fm = ctx([-2] + [0] * 19 + [1])
    zero = ctx([])
    one = ctx([1])

    def mul(x, y):
        return x * y % fm

    def mono(e, scalar=1):
        q, j = divmod(e, 20)
        return ctx([0] * j + [scalar * pow(2, q, mod) % mod])

    def rp(e):
        return mono(26 * e, pow(a, -e, mod))

    m = 4 * h + 4
    H = [one]
    for s in range(2):
        for k in range(m + 1, m + h + 1):
            node = mono(
                -26 * k - 295, pow(a, k + 11, mod) * pow(2 * pow(a, -1, mod), s, mod)
            )
            new = [zero] * (len(H) + 1)
            for i, v in enumerate(H):
                new[i] -= mul(node, v)
                new[i + 1] += v
            H = new
    partial = []
    for s in range(2):
        sums = [zero]
        for k in range(m + 1):
            tri = k * (k - 1) // 2
            value = mono(
                26 * tri + 295 * k,
                pow(a, -tri - 11 * k, mod) * pow(a * pow(2, -1, mod), s * k, mod),
            )
            sums.append(sums[-1] + value)
        partial.append(sums)
    out = []
    b = pow(a * pow(2, -1, mod), 10, mod)
    for j in range(3):
        av = [mul(v, rp(-(i + j) * (i + j + 1) // 2)) for i, v in enumerate(H)]
        A = sum(av, zero)
        Bs = [
            sum((mul(v, partial[s][m - i - j + 1]) for i, v in enumerate(av)), zero)
            for s in range(2)
        ]
        C = (Bs[0] - b * Bs[1] + b * A) * (eta * pow(a, -10, mod))
        out.append((A, C))

    def project(x):
        return sum(PI[e] * int(x[e]) for e in E) % mod

    matrix = []
    for A, C in out:
        for e in range(20):
            Ae = mul(mono(e), A)
            Ce = mul(mono(e), C)
            pa = project(Ae)
            matrix.append(
                [(project(mul(mono(f), Ae)) - PI[f] * pa) % mod for f in E[1:]]
                + [pa, -project(Ce) % mod]
            )
    return matrix


def local(h, p, accuracy=12, l=1, a=3, eta=1):
    start = time.monotonic()
    mod = p**accuracy
    A = sources(h, p, accuracy, a, eta)
    for j in range(5):
        pivot = next(i for i in range(j, 60) if A[i][j] % p)
        A[j], A[pivot] = (A[pivot], A[j])
        inv = pow(A[j][j], -1, mod)
        A[j] = [x * inv % mod for x in A[j]]
        for i in range(60):
            if i != j:
                q = A[i][j]
                A[i] = [(x - q * y) % mod for x, y in zip(A[i], A[j])]
    image = [row[5:] for row in A[5:]]

    def val(x):
        x %= mod
        if not x:
            return accuracy
        v = 0
        while not x % p:
            v += 1
            x //= p
        return v

    exponent = min(
        (val(x[0] * y[1] - x[1] * y[0]) for i, x in enumerate(image) for y in image[:i])
    )
    require(exponent < accuracy, 'exponent < accuracy')
    row = next(x for x in image if x[0] % p)
    rho = -row[1] * pow(row[0], -1, p**exponent) % p**exponent if exponent else None
    predicted = 0
    n = h // (10 * l)
    delta = 2 ** (13 * l) - a ** (10 * l)
    e = 0
    while not delta % p:
        e += 1
        delta //= p
    require(e, 'e')
    predicted = e * n
    t = n
    while t:
        t //= p
        predicted += t
    if exponent:
        independently = odd_bank(p, exponent, l, a, eta)
        require(rho == independently, 'rho == independently')
        require(
            all(((c0 + rho * c1) % p**exponent == 0 for c1, c0 in image)),
            'all(((c0 + rho * c1) % p ** exponent == 0 for c1, c0 in image))',
        )
    require(exponent >= predicted, 'exponent >= predicted')
    rec = dict(
        h=h,
        p=p,
        l=l,
        a=a,
        eta=eta,
        det_order=exponent,
        factorial_lower=predicted,
        old_lower=e * n,
        rho=rho,
        accuracy=accuracy,
        seconds=time.monotonic() - start,
    )
    return rec
