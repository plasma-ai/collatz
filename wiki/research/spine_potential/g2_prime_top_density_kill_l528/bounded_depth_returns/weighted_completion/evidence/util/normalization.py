"""Exact checks of retained residue and prime-tick witnesses.

Search is deliberately absent: the asset holds the integral vectors. The
checker reconstructs their literal orbits, all prefix coefficients, the rows,
the complete affine images and their full gcd. Infinite conclusions are proved
in L4355--L4360; finite checks neither assert divergence of the quinary orbit
nor turn a formal tape into one infinite positive-integer orbit.
"""

import json
import math
import random
from fractions import Fraction
from pathlib import Path

from .common import need, rank_mod


def valuation(value, prime=2):
    need(value != 0, 'valuation has a nonzero argument')
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def orbit(tag, seed, length=600):
    p = 5 if tag == 'quinary' else 3
    q = 128 if tag == 'full_digit' else 2
    sign = -1 if tag == 'signed' else 1
    x = seed
    initial = seed if tag in ('V', 'full_digit') else (p - 2) * seed + sign
    values, bits, exponents, deposits = [initial], [], [], []
    counts, source, constant = [0], [1], [0]
    for t in range(length):
        bit = x % 2
        if tag == 'full_digit':
            exponent, deposit = 5, (-243 * x) % 128
            x = (243 * x + deposit) // 128
        elif tag == 'V':
            exponent, deposit = 1, bit
            x = (3 * x + bit) // 2
        else:
            exponent, deposit = bit, sign * (1 - bit)
            x = (p * x + sign) // 2 if bit else x // 2
        value = x if tag in ('V', 'full_digit') else (p - 2) * x + sign
        values.append(value)
        bits.append(bit)
        exponents.append(exponent)
        deposits.append(deposit)
        counts.append(counts[-1] + exponent)
        source.append(p**exponent * source[-1])
        constant.append(p**exponent * constant[-1] + q**t * deposit)
        need(
            q ** (t + 1) * value == source[-1] * initial + constant[-1],
            'literal prefix',
        )
    return dict(
        tag=tag,
        seed=seed,
        p=p,
        q=q,
        z=values,
        bits=bits,
        e=exponents,
        d=deposits,
        O=counts,
        P=source,
        E=constant,
    )


def quotient(data, fixed=None):
    p, q = data['p'], data['q']
    aa, rr, uu, ww, ee, dd, count = {}, {}, {}, {}, {}, {}, {}
    for t, value in enumerate(data['z']):
        if fixed is not None and data['O'][t] < fixed:
            continue
        weight = Fraction(data['P'][t] + abs(data['E'][t]), q**t)
        a = fixed if fixed is not None else 0
        if fixed is None:
            while p ** (a + 1) <= weight:
                a += 1
        need(0 <= a <= data['O'][t], 'available normalization level')
        modulus = p**a
        residue = data['E'][t] * pow(q, -t, modulus) % modulus
        need(residue == value % modulus, 'tape residue agrees with actual integer')
        need(data['P'][t] % modulus == 0, 'source coefficient division')
        need((data['E'][t] - q**t * residue) % modulus == 0, 'constant division')
        aa[t], rr[t], uu[t] = a, residue, (value - residue) // modulus
        ww[t] = Fraction(
            data['P'][t] + abs(data['E'][t] - q**t * residue), modulus * q**t
        )
        count[t] = data['O'][t] - a if fixed is None else data['O'][t]
        if fixed is None:
            need(ww[t] < p + 1, 'flat full source weight')
            need(0 <= uu[t] < p * data['z'][0], 'bounded actual quotient')
            if data['tag'] == 'collatz':
                need(uu[t] >= 1, 'positive Collatz quotient')
    for t in aa:
        if t + 1 not in aa:
            continue
        exponent = data['e'][t] + aa[t] - aa[t + 1]
        need(exponent >= 0, 'integral modified multiplier')
        numerator = p ** data['e'][t] * rr[t] + data['d'][t] - q * rr[t + 1]
        need(numerator % p ** aa[t + 1] == 0, 'modified deposit division')
        deposit = numerator // p ** aa[t + 1]
        need(q * uu[t + 1] == p**exponent * uu[t] + deposit, 'quotient transport')
        need(deposit % 2 == uu[t] % 2, 'quotient parity')
        if fixed is None and q == 2:
            need(exponent in (0, 1), 'modified shortcut exponent')
            need(-2 <= deposit <= p, 'bounded control deposit')
            if data['tag'] == 'collatz':
                need(-1 <= deposit <= 3, 'ternary adaptive deposit alphabet')
        if fixed is not None and data['tag'] != 'full_digit':
            decoded = (
                (rr[t] + uu[t]) % 2 if data['tag'] == 'V' else (1 - rr[t] - uu[t]) % 2
            )
            need(decoded == data['bits'][t], 'fixed-level branch decoder')
        ee[t], dd[t] = exponent, deposit
    return dict(a=aa, r=rr, u=uu, w=ww, e=ee, d=dd, O=count)


def rows(data, level, starts, order):
    p, q = data['p'], data['q']
    counts = [
        [level['O'][t + s] - level['O'][t] for s in range(order + 2)] for t in starts
    ]
    clock = [max(c[s] for c in counts) for s in range(order + 2)]
    matrix = [
        [
            p ** (clock[s + 1] - counts[i][s + 1]) * level['d'][t + s]
            for i, t in enumerate(starts)
        ]
        + [q - p ** (clock[s + 1] - clock[s])]
        for s in range(order + 1)
    ]
    return matrix, counts, clock


def pair(data, level, starts, vector, shift=0, multipliers=None):
    p, q, end = data['p'], data['q'], max(starts)
    if multipliers is None:
        multipliers = [1] * len(starts)
    a = sum(
        g * lam * (data['P'][t + shift] // p ** level['a'][t + shift]) * q ** (end - t)
        for g, lam, t in zip(vector[:-1], multipliers, starts)
    )
    b = sum(
        g
        * lam
        * (
            (data['E'][t + shift] - q ** (t + shift) * level['r'][t + shift])
            // p ** level['a'][t + shift]
        )
        * q ** (end - t)
        for g, lam, t in zip(vector[:-1], multipliers, starts)
    ) + vector[-1] * q ** (end + shift)
    value = (
        sum(
            g * lam * level['u'][t + shift]
            for g, lam, t in zip(vector[:-1], multipliers, starts)
        )
        + vector[-1]
    )
    need(a * data['z'][0] + b == q ** (end + shift) * value, 'complete source pair')
    return a, b, value


def selected(record):
    data = orbit(record['map'], record['seed'])
    level = quotient(data, record.get('a'))
    starts, vector, m = record['starts'], record['vector'], record['m']
    need(len(vector) == len(starts) + 1, 'witness dimension')
    matrix, counts, clock = rows(data, level, starts, m)
    defects = [sum(g * c for g, c in zip(vector, row)) for row in matrix]
    need(all(d == 0 for d in defects[:m]), 'retained exact kernel vector')
    need(defects[m] % 2 == 1, 'retained odd-next selector')
    a, b, value = pair(data, level, starts, vector)
    precision = m * valuation(data['q'])
    need(valuation(value) == precision, 'selected valuation on the same seed')
    weight = sum(abs(g) * level['w'][t] for g, t in zip(vector[:-1], starts)) + abs(
        vector[-1]
    )
    need(abs(a) + abs(b) <= data['q'] ** max(starts) * weight, 'full weighted height')
    content = math.gcd(a, b)
    nu = precision + max(starts) * valuation(data['q']) - valuation(content)
    need(
        nu >= 0 and 2**nu <= data['z'][0] * ((abs(a) + abs(b)) // content),
        'primitive consumer',
    )
    if 'a' in record:
        t0 = starts[0]
        need(
            rank_mod(
                [
                    [level['u'][t0 + i + j] % 2 for i in range(m + 1)]
                    for j in range(m + 1)
                ],
                2,
            )
            == m + 1,
            'retained leading normal order',
        )
    if record['map'] == 'V' and record['seed'] == 1:
        need(set(level['u'].values()) == {1, 2}, 'leading ternary digit control')
        need(
            max(clock[s] - min(c[s] for c in counts) for s in range(m + 2)) <= 2,
            'bounded control spread',
        )
        need(
            sum(abs(g) for g in vector) >= 2 ** (m - 1),
            'selected exponential coefficient floor',
        )


def first_failure(record):
    data = orbit(record['map'], record['seed'])
    level = quotient(data)
    starts, vector, j = record['starts'], record['vector'], record['first_failed']
    matrix, counts, clock = rows(data, level, starts, j)
    defects = [sum(g * c for g, c in zip(vector, row)) for row in matrix]
    need(all(d == 0 for d in defects[:j]) and defects[j] != 0, 'first failed shift')
    a0, b0, initial = pair(data, level, starts, vector)
    need(initial == 0, 'seed-zero initial evaluation')
    if record['kind'] == 'source_zero':
        need((a0, b0) == (0, 0), 'initial zero polynomial')
    else:
        need(a0 != 0, 'initial nonzero seed-zero direction')
    p, q, end, delta = data['p'], data['q'], max(starts), defects[j]
    multipliers = [p ** (clock[j + 1] - c[j + 1]) for c in counts]
    a, b, value = pair(data, level, starts, vector, j + 1, multipliers)
    need(
        (a, b)
        == (p ** clock[j + 1] * a0, p ** clock[j + 1] * b0 + q ** (end + j) * delta),
        'first-failure polynomial identity',
    )
    need(delta % q == 0 and value == delta // q, 'first-failure integral evaluation')
    content = math.gcd(a, b)
    need(
        content == math.gcd(p ** clock[j + 1] * a0, q ** (end + j) * delta),
        'exact full gcd',
    )
    odd = content // 2 ** valuation(content)
    need(delta % odd == 0, 'odd content divides first deposit')
    nu = (end + j) * valuation(q) + valuation(delta) - valuation(content)
    need(
        2**nu <= data['z'][0] * ((abs(a) + abs(b)) // content), 'first-failure consumer'
    )
    if record['kind'] == 'source_zero':
        need(
            a == 0 and abs(b) == content and nu == 0,
            'source-zero firing loses all precision',
        )
    elif data['tag'] == 'collatz':
        need(
            2**nu > (abs(a) + abs(b)) // content,
            'actual positive surplus beyond the triangle lower bound',
        )


def fixed_state_and_interlevel():
    cases = 0
    for p in (3, 5):
        for a in (1, 2, 3):
            modulus = p**a
            for output in ((0,), (1,), (0, 1), (0, 0, 1, 1, 1)):
                for residue in range(modulus):
                    state, seen = (residue, 0), set()
                    while state not in seen:
                        seen.add(state)
                        r, phase = state
                        bit = (1 - r - output[phase]) % 2
                        rn = (p**bit * r + 1 - bit) * pow(2, -1, modulus) % modulus
                        deposit = (p**bit * r + 1 - bit - 2 * rn) // modulus
                        need(
                            deposit % 2 == output[phase], 'finite-state output decoder'
                        )
                        state = (rn, (phase + 1) % len(output))
                    need(len(seen) <= modulus * len(output), 'finite-state bound')
                    cases += 1
    rng = random.Random(613)
    comparisons = 0
    for tag, seed in (('collatz', 837799), ('V', 5), ('quinary', 7), ('signed', 17)):
        data = orbit(tag, seed)
        for a in (0, 1, 2, 4):
            lower, higher = quotient(data, a), quotient(data, a + 1)
            t0 = next(t for t, o in enumerate(data['O']) if o >= a + 3)
            starts = list(range(t0, t0 + 9))
            matrix, counts, clock = rows(data, lower, starts, 12)
            upper_matrix, _, _ = rows(data, higher, starts, 12)
            digit = {
                t: (higher['r'][t] - lower['r'][t]) // data['p'] ** a
                for t in higher['r']
            }
            need(all(0 <= e < data['p'] for e in digit.values()), 'interlevel digits')
            need(
                all(
                    lower['u'][t] == data['p'] * higher['u'][t] + digit[t]
                    for t in digit
                ),
                'interlevel values',
            )
            g = [rng.randrange(-9, 10) for _ in starts] + [rng.randrange(-9, 10)]
            lo = g[:-1] + [
                data['p'] * g[-1] - sum(c * digit[t] for c, t in zip(g[:-1], starts))
            ]
            lower_pair = pair(data, lower, starts, lo)
            higher_pair = pair(data, higher, starts, g)
            need(
                lower_pair == tuple(data['p'] * v for v in higher_pair),
                'matched complete source pairs',
            )
            correction = [
                sum(
                    c * data['p'] ** (clock[s] - counts[i][s]) * digit[t + s]
                    for i, (c, t) in enumerate(zip(g[:-1], starts))
                )
                + lo[-1]
                - data['p'] * g[-1]
                for s in range(14)
            ]
            need(correction[0] == 0, 'matched endpoint correction')
            for s in range(13):
                dl = sum(c * d for c, d in zip(lo, matrix[s]))
                dh = sum(c * d for c, d in zip(g, upper_matrix[s]))
                need(
                    dl
                    == data['p'] * dh
                    + 2 * correction[s + 1]
                    - data['p'] ** (clock[s + 1] - clock[s]) * correction[s],
                    'interlevel defect identity',
                )
            comparisons += 1
    return cases, comparisons


def mixed(record):
    data = orbit(record['map'], record['seed'])
    level = quotient(data, 0)
    starts = list(range(record['T0'], record['T0'] + record['n'] + 1))
    m, k, g, p = record['m'], record['k'], record['selected_vector'], data['p']
    matrix, _, _ = rows(data, level, starts, m)
    defects = [sum(c * d for c, d in zip(g, row)) for row in matrix]
    need(all(d == 0 for d in defects[:m]) and defects[m] % 2, 'joint forward selection')
    if data['tag'] == 'V':
        backward = [
            [-data['bits'][t - h] for t in starts] + [p - 2] for h in range(1, k + 1)
        ]
    else:
        distances = [
            [0] + [t - j for j in range(t - 1, -1, -1) if data['bits'][j]][:k]
            for t in starts
        ]
        need(all(len(d) == k + 1 for d in distances), 'whole backward bank available')
        clock = [max(d[h] for d in distances) for h in range(k + 1)]
        backward = [
            [
                -(2 ** (clock[h] - d[h])) * (2 ** (d[h] - d[h - 1]) - 2)
                for d in distances
            ]
            + [p - 2 ** (clock[h] - clock[h - 1])]
            for h in range(1, k + 1)
        ]
    need(
        all(sum(c * d for c, d in zip(g, row)) == 0 for row in backward),
        'joint backward kernel',
    )
    a, b, value = pair(data, level, starts, g)
    need(valuation(value) == m and value % p**k == 0, 'joint prime divisibility')
    need(a % p**k == 0 and b % p**k == 0, 'backward gain is complete common content')
    content = math.gcd(a, b)
    nu = max(starts) + m - valuation(content)
    need(
        2**nu <= data['z'][0] * ((abs(a) + abs(b)) // content),
        'joint primitive consumer',
    )


def hidden_levels():
    for a in range(1, 6):
        gap = 2 * 3 ** (a - 1)
        elapsed, depths = 0, []
        for _ in range(6):
            depth = (2 * elapsed + 6) // 3
            need(3 * depth - 2 * elapsed <= 6, 'formal depth-two pd envelope')
            depths.append(depth)
            elapsed += depth + gap
        for count in (5, 6):
            odds = sum(depths[:count])
            need(3**odds > 2 ** (odds + count * gap), 'formal stage expansion')
        need(valuation(2 ** (gap + 1) - 2, 3) == a, 'exact hidden ternary depth')
    # The rank-one control uses a finite Thue--Morse-selected 4/5 run tape.
    bits = [b for i in range(100) for b in ([1] * (4 + i.bit_count() % 2) + [0, 0])]
    odd_positions = [j for j, b in enumerate(bits) if b]
    for k in (4, 8, 16, 24, 32):
        ends = odd_positions[k + 2 : k + 2 + 2 * k + 1]
        distance = [
            [0] + [t - j for j in reversed(odd_positions) if j < t][: k + 1]
            for t in ends
        ]
        clock = [max(d[h] for d in distance) for h in range(k + 2)]
        matrix = [
            [-(2 ** (clock[h] - d[h])) * (2 ** (d[h] - d[h - 1]) - 2) for d in distance]
            + [3 - 2 ** (clock[h] - clock[h - 1])]
            for h in range(1, k + 2)
        ]
        need(rank_mod(matrix, 3) == 1, 'raw backward rank collapse')
    need(
        3 * Fraction(2, 3) == 2 and 1 % 3 != 0,
        'endpoint-only integrality counterexample',
    )
    return 10


def run():
    path = Path(__file__).resolve().parents[1] / 'assets' / 'residue_vectors.json'
    witnesses = json.loads(path.read_text())
    for record in witnesses['adaptive'] + witnesses['fixed']:
        selected(record)
    for record in witnesses['firing']:
        first_failure(record)
    for record in witnesses['mixed']:
        mixed(record)
    automata, comparisons = fixed_state_and_interlevel()
    hidden = hidden_levels()
    # A realized zero need not remain an infinite zero-defect recurrence.
    data = orbit('collatz', 27)
    level = quotient(data, 0)
    vector = [0, -11, 7, 0, 21]
    matrix, _, _ = rows(data, level, [0, 1, 2, 3], 2)
    need(pair(data, level, [0, 1, 2, 3], vector)[2] == 0, 'finite realized zero')
    need(
        [sum(c * d for c, d in zip(vector, row)) for row in matrix] == [0, -54, -21],
        'later nonzero defects',
    )
    for first in (0, 1):
        for second in (0, 1):
            source = [1, 243, 243**2]
            constant = [0, -9 + first, 243 * (-9 + first) + 128 * (-9 + second)]
            filt = [243, -371, 128]
            a = sum(
                g * s * 128 ** (2 - t) for t, (g, s) in enumerate(zip(filt, source))
            )
            b = sum(
                g * c * 128 ** (2 - t) for t, (g, c) in enumerate(zip(filt, constant))
            )
            need(
                (a, b) == (0, 128**2 * (second - first)),
                'complete source-annihilating filter',
            )
    return {
        **{key: len(value) for key, value in witnesses.items()},
        'automata': automata,
        'interlevel': comparisons,
        'hidden': hidden,
    }
