"""Exact endpoint certificate for the convex Hadamard window, all three charts."""
from checks import require
from math import log, exp, gcd
from pathlib import Path
import json
from flint import fmpz
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def window(p, q, Y):
    lr = log(p / q)
    R = p - q

    def f(N):
        return 0.5 * N * log(N) - (N - 1) * log(2 * q) + Y + (N + 2) * lr - log(R / q)
    opt = exp(2 * (log(2 * q) - lr) - 1)
    if f(opt) >= 0:
        return None
    lo, hi = (2.0, opt)
    for _ in range(65):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            hi = mid
        else:
            lo = mid
    N0 = max(2, int(hi) + 1)
    lo, hi = (opt, max(4.0, 2 * opt))
    while f(hi) < 0:
        hi *= 2
    for _ in range(65):
        mid = (lo + hi) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    Ns = int(lo) - 1
    G = (Ns - 2 * N0 + 1) * lr - log(2) - 2 * log(N0 - 1) - 0.5 * (N0 - 1) * log(N0 - 1) + (N0 - 2) * log(2)
    return (N0, Ns, G)

def exact(p, q, B, N0, Ns):
    require(p > q >= 2 and gcd(p, q) == 1, "coprime expanding ratio")
    require(B >= 2 and Ns >= N0 >= 3, "finite theorem parameter range")
    p, q, B = map(fmpz, (p, q, B))
    for N in (N0, Ns):
        require(fmpz(N) ** N * B ** 2 * p ** (2 * N + 4) < fmpz(4) ** (N - 1) * (p - q) ** 2 * q ** (4 * N), 'fmpz(N) ** N * B ** 2 * p ** (2 * N + 4) < fmpz(4) ** (N - 1) * (p - q) ** 2 * q ** (4 * N)')
    L = N0 - 1
    e = Ns - 2 * N0 + 1
    require(e > 0, 'e > 0')
    require(p ** (2 * e) * fmpz(4) ** (L - 1) > 4 * fmpz(L) ** (L + 4) * q ** (2 * e), 'p ** (2 * e) * fmpz(4) ** (L - 1) > 4 * fmpz(L) ** (L + 4) * q ** (2 * e)')
