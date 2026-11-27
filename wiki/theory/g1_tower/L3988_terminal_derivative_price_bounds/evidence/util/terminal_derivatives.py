"""First tests of uniform linear/quadratic critical Hasse-derivative barriers.

No coefficient gcd is omitted. All source residues use complete original
prefixes; tests use two compatible literal cutoffs and exact inequalities.
"""
from proof_checks import require, checker
import json
import math
import sys
from pathlib import Path
from flint import fmpz
from fast_source import source, literal, evalmod
HERE = Path(__file__).resolve().parent
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/util'))
import deformation as gd

def vp(n, p):
    n = abs(fmpz(n))
    require(n, 'n')
    lo, hi = (0, 1)
    while n % fmpz(p) ** hi == 0:
        lo, hi = (hi, 2 * hi)
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if n % fmpz(p) ** mid == 0:
            lo = mid
        else:
            hi = mid
    return lo
gd.sh.valuation = vp

def check(N, a):
    rec = gd.run(N, a, -40, 32)
    co = list(map(int, rec['primitive_coefficients']))
    bits = rec['bits']
    rho, rho2 = (source(bits), source(bits + 257))
    require(rho2 % 2 ** bits == rho, 'rho2 % 2 ** bits == rho')
    rows = []
    e = [3 - (a + j).bit_count() % 2 for j in range(3)]
    omega = vp(e[0] * e[2] - e[1] ** 2, 2)
    require(omega in (0, 1), 'omega in (0, 1)')
    for d in (1, 2):
        r = N - d
        raw = [math.comb(k, r) * co[k] for k in range(r, N + 1)]
        g = math.gcd(*raw)
        pp = [c // g for c in raw]
        require(all((c > 0 for c in pp)) and math.gcd(*pp) == 1, 'all((c > 0 for c in pp)) and math.gcd(*pp) == 1')
        value = gd.sh.evalmod(gd.sh.Poly(pp), rho, 2 ** bits)
        H = vp(value, 2)
        require(H == vp(gd.sh.evalmod(gd.sh.Poly(pp), rho2, 2 ** (bits + 257)), 2), 'H == vp(gd.sh.evalmod(gd.sh.Poly(pp), rho2, 2 ** (bits + 257)), 2)')
        if d == 1:
            expected_V = 20 * a * a + 67 * a + 11 + a.bit_count() % 2
            delta = 3 + 16 * (a + N - 2) * (a + 3 * N - 3) + 53 * (a + 2 * N - 2)
        else:
            expected_V = 40 * a * a + 214 * a + 236 + omega
            delta = 32 * a * a + 128 * a * r + 96 * r * r + 132 * a + 200 * r + 99
        expected_lead3 = delta + vp(math.comb(N, d), 3)
        require(H + vp(g, 2) == expected_V, 'H + vp(g, 2) == expected_V')
        require(vp(pp[-1], 3) == expected_lead3, 'vp(pp[-1], 3) == expected_lead3')
        if r >= 1:
            require(3 ** expected_lead3 > 2 ** H, '3 ** expected_lead3 > 2 ** H')
            require(sum(pp) > 2 ** H, 'sum(pp) > 2 ** H')
        rows.append(dict(degree=d, derivative_order=r, H=H, source_value_before_two_content=H + vp(g, 2), leading_three=expected_lead3, gain=H - math.log2(sum(pp)), exact_negative=r >= 1, gcd=str(g)))
    return dict(N=N, a=a, rows=rows)
