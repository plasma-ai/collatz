"""Exact paid-capture refutations and the L9409 unbounded family certificate.

All inputs are displayed constants or literal ordinary payments. Python
integers and Fraction provide exact arithmetic; require raises under -O too.
The finite checks certify the inputs to the written infinite-family induction,
not a simulated giant trajectory or an ordinary divergent orbit.
"""

from __future__ import annotations

from fractions import Fraction as F

from .carry import pair_rows, require

WORD = '011111111111001111110111001011111101100001011010010010101'
C = 1150877825074878694
DEN = 3**37
N_STAR = F(DEN - C, DEN)
M_STAR = F(-C, DEN)
CYCLE = [-25, -37, -55, -82, -41, -61, -91, -136, -68, -34, -17]


def step(z, a=3, c=1):
    z = F(z)
    require(z.denominator % 2, 'z.denominator % 2')
    return (a * z + c) / 2 if z.numerator % 2 else z / 2


def power_two_log_mod_three(target, height):
    """Lift the unique exponent modulo 2*3**(height-1), without a search."""
    require(target % 3, 'target % 3')
    exponent = 0 if target % 3 == 1 else 1
    period = 2
    modulus = 3
    for _ in range(1, height):
        modulus *= 3
        candidates = [exponent + j * period for j in range(3)]
        good = [e for e in candidates if pow(2, e, modulus) == target % modulus]
        require(len(good) == 1, 'len(good) == 1')
        exponent = good[0]
        period *= 3
    require(
        pow(2, exponent, modulus) == target % modulus,
        'pow(2, exponent, modulus) == target % modulus',
    )
    return (exponent, period)


def unbounded_family(checker):
    require(
        len(WORD) == 57 and WORD.count('1') == 37,
        "len(WORD) == 57 and WORD.count('1') == 37",
    )
    require(DEN == 450283905890997363, 'DEN == 450283905890997363')
    require(
        F(-700593919183881331, DEN) == N_STAR, 'N_STAR == F(-700593919183881331, DEN)'
    )
    require(
        -2 < N_STAR < -1 and -3 < M_STAR < -2, '-2 < N_STAR < -1 and -3 < M_STAR < -2'
    )
    z = F(0)
    for e in reversed(list(map(int, WORD))):
        z = (2 * z - e) / (3 if e else 1)
    require(z == M_STAR, 'z == M_STAR')
    rows = []
    x, y, qx, qy = (N_STAR, M_STAR, 0, 0)
    threshold = F(0)
    for t in range(67):
        p = F(3**qx, 2**t)
        k = qx - qy
        r = F(3) ** k * (y + 1) - x
        require(x < 0, 'x < 0')
        require(p > 1 if t else p == 1, 'p > 1 if t else p == 1')
        if t:
            threshold = max(threshold, (N_STAR - x) / (p - 1))
            require(x - N_STAR >= -(p - 1), 'x - N_STAR >= -(p - 1)')
        if t < 57:
            require(y.numerator % 2 == int(WORD[t]), 'y.numerator % 2 == int(WORD[t])')
        else:
            require(y == 0 and qy == 37, 'y == 0 and qy == 37')
        if 55 <= t < 66:
            require(x == CYCLE[t - 55], 'x == CYCLE[t - 55]')
        rows.append((x, y, qx, qy, p, k, r))
        qx += x.numerator % 2
        qy += y.numerator % 2
        x, y = (step(x), step(y))
    require(
        rows[23][:4] == (F(-29166778931, 3**20), F(-26067415019, 3**18), 17, 19),
        'rows[23][:4] == (F(-29166778931, 3 ** 20), F(-26067415019, 3 ** 18), 17, 19)',
    )
    require(rows[23][5:] == (-2, F(1)), 'rows[23][5:] == (-2, F(1))')
    require(
        next((t for t, row in enumerate(rows) if row[5] < 0 and row[6] <= 1)) == 23,
        'next((t for t, row in enumerate(rows) if row[5] < 0 and row[6] <= 1)) == 23',
    )
    require(
        rows[55][:4] == (F(-25), F(-2, 3), 39, 36),
        'rows[55][:4] == (F(-25), F(-2, 3), 39, 36)',
    )
    require(
        rows[57][:4] == (F(-55), F(0), 41, 37), 'rows[57][:4] == (F(-55), F(0), 41, 37)'
    )
    require(rows[66][0] == rows[55][0] == -25, 'rows[66][0] == rows[55][0] == -25')
    require(rows[66][2] - rows[55][2] == 7, 'rows[66][2] - rows[55][2] == 7')
    require(rows[55][4] > 100, 'rows[55][4] > 100')
    require(3**7 > 2**11, '3 ** 7 > 2 ** 11')
    require(
        threshold == F(250310013292883968, DEN) < 1,
        'threshold == F(250310013292883968, DEN) < 1',
    )
    exponent, period = power_two_log_mod_three(C, 38)
    require(period == 2 * DEN, 'period == 2 * DEN')
    offset = -exponent * pow(period, -1, 11) % 11
    e0 = exponent + offset * period
    step_e = 11 * period
    require(e0 % 11 == 0, 'e0 % 11 == 0')
    require(pow(2, e0, 3**38) == C % 3**38, 'pow(2, e0, 3 ** 38) == C % 3 ** 38')
    require(pow(2, step_e, 3**38) == 1, 'pow(2, step_e, 3 ** 38) == 1')
    require((1 - C * pow(DEN, -1, 4)) % 4 == 3, '(1 - C * pow(DEN, -1, 4)) % 4 == 3')
    require(C + 7 * DEN < 2**66, '2 ** 66 > C + 7 * DEN')
    require(
        F(4, 3) / F(9, 8) ** 2 == F(256, 243) > 1,
        'F(4, 3) / F(9, 8) ** 2 == F(256, 243) > 1',
    )
    require(3**77 > 2**122, '3 ** 77 > 2 ** 122')
    require(2**111 > 3**70, '2 ** 111 > 3 ** 70')
    require(3388 == 22 * 11 * 14, '3388 == 22 * 11 * 14')
    modulus = 2**67
    original = N_STAR.numerator * pow(DEN, -1, modulus) % modulus
    while original < 7 or original % 3 != 1:
        original += modulus
    xx, yy = (F(original), F(original - 1))
    d = original - N_STAR
    for t, (x, y, qx, qy, p, k, r) in enumerate(rows):
        require(
            xx.denominator == yy.denominator == 1,
            'xx.denominator == yy.denominator == 1',
        )
        require(xx >= original and yy > 0, 'xx >= original and yy > 0')
        require(xx == x + p * d, 'xx == x + p * d')
        require(yy == y + F(3**qy, 2**t) * d, 'yy == y + F(3 ** qy, 2 ** t) * d')
        require(F(3) ** k * (yy + 1) - xx == r, 'F(3) ** k * (yy + 1) - xx == r')
        if t == 23:
            require(
                F(3) ** k * F(yy + 1, xx + 1) == 1, 'F(3) ** k * F(yy + 1, xx + 1) == 1'
            )
        xx, yy = (step(xx), step(yy))
    for a, c, cycle in (
        (3, 1, CYCLE),
        (3, -1, [-z for z in CYCLE]),
        (3, 1, [1, 2]),
        (5, 1, [1, 3, 8, 4, 2]),
    ):
        require(
            all(
                (
                    step(z, a, c) == cycle[(i + 1) % len(cycle)]
                    for i, z in enumerate(cycle)
                )
            ),
            'all((step(z, a, c) == cycle[(i + 1) % len(cycle)] for i, z in enumerate(cycle)))',
        )
    result = dict(
        word=WORD,
        C=C,
        denominator=DEN,
        rational_floor_threshold=str(threshold),
        exponent_residue_mod_phi=exponent,
        exponent_residue_mod_11phi=e0,
        exponent_period=step_e,
        floor_control_original=original,
        guaranteed_gain_per_output_cycle='256/243',
    )
    require(e0 == 6569009378645165518, 'displayed exponent residue')
    require(step_e == 9906245929601941986, 'displayed exponent period')
    checker.check(
        'exact rational seed, integer progression and all original-floor induction inputs',
        True,
    )
    return result


def paid_rows(n, m):
    x, y, qx, qy = n, m, 0, 0
    rows = []
    for t in range(20000):
        if x < n:
            return rows, (x, y, qx, qy)
        k = qx - qy
        q = F(3) ** k * F(y + 1, x + 1)
        rows.append((x, y, qx, qy, q))
        e, delta = x % 2, y % 2
        xx = (3 * x + 1) // 2 if e else x // 2
        yy = (3 * y + 1) // 2 if delta else y // 2
        qq = F(3) ** (k + e - delta) * F(yy + 1, xx + 1)
        require(
            qq
            == q
            * (F(y + 2, y + 1) if not delta else 1)
            / (F(x + 2, x + 1) if not e else 1),
            'level-blind amplitude identity',
        )
        x, y, qx, qy = xx, yy, qx + e, qy + delta
    raise ArithmeticError('named original did not descend within its explicit cap')


def paid_failures(checker):
    inputs = [
        (
            32927743,
            32927742,
            23,
            114,
            119,
            (35716823, 1, 16),
            F(4782969, 1984268),
            F(258280326, 60272141),
            118,
        ),
        (
            59362239,
            59362238,
            19,
            99,
            183,
            (26048699603, 1, 22),
            F(387420489, 160794442),
            F(5083731656658, 15914129),
            181,
        ),
        (
            3062779,
            3062777,
            11,
            82,
            92,
            (36830219, 1, 16),
            F(14348907, 6138370),
            F(86093442, 11653313),
            90,
        ),
        (27, 23, 3, 13, 59, (206, 1, 5), F(54, 23), F(39366, 31), 57),
    ]
    result = []
    for n, m, tau, escape, sigma, state, value, maximum, argmax in inputs:
        rows, terminal = paid_rows(n, m)
        require(0 < m < n and n % 4 == 3 and n % 3 != 2, 'proper original domain')
        require(
            len(rows) == sigma and terminal[0] < n, 'literal first original descent'
        )
        require(
            next(t for t, row in enumerate(rows) if row[2] < row[3] and row[4] <= 1)
            == tau,
            'first negative capture',
        )
        require(
            next(t for t in range(tau, sigma) if rows[t][4] > 2) == escape,
            'first post-capture escape',
        )
        x, y, a, b, q = rows[escape]
        require((x, y, a - b) == state and q == value, 'exact escape state and ratio')
        require(
            max(row[4] for row in rows[tau:]) == maximum and rows[argmax][4] == maximum,
            'maximum in the specified post-capture pre-descent window',
        )
        if n in (32927743, 59362239):
            expected = (
                (506912974, 4562216774, 17, 19)
                if n == 32927743
                else (60172135, 541549223, 12, 14)
            )
            require(
                rows[tau][:4] == expected and rows[tau][4] == 1,
                'exact adjacent capture',
            )
            require(
                next(t for t, row in enumerate(rows) if row[1] == 1) == escape,
                'first arrival of this output at one',
            )
            require(
                all(3**a >= 2**t for t, (_, _, a, _, _) in enumerate(rows)),
                'all prefix homogeneous multipliers pay the original floor',
            )
            require(3 ** terminal[2] < 2**sigma, 'descent prefix contracts')
            for t, (x, y, a, b, _) in enumerate(rows):
                xx = x + 3**a * 2 ** (sigma - t)
                yy = y + 3**b * 2 ** (sigma - t)
                if t >= tau:
                    require(
                        F(3) ** (a - b) * F(yy + 1, xx + 1) <= 2,
                        'full-word unit lift suppresses leakage',
                    )
            for z in (3, 6, 381):
                original = n + 2**sigma * z
                lifted, _ = paid_rows(original, original - 1)
                require(
                    len(lifted) == sigma and original % 3 == n % 3,
                    'lifted source first descent and eligible residue',
                )
                for t, (x, y, a, b, _) in enumerate(rows):
                    require(
                        lifted[t][:4]
                        == (
                            x + 3**a * 2 ** (sigma - t) * z,
                            y + 3**b * 2 ** (sigma - t) * z,
                            a,
                            b,
                        ),
                        'full-word joint lift identity',
                    )
                require(
                    lifted[tau][4] == 1 and all(row[4] <= 2 for row in lifted[tau:]),
                    'same capture without the base leakage',
                )
        checker.check(f'original-paid amplitude counterexample ({n},{m})', True)
        result.append(
            dict(
                n=n,
                m=m,
                capture=tau,
                escape=escape,
                descent=sigma,
                escape_ratio=str(value),
                maximum=str(maximum),
                maximum_clock=argmax,
            )
        )
    return result


def restricted_words(checker):
    for block, fixed_r in (('110', 5), ('101', 7)):
        k, r = 0, F(0)
        for depth in range(1, 101):
            for e in map(int, block):
                beta = F(3) ** (-k) * r - 1
                require(beta.denominator % 2 == 1, 'odd denominator for branch parity')
                delta = (e + beta.numerator) % 2
                r = (3**e * r - e + (1 - delta) * F(3) ** (k + e)) / 2
                k += e - delta
            if depth >= 3:
                require(
                    (k, r) == (3 - depth, F(fixed_r)),
                    'repeated-block unbounded-level control',
                )
        for depth in (3, 10, 30):
            length = 3 * depth
            original = 2**length - fixed_r
            x, y, a, b = original, original - 1, 0, 0
            for e in map(int, block * depth):
                require(x % 2 == e and y > 0, 'literal positive block lift')
                if block == '110':
                    require(x >= original, '110 full original floor')
                a += x % 2
                b += y % 2
                x, y = int(step(x)), int(step(y))
            require(
                a - b == 3 - depth and F(3) ** (a - b) * (y + 1) - x == fixed_r,
                'finite block lift terminal level and carry',
            )
            if block == '110':
                require(
                    x == 3 ** (2 * depth) - 5
                    and y == 3 ** (3 * depth - 3) - 1
                    and x >= original,
                    '110 exact finite endpoint and floor',
                )
    checker.check(
        'restricted E3 block controls do not have bounded coefficient levels', True
    )
    return {
        'repeated_blocks': ['110', '101'],
        'levels_checked': 100,
        'literal_depths': [3, 10, 30],
        'infinite_ordinary_source': False,
    }


def check_all(checker):
    merger = pair_rows(1023, 767)
    checker.check(
        'a certified smaller merger can occur after the first original descent',
        next(row['t'] for row in merger if row['x'] < 1023) == 18
        and next(row['t'] for row in merger if row['x'] == row['y']) == 41
        and merger[41]['x'] == 2,
    )
    return {
        'paid_failures': paid_failures(checker),
        'unbounded_family': unbounded_family(checker),
        'restricted_words': restricted_words(checker),
    }
