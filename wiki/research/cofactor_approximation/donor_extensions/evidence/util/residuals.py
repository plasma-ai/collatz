"""First tests of translated and growing pure-companion donor families.

All construction decisions use exact guarded dyadic inverse heads. Counts,
ratios and (for retained small instances) actual inverse guards are replayed.
"""

from common import require, OUTPUT
from fractions import Fraction as F
import json
import sys
from common import cost_head, counts, inverse, residual, residual_bound


def ratio(H, e, J):
    a, b = counts(J)
    D, B = (H + 1 - e - a, b - H - 3)
    shift = (1 + D) // 2
    R = F(2) ** (B + 3 * shift) * F(3) ** (D - 2 * shift)
    return (R, shift, a)


if sys.argv[1] == 'offsets':
    for H in [4, 6, 8, 10, 12, 16, 24, 32, 48, 64]:
        hits = []
        for e in range(1, min(10, H) + 1):
            for delta in range(-4, 5):
                if delta == 0:
                    continue
                J = cost_head(3 ** (H - e) - delta * (1 << H + 1), H + 1, e + 1)
                if J is None:
                    continue
                R, shift, a = ratio(H, e, J)
                require(R < 1, 'R < 1')
                z = F(-1) + delta - F(3 ** (H - e), 1 << H + 1)
                for letter in J:
                    z = inverse(z, letter)
                require(z == -3, 'z == -3')
                if H <= 12:
                    h, r = (H - 2, (1 << H - 2) - 1)
                    A = 9 ** (1 << h) - 1 >> h + 3
                    x = F(3 ** (H - e) * A - 1 + delta)
                    for letter in J + 'UV' * (r + shift):
                        x = inverse(x, letter)
                        require(
                            x.denominator == 1 and x >= 0,
                            'x.denominator == 1 and x >= 0',
                        )
                    n = 12 * 8**r - 3
                    require(
                        x + 3 == R * (n + 3) and x < n, 'x + 3 == R * (n + 3) and x < n'
                    )
                hits.append((e, delta, str(R), J))
        print(json.dumps(dict(H=H, hit_count=len(hits), hits=hits)), flush=True)
        cost_head.cache_clear()
elif sys.argv[1] == 'pure':
    rows = []
    for e in range(1, int(sys.argv[2]) + 1):
        opts = []
        for s in range(residual_bound(e) + 1):
            J = residual(e, s)
            if J is None:
                continue
            a, b = counts(J)
            D, B = (1 + s - a, b - e - s - 3)
            shift = (1 + D) // 2
            R = F(2) ** (B + 3 * shift) * F(3) ** (D - 2 * shift)
            require(0 < R < 1, '0 < R < 1')
            opts.append((s, str(R), J, a, shift))
        if opts:
            row = dict(
                e=e,
                s=opts[0][0],
                R=opts[0][1],
                J=opts[0][2],
                a=opts[0][3],
                shift=opts[0][4],
            )
            rows.append(row)
            print(json.dumps(row), flush=True)
        else:
            print(json.dumps(dict(e=e, missing=True)), flush=True)
        cost_head.cache_clear()
    out = OUTPUT / 'pure_donors.json'
    out.write_text(json.dumps(rows, indent=2) + '\n')
else:
    raise ValueError(sys.argv[1])
