"""Retained expanding-return certificates; no discovery search is rerun.

Every literal orbit check keeps the same initial positive integer pair.
Binary cylinder lifts and negative rational controls are labelled separately.
"""

from fractions import Fraction as F
from itertools import product

from .arithmetic import T, v2
from .checks import require
from .renewal import budget_step, insertion_bound, pair_certificate, word_formula


U = '0101101101100101111'
V = '0111110110111010100'
A, C, D = 531441, 194439, 524288
P, c = 7153, 64813
W = '1110010101000010010'
SEED = int(
    '733196304020426254468345594240645858250229212726893422792934768992'
    '564723862542123773269444425240555372038'
)
END = int(
    '243090496630802115984880878545997632071420072022082708573027197646'
    '24930417526892672375319567106612087326918'
)


def valuation(n, prime):
    require(n != 0, 'valuation argument is nonzero')
    n, count = abs(n), 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def cylinder(code):
    """Least initial parameter residue, with every extension digit retained."""
    initial, current, h, a = 0, 0, 0, 0
    rows = []
    for r in map(int, code):
        ar, cr, dr = A * 3**r, C * 2**r, D * 2**r
        residue = -cr * pow(ar, -1, dr) % dr
        digit = (residue - current) * pow(3**a, -1, dr) % dr
        initial += 2**h * digit
        current += 3**a * digit
        require((ar * current + cr) % dr == 0, 'extended return divisibility')
        current = (ar * current + cr) // dr
        h, a = h + 19 + r, a + 12 + r
        rows.append({'precision': h, 'initial': initial, 'digit': digit})
    return initial, current, rows


def literal(s, code, floor_n=None):
    x, y = 27 * s - 1, 7 * s - 1
    poles = [s]
    for r in map(int, code):
        for e, delta in zip(map(int, '1' * r + U), map(int, '1' * r + V)):
            require((x % 2, y % 2) == (e, delta), 'literal paired return word')
            require(floor_n is None or x >= floor_n, 'original source floor')
            x, y = T(x), T(y)
        require((x + 1) % 27 == 0, 'integer pole parameter')
        s = (x + 1) // 27
        require(y == 7 * s - 1, 'same output at returned pole')
        poles.append(s)
    require(floor_n is None or x >= floor_n, 'terminal original floor')
    return poles


def check_words(checker):
    rows = []
    for r, residue in ((0, 384265), (1, 605702)):
        source, output = '1' * r + U, '1' * r + V
        xr, ax, cx = word_formula(source)
        yr, ay, cy = word_formula(output)
        modulus = 1 << len(source)
        checker.check(
            f'expanding return {r}: independent input and output cylinders',
            (xr + 1) * pow(27, -1, modulus) % modulus == residue
            and (yr + 1) * pow(7, -1, modulus) % modulus == residue,
        )
        checker.check(
            f'expanding return {r}: all-cylinder affine identity and insertion bound',
            ax == ay == 12 + r and cx == 27 * C * 2**r
            and cy == 7 * C * 2**r
            and insertion_bound(source, output) == 4,
        )
        x, y, j, budget, mult = 27 * residue - 1, 7 * residue - 1, 3, F(0), F(1)
        trace, least = [(j, str(budget))], F(1)
        for e, delta in zip(map(int, source), map(int, output)):
            require((x % 2, y % 2) == (e, delta), 'least positive literal lift')
            j, budget = budget_step(j, budget, e, delta)
            x, y = T(x), T(y)
            require(budget == F(3)**j * (y + 1) - 7 * (x + 1), 'literal budget')
            mult *= F(3**e, 2)
            least = min(least, mult)
            trace.append((j, str(budget)))
        checker.check(f'expanding return {r}: terminal pole and levels',
                      j == 3 and budget == 0 and min(t[0] for t in trace) == 0
                      and max(t[0] for t in trace) == 3)
        rows.append({'wait': r, 'residue': residue, 'trace': trace,
                     'least_multiplier': str(least)})
    checker.check('unassisted prefix multiplier and paid one-wait margin',
                  rows[0]['least_multiplier'] == '6561/32768'
                  and F(27, 8) * F(3, 2) * F(6561, 32768) == F(A, D) > 1)
    for a, b in product((0, 1), repeat=2):
        source, output = '1' * a + U + '1' * b + U, '1' * a + V + '1' * b + V
        require(insertion_bound(source, output) == 4, 'all binary block junctions')
        require(max(map(len, source.split('0'))) <= 5
                and max(map(len, output.split('0'))) <= 5, 'full odd runs')
    checker.check('all four block junctions retain insertion four and odd runs five', True)
    return rows


def check_paid(checker):
    initial, end, lifts = cylinder(W)
    checker.check('one fixed nineteen-block seed and post-seed zero extension',
                  initial == SEED and end == END
                  and lifts[-2]['initial'] == SEED
                  and lifts[-2]['precision'] == 350
                  and lifts[-1]['precision'] == 369 and lifts[-1]['digit'] == 0
                  and SEED.bit_length() == 349 and (8 * SEED - 1).bit_length() == 352)
    poles = literal(SEED, W, 8 * SEED - 1)
    checker.check('same paid output reaches all nineteen claimed returns', poles[-1] == END)
    z = P * END + C
    checker.check('actual endpoint fails both guards',
                  (z % D, z % (2 * D)) == (105453, 629741))
    rows, start, period = pair_certificate(8 * SEED - 1, 7 * SEED - 1, 3, 7)
    descent = next(t for t, row in enumerate(rows) if row['x'] < 8 * SEED - 1)
    next_pole = next(t for t in range(371, len(rows)) if rows[t]['E'] == '0')
    checker.check('complete future keeps the finite witness honest',
                  (descent, next_pole, start, period) == (405, 544, 2238, 2)
                  and max(row['insertion_depth'] for row in rows) == 12
                  and {row['x'] for row in rows[start:]} == {1, 2}
                  and {row['y'] for row in rows[start:]} == {1, 2})
    comparisons = 0
    for length in range(1, len(W)):
        for i in range(len(W) - length + 1):
            for j in range(i + 1, len(W) - length + 1):
                if W[i:i + length] != W[j:j + length]:
                    continue
                h = 19 * length + W[i:i + length].count('1')
                diff = poles[j] - poles[i]
                require(diff > 0 and diff % 2**h == 0, 'equal-window integer separation')
                require(P * diff < (P * SEED + C) * F(3**13, 2**20)**j,
                        'equal-window growth bound')
                comparisons += 1
    checker.check('all equal-window pairs of the retained code are checked', comparisons == 146)
    return {'initial_parameter': SEED, 'code': W, 'returned_parameters': poles,
            'cylinder_lifts': lifts, 'first_original_descent': descent + 3,
            'pair_cycle_start': start, 'pair_cycle_period': period,
            'max_insertion_depth': 12}


def check_periodic(checker):
    aa, cc, dd = 1, 0, 1
    for r in map(int, W):
        ar, cr, dr = A * 3**r, C * 2**r, D * 2**r
        aa, cc, dd = ar * aa, ar * cc + cr * dd, dr * dd
    fixed = F(cc, dd - aa)
    checker.check('negative rational period has exact length and odd count',
                  aa == 3**236 and dd == 2**369 and aa > dd and fixed < 0
                  and fixed.denominator % 2 == 1)
    residue = fixed.numerator * pow(fixed.denominator, -1, dd) % dd
    tail = (fixed - SEED) / 2**350
    checker.check('zero extension lies in the purely periodic binary tail',
                  residue == SEED < 2**350 and -1 < tail < 0
                  and tail.denominator == fixed.denominator
                  and tail.numerator % 2**19 == 0)
    x, y = 27 * fixed - 1, 7 * fixed - 1
    start = x, y
    for _ in range(2):
        for r in map(int, W):
            for e, delta in zip(map(int, '1' * r + U), map(int, '1' * r + V)):
                require(x.denominator % 2 and y.denominator % 2, 'odd rational denominators')
                require((x.numerator % 2, y.numerator % 2) == (e, delta), 'rational literal word')
                x = (3 * x + 1) / 2 if e else x / 2
                y = (3 * y + 1) / 2 if delta else y / 2
        require((x, y) == start, 'complete rational period')
    checker.check('two exact negative rational periods replay', True)
    return {'code': W, 'fixed_parameter': str(fixed), 'centered_tail': str(tail),
            'clock_period': 369, 'odd_count': 236}


def crt_pair(a, m, b, n):
    return a + m * ((b - a) * pow(m, -1, n) % n), m * n


def check_valuations(checker):
    reports = []
    for v, ell in ((13, 0), (13, 1), (13, 4), (13, 16), (25, 0), (61, 0), (205, 0)):
        a, b = (v - 13) // 12, 20 + 19 * ell
        odd = c * pow(3**(13 + 12 * ell), -1, 2**20) % 2**20
        z, modulus = crt_pair(c + 2**b * odd, 2**(b + 20),
                              (1 if a % 2 == 0 else 2) * 3**v, 3**(v + 1))
        z, modulus = crt_pair(z, modulus, C % P, P)
        if z <= C:
            z += modulus
        require(valuation(z, 3) == v and v2(z - c) == b, 'independent exact valuations')
        prepaid_z = 2**(20 + 19 * a) * (z // 3**v) + c
        require((prepaid_z - C) % P == 0, 'same modulus class at paid entry')
        prepaid_s = (prepaid_z - C) // P
        require(prepaid_s > 0 and prepaid_s % 3 == 2, 'positive entry without immediate odd predecessor')
        code = '1' + '0' * a + '1' + '0' * ell + '1'
        poles = literal(prepaid_s, code, 8 * prepaid_s - 1)
        zp = 3**13 * (z - c) // 2**20
        require(valuation(zp, 3) == 13 and v2(zp) == 19 * ell, 'exact reset and replenishment')
        require(P * poles[a + 1] + C == z and zp > z, 'paid occurrence of tested counter')
        reports.append({'v3': v, 'intervening_C0': ell, 'prepaid_s': prepaid_s,
                        'code': code, 'z': z, 'z_after_C1': zp})
    row = reports[0]
    checker.check('fixed same-valuation growth witness',
                  row['prepaid_s'] == 2373161742373568006
                  and row['z'] == 25810235167920566107437
                  and row['z_after_C1'] == 39243556560158367743277
                  and v2(row['z']) == v2(row['z_after_C1']) == 0
                  and valuation(row['z'], 3) == valuation(row['z_after_C1'], 3) == 13)
    s = row['prepaid_s']
    path, pre, per = pair_certificate(8 * s - 1, 7 * s - 1, 3, 7)
    checker.check('valuation witness complete future and first descent',
                  (pre, per) == (447, 2)
                  and next(t for t, r in enumerate(path) if r['x'] < 8 * s - 1) == 72
                  and max(r['insertion_depth'] for r in path) == 6
                  and {r['x'] for r in path[pre:]} == {1, 2}
                  and {r['y'] for r in path[pre:]} == {1, 2})
    return reports


def check_completions(checker):
    reports = {'waits': [], 'memory_lifts': [], 'codes': []}
    for r in (0, 1, 2, 3, 8, 16, 32):
        odd = 384265 * pow(3**r, -1, D) % D
        s = 2**r * odd
        require(v2(s) == r, 'exact forced waiting length')
        # literal accepts a single digit as a waiting length, so long waits
        # are replayed explicitly instead of encoded as multiple digits.
        x, y, least = 27 * s - 1, 7 * s - 1, 27 * s - 1
        for e, delta in zip(map(int, '1' * r + U), map(int, '1' * r + V)):
            require((x % 2, y % 2) == (e, delta), 'arbitrary-wait literal word')
            least = min(least, x)
            x, y = T(x), T(y)
        end = (3**(12 + r) * s + 2**r * C) // 2**(19 + r)
        require((x, y) == (27 * end - 1, 7 * end - 1), 'arbitrary-wait return')
        rr = v2(end)
        require(3**rr * (end // 2**rr) % D != 384265, 'next waiting guard fails')
        require((least >= 8 * s - 1) == (r > 0), 'one-block source floor')
        reports['waits'].append({'wait': r, 'parameter': s, 'end': end})
    rr = v2(END)
    checker.check('all-wait repair fails on the original nineteen-return endpoint',
                  rr == 1 and 3**rr * (END // 2**rr) % D == 412969)
    for target in (384265, 1):
        delta = 3**(236 + 25)
        k = (target - END) * pow(delta, -1, 2**20) % 2**20
        initial = SEED + 2**369 * 3**25 * k
        end = literal(initial, W)[-1]
        require(end == END + delta * k and end % 2**20 == target, 'finite-memory CRT lift')
        if target == 384265:
            literal(end, '0')
        else:
            require(end % D != 384265 and end % (2 * D) != 605702, 'inadmissible current parameter')
        reports['memory_lifts'].append({'target': target, 'initial': initial})
    fib = '0'
    while len(fib) < 128:
        fib = ''.join('01' if bit == '0' else '0' for bit in fib)
    codes = ('0' * 128, '01' * 64,
             ''.join(str(k.bit_count() % 2) for k in range(128)), fib[:128],
             ''.join(f'{k:b}' for k in range(1, 129))[:128])
    for code, bits in zip(codes, (2430, 2496, 2496, 2479, 2508)):
        seed, end, lifts = cylinder(code)
        require(literal(seed, code)[-1] == end and seed.bit_length() == bits,
                '128-block least positive finite lift')
        require(all(row['digit'] > 0 for row in lifts), 'no zero extension in named control prefix')
        reports['codes'].append({'code': code, 'least_parameter': seed, 'bits': bits})
    checker.check('seven waits, two distinct memory lifts and five 128-block codes replay', True)
    return reports


def check_bernoulli_controls(checker):
    def formal(j, budget, e, gauge=7):
        require(budget.denominator % 2 == 1, 'formal odd denominator')
        delta = (e + budget.numerator) % 2
        return budget_step(j, budget, e, delta, gauge), delta

    checker.check('initial nonidentity does not exclude later merger for unit gauge',
                  formal(1, F(1), 0, 1)[0] == (0, F(0))
                  and (T(4), T(1)) == (2, 2))
    checker.check('positive level alone does not clear a ternary denominator',
                  formal(6, F(1, 3), 0)[0] == (5, F(-10, 3)))
    rho, largest, count = F(7, 10), F(0), 0
    for j in range(-6, 7):
        diff = F(7) - F(3)**j
        require(valuation(diff.numerator, 2) == (1 if j % 2 == 0 else 2), 'gauge-seven binary order')
        for numerator in range(-100, 101):
            budget = F(numerator, 3**max(-j, 0))
            agreement = F(0)
            for bits in product((0, 1), repeat=3):
                jj, ee, same, probability = j, budget, True, F(1)
                for bit in bits:
                    (jj, ee), delta = formal(jj, ee, bit)
                    same &= bit == delta
                    probability *= rho if bit else 1 - rho
                if same:
                    agreement += probability
            require(agreement <= rho, 'exact three-clock agreement bound')
            largest = max(largest, agreement)
            count += 1
    checker.check('exact local three-clock grid and sharp value at rho=7/10',
                  count == 2613 and largest == rho)
    for multiplier, sign, cycle in ((3, 1, (1, 2)), (3, -1, (5, 7, 10)),
                                    (5, 1, (1, 3, 8, 4, 2))):
        for i, x in enumerate(cycle):
            nxt = (multiplier * x + sign) // 2 if x % 2 else x // 2
            require(nxt == cycle[(i + 1) % len(cycle)], 'native cycle control')
    checker.check('positive, signed and quinary native cycles remain', True)
    return {'states': count, 'rho': str(rho), 'largest_agreement_probability': str(largest)}


def check_all(checker):
    return {'words': check_words(checker), 'paid': check_paid(checker),
            'negative_rational': check_periodic(checker),
            'valuation_controls': check_valuations(checker),
            'completion_controls': check_completions(checker),
            'bernoulli_controls': check_bernoulli_controls(checker)}
