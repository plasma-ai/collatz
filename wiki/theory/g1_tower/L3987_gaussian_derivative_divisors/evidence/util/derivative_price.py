"""Primitive Hasse derivatives and discriminants of critical pencils.

Each source polynomial is freshly reconstructed from complete heads. Full
derivative gcds, literal source evaluations and positive root guards are paid.
"""
from proof_checks import require, checker
import json
import math
import sys
import time
from pathlib import Path
from flint import fmpz, fmpz_poly
from fast_source import source, evalmod
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
ROOT = next((p for p in HERE.parents if (p / 'pyproject.toml').is_file()))
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3980_deformed_pencil_price_bounds/evidence/util'))
import deformation as gd
gd.sh.source = source
gd.sh.evalmod = evalmod

def vp(n, p):
    n = abs(fmpz(n))
    if not n:
        raise ValueError('zero valuation')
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

def run(N):
    t0 = time.monotonic()
    rec = gd.run(N, 1, -40, 32)
    co = list(map(int, rec['primitive_coefficients']))
    poly = fmpz_poly(co)
    bits = max(rec['bits'], max((abs(c).bit_length() for c in co)) + 2048)
    rho = gd.sh.source(bits, 'tm')
    rho2 = gd.sh.source(bits + 257, 'tm')
    require(rho2 % (1 << bits) == rho, 'rho2 % (1 << bits) == rho')
    rows = []
    for j in range(N):
        raw = [math.comb(k, j) * co[k] for k in range(j, N + 1)]
        g = math.gcd(*raw)
        pp = [c // g for c in raw]
        require(math.gcd(*pp) == 1 and all((c > 0 for c in pp)), 'math.gcd(*pp) == 1 and all((c > 0 for c in pp))')
        val = gd.sh.evalmod(gd.sh.Poly(pp), rho, 1 << bits)
        require(val, 'val')
        H = (int(val) & -int(val)).bit_length() - 1
        val2 = gd.sh.evalmod(gd.sh.Poly(pp), rho2, 1 << bits + 257)
        require((int(val2) & -int(val2)).bit_length() - 1 == H, '(int(val2) & -int(val2)).bit_length() - 1 == H')
        v2, v3 = (vp(g, 2), vp(g, 3))
        odd = g // (2 ** v2 * 3 ** v3)
        norm = sum(pp)
        rows.append(dict(order=j, degree=N - j, H=H, norm_bits=math.log2(norm), gain=H - math.log2(norm), gain_per_degree=(H - math.log2(norm)) / (N - j), gcd=str(g), gcd_two=v2, gcd_three=v3, gcd_six_free=str(odd), gcd_six_free_bits=math.log2(odd), leading_three_valuation=vp(pp[-1], 3), three_face_gain_upper=H - vp(pp[-1], 3) * math.log2(3), coefficients=[str(c) for c in pp], source_bits=bits, positive_coefficients=True))
    disc = poly.discriminant()
    require(disc, 'disc')
    d2, d3 = (vp(disc, 2), vp(disc, 3))
    dc = dict(log2_abs=math.log2(abs(int(disc))), v2=d2, v3=d3, residual_log2=math.log2(abs(int(disc))) - d2 - d3 * math.log2(3))
    dc['content_bound_bits'] = dc['residual_log2'] / (2 * N - 2)
    ans = dict(N=N, raw=rec, derivatives=rows, discriminant=dc, seconds=time.monotonic() - t0)
    OUTPUT.joinpath(f'derivative_N{N}.json').write_text(json.dumps(ans, indent=2) + '\n')
    return ans
