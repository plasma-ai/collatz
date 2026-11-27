from proof_checks import require, checker
"""First test of derivative families outside the critical placement theorem."""
import json, sys, math, time
from pathlib import Path
ROOT = Path.cwd()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/util'))
import derivative_price as dp
from minors import vp
rows = []
for N, p, ell in [(N, p, l) for N in [4, 6, 10] for p, l in [(-45, 36), (-60, 48), (-43, 30), (-37, 31)]]:
    raw = dp.gd.run(N, 1, p, ell)
    co = list(map(int, raw['primitive_coefficients']))
    bits = raw['bits']
    xi = dp.gd.sh.source(bits, 'tm')
    xi2 = dp.gd.sh.source(bits + 257, 'tm')
    deriv = []
    for r in range(N):
        cc = [math.comb(j, r) * co[j] for j in range(r, N + 1)]
        g = math.gcd(*cc)
        cc = [x // g for x in cc]
        require(all((x > 0 for x in cc)), 'all((x > 0 for x in cc))')
        value = dp.gd.sh.evalmod(dp.gd.sh.Poly(cc), xi, 1 << bits)
        require(value, 'value')
        H = vp(value, 2)
        require(H == vp(dp.gd.sh.evalmod(dp.gd.sh.Poly(cc), xi2, 1 << bits + 257), 2), 'H == vp(dp.gd.sh.evalmod(dp.gd.sh.Poly(cc), xi2, 1 << bits + 257), 2)')
        deriv.append(dict(r=r, d=N - r, H=H, gain=H - math.log2(sum(cc)), three_price_bound=H - vp(cc[-1], 3) * math.log2(3) - (N - r), gcd_bits=math.log2(g)))
    require(all((z['gain'] < 0 for z in deriv)), 'finite shifted derivative gains negative')
    row = dict(N=N, p=p, ell=ell, full_content=raw['odd_content'], derivatives=deriv)
    rows.append(row)
    print(json.dumps(row), flush=True)
(HERE.parent / 'output').mkdir(exist_ok=True)
(HERE.parent / 'output/shift_derivatives.json').write_text(json.dumps(rows, indent=2) + '\n')
raise SystemExit(checker.finish())
