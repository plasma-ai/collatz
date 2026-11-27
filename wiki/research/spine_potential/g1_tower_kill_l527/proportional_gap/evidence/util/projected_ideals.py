"""Does either actual A-null B-coordinate ideal supply the missing height?"""

import sys, json, math, time
from flint import fmpz_mat, fmpq
from util.asymmetric_windows import (
    forms,
    expected,
    mul,
    monomial,
    coords,
    require,
    log2int,
)


def val(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def index(rows, rank):
    H = fmpz_mat(rows).hnf()
    L = fmpz_mat([[H[i, j] for j in range(rank)] for i in range(rank)])
    require(L.det() != 0, 'full projected ideal rank')
    return abs(int(L.det()))


def run(h, a):
    start = time.monotonic()
    m = 18 * h // 5
    D = h // 6
    rows = []
    for d in range(-D, D + 2):
        A, C, Bs, _ = forms(h, m, d, a)
        _, _, _, b, Dd, _ = expected(h, m, d)
        scale = fmpq(2) ** ((Dd + 19) // 20) * fmpq(a) ** (-b)
        for e in range(20):
            row = [c for w in (A, *Bs) for c in coords(mul(monomial(e), w * scale))]
            require(all(c.q == 1 for c in row), 'safe integral source')
            rows.append([int(c) for c in row])
    H = fmpz_mat(rows).hnf()
    require(
        all(H[i, j] == 0 for i in range(20, 60) for j in range(20)),
        'actual A-null kernel',
    )
    T = [[int(H[i, j]) for j in range(20, 60)] for i in range(20, 60)]
    out = {}
    for name, rr, rk in [
        ('IA', [[int(H[i, j]) for j in range(20)] for i in range(20)], 20),
        ('T', T, 40),
        ('B0', [r[:20] for r in T], 20),
        ('B1', [r[20:] for r in T], 20),
    ]:
        det = index(rr, rk)
        v2, r = val(det, 2)
        va, odd = val(r, a)
        out[name] = dict(
            lognorm=log2int(det),
            v2=v2,
            va=va,
            away_log=log2int(odd),
            away_per_coordinate=log2int(odd) / rk,
        )
    print(
        json.dumps(dict(h=h, a=a, ideals=out, seconds=time.monotonic() - start)),
        flush=True,
    )


if __name__ == '__main__':
    for h in map(int, sys.argv[2:]):
        run(h, int(sys.argv[1]))
