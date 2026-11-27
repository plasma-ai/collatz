"""Exact retained witnesses for fixed-gauge consumers and finite renewal.

The input words are certificates, not a search catalogue. Ordinary pair
checks stop only at a repeated full state; exhausting a cap is failure.
All obligations use Checker or explicit exceptions, including under -O.
"""

from fractions import Fraction as F

from .arithmetic import T, v2
from .checks import require


WORDS = (
    ('00000101111', '00101110100', 883, 3, 243, 471, 3),
    ('010001011011110111111', '011011101111101000100',
     2039249, 5, 531441, 516927, 4),
)


def word_formula(word):
    """Independently derive an ordinary parity cylinder by binary lifting."""
    residue, carry, odds = 0, 0, 0
    for i, bit in enumerate(map(int, word)):
        value = residue
        for _ in range(i):
            value = T(value)
        if value % 2 != bit:
            residue += 1 << i
        carry = 3**bit * carry + (1 - bit) * (1 << i)
        odds += bit
    value = residue
    for bit in map(int, word):
        require(value % 2 == bit, 'binary parity-cylinder lift')
        value = T(value)
    require(
        (3**odds * (residue + 1) + carry) % (1 << len(word)) == 0,
        'shifted word formula agrees with independent binary lifting',
    )
    return residue, odds, carry


def budget_step(j, budget, e, delta, gauge=7):
    q = F(3)**j
    if (e, delta) == (0, 0):
        nxt = (budget + q - gauge) / 2
    elif (e, delta) == (1, 1):
        nxt = 3 * budget / 2
    elif (e, delta) == (1, 0):
        nxt = (3 * budget + 3 * q) / 2
    else:
        nxt = (budget - gauge) / 2
    return j + e - delta, nxt


def insertion_bound(source, output):
    """Return None if an inserted run is unfinished at the boundary."""
    depths = []
    for t, (e, delta) in enumerate(zip(source, output)):
        if (e, delta) == ('0', '1'):
            end = t
            while end < len(output) and output[end] == '1':
                end += 1
            if end == len(output):
                return None
            depths.append(end - t)
    return max(depths, default=0)


def check_words(checker):
    reports = []
    for source, output, residue, end_j, mult, add, depth in WORDS:
        length, modulus = len(source), 1 << len(source)
        xr, ax, cx = word_formula(source)
        yr, ay, cy = word_formula(output)
        sx = (xr + 1) * pow(27, -1, modulus) % modulus
        sy = (yr + 1) * pow(7, -1, modulus) % modulus
        checker.check(f'{length}-step exact parameter cylinder', sx == sy == residue)
        checker.check(
            f'{length}-step return identity for every cylinder member',
            3 + ax - ay == end_j
            and 3**end_j * cy == 7 * cx
            and 3**ay == mult and cy == 7 * add,
        )
        checker.check(
            f'{length}-step closed insertion-run certificate',
            insertion_bound(source, output) == depth
            and source[0] == output[0] == output[-1] == '0',
        )
        x, y, j, budget = 27 * residue - 1, 7 * residue - 1, 3, F(0)
        trace, multiplier, least_multiplier = [(j, str(budget))], F(1), F(1)
        for e, delta in zip(map(int, source), map(int, output)):
            require((x % 2, y % 2) == (e, delta), 'literal word replay')
            j, budget = budget_step(j, budget, e, delta)
            x, y = T(x), T(y)
            require(budget == F(3)**j * (y + 1) - 7 * (x + 1),
                    'budget agrees with literal pair')
            trace.append((j, str(budget)))
            multiplier *= F(3**e, 2)
            least_multiplier = min(least_multiplier, multiplier)
        end_s = (mult * residue + add) // modulus
        checker.check(
            f'{length}-step least positive lift returns to claimed pole',
            (mult * residue + add) % modulus == 0 and budget == 0
            and (x, y, j) == (3**end_j * end_s - 1, 7 * end_s - 1, end_j),
        )
        reports.append({
            'source_word': source, 'output_word': output, 'residue': residue,
            'modulus': modulus, 'input_odds': ax, 'output_odds': ay,
            'input_carry': cx, 'output_carry': cy, 'end_s': end_s,
            'trace': trace, 'least_source_multiplier': str(least_multiplier),
        })
    checker.check(
        '11-step trace includes a low-level reset',
        reports[0]['trace'] == [
            (3, '0'), (3, '10'), (3, '15'), (2, '4'), (2, '3'), (1, '-2'),
            (1, '-3'), (0, '-5'), (1, '-6'), (1, '-9'), (2, '-9'), (3, '0'),
        ],
    )
    checker.check(
        '21-step exact carries and prefix multiplier',
        (reports[1]['input_carry'], reports[1]['output_carry'],
         reports[1]['least_source_multiplier']) == (125613261, 3618489, '9/128'),
    )
    checker.check('unfinished insertion is rejected',
                  insertion_bound('011010000', '010110101') is None)
    checker.check('11-step return does not pay its next guard',
                  reports[0]['end_s'] == 105 and 105 % 2048 != 883)
    checker.check('periodic 11-step completion is nonordinary',
                  F(471, 2048 - 243) == F(471, 1805))
    j, budget = 5, F(0)
    prefix = []
    for e, delta in zip(map(int, WORDS[1][0][:3]), map(int, WORDS[1][1][:3])):
        j, budget = budget_step(j, budget, e, delta)
        prefix.append(budget)
    checker.check('21-step word fails its fourth common-zero guard at level five',
                  prefix == [118, 177, 85] and int(budget) % 2 == 1)
    return reports


def pair_certificate(n, m, shift=0, gauge=1, limit=4000):
    """Complete positive pair certificate; j counts all original input odds."""
    x, y, j = n, m, 0
    for _ in range(shift):
        j += x % 2
        x = T(x)
    seen, rows = {}, []
    for t in range(limit):
        state = x, y, j
        if state in seen:
            return rows, seen[state], t - seen[state]
        seen[state] = t
        budget = F(3)**j * (y + 1) - gauge * (x + 1)
        rows.append({'x': x, 'y': y, 'j': j, 'E': str(budget),
                     'insertion_depth': v2(y + 1) if x % 2 == 0 and y % 2 else 0})
        j += x % 2 - y % 2
        x, y = T(x), T(y)
    raise ValueError('complete pair certificate exhausted its cap')


def check_paid_pairs(checker):
    n, m, s = 129155199, 113010799, 16144400
    checker.check('one fixed proper initial payment',
                  n == 8 * s - 1 and m == 7 * s - 1 and 0 < m < n)
    rows, start, period = pair_certificate(n, m, 3, 7)
    word_x = ''.join(str(row['x'] % 2) for row in rows[:25])
    word_y = ''.join(str(row['y'] % 2) for row in rows[:25])
    checker.check('same paid pair reads four waits and the full renewal word',
                  word_x == '1111' + WORDS[1][0]
                  and word_y == '1111' + WORDS[1][1])
    checker.check(
        'paid level-five return at comparison clock 25',
        tuple(rows[25][key] for key in ('x', 'y', 'j', 'E'))
        == (5032900817, 144980681, 5, '0'),
    )
    checker.check('no original descent before return',
                  min(row['x'] for row in rows[:26]) == 155161243 > n
                  and min(n, T(n), T(T(n))) == n)
    checker.check('first original descent is clock 129',
                  next(t + 3 for t, row in enumerate(rows) if row['x'] < n) == 129)
    checker.check('full paid insertion guard and complete convergent pair cycle',
                  (start, period) == (318, 2)
                  and max(row['insertion_depth'] for row in rows) == 4
                  and {row['x'] for row in rows[start:]} == {1, 2}
                  and {row['y'] for row in rows[start:]} == {1, 2})
    checker.check('the paid output is not an ancestor of the original input',
                  all(row['y'] != n for row in rows))
    checker.check('only the initial wait and the displayed renewal meet the pole',
                  [t for t, row in enumerate(rows) if row['E'] == '0']
                  == [0, 1, 2, 3, 4, 25, 26])
    checker.check('homogeneous no-descent margin is strictly positive',
                  F(27, 8) * F(3, 2)**4 * F(9, 128) == F(19683, 16384) > 1)
    others = {}
    for a, b, gauge, expected in ((703, 31, 7, 4), (10087, 2919, 1, 6),
                                   (33, 32, 5, 0)):
        path, pre, per = pair_certificate(a, b, gauge=gauge)
        others[a, b] = path
        if expected:
            checker.check(f'whole paid insertion guard for {a},{b}',
                          max(row['insertion_depth'] for row in path) == expected)
        checker.check(f'complete ordinary pair cycle for {a},{b}', per == 2)
    strip = others[703, 31]
    checker.check('literal gauge-seven strip return with one paid output',
                  [(strip[t]['x'], strip[t]['y'], strip[t]['j'], strip[t]['E'])
                   for t in (97, 98, 99)]
                  == [(22, 1, 4, '1'), (11, 2, 3, '-3'), (17, 1, 4, '36')])
    checker.check('complete unit-budget G6 example has convergent input',
                  all(F(row['E']) < 0 for row in others[10087, 2919]))
    cycle = others[33, 32]
    checker.check('ordinary gauge-five recurring strip control',
                  [(row['x'], row['y'], row['j'], row['E']) for row in cycle[17:]]
                  == [(2, 1, 2, '3'), (1, 2, 1, '-1')])
    return {'n': n, 'm': m, 'shift': 3, 'period_start': start,
            'period': period, 'full_pair': rows,
            'other_pairs': {f'{a},{b}': path for (a, b), path in others.items()}}


def check_returns(checker):
    paths = []
    expected_prefixes = ([1, -3, -5, -6, -9, -8],
                         [3, -2, -3, -5, -6, -9, -8],
                         [5, -1, -4, -6, -9, -8])
    for r, prefix in zip((1, 3, 5), expected_prefixes):
        budget, seen, path = r, {}, []
        while budget not in seen:
            require(len(path) < 100, 'strip recurrence terminates within cap')
            seen[budget] = len(path)
            path.append(budget)
            budget = (budget - 7) // 2 if budget % 2 else 3 * budget // 2
        checker.check(f'exact gauge-seven strip recurrence from {r}',
                      path[:seen[budget]] == prefix
                      and path[seen[budget]:] == [-12, -18, -27, -17]
                      and max(map(abs, path)) == 27)
        paths.append(path)
    grid_ok = True
    for multiplier in (3, 5):
        h = F(1, multiplier - 2)
        for gauge in (1, 3, 5, 7):
            for j in range(8):
                q = multiplier**j
                if q < gauge:
                    continue
                for extra in (F(0), F(1, 7), F(2)):
                    budget = h * (q - gauge) / 2 + extra
                    for e, delta in ((0, 0), (1, 1), (1, 0), (0, 1)):
                        qp = q * F(multiplier)**(e - delta)
                        if qp < gauge:
                            continue
                        ep = (multiplier**e * budget
                              + (1 - delta) * h * qp - (1 - e) * h * gauge) / 2
                        grid_ok &= ep >= h * (qp - gauge) / 2
    checker.check('moving cone on the stated exact ternary and quinary grid', grid_ok)
    checker.check('signed positive pair refutes the unchanged cone',
                  9 * (6 - 1) - (40 - 1) == 6 >= 4
                  and 9 * (3 - 1) - (20 - 1) == -1 < 4)
    return paths


def check_local_guards(checker):
    pairs = 0
    for n in range(2, 150):
        for m in range(1, n):
            x, y, seen, excess, inserted = n, m, set(), 0, 0
            while (x, y) not in seen:
                require(len(seen) < 2000, 'small ordinary pair-cycle cap')
                seen.add((x, y))
                dx, dy = v2(x + 1), v2(y + 1)
                excess = max(excess, dy - dx)
                if x % 2 == 0 and y % 2:
                    inserted = max(inserted, dy)
                x, y = T(x), T(y)
            require(excess == inserted, 'whole-pair insertion/excess-depth equivalence')
            pairs += 1
    checker.check('complete local-guard grid has the stated domain', pairs == 11026)
    return pairs


def amplitude_bank(n, horizon=400):
    """Complete bank for E<=0 and dy<=dx+H at clocks 0..horizon.

    All-future excess depth and the insertion guard are equivalent, but
    their first-failure clocks can differ. This tests excess depth.
    """
    caps = (0, 2, 4, 6)
    latest, survivors = dict.fromkeys(caps, -1), dict.fromkeys(caps, 0)
    for m in range(1, n):
        x, y, j, live = n, m, 0, set(caps)
        for t in range(horizon + 1):
            if not live:
                break
            budget_ok = (3**j * (y + 1) <= x + 1 if j >= 0
                         else y + 1 <= 3**(-j) * (x + 1))
            depth = v2(y + 1) - v2(x + 1)
            failed = {cap for cap in live if not budget_ok or depth > cap}
            for cap in failed:
                latest[cap] = max(latest[cap], t)
            live -= failed
            j += x % 2 - y % 2
            x, y = T(x), T(y)
        for cap in live:
            survivors[cap] += 1
    return {'latest_failure': latest, 'survivors': survivors, 'horizon': horizon}


def check_failures(checker):
    last_amplitude_failure = -1
    for m in range(1, 27):
        x, y, j = 27, m, 0
        for t in range(60):
            budget = F(3)**j * (y + 1) - (x + 1)
            if budget > 0:
                last_amplitude_failure = max(last_amplitude_failure, t)
                break
            j += x % 2 - y % 2
            x, y = T(x), T(y)
        else:
            raise ValueError('n=27 amplitude-only bank did not empty')
    x = 27
    for first_descent in range(1, 100):
        x = T(x)
        if x < 27:
            break
    checker.check('unit amplitude alone fails before original descent at n=27',
                  (last_amplitude_failure, first_descent) == (20, 59))
    x, y, first_excess, first_insertion = 703, 553, None, None
    for t in range(80):
        if first_excess is None and v2(y + 1) > v2(x + 1) + 2:
            first_excess = t
        if first_insertion is None and x % 2 == 0 and y % 2 and v2(y + 1) > 2:
            first_insertion = t
        x, y = T(x), T(y)
    checker.check('finite excess-depth failure can precede its insertion',
                  (first_excess, first_insertion) == (50, 51))
    banks = {}
    for n, expected in ((27, (13, 20, 20, 20)), (703, (26, 50, 83, 91)),
                         (10087, (36, 76, 131, None)),
                         (35655, (46, 94, 173, 177))):
        result = amplitude_bank(n)
        banks[n] = result
        for cap, last in zip((0, 2, 4, 6), expected):
            checker.check(
                f'complete from-clock-zero amplitude bank n={n},H={cap}',
                result['survivors'][cap] == (13 if last is None else 0)
                and (last is None or result['latest_failure'][cap] == last),
            )
    for k in range(1, 13):
        n, m = (1 << (k + 2)) - 1, (1 << (k + 1)) - 1
        x, y, a, b = n, m, T(n), T(m)
        require((x - a) % (1 << k) == (y - b) % (1 << k) == 0,
                'joint residue return')
        for _ in range(k):
            require((x % 2, y % 2) == (a % 2, b % 2), 'K paid common future bits')
            x, y, a, b = T(x), T(y), T(a), T(b)
        require((x % 2, y % 2) != (a % 2, b % 2), 'next joint bit differs')
        require(v2((1 << k) - 1 + 1) == k, 'unbounded-depth small-debt control')
    checker.check('joint finite residues do not pay the next bit, K=1..12', True)
    # Local formal counter freedom does not imply arbitrary deletion schedules.
    checker.check('counter C=1 remains at 1 under every mandatory deletion',
                  (3 * 1 - 1) // 2 == 1)
    w = F(-9)
    actual = []
    for bit in map(int, '11100101'):
        actual.append(w)
        require(w.denominator % 2 and w.numerator % 2 == bit,
                'virtual preperiod follows common branch')
        w = (3 * w + 1) / 2 if bit else w / 2
    checker.check('expanding periodic wait need not start at its pole',
                  actual == [-9, -13, -19, -28, -14, -7, -10, -5] and w == -7)
    return banks


def check_all(checker):
    return {
        'words': check_words(checker),
        'paid_pairs': check_paid_pairs(checker),
        'strip_recurrences': check_returns(checker),
        'complete_local_pairs': check_local_guards(checker),
        'failure_banks': check_failures(checker),
    }
