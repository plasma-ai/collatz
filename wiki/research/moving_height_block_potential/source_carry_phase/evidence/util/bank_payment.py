'Exact constants and cardinalities for a growing resonance-bank payment.'
from pathlib import Path
from require import require
OUT = Path(__file__).resolve().parents[1] / "output"
OUT.mkdir(exist_ok=True)

from fractions import Fraction as F
from pathlib import Path
import json

def bank(h, k):
    P = 3 ** k
    c = min(k, 3)
    D = h // 216 - 2
    require(D >= 0 and D <= h, 'D >= 0 and D <= h')
    return {(j * 3 ** (k - c) + l * pow(2, h - d, P)) % P for j in range(3 ** c) for d in range(D + 1) for l in range(-4, 5)}
if __name__ == '__main__':
    base = F(3267, 3500)
    rho = F(29, 30)
    r = base / rho ** 2
    require(r == F(29403, 29435), 'r == F(29403, 29435)')
    require(9 * 12000 * r ** 12000 < 1, '9 * 12000 * r ** 12000 < 1')
    require(F(12001, 12000) * r < 1, 'F(12001, 12000) * r < 1')
    require(576 * r ** 6000 < 1, '576 * r ** 6000 < 1')
    rows = []
    for h in (12000, 12001, 12204, 24000):
        D = h // 216 - 2
        bound = 27 * (1 + 8 * (D + 1))
        require(bound <= h, 'bound <= h')
        for k in (1, 2, 3, 10, 40):
            ss = bank(h, k)
            require(0 in ss and len(ss) <= bound, '0 in ss and len(ss) <= bound')
            require(all((-a % 3 ** k in ss for a in ss)), 'all((-a % 3 ** k in ss for a in ss))')
            require(pow(2, h, 3 ** k) in ss and pow(2, h - 1, 3 ** k) in ss, 'pow(2, h, 3 ** k) in ss and pow(2, h - 1, 3 ** k) in ss')
            rows.append(dict(h=h, k=k, D=D, size=len(ss), bound=bound))
    (OUT / (Path(__file__).stem + '.json')).write_text(json.dumps(dict(height_threshold=12000, ratio=str(r), cardinality_checks=rows, claim='Any frequency bank of at most h terms per fibre, including zero if desired, costs less than half W0 rho^(2h) for h>=12000, conditional on Z1.'), indent=2))
    print('PASS exact sparse-bank payment constants, monotonicity, and explicit bank cardinalities')
