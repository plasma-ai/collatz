"""Periodic-prefix adversary: exact one-direction height lower bound."""
from checks import require
from flint import fmpq_poly, fmpz_poly
from fractions import Fraction
from math import gcd, lcm, log
from pathlib import Path
import random, json
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def primitive(values):
    v = list(map(Fraction, map(str, values)))
    D = lcm(*(x.denominator for x in v))
    a = [int(x * D) for x in v]
    g = gcd(*a)
    return [x // g for x in a]

def instance(t, fixture):
    v = list(map(int, fixture['word']))
    N = (4 * (t - 1) + 2) // 3
    require(3 * N // 4 == t - 1 and t <= N + 1 < 2 * t, '3 * N // 4 == t - 1 and t <= N + 1 < 2 * t')
    missing = N % t
    f = fmpq_poly(v)
    mod = fmpq_poly([-1] + [0] * (t - 1) + [1])
    g, s, u = f.xgcd(mod)
    if g.degree() != 0:
        return None
    inv = s / g[0]
    c = primitive(inv * fmpq_poly([0] * missing + [1]) % mod)
    c += [0] * (t - len(c))
    vp = fmpz_poly(v)
    cp = fmpz_poly(c)
    m = fmpz_poly([-1] + [0] * (t - 1) + [1])
    out = vp * cp % m
    require(all((out[i] == 0 for i in range(t) if i != missing)) and out[missing] != 0, 'all((out[i] == 0 for i in range(t) if i != missing)) and out[missing] != 0')
    require(all((out[k % t] == 0 for k in range(N + 1, N + t))), 'all((out[k % t] == 0 for k in range(N + 1, N + t)))')
    H = max(map(abs, c))
    mmax = (N + 1 + t - 1) // t
    if t == 361:
        require(H * 9 ** N > mmax * 8 ** (N + 3 * N // 4), 'H * 9 ** N > mmax * 8 ** (N + 3 * N // 4)')
    return dict(t=t, N=N, L=t - 1, primitive_height=str(H), lower_nats_per_N=(log(H) - log(mmax)) / N, word=''.join(map(str, v)), primitive_vector=[str(x) for x in c], missing_row=missing, image=str(out[missing]))
