"""Exact finite checks; the infinite conclusion rests on the written proof."""

from fractions import Fraction as F

from common import balanced, require


def balanced_word(count):
    return None, balanced(count)


def v2(n):
    return (n & -n).bit_length() - 1


def gap_offset(bits, a=3, eta=1):
    A, B = (F(1), F(0))
    for bit in bits:
        A *= F(a if bit else 1, 2)
        B = a * B / 2 if bit else (B + eta) / 2
    return (A, B)


def integer_test(M):
    states = [M]
    while states[-1] != 1:
        x = states[-1]
        states.append((3 * x + 1) // 2 if x & 1 else x // 2)
    require('len(set(states)) == len(states)', len(set(states)) == len(states))
    anchors = [
        t for t, x in enumerate(states) if x & 1 and (t == 0 or states[t - 1] % 2 == 0)
    ]
    scores = {t: 3 * v2(states[t] + 1) - 2 * t for t in anchors}
    record, pd = (None, [])
    for t in reversed(anchors):
        if record is None or scores[t] >= record:
            pd.append(t)
        record = scores[t] if record is None else max(record, scores[t])
    pd.reverse()
    rows = []
    for left, right in zip(pd, pd[1:]):
        dl, d = (v2(states[left] + 1), v2(states[right] + 1))
        exit_time = left + dl
        G, Q = (right - exit_time, 3 * d - 2 * (right - exit_time))
        require('G >= 1', G >= 1)
        if Q <= 0:
            continue
        bits = [x & 1 for x in states[exit_time:right]]
        require('bits[0] == 0', bits[0] == 0)
        A, B = gap_offset(bits)
        y, m, h = (states[right] + 1, (states[right] + 1) // 2**d, d // 10)
        require('m & 1', m & 1)
        require(
            'y == A * (states[exit_time] + 1) + B', y == A * (states[exit_time] + 1) + B
        )
        require('0 < B <= F(1, 3) * F(3, 2) ** G', 0 < B <= F(1, 3) * F(3, 2) ** G)
        require('3 * B * 2 ** h < 2 ** d', 3 * B * 2**h < 2**d)
        charge = B / (y - B)
        require('charge <= F(1, 2 ** (h + 1) * m)', charge <= F(1, 2 ** (h + 1) * m))
        factor = F(y, 1) / (A * F(3, 2) ** dl * (states[left] + 1))
        require('factor == 1 + charge', factor == 1 + charge)
        rows.append(
            dict(
                left=left,
                right=right,
                depth=d,
                G=G,
                clearance=Q,
                odd_part=m,
                offset=str(B),
                factor=str(factor),
                charge=str(charge),
                bound=str(F(1, 2 ** (h + 1) * m)),
            )
        )
    return dict(M=M, pd_anchors=len(pd), positive_clearance_pairs=len(rows), rows=rows)


def gap_extremes():
    cases = []
    for G in range(1, 13):
        best, arg = (F(-1), None)
        for tail in range(2 ** (G - 1)):
            bits = [0] + [tail >> j & 1 for j in range(G - 1)]
            _, B = gap_offset(bits)
            require('B <= F(1, 3) * F(3, 2) ** G', B <= F(1, 3) * F(3, 2) ** G)
            if B > best:
                best, arg = (B, bits)
        require('best == F(1, 3) * F(3, 2) ** G', best == F(1, 3) * F(3, 2) ** G)
        cases.append(dict(G=G, maximum=str(best), maximizing_bits=arg))
    return cases


def shallow_families():
    rows = []
    for b in (1, 8, 64, 128):
        A, B = gap_offset([0] + [1, 0] * b)
        require('B == 2 - F(3, 2) * F(3, 4) ** b', B == 2 - F(3, 2) * F(3, 4) ** b)
        rows.append(dict(grammar='0(10)^b', b=b, offset=str(B)))
    d, next_d, n = (7, 343, 170)
    bits = [0] + [1, 1, 0] * n
    A, B = gap_offset(bits)
    require('B == F(9, 2) * F(9, 8) ** n - 4', B == F(9, 2) * F(9, 8) ** n - 4)
    require('len(bits) == (3 * next_d - d) // 2', len(bits) == (3 * next_d - d) // 2)
    require(
        '3 * B * 2 ** (next_d // 10) < 2 ** next_d',
        3 * B * 2 ** (next_d // 10) < 2**next_d,
    )
    rows.append(
        dict(
            grammar='0(110)^n',
            n=n,
            next_depth=next_d,
            clearance=3 * next_d - 2 * len(bits),
            offset=str(B),
            offset_over_dyadic_modulus=str(B / 2**next_d),
        )
    )
    return rows


def constants_and_sorting():
    require('3 ** 15 < 2 ** 24', 3**15 < 2**24)
    require('5 ** 3 > 2 ** 5', 5**3 > 2**5)
    rows = []
    for h in (0, 1, 2, 4, 8):
        total = sum(
            (F(1, 2 ** (d // 10 + 1)) for d in range(10 * h, 10 * (h + 20))), F(0)
        )
        infinite = F(10, 2**h)
        require(
            'total == infinite * (1 - F(1, 2 ** 20))',
            total == infinite * (1 - F(1, 2**20)),
        )
        rows.append(dict(min_depth=10 * h, logarithmic_exponent=str(infinite)))
    require(
        'sum((F(1, 1) for _ in range(8))) > sum((F(1, j) for j in range(1, 9)))',
        sum((F(1, 1) for _ in range(8))) > sum((F(1, j) for j in range(1, 9))),
    )
    return rows


def run():
    records = [integer_test(M) for M in (7, 27, 63728127, 7887663552367)]
    require(
        'declared actual complete-gap coverage',
        [r['positive_clearance_pairs'] for r in records] == [1, 11, 101, 150],
    )
    require(
        'all gap lengths and shallow grammars checked',
        len(gap_extremes()) == 12 and len(shallow_families()) == 5,
    )
    constants_and_sorting()
    print(
        '263 actual complete pd gaps, all binary gap lengths 1..12 and shallow controls passed'
    )
