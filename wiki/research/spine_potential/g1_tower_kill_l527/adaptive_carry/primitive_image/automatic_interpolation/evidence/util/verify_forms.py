"""Verify every reported form using direct original parity-prefix composition."""

from pathlib import Path
from math import gcd
import json
import sys

from forms import depths, v2

OUT = Path(__file__).resolve().parents[1] / 'output'


def original_seed(d, precision):
    # Direct shortcut-x composition, independent of the alpha series:
    # 2^t x_t = 3^s x_0 + C.  An entire odd run of length h adds
    # (3^h - 2^h) 2^t, and the intervening even letter changes only t.
    modulus = 1 << precision
    s = t = C = 0
    for h in d:
        three = pow(3, h, modulus)
        C = (three * C + ((three - (1 << h)) << t)) % modulus
        s += h
        t += h + 1
        if t >= precision:
            return -C * pow(pow(3, s, modulus), -1, modulus) % modulus
    raise RuntimeError('insufficient original word')


def original_pair(d, n, U, V):
    # Compose y=x+1 first, rather than the odd-bank recurrence in record().
    s = t = C = 0
    for h in d[:n]:
        C = 3 ** h * C + 2 ** (t + h)
        s += h
        t += h + 1
    A = -U * 3 ** (d[n] + s)
    B = V * 2 ** (t + d[n]) - U * 3 ** d[n] * (3 ** s + C)
    content = gcd(A, B)
    return A // content, B // content, content, t + d[n]


def main():
    d = depths('tm', 12000)
    count = 0
    for stem in ('fast_small', 'offdiag'):
        rows = json.loads((OUT / f'{stem}.json').read_text())
        for row in rows:
            U = int(row.get('U_hex', row.get('coefficient_u_hex')), 16)
            V = int(row.get('V_hex', row.get('coefficient_v_hex')), 16)
            A, B, content, charge = original_pair(d, row['anchor'], U, V)
            if content != 1:
                raise RuntimeError('unexpected full pullback content')
            if U * V >= 0 or A * B <= 0:
                raise RuntimeError('reported negative-root property failed')
            if (abs(A) + abs(B)).bit_length() != row['global_h_bits']:
                raise RuntimeError('original primitive height disagrees')
            if row['valuation'] + charge - v2(content) != row['global_v']:
                raise RuntimeError('original valuation transport disagrees')
            precision = row['global_v'] + 1
            M = original_seed(d, precision)
            if v2((A * M + B) % (1 << precision)) != row['global_v']:
                raise RuntimeError('original parity seed disagrees with reported valuation')
            root = A != 0 and -B % A == 0 and -B // A > 0
            if root != row['root_positive_integer']:
                raise RuntimeError('original positive-root flag disagrees')
            count += 1
    controls = 0
    for a, eta, cycle in ((3, -1, [5, 7, 10]),
                          (5, 1, [13, 33, 83, 208, 104, 52, 26])):
        for x, next_x in zip(cycle, cycle[1:] + cycle[:1]):
            y = (a - 2) * x + eta
            next_y = (a - 2) * next_x + eta
            expected = a * y // 2 if x % 2 else (y + eta) // 2
            if next_y != expected:
                raise RuntimeError('signed/multiplier control failed')
            if (next_y - eta) % (a - 2):
                raise RuntimeError('transformed state filter failed')
            controls += 1
    result = dict(original_prefix_forms=count, control_steps=controls,
                  exact_seed_seven_root='9(s-7)/4096')
    (OUT / 'verified.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
