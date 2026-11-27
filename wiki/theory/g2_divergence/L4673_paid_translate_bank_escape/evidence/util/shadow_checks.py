"""First exact tests of positive input shadows for output-all-odd excursions."""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
from families import orbit_cycle


def main():
    states = [
        (F(43, 64), F(-29, 16)),
        (F(43, 64), F(-15, 8)),
        (F(43, 64), F(-5, 4)),
        (F(43, 64), F(-1325, 4)),
        (F(43, 64) * F(3) ** (-9), F(-171775, 157464)),
    ]
    expected = [F(73, 43), F(77, 43), F(37, 43), F(21157, 43), F(1374157, 43)]
    rows = []
    for (a, b), want, transient_length in zip(states, expected, (22, 67, 68, 163, 113)):
        q = -b / a - 1
        require(q == want and a * (q + 1) + b == 0, 'shadow_checks: check 18')
        pre, pb, vals, bits = orbit_cycle(q, 50000)
        require(len(vals) == 11 and sum(bits) == 3, 'shadow_checks: check 20')
        require(
            min(vals) == F(1, 43) and max(vals) == F(56, 43), 'shadow_checks: check 21'
        )
        require(len(pre) == transient_length, 'stated transient length')
        require(''.join(map(str, bits)) == '10001000001', 'literal cycle parity word')
        rows.append(
            dict(
                q=str(q),
                a=str(a),
                b=str(b),
                transient=[str(v) for v in pre],
                cycle=[str(v) for v in vals],
                bits=''.join(map(str, bits)),
            )
        )
    require(27 < 2048, 'shadow_checks: check 28')
    require(3**39 > 2**55, 'shadow_checks: check 29')
    require(3**123 < 2**220, 'shadow_checks: check 32')
    (OUTPUT / 'shadow_checks.json').write_text(json.dumps(rows, indent=2) + '\n')
    print([(r['q'], len(r['transient']), len(r['cycle']), r['bits']) for r in rows])


if __name__ == '__main__':
    main()
