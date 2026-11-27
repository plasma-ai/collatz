"""All bounded-slope histories into the unchanged positive comparison endpoint.

For each t-cylinder retain Y=17*g_t+12. A native word with H odd steps
and length n gives A(g)=T_word^-1(Y), slope 17*3^(5t-H)*2^(n-7t).
Integrality on the full q^t-cylinder forces H<=5t. A bound on slope
forces a finite n bound, so this test exhausts the stated class without
assuming any graph joins or replacing the original source.
"""

from fractions import Fraction as F
from itertools import product, combinations


def run(t, bound=None, h=5, b_clock=7, digit_offset=106, anchor_a=17, anchor_c=12):
    p, q = (3**h, 2**b_clock)
    if bound is None:
        bound = F(anchor_a)
    if not anchor_a % 3 != 0:
        raise ArithmeticError('Certificate obligation failed: anchor_a % 3 != 0')
    if not F(anchor_c, anchor_a) <= F(digit_offset + 1, p - q):
        raise ArithmeticError(
            'Certificate obligation failed: F(anchor_c, anchor_a) <= F(digit_offset + 1, p - q)'
        )
    K, L = (h * t, b_clock * t)
    states = list(product((0, 1), repeat=t))
    endpoints, residues = ({}, {})
    for s in states:
        carry = 0
        for i, bit in enumerate(s):
            carry = p * carry + (digit_offset + bit) * q**i
        g = -carry * pow(p**t, -1, q**t) % q**t or q**t
        residues[s] = g
        for bit in s:
            if not (p * g + digit_offset + bit) % q == 0:
                raise ArithmeticError(
                    'Certificate obligation failed: (p * g + digit_offset + bit) % q == 0'
                )
            g = (p * g + digit_offset + bit) // q
        endpoints[s] = anchor_a * g + anchor_c
        if not endpoints[s] > 0:
            raise ArithmeticError('Certificate obligation failed: endpoints[s] > 0')
    choices = {s: [] for s in states}
    counts = {}
    for H in range(K + 1):
        mod = 3**H
        n = H
        while F(anchor_a) * 3 ** (K - H) * F(2) ** (n - L) <= bound:
            u = F(anchor_a) * 3 ** (K - H) * F(2) ** (n - L)
            target = {}
            for s, y in endpoints.items():
                target.setdefault(2**n * y % mod, []).append(s)
            count = 0
            powers2 = [2**j for j in range(n)]
            powers3 = [3**j for j in range(H)]
            for ones in combinations(range(n), H):
                count += 1
                b = sum(
                    (powers2[pos] * powers3[H - 1 - j] for j, pos in enumerate(ones))
                )
                for s in target.get(b % mod, ()):
                    value = (2**n * endpoints[s] - b) // mod
                    c = value - u * residues[s]
                    word = ''.join(('1' if j in ones else '0' for j in range(n)))
                    for lift in (0, 1):
                        original = residues[s] + lift * q**t
                        y = u * original + c
                        if not y.denominator == 1:
                            raise ArithmeticError(
                                'Certificate obligation failed: y.denominator == 1'
                            )
                        y = int(y)
                        for ch in word:
                            if not y % 2 == int(ch):
                                raise ArithmeticError(
                                    'Certificate obligation failed: y % 2 == int(ch)'
                                )
                            y = (3 * y + 1) // 2 if y % 2 else y // 2
                        if not y == endpoints[s] + anchor_a * p**t * lift:
                            raise ArithmeticError(
                                'Certificate obligation failed: y == endpoints[s] + anchor_a * p ** t * lift'
                            )
                    if not c <= u * F(digit_offset + 1, p - q) - 1 + F(2, 3) ** H:
                        raise ArithmeticError(
                            'Certificate obligation failed: c <= u * F(digit_offset + 1, p - q) - 1 + F(2, 3) ** H'
                        )
                    choices[s].append(
                        dict(
                            length=n,
                            odds=H,
                            u=str(u),
                            c=str(c),
                            floor=str((1 - c) / u),
                            word=word,
                        )
                    )
            counts[f'{n}/{H}'] = count
            n += 1
    mins = {s: min(choices[s], key=lambda v: (F(v['u']), F(v['c']))) for s in states}
    floors = {s: max(choices[s], key=lambda v: F(v['floor'])) for s in states}
    return dict(
        t=t,
        p=p,
        q=q,
        digit_offset=digit_offset,
        anchor=[anchor_a, anchor_c],
        bound=str(bound),
        history_tests=sum(counts.values()),
        min_slope={''.join(map(str, s)): v['u'] for s, v in mins.items()},
        max_min_slope=str(max((F(v['u']) for v in mins.values()))),
        minimum_witnesses={''.join(map(str, s)): v for s, v in mins.items()},
        maximum_floors={''.join(map(str, s)): v['floor'] for s, v in floors.items()},
        floor_witnesses={''.join(map(str, s)): v for s, v in floors.items()},
        candidate_counts={''.join(map(str, s)): len(v) for s, v in choices.items()},
    )
