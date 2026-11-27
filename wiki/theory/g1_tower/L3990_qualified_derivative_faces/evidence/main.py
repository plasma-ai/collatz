"""Rebuild qualified derivative faces and singular placement certificates.

Run from the repository root with uv run --no-sync python and this path.
Default: 2406 nonconsecutive minors, full pencils N=4,6,10, and all potentially
competitive placements at (N,r)=(24,4..12),(40,14..18); about two minutes.
--quick uses N=4,6 and the single singular coefficient (24,8).
Only the written proof establishes the quantified conditional statements.
"""
import itertools
import json
import math
import sys
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(HERE / 'util'))
from proof_checks import checker, require
from minors import W, detval, heads, headlower, vp
from placement_singular import F, run as placement

sys.path.insert(0, str(ROOT / 'wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/util'))
import derivative_price as dp


def main():
    args = evidence_parser(__doc__).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    dp.OUTPUT = output
    h = heads(24, 1024)
    count = 0
    for a in [1, 2, 5]:
        for d in range(2, 4 if args.quick else 6):
            subsets = list(itertools.combinations(range(d + 2), d))
            for I in subsets:
                for J in subsets:
                    value = detval([[h[a + i + j] for j in J] for i in I], 3, 1024)
                    require(value is not None, 'nonconsecutive determinant determined')
                    require(value >= headlower(a, I, J), 'nonconsecutive minor bound')
                    count += 1
    derivatives = []
    for N in ([4, 6] if args.quick else [4, 6, 10]):
        rec = dp.run(N)
        co = list(map(int, rec['raw']['primitive_coefficients']))
        k3 = rec['raw']['k3']
        for row in rec['derivatives']:
            r, d = row['order'], N - row['order']
            vals = [vp(math.comb(j, r) * co[j], 3) for j in range(r, N + 1)]
            delta = vals[-1] - min(vals)
            B2 = row['H'] + row['gcd_two']
            bound = B2 - vp(math.comb(N, r), 2) - math.log2(3) * delta - d
            require(row['gain'] < bound, 'strengthened content-independent price')
            if d >= 2 and vp(W(2 * r, d - 2), 3) < 10:
                expected = F(N, r, 1) + vp(W(2 * r, d - 2), 3)
                require(vp(co[r], 3) + k3 == expected, 'qualified coefficient face')
                require(vals[0] == min(vals) and vals.count(vals[0]) == 1,
                        'unique derivative coefficient three minimum')
            if vp(W(1, d), 2) == 0:
                require(B2 == (80 * d**3 + 201 * d*d + 13 * d) // 3,
                        'qualified binary source face')
            derivatives.append(dict(N=N, r=r, gain=row['gain'], upper=bound))
    pairs = [(24, 8)] if args.quick else [(24, r) for r in range(4, 13)] + [(40, r) for r in range(14, 19)]
    singular = [placement(N, r, 1, 4096) for N, r in pairs]
    require(all(z['canonical_strict'] for z in singular), 'all possible competitors are later')
    for z in singular:
        if (z['N'], z['r']) in [(24, 8), (40, 16)]:
            require(len(z['competitors']) == 7, 'seven surviving comparisons')
            require(z['min_gap'] == (182 if z['N'] == 24 else 342), 'exact competitor margin')
    # A positive upper bound is a control against an all-order negative claim.
    N, r, d = 40, 1, 39
    omega = vp(W(2, d - 2), 3)
    require(omega == 4 and vp(W(1, d), 2) == 0, 'small derivative exception residuals')
    cN3 = 3*N + 32*N*math.comb(N, 2)
    delta = vp(math.comb(N, r), 3) + cN3 - F(N, r, 1) - omega
    upper = (80*d**3 + 201*d*d + 13*d)/3 - math.log2(3)*delta - d
    require(upper > 5118 and upper < 5119, 'positive relaxed bound does not prove gain')
    (output / 'result.json').write_text(json.dumps(dict(minors=count,derivatives=derivatives,singular=singular,positive_upper=upper),indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
