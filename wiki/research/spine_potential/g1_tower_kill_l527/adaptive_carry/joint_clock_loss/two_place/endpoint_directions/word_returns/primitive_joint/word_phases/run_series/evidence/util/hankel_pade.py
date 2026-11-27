"""Exact run coefficients and rational null vectors; no tail heuristic."""
from checks import require
import json
import math
import random
import sys
from fractions import Fraction

def v2int(x: int) -> int:
    require(x != 0, 'hankel_pade: x != 0')
    return (x & -x).bit_length() - 1

def v2frac(f: Fraction) -> int:
    return v2int(f.numerator) - v2int(f.denominator)

def coeffs(runs):
    c, s, sig = ([], 0, [])
    for l, r in enumerate(runs):
        s += r
        sig.append(s)
        c.append(Fraction(2 ** (l + s), 3 ** s))
    return (c, sig)

def nullvec(rows):
    """Exact null vector of an n x (n+1) rational matrix (rank n assumed)."""
    n = len(rows)
    a = [list(r) for r in rows]
    piv_cols = []
    r = 0
    for col in range(n + 1):
        p = next((i for i in range(r, n) if a[i][col] != 0), None)
        if p is None:
            continue
        a[r], a[p] = (a[p], a[r])
        inv = 1 / a[r][col]
        a[r] = [x * inv for x in a[r]]
        for i in range(n):
            if i != r and a[i][col] != 0:
                f = a[i][col]
                a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        piv_cols.append(col)
        r += 1
        if r == n:
            break
    free = [cidx for cidx in range(n + 1) if cidx not in piv_cols]
    if len(free) != 1:
        return None
    fcol = free[0]
    beta = [Fraction(0)] * (n + 1)
    beta[fcol] = Fraction(1)
    for i, pc in enumerate(piv_cols):
        beta[pc] = -a[i][fcol]
    den = 1
    for b in beta:
        den = den * b.denominator // math.gcd(den, b.denominator)
    ints = [int(b * den) for b in beta]
    g = 0
    for x in ints:
        g = math.gcd(g, x)
    return [x // g for x in ints]

def schedules(d0=3, T=80, seed=7):
    """Return the frozen schedule inputs; reject an unretained parameter set."""
    from pathlib import Path
    require(d0 == 3 and seed == 7 and 0 < T <= 600, 'retained schedule domain')
    inputs = json.loads((Path(__file__).resolve().parents[1] / 'assets/schedules.json').read_text())
    require(len(inputs) == 8 and all(len(v) == 600 for v in inputs.values()), 'complete schedule inputs')
    return {k: v[:T] for k, v in inputs.items()}
