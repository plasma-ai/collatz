"""Exact finite count/carry controls; no infinite ordinary realization is asserted."""

from .obligations import require
from fractions import Fraction as Q


def step(z, multiplier=3, additive=1):
    bit = int(z.numerator % 2 == 0)
    return ((multiplier * z if bit else z + additive) / 2, bit)


def pair_step(state, bit):
    k, b = state
    out = bit if b.numerator % 2 == 0 else 1 - bit
    kp = k + bit - out
    bp = (3**bit * b + Q(3) ** kp * (1 - out) - (1 - bit)) / 2
    return ((kp, bp), out)


def recurrence_lifts():
    word = '001111'
    output = '111010'
    rows = []
    for repeats in (1, 2, 5, 10, 20, 50):
        modulus = 2 ** (6 * repeats)
        z0 = -243 * pow(17, -1, modulus) % modulus
        require(z0 > 0, 'z0 > 0')
        z, u = (Q(z0), Q(z0 + 11))
        state = (0, Q(11))
        lz, lu = (z, u)
        pz = pu = Q(1)
        min_b = Q(11)
        states = []
        for i in range(6 * repeats):
            zn, bit = step(z)
            un, out = step(u)
            require(bit == int(word[i % 6]), 'bit == int(word[i % 6])')
            require(out == int(output[i % 6]), 'out == int(output[i % 6])')
            sn, predicted = pair_step(state, bit)
            require(predicted == out, 'predicted == out')
            require(
                Q(3) ** sn[0] * un - zn == sn[1], 'Q(3) ** sn[0] * un - zn == sn[1]'
            )
            require(sn[1] != 0, 'sn[1] != 0')
            if bit == 0:
                lz += 1 / pz
            if out == 0:
                lu += 1 / pu
            pz *= Q(3**bit, 2)
            pu *= Q(3**out, 2)
            require(zn == pz * lz and un == pu * lu, 'zn == pz * lz and un == pu * lu')
            min_b = min(min_b, sn[1])
            if i < 6:
                states.append([sn[0], str(sn[1])])
            z, u, state = (zn, un, sn)
            if (i + 1) % 6 == 0:
                require(state == (0, Q(11)), 'state == (0, Q(11))')
        require(z > z0 and lz >= z0, 'z > z0 and lz >= z0')
        rows.append(
            dict(
                repeats=repeats,
                source=str(z0),
                output=str(z0 + 11),
                endpoint=str(z),
                minimum_carry=str(min_b),
                states=states,
            )
        )
    return rows


def finite_orbit(start, multiplier=3, additive=1):
    z = Q(start)
    seen = set()
    rows = []
    p = Q(1)
    l = z
    ones = 0
    while z not in seen:
        require(len(rows) < 100000, 'len(rows) < 100000')
        seen.add(z)
        zn, bit = step(z, multiplier, additive)
        rows.append((z, p, l, ones, bit))
        if not bit:
            l += additive / p
        p *= Q(multiplier**bit, 2)
        require(zn == p * l, 'zn == p * l')
        ones += bit
        z = zn
    return (rows, z, p, ones)


def product_clocks():
    lam = Q(243, 128)
    result = []
    for r, source in (
        (47120, 463964),
        (58100, 572072),
        (4333054444307495012356700, 42663920682412258583204444),
    ):
        anchors = [Q(source)]
        input_symbols = []
        for _ in range(40):
            z = anchors[-1]
            word = ''
            for _ in range(7):
                z, bit = step(z)
                word += str(bit)
            if word not in ('1101110', '1110110'):
                break
            input_symbols.append(int(word == '1110110'))
            anchors.append(z)
        remainders = [2 * a - b for a, b in zip(anchors, anchors[1:])]
        require(remainders[0] == r, 'remainders[0] == r')
        rows, repeated, terminal_product, terminal_ones = finite_orbit(r)
        mu_max = max((row[1] for row in rows))
        threshold = Q(1)
        selected = []
        last = 0
        for i in range(1, 200):
            threshold *= lam
            hit = next(
                (s for s in range(last + 1, len(rows)) if rows[s][1] >= threshold), None
            )
            if hit is None:
                first_missing = i
                break
            z, mu, l, ones, bit = rows[hit]
            a = mu / threshold
            require(1 <= a < Q(3, 2), '1 <= a < Q(3, 2)')
            require(
                Q(3) ** (ones - 5 * i) * Q(2) ** (7 * i - hit) == a,
                'Q(3) ** (ones - 5 * i) * Q(2) ** (7 * i - hit) == a',
            )
            selected.append(
                dict(
                    block=i,
                    time=hit,
                    length=hit - last,
                    count_exponent=ones - 5 * i,
                    clock_exponent=7 * i - hit,
                    coefficient=str(a),
                )
            )
            if i < len(remainders):
                intercept = z - a * remainders[i]
                selected[-1]['intercept'] = str(intercept)
                previous_i = i - 1
                old_a = rows[last][1] / lam**previous_i
                old_b = rows[last][0] - old_a * remainders[previous_i]
                length = hit - last
                block_ones = ones - rows[last][3]
                deposit = z * 2**length - 3**block_ones * rows[last][0]
                innovation = 128 * remainders[i] - 243 * remainders[previous_i]
                require(
                    innovation
                    == 172 - 36 * (2 * input_symbols[previous_i] - input_symbols[i]),
                    'innovation == 172 - 36 * (2 * input_symbols[previous_i] - input_symbols[i])',
                )
                require(
                    a == old_a * Q(3) ** (block_ones - 5) * Q(2) ** (7 - length),
                    'a == old_a * Q(3) ** (block_ones - 5) * Q(2) ** (7 - length)',
                )
                require(
                    intercept
                    == (3**block_ones * old_b + deposit) / 2**length
                    - a * innovation / 128,
                    'intercept == (3 ** block_ones * old_b + deposit) / 2 ** length - a * innovation / 128',
                )
            last = hit
        else:
            raise AssertionError('increase test horizon')
        require(repeated in (2, 3), 'repeated in (2, 3)')
        result.append(
            dict(
                source=str(r),
                binary_source=str(source),
                guarded_blocks=len(input_symbols),
                binary_word=''.join(map(str, input_symbols)),
                transient_distinct=len(rows),
                maximum_product=str(mu_max),
                first_missing=first_missing,
                selections=selected,
            )
        )
    return result


def branching_seed_loops():
    rows = []
    seed = (1, Q(0))
    core = '010000000111'
    for leading_ones in (13, 14):
        word = '1' * leading_ones + core
        state = seed
        output = ''
        z, u = (Q(6), Q(2))
        source_product = Q(1)
        min_product = Q(1)
        largest_b = Q(0)
        for bit in map(int, word):
            state, e = pair_step(state, bit)
            output += str(e)
            z = (3**bit * z + (1 - bit)) / 2
            u = (3**e * u + (1 - e)) / 2
            require(
                Q(3) ** state[0] * u - z == state[1],
                'Q(3) ** state[0] * u - z == state[1]',
            )
            require(state != (0, Q(0)), 'state != (0, Q(0))')
            require(
                abs(state[0]) <= 3 and abs(state[1]) <= 30,
                'abs(state[0]) <= 3 and abs(state[1]) <= 30',
            )
            source_product *= Q(3**bit, 2)
            min_product = min(min_product, source_product)
            largest_b = max(largest_b, abs(state[1]))
        require(state == seed, 'state == seed')
        require(
            source_product > 1 and min_product >= 1,
            'source_product > 1 and min_product >= 1',
        )
        require(
            sum(map(int, output)) == sum(map(int, word)),
            'sum(map(int, output)) == sum(map(int, word))',
        )
        rows.append(
            dict(
                source_word=word,
                output_word=output,
                multiplier=str(source_product),
                smallest_prefix_product=str(min_product),
                largest_carry=str(largest_b),
                forced_positive_endpoint=str(z),
                actual_parity_for_real_seed_asserted=False,
            )
        )
    input_word = '1' + ''.join(('1' * n + core for n in (13, 14, 13, 14)))
    power, deposit = (1, 0)
    for t, bit in enumerate(map(int, input_word)):
        power *= 3**bit
        deposit = 3**bit * deposit + (1 - bit) * 2**t
    modulus = 2 ** len(input_word)
    original = -deposit * pow(power, -1, modulus) % modulus
    require(original >= 4 and original % 2 == 0, 'original >= 4 and original % 2 == 0')
    z, first_bit = step(Q(original))
    require(first_bit == 1, 'first_bit == 1')
    u = Q(original, 2)
    state = seed
    for bit in map(int, input_word[1:]):
        zp, actual = step(z)
        up, output = step(u)
        state, predicted = pair_step(state, bit)
        require(
            actual == bit and predicted == output,
            'actual == bit and predicted == output',
        )
        require(zp >= original, 'zp >= original')
        require(
            Q(3) ** state[0] * up - zp == state[1],
            'Q(3) ** state[0] * up - zp == state[1]',
        )
        require(
            abs(state[0]) <= 3 and abs(state[1]) <= 7,
            'abs(state[0]) <= 3 and abs(state[1]) <= 7',
        )
        require(state != (0, Q(0)), 'state != (0, Q(0))')
        z, u = (zp, up)
    require(state == seed, 'state == seed')
    return dict(
        loops=rows,
        ordinary_finite_lift=dict(
            source=str(original),
            half_source=str(original // 2),
            source_word=input_word,
            native_steps=len(input_word),
            final_source=str(z),
            final_output=str(u),
            source_floor_holds=True,
            infinite_ordinary_extension_asserted=False,
        ),
    )


def control_cycles():
    minus, mr, _, _ = finite_orbit(4, 3, -1)
    five, fr, _, _ = finite_orbit(40, 5, 1)
    five_small, sr, _, _ = finite_orbit(19, 5, 1)
    require(
        [v[0] for v in minus] == [4, 6, 9] and mr == 4,
        '[v[0] for v in minus] == [4, 6, 9] and mr == 4',
    )
    require(
        [v[0] for v in five] == [40, 100, 250, 625, 313, 157, 79] and fr == 40,
        '[v[0] for v in five] == [40, 100, 250, 625, 313, 157, 79] and fr == 40',
    )
    require(
        [v[0] for v in five_small] == [19, 10, 25, 13, 7, 4] and sr == 10,
        '[v[0] for v in five_small] == [19, 10, 25, 13, 7, 4] and sr == 10',
    )
    require(Q(3**2, 2**3) > 1, 'Q(3 ** 2, 2 ** 3) > 1')
    require(
        Q(5**3, 2**7) < 1 and Q(5**2, 2**5) < 1,
        'Q(5 ** 3, 2 ** 7) < 1 and Q(5 ** 2, 2 ** 5) < 1',
    )
    z, u = (Q(-4), Q(-2))
    source_ones = output_ones = 0
    for t in range(1, 91):
        z, bit = step(z)
        source_ones += bit
        if t >= 2:
            u, out = step(u)
            output_ones += out
        if t % 3 == 0 and t >= 6:
            k = source_ones - output_ones
            require(
                k == 3 - t // 3 and Q(3) ** k * u - z == 4,
                'k == 3 - t // 3 and Q(3) ** k * u - z == 4',
            )
    return dict(
        minus_cycle=[str(v[0]) for v in minus],
        minus_product_per_cycle='9/8',
        five_source_cycle=[str(v[0]) for v in five],
        five_small_cycle=[str(v[0]) for v in five_small[1:]],
        five_count_drift_per_35_steps=1,
        negative_110_count_checks=29,
    )


def ordinary_packing():
    checks = 0
    best = (Q(0), None)
    for r in range(2, 302):
        rows, _, _, _ = finite_orbit(r)
        odd = []
        floor_odd = 3
        for t, (z, p, l, ones, bit) in enumerate(rows):
            q = len(odd)
            correction = l / r
            bound = Q(floor_odd + 2 * q - 1, floor_odd - 1)
            require(correction**2 <= bound, 'correction ** 2 <= bound')
            if correction**2 / bound > best[0]:
                best = (correction**2 / bound, (r, t))
            if not bit:
                odd.append(z)
            checks += 1
    return dict(checks=checks, largest_bound_ratio=str(best[0]), at=best[1])


def compact_coefficients():
    rows = []
    for q in (10, 100, 1000):
        p = 0
        while 3**p < 2**q:
            p += 1
        a = Q(3**p, 2**q)
        require(1 <= a < 3, '1 <= a < 3')
        rows.append(dict(ternary_exponent=p, dyadic_exponent=-q, coefficient=float(a)))
    return rows


def balanced_formal_prefix():
    product = Q(1)
    z = Q(100)
    lower, upper = (Q(3, 4), Q(9, 8))
    zero_sum = Q(0)
    zero_count = 0
    letters = 0
    longest = run = 0
    for _ in range(1000):
        word = (1, 0) if product >= 1 else (1, 1, 0)
        for bit in word:
            if not bit:
                zero_sum += 1 / product
                zero_count += 1
            z = (3**bit * z + (1 - bit)) / 2
            product *= Q(3**bit, 2)
            letters += 1
            run = run + 1 if bit else 0
            longest = max(longest, run)
        require(lower <= product < upper, 'lower <= product < upper')
        require(z == product * (100 + zero_sum), 'z == product * (100 + zero_sum)')
    require(longest == 2, 'longest == 2')
    return dict(
        letters=letters,
        zeros=zero_count,
        longest_one_run=longest,
        product=float(product),
        real_seed=100,
        final_real_value=float(z),
        normalized_constant=float(100 + zero_sum),
        ordinary_realization_asserted=False,
    )
