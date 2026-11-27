"""An exact full-D failure of the translated 333-tail repair, and its scope."""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import json
import sys
from core import T, d, D, depthword, Jless
from families import inverse_word, orbit_cycle, lift
from periodic_tails import PREFIX


def main():
    a = F(43, 64) * F(3) ** (-9)
    b = F(-171775, 69984)
    suffix = [1, 0, 1, 1, 1, 0]
    qx = inverse_word(F(0), suffix)
    qy = a * (qx + 1) + b - 1
    require(qx == F(-103, 81) and qy == F(-5507587, 1594323), 'depth_escape: check 19')
    pre, pb, vals, bits = orbit_cycle(qy)
    require(
        len(pre) == 23 and vals == [F(-1)] and (bits == [1]), 'depth_escape: check 21'
    )
    require(
        ''.join(map(str, pb)) == '11110111111000110010100', 'depth_escape: check 22'
    )
    fixtures = []
    for r in (8, 16, 48, 128):
        w = depthword([(v, 1) for v in PREFIX]) + [1, 1, 1, 0] * r
        length = len(w)
        c = ((5 * 3 ** sum(w) + 1) ** 3).bit_length() // 2 + 2
        for mod3 in (0, 1):
            n = lift(w, mod3)
            m = int(F(43, 64) * (n + 1) - F(1325, 4) - 1)
            require(
                d(m) == 5 and Jless(m, n) and (D(n) == 12), 'depth_escape: check 31'
            )
            x, y = (n, m)
            first_floor_failure = None
            source_depth_at_witness = None
            for t in range(length + c + 1):
                if first_floor_failure is None and Jless(x, n):
                    first_floor_failure = t
                if t == length + 17:
                    source_depth_at_witness = d(y)
                    require(d(y) >= c - 23, 'depth_escape: check 40')
                    gx = (x & -x).bit_length() - 1
                    require(d(y) == gx - 6, 'depth_escape: check 44')
                x, y = (T(x), T(y))
            lower = 3 * c - 2 * length - 103
            require(D(m) >= lower and lower >= 10 * r - 20, 'depth_escape: check 47')
            require(first_floor_failure is not None, 'depth_escape: check 48')
            fixtures.append(
                dict(
                    r=r,
                    mod3=mod3,
                    n=str(n),
                    m=str(m),
                    L=length,
                    c=c,
                    Dn=12,
                    Dm=D(m),
                    lower_bound=lower,
                    witness_time=length + 17,
                    witness_depth=source_depth_at_witness,
                    first_input_floor_failure=first_floor_failure,
                )
            )
            print(
                'r',
                r,
                'mod3',
                mod3,
                'D',
                D(m),
                'lower',
                lower,
                'input floor fails',
                first_floor_failure,
                flush=True,
            )
    positive_reset = []
    for endpoint in (F(1), F(2)):
        q = inverse_word(endpoint, suffix)
        y = a * (q + 1) + b - 1
        pre1, pb1, vals1, bits1 = orbit_cycle(y)
        require(set(vals1) == {F(1), F(2)}, 'depth_escape: check 64')
        positive_reset.append(
            dict(
                endpoint=str(endpoint),
                shadow=str(y),
                transient=len(pre1),
                cycle=[str(v) for v in vals1],
            )
        )
    out = dict(
        zero_shadow=str(qy),
        transient=[str(v) for v in pre],
        bits=pb,
        fixtures=fixtures,
        positive_reset=positive_reset,
    )
    (OUTPUT / 'depth_escape.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
