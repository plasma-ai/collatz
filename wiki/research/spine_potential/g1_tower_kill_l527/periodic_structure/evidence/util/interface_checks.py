"""Counterexample checks for the first-drop law and the residue recurrence."""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path

from checks import check
from clock_intervals import repunit, valuation

HERE = Path(__file__).resolve().parent.parent / 'output'


def main():
    counts = Counter()
    for d in range(1, 9):
        Q = 3**d
        for h in range(1, 5):
            A = 2**h
            B = Q - A
            if B <= 0:
                continue
            for e in range(1, 17):
                H0 = 1 << e
                for s in (-1, 1):
                    for s1 in (-1, 1):
                        T = H0 + s1
                        if gcd(T, B) != 1:
                            continue
                        vbase = s * pow(2 * T, -1, B) % B if B > 1 else 0
                        for j in range(1, 18):
                            v = vbase + j * B
                            n = (2 * v * T - s) // B
                            check(n > 0 and n % 2, 'n > 0 and n % 2')
                            a0 = 1 + valuation(v, 2)
                            check(
                                valuation(B * n + s, 2) == a0,
                                'valuation(B * n + s, 2) == a0',
                            )
                            run = (a0 - 1) // h
                            x = n
                            for _ in range(run):
                                y = Q * x + s
                                check(repunit.v2(y) == h, 'repunit.v2(y) == h')
                                x = y >> h
                            last = repunit.v2(Q * x + s)
                            if a0 % h:
                                check(last == a0 % h < h, 'last == a0 % h < h')
                                counts['first_drop_below_floor'] += 1
                            else:
                                check(last > h, 'last > h')
                                counts['first_drop_above_floor'] += 1
                            counts['first_drop_cases'] += 1
    carries = Counter()
    for precision in range(1, 33):
        M = 3**precision
        for s in (-1, 1):
            values = [
                s * (2**e + (-1) ** e) * pow(2 ** (2 * e + 1), -1, M) % M
                for e in range(131)
            ]
            for e in range(129):
                defect = 8 * values[e + 2] - 2 * values[e + 1] - values[e]
                check(defect % M == 0, 'defect % M == 0')
                carry = defect // M
                check(-2 <= carry <= 7, '-2 <= carry <= 7')
                carries[carry] += 1
                counts['modular_recurrence_cases'] += 1
    for e in range(129):
        r = lambda j: Fraction(2**j + (-1) ** j, 2 ** (2 * j + 1))
        check(
            8 * r(e + 2) == 2 * r(e + 1) + r(e), '8 * r(e + 2) == 2 * r(e + 1) + r(e)'
        )
        counts['rational_recurrence_cases'] += 1
    check(3**3 > 6 * 3, '3 ** 3 > 6 * 3')
    check(2**6 > 7**2, '2 ** 6 > 7 ** 2')
    check(2 * 7**2 > 8**2, '2 * 7 ** 2 > 8 ** 2')
    check(2**128 > 1296 * 256**4, '2 ** 128 > 1296 * 256 ** 4')
    check(2 * 256**8 > 257**8, '2 * 256 ** 8 > 257 ** 8')
    counts['partial_split_tail_anchors'] = 5
    result = dict(
        counts=counts,
        carry_counts=carries,
        floor_domain='Q=3^d, d=1..8; h=1..4; e=1..16; both signs and repunit signs; 17 positive bank residues per coprime case',
        recurrence_domain='precision=1..32; e=0..128; both toll signs',
    )
    (HERE / 'interface_checks.json').write_text(json.dumps(result, indent=2) + '\n')
    print(dict(counts), flush=True)
    print('carry counts', dict(sorted(carries.items())), flush=True)


if __name__ == '__main__':
    main()
