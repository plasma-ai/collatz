"""Exact distinct-factor clock domain, both sign splittings and all parities."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from checks import check
from repunit_factors import decode, v2

OUT = Path(__file__).resolve().parent.parent / 'output'


def run():
    results = {}
    examples = []
    successes = []
    for name, q, s in [('native', 3, 1), ('neg3', 3, -1), ('five', 5, 1)]:
        c = Counter()
        for d in (1, 2, 3, 4, 8, 16):
            Q = q**d
            for h in (1, 2):
                A = 2**h
                B = Q - A
                if B <= 0:
                    continue
                for u1 in range(1, 33):
                    for u2 in range(u1 + 1, 33):
                        u = u1 + u2
                        Y = Q**u
                        N = Y.bit_length() - (s == -1)
                        X = 2**N
                        if s == 1 and (not Y < X <= (Q + 1) ** u):
                            continue
                        if s == -1 and (not (Q - 1) ** u <= X < Y):
                            continue
                        E = N - h * u
                        if E < 4 or E % 2:
                            continue
                        e = E // 2
                        H0 = 2**e
                        H = H0**2
                        Zn = (H - 1) * Q ** (u - 1) * (Q + A * H)
                        Zd = abs(X * X - Y * Y)
                        c['clocks'] += 1
                        for s1 in (-1, 1):
                            s2 = s * s1
                            Y1, Y2 = (Q**u1, Q**u2)
                            z1 = s1 * pow(Y1, -1, H0) % H0
                            z2 = s2 * pow(Y2, -1, H0) % H0
                            w1 = (Y1 * z1 - s1) // H0
                            w2 = (Y2 * z2 - s2) // H0
                            z = z1 * z2
                            c['sign_cases'] += 1
                            parity = f'{w1 % 2}{w2 % 2}'
                            c['parity_' + parity] += 1
                            small = z * Zd <= Zn
                            c['small_without_bit'] += int(small)
                            exact = v2(Y * z - s) == E
                            if not exact:
                                continue
                            c['exact_' + parity] += 1
                            check(
                                z == s * pow(Y, -1, H) % H, 'z == s * pow(Y, -1, H) % H'
                            )
                            c['exact_and_small'] += int(small)
                            bank = (A**u * z - s) % B == 0
                            examples.append(
                                dict(
                                    system=name,
                                    d=d,
                                    h=h,
                                    u1=u1,
                                    u2=u2,
                                    e=e,
                                    s1=s1,
                                    parity=parity,
                                    small=small,
                                    bank=bank,
                                )
                            )
                            if not small or not bank:
                                continue
                            c['arithmetic_pass'] += 1
                            verdict, cycle = decode(Q, s, h, u, E, z)
                            c['decoder_' + verdict] += 1
                            if cycle:
                                successes.append(cycle)
        results[name] = dict(c)
    for H0 in (2**e for e in range(1, 33)):
        for r in range(1, 65):
            v = r * (r + 1) // 2
            check(
                2 * v * H0**2 - H0 - 1 == (r * H0 - 1) * ((r + 1) * H0 + 1),
                '2 * v * H0 ** 2 - H0 - 1 == (r * H0 - 1) * ((r + 1) * H0 + 1)',
            )
            check(
                2 * v * H0**2 + H0 - 1 == (r * H0 + 1) * ((r + 1) * H0 - 1),
                '2 * v * H0 ** 2 + H0 - 1 == (r * H0 + 1) * ((r + 1) * H0 - 1)',
            )
            if H0 % 9 == 1:
                check(
                    (H0 + 2) % 3 == 0 and (H0 + 2) % 9 != 0,
                    '(H0 + 2) % 3 == 0 and (H0 + 2) % 9 != 0',
                )
            if H0 % 9 == 8:
                check(
                    (H0 - 2) % 3 == 0 and (H0 - 2) % 9 != 0,
                    '(H0 - 2) % 3 == 0 and (H0 - 2) % 9 != 0',
                )
    check(2**64 > 1296 * 128**2, '2 ** 64 > 1296 * 128 ** 2')
    check(2 * 128**4 > 129**4, '2 * 128 ** 4 > 129 ** 4')
    result = dict(
        counts=results,
        exact_examples=examples,
        cycles=successes,
        split_identity_pairs=32 * 64,
        tail_anchor=[128, 1296],
    )
    (OUT / 'full_factor_test.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(results, indent=2))
    print('cycle count', len(successes))


if __name__ == '__main__':
    run()
