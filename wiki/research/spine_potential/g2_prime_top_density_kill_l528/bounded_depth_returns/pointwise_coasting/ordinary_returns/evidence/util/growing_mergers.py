"""Exact fixed-source GE-entry return and the aligned constant-block barrier.

Finite exact checks; the all-depth anchor reduction is proved in L9346. No finite output certifies universal GE exclusion.
All orbit replays retain their original source and prefix unchanged.
"""

from fractions import Fraction as F
from .shadow_checks import T, branch, advance_state, postbit_word
from .arithmetic import require

M0, M1 = ('1101110', '1110110')
BRIDGE = M1 + '000'
WORD = BRIDGE + M0 + M1


def price(n):
    d = (n + 1 & -(n + 1)).bit_length() - 1
    return (n + 1 >> d, d)


def orbit(n):
    values = [n]
    while values[-1] != 1:
        values.append(T(values[-1]))
        require(len(values) < 100000, 'len(values) < 100000')
    return values


def parity(x, length, p=3, c=1):
    word = ''
    for _ in range(length):
        word += str(x & 1)
        x = T(x, p, c)
    return (word, x)


def affine(word, a, b):
    multiplier, deposit, modulus, _ = branch(word)
    return (F(multiplier * a, modulus), F(multiplier * b + deposit, modulus))


def local_gate():
    result = []
    for first in (M0, M1):
        for second in (M0, M1):
            word = first + second
            x = branch(word)[3]
            require(x > 0, 'x > 0')
            y = 3 * x + 2
            xx, yy = (x, y)
            meet = None
            for t in range(15):
                if xx == yy and meet is None:
                    meet = t
                if t != 14:
                    xx, yy = (T(xx), T(yy))
            require(
                meet == (4 if first == M0 else 5), 'meet == (4 if first == M0 else 5)'
            )
            require(
                xx == yy and xx > x and (yy > y), 'xx == yy and xx > x and (yy > y)'
            )
            result.append(
                dict(
                    input=word,
                    example_x=x,
                    meeting_offset=meet,
                    clocks_advanced=14,
                    both_values_increased=True,
                )
            )
    require(
        affine('1101', 1, 0) == affine('1100', 3, 2),
        "affine('1101', 1, 0) == affine('1100', 3, 2)",
    )
    require(
        affine('11101', 1, 0) == affine('11100', 3, 2),
        "affine('11101', 1, 0) == affine('11100', 3, 2)",
    )
    require(243**2 - 3 * 128**2 == 9897 > 0, '243 ** 2 - 3 * 128 ** 2 == 9897 > 0')
    require(
        (243 + 128) * 251 - 2 * 128**2 == 60353 > 0,
        '(243 + 128) * 251 - 2 * 128 ** 2 == 60353 > 0',
    )
    return result


def original_carries(n, end):
    """Literal shared original digits, including the permanently zero tail."""
    x, y = (T(n), n >> 1)
    a, b, power_o, power_q = (2, 0, 3, 1)
    for t in range(1, end):
        require(x == a + power_o * (n >> t), 'x == a + power_o * (n >> t)')
        require(y == b + power_q * (n >> t), 'y == b + power_q * (n >> t)')
        digit = n >> t & 1
        e, f = (a + digit & 1, b + digit & 1)
        require((e, f) == (x & 1, y & 1), '(e, f) == (x & 1, y & 1)')
        a = (3**e * (a + digit * power_o) + e) // 2
        b = (3**f * (b + digit * power_q) + f) // 2
        power_o *= 3**e
        power_q *= 3**f
        x, y = (T(x), T(y))
        if t + 1 >= n.bit_length():
            require((a, b) == (x, y), '(a, b) == (x, y)')
    return dict(
        end_clocks=[end, end - 1],
        zero_tail_from=n.bit_length(),
        final_carries_equal=a == b,
    )


def fixed_source():
    h, u = (3088, 5)
    z = u * 3**h
    n, m = (u * (1 << h + 3) - 1, u * (1 << h + 2) - 1)
    require(
        m == n >> 1 and price(n) == (5, 3091) and (price(m) == (5, 3090)),
        'm == n >> 1 and price(n) == (5, 3091) and (price(m) == (5, 3090))',
    )
    require(z % (1 << 21) == 615493, 'z % (1 << 21) == 615493')
    require(
        branch(BRIDGE)[3] == 551 == 8 * 69 - 1, 'branch(BRIDGE)[3] == 551 == 8 * 69 - 1'
    )
    require(branch(WORD)[3] == 4923943, 'branch(WORD)[3] == 4923943')
    require(parity(8 * z - 1, 24)[0] == WORD, 'parity(8 * z - 1, 24)[0] == WORD')
    xs, ys = (orbit(n), orbit(m))
    require(
        xs[h] == 8 * z - 1 and ys[h] == 4 * z - 1,
        'xs[h] == 8 * z - 1 and ys[h] == 4 * z - 1',
    )
    entry, merger, returned = (h + 10, h + 14, h + 24)
    require(
        entry > n.bit_length() and entry - 1 > m.bit_length(),
        'entry > n.bit_length() and entry - 1 > m.bit_length()',
    )
    require(ys[entry - 1] == 3 * xs[entry] + 2, 'ys[entry - 1] == 3 * xs[entry] + 2')
    require(xs[merger] == ys[merger - 1], 'xs[merger] == ys[merger - 1]')
    require(xs[returned] == ys[returned - 1], 'xs[returned] == ys[returned - 1]')
    require(xs[returned] % 2 == 0, 'xs[returned] % 2 == 0')
    require(
        xs[returned] > xs[entry] and ys[returned - 1] > ys[entry - 1],
        'xs[returned] > xs[entry] and ys[returned - 1] > ys[entry - 1]',
    )
    require(price(xs[returned])[0] > u, 'price(xs[returned])[0] > u')
    aligned = next(
        (t for t in range(1, min(len(xs), len(ys) + 1)) if xs[t] == ys[t - 1])
    )
    require(aligned == merger, 'aligned == merger')
    y_clocks = {}
    for s, value in enumerate(ys):
        y_clocks.setdefault(value, s)
    first_common = next(
        ((t, y_clocks[value]) for t, value in enumerate(xs) if value in y_clocks)
    )
    summaries = []
    for source, values, offset in ((n, xs, 0), (m, ys, 1)):
        loss = next((t for t, x in enumerate(values) if price(x) < price(source)))
        require(loss > returned - offset, 'loss > returned - offset')
        summaries.append(
            dict(
                bits=source.bit_length(),
                price=list(price(source)),
                first_price_loss=loss,
                loss_value=values[loss],
                first_one=len(values) - 1,
                odd_steps=sum((x & 1 for x in values[:-1])),
                max_bits=max((x.bit_length() for x in values)),
                max_future_depth_at_merger=max(
                    (price(x)[1] for x in values[merger - offset :])
                ),
                full_future_D_at_merger=max(
                    (
                        3 * price(x)[1] - 2 * r
                        for r, x in enumerate(values[merger - offset :] + [2, 1])
                    )
                ),
                merger_value_bits=values[merger - offset].bit_length(),
            )
        )
    wi, wo = (parity(xs[h], 14)[0], parity(ys[h], 13)[0])
    ai, ci, _, _ = branch(wi)
    ao, co, _, _ = branch(wo)
    require(
        wi == '11101100001101' and wo == '1100110111100',
        "wi == '11101100001101' and wo == '1100110111100'",
    )
    require(
        ai == ao == 3**8 and ci == 30329 and (co == 18445),
        'ai == ao == 3 ** 8 and ci == 30329 and (co == 18445)',
    )
    require(ci + ai == 2 * co, 'ci + ai == 2 * co')
    output_entry_word = parity(ys[h], 9)[0]
    require(
        branch(output_entry_word)[3] == 275 == 4 * 69 - 1,
        'branch(output_entry_word)[3] == 275 == 4 * 69 - 1',
    )
    output_return_word = parity(ys[h], 23)[0]
    gx, gy = (affine(BRIDGE, 8, -1), affine(output_entry_word, 4, -1))
    rx, ry = (affine(WORD, 8, -1), affine(output_return_word, 4, -1))
    require(gx == (F(243, 128), F(1, 128)), 'gx == (F(243, 128), F(1, 128))')
    require(gy == (F(729, 128), F(259, 128)), 'gy == (F(729, 128), F(259, 128))')
    require(gy == (3 * gx[0], 3 * gx[1] + 2), 'gy == (3 * gx[0], 3 * gx[1] + 2)')
    require(
        rx == ry == (F(14348907, 2097152), F(13098281, 2097152)),
        'rx == ry == (F(14348907, 2097152), F(13098281, 2097152))',
    )
    require(
        (rx[0] - gy[0], rx[1] - gy[1]) == (F(2404971, 2097152), F(8854825, 2097152)),
        '(rx[0] - gy[0], rx[1] - gy[1]) == (F(2404971, 2097152), F(8854825, 2097152))',
    )
    return dict(
        h=h,
        u=u,
        source='5*2^3091-1',
        prefix='5*2^3090-1',
        word=WORD,
        output_entry_word=output_entry_word,
        output_return_word=output_return_word,
        entry_clocks=[entry, entry - 1],
        merger_clocks=[merger, merger - 1],
        return_clocks=[returned, returned - 1],
        first_common_clocks=list(first_common),
        first_aligned=aligned,
        sources=summaries,
        carries=original_carries(n, returned),
        first_GE_exit=h + 7,
        return_GE_exit=returned,
        complete_orbits_terminate=True,
    )


def native_controls():
    n = 5 * (1 << 3091) - 1
    result = []
    for p, c in ((3, -1), (5, 1)):
        word = parity(n, 16, p, c)[0]
        require(word.startswith('10'), "word.startswith('10')")
        require(T(5, p, c) - 3 * T(1, p, c) == 4, 'T(5, p, c) - 3 * T(1, p, c) == 4')
        tests = []
        for ge in (M0 + M0, M0 + M1, M1 + M0, M1 + M1):
            x = branch(ge, p, c)[3]
            y = p * x + (p + c) // 2
            seen = []
            for t in range(15):
                if x == y:
                    seen.append(t)
                if t != 14:
                    x, y = (T(x, p, c), T(y, p, c))
            tests.append(dict(native_input=ge, equality_offsets=seen))
        result.append(
            dict(
                p=p,
                c=c,
                same_original_first16=word,
                long_odd_precondition=False,
                native_local_tests=tests,
            )
        )
    for wi, wo in (('1101', '1100'), ('11101', '11100')):
        ai, bi, mi, _ = branch(wi, 3, -1)
        ao, bo, mo, _ = branch(wo, 3, -1)
        require(
            mi == mo and (ai, bi) != (3 * ao, 2 * ao + bo),
            'mi == mo and (ai, bi) != (3 * ao, 2 * ao + bo)',
        )
    require(
        all(
            not test['equality_offsets']
            for control in result
            for test in control['native_local_tests']
        ),
        'the four native two-block representatives have no merger through 14 steps',
    )
    for seed, p, c, period in (
        (5, 3, -1, 3),
        (17, 3, -1, 11),
        (3, 5, 1, 5),
        (13, 5, 1, 7),
    ):
        require(
            parity(seed, period, p, c)[1] == seed,
            'parity(seed, period, p, c)[1] == seed',
        )
    return result


def anchor_barrier():
    """All-depth proof reduced to a finite rational orbit and affine bounds."""
    x0, y0 = (F(-251, 115), F(-481, 345))
    x, y, ax, ay = (x0, y0, F(8), F(8, 3))
    states = []
    words = []
    for t in range(213):
        states.append((x, y, ax, ay))
        require(ax - ay >= F(16, 3), 'ax - ay >= F(16, 3)')
        require(
            x - y + (ax - ay) * F(132, 115) >= F(16, 3),
            'x - y + (ax - ay) * F(132, 115) >= F(16, 3)',
        )
        e, f = (x.numerator & 1, y.numerator & 1)
        require(e == int(M1[t % 7]), 'e == int(M1[t % 7])')
        words.append(str(f))
        x = (3 * x + 1) / 2 if e else x / 2
        y = (3 * y + 1) / 2 if f else y / 2
        ax *= F(3**e, 2)
        ay *= F(3**f, 2)
    require(
        states[23][:2] == states[212][:2] == (F(-421, 115), F(77, 115)),
        'states[23][:2] == states[212][:2] == (F(-421, 115), F(77, 115))',
    )
    require(states[23][1] == states[50][1], 'states[23][1] == states[50][1]')
    cycle = ''.join(words[23:50])
    require(
        cycle == '111111000101000110100010001' and cycle.count('1') == 13,
        "cycle == '111111000101000110100010001' and cycle.count('1') == 13",
    )
    require(
        states[212][2] / states[23][2] == F(3**135, 2**189) > 1,
        'states[212][2] / states[23][2] == F(3 ** 135, 2 ** 189) > 1',
    )
    require(
        states[212][3] / states[23][3] == F(3**91, 2**189) < 1,
        'states[212][3] / states[23][3] == F(3 ** 91, 2 ** 189) < 1',
    )
    return dict(
        input_anchor=str(x0),
        output_anchor=str(y0),
        output_cycle_entry=23,
        output_cycle_period=27,
        output_cycle_word=cycle,
        output_cycle_ones=13,
        pair_cycle_entry=23,
        pair_period=189,
        input_multiplier='3^135/2^189 > 1',
        output_multiplier='3^91/2^189 < 1',
        checked_phase_range=[0, 212],
        difference_lower_bound_at_Z_ge_1='16/3',
        ordinary_infinite_counterexample=False,
    )


def bank_first_test():
    """Finite state search; not a supplier or a complete bank obstruction."""
    rows = []
    for j in range(1, 9):
        todo = {(j, 3**j - 1): ''}
        seen = set(todo)
        hits = []
        for depth in range(12):
            new = {}
            for state, word in todo.items():
                for digit, block in ((0, M1), (1, M0)):
                    if depth == 0 and digit:
                        continue
                    nxt, cut = advance_state(state, block)
                    require(nxt != (j, 3**j - 1), 'nxt != (j, 3 ** j - 1)')
                    if cut is not None:
                        hits.append(dict(word=word + str(digit), cut=cut))
                    elif nxt not in seen:
                        seen.add(nxt)
                        new[nxt] = word + str(digit)
            todo = new
        require(not hits, 'not hits')
        rows.append(dict(prefix_j=j, states=len(seen), blocks=12, identity_hits=hits))
    return rows


def switch_anchor_first_test():
    rows = []
    for code in ('0', '01', '001', '011', '0001', '0111'):
        word = ''.join((M1 if e == '0' else M0 for e in code))
        a, b, modulus, _ = branch(word)
        anchor = F(-b, a - modulus)
        y = (anchor - 2) / 3
        denominator = y.denominator
        value = y.numerator
        seen = {}
        output = ''
        for t in range(10000):
            if value in seen:
                start = seen[value]
                cycle = output[start:]
                rows.append(
                    dict(
                        code=code,
                        input_anchor=str(anchor),
                        cycle_entry=start,
                        cycle_period=len(cycle),
                        cycle_ones=cycle.count('1'),
                        output_cycle_start=str(F(value, denominator)),
                        contracting=3 ** cycle.count('1') < 2 ** len(cycle),
                    )
                )
                break
            seen[value] = t
            output += str(value & 1)
            value = (3 * value + denominator) // 2 if value & 1 else value // 2
        else:
            rows.append(
                dict(
                    code=code,
                    input_anchor=str(anchor),
                    cutoff=10000,
                    cycle_found=False,
                    final_numerator_bits=value.bit_length(),
                )
            )
    return rows


def unmatched_clock_first_test():
    rows = []
    for length in (2, 3):
        h = int(postbit_word([0] * length)['h'])
        n = 61 * (1 << h + 3) - 1
        m = n >> 1
        xs, ys = (orbit(n), orbit(m))
        y_clocks = {}
        for s, y in enumerate(ys):
            y_clocks.setdefault(y, s)
        first = next(((t, y_clocks[x]) for t, x in enumerate(xs) if x in y_clocks))
        require(first[0] > h + 7 * length, 'first[0] > h + 7 * length')
        require(
            parity(xs[h], 7 * length)[0] == M1 * length,
            'parity(xs[h], 7 * length)[0] == M1 * length',
        )
        rows.append(
            dict(
                blocks=length,
                h=h,
                source=f'61*2^{h + 3}-1',
                prefix=f'61*2^{h + 2}-1',
                prices=[list(price(n)), list(price(m))],
                GE_interval=[h, h + 7 * length],
                source_bits=[n.bit_length(), m.bit_length()],
                first_common_clocks=list(first),
                common_value_bits=xs[first[0]].bit_length(),
                first_one=[len(xs) - 1, len(ys) - 1],
                complete_orbits_terminate=True,
            )
        )
    return rows


def retained_history_gates():
    rows = []
    fixtures = (
        (270271, 8445, ((146, 65), (250, 104))),
        (61 * (1 << 6897) - 1, 61 * (1 << 6896) - 1, ((6904, 6903), (7607, 7606))),
    )
    for n, m, marked in fixtures:
        xs, ys = (orbit(n), orbit(m))
        output_clocks = {}
        for s, value in enumerate(ys):
            output_clocks.setdefault(value, s)
        input_word = ''.join((str(x & 1) for x in xs))
        gates = []
        for t, x in enumerate(xs[:-7]):
            block = input_word[t : t + 7]
            if block not in (M0, M1):
                continue
            s = output_clocks.get(3 * x + 2)
            if s is None:
                continue
            offset = 4 if block == M0 else 5
            require(
                xs[t + offset] == ys[s + offset], 'xs[t + offset] == ys[s + offset]'
            )
            gates.append(
                dict(
                    clocks=[t, s],
                    meeting_offset=offset,
                    next14=input_word[t : t + 14],
                    two_GE_blocks=input_word[t + 7 : t + 14] in (M0, M1),
                    growth_after14=[xs[t + 14] > xs[t], ys[s + 14] > ys[s]],
                )
            )
        marked_results = []
        for t, s in marked:
            value = ys[s] - 3 * xs[t] - 2
            require(value != 0, 'value != 0')
            marked_results.append(
                dict(clocks=[t, s], gate_zero=False, gate_sign=1 if value > 0 else -1)
            )
        rows.append(
            dict(
                source='270271' if n == 270271 else '61*2^6897-1',
                prefix='8445' if m == 8445 else '61*2^6896-1',
                complete_futures=True,
                gate_incidences=gates,
                marked_cuts=marked_results,
            )
        )
    return rows


def second_bridge():
    h = 28012
    z = 3**h
    n = (1 << h + 3) - 1
    m = n >> 1
    bridge = '111010000'
    word = bridge + M0 + M0
    require(z % (1 << 20) == 754545, 'z % (1 << 20) == 754545')
    require(parity(8 * z - 1, 23)[0] == word, 'parity(8 * z - 1, 23)[0] == word')
    require(
        branch(bridge)[3] == 391 == 8 * 49 - 1, 'branch(bridge)[3] == 391 == 8 * 49 - 1'
    )
    require(
        affine(bridge, 8, -1) == (F(81, 64), F(-1, 64)),
        'affine(bridge, 8, -1) == (F(81, 64), F(-1, 64))',
    )
    require(
        affine('11000111', 4, -1) == (F(243, 64), F(125, 64)),
        "affine('11000111', 4, -1) == (F(243, 64), F(125, 64))",
    )
    require(
        affine(word, 8, -1) == (F(4782969, 1048576), F(6755479, 1048576)),
        'affine(word, 8, -1) == (F(4782969, 1048576), F(6755479, 1048576))',
    )
    require(
        affine(word, 8, -1) == affine('1100011111001101101110', 4, -1),
        "affine(word, 8, -1) == affine('1100011111001101101110', 4, -1)",
    )
    rx, ry = (affine(word, 8, -1), affine('11000111', 4, -1))
    require(
        (rx[0] - ry[0], rx[1] - ry[1]) == (F(801657, 1048576), F(4707479, 1048576)),
        '(rx[0] - ry[0], rx[1] - ry[1]) == (F(801657, 1048576), F(4707479, 1048576))',
    )
    ai, ci, _, _ = branch(bridge + '1101')
    ao, co, _, _ = branch('110001111100')
    require(
        ai == ao == 3**7 and ci + ai == 2 * co,
        'ai == ao == 3 ** 7 and ci + ai == 2 * co',
    )
    x, y = (n, m)
    first = None
    previous_y = y
    for t in range(h + 24):
        if t:
            if x == previous_y and first is None:
                first = t
            if t == h + 9:
                entry_x, entry_y = (x, previous_y)
                require(entry_y == 3 * entry_x + 2, 'entry_y == 3 * entry_x + 2')
            if t == h + 23:
                require(
                    x == previous_y and x > entry_x and (previous_y > entry_y),
                    'x == previous_y and x > entry_x and (previous_y > entry_y)',
                )
        previous_y = y
        x, y = (T(x), T(y))
    require(first == h + 13, 'first == h + 13')
    summaries = []
    for source, offset in ((n, 0), (m, 1)):
        source_price = price(source)
        x = source
        t = odd = depth = 0
        envelope = None
        maximum = x.bit_length()
        loss = None
        while x != 1:
            px = price(x)
            if px < source_price and loss is None:
                loss = dict(clock=t, value=x, price=list(px))
            if t >= h + 13 - offset:
                depth = max(depth, px[1])
                score = 3 * px[1] - 2 * (t - (h + 13 - offset))
                envelope = score if envelope is None else max(envelope, score)
            odd += x & 1
            x = T(x)
            t += 1
            maximum = max(maximum, x.bit_length())
            require(t < 500000, 't < 500000')
        envelope = max(
            envelope, 3 - 2 * (t - (h + 13 - offset)), -2 * (t + 1 - (h + 13 - offset))
        )
        require(
            loss is not None and loss['clock'] > h + 23 - offset,
            "loss is not None and loss['clock'] > h + 23 - offset",
        )
        summaries.append(
            dict(
                source_bits=source.bit_length(),
                price=list(source_price),
                first_price_loss=loss,
                first_one=t,
                odd_steps=odd,
                max_bits=maximum,
                max_future_depth_at_merger=depth,
                full_future_D_at_merger=envelope,
            )
        )
    return dict(
        source='2^28015-1',
        prefix='2^28014-1',
        h=h,
        input_word=word,
        output_return_word='1100011111001101101110',
        entry_clocks=[h + 9, h + 8],
        first_aligned_merger=[h + 13, h + 12],
        return_clocks=[h + 23, h + 22],
        sources=summaries,
        merger_deposits=[ci, co],
        complete_orbits_terminate=True,
        full_unmatched_clock_index_built=False,
    )


def delayed_gate_lifts():
    rows = []
    for u in (1, 3, 5, 7, 129, 173):
        first_coset = u % 8 in (1, 3)
        bridge = '111010000' if first_coset else BRIDGE
        extra = max(0, u.bit_length() + 4 - len(bridge))
        tail = M0 + (M0 if first_coset else M1)
        word = bridge + '1' * extra + tail
        bits = len(word) - 3
        modulus = 1 << bits
        target_z = (branch(word)[3] + 1) // 8
        quotient = target_z * pow(u, -1, modulus) % modulus
        odd_h = 0 if quotient % 8 == 1 else 1
        target = quotient * pow(3**odd_h, -1, modulus) % modulus
        require(target % 8 == 1, 'target % 8 == 1')
        rho = 0
        for bit in range(3, bits):
            if pow(9, rho, 1 << bit + 1) != target % (1 << bit + 1):
                rho += 1 << bit - 3
        h = 2 * rho + odd_h
        if not h:
            h += 1 << bits - 2
        require(
            u * pow(3, h, modulus) % modulus == target_z,
            'u * pow(3, h, modulus) % modulus == target_z',
        )
        output_word = parity(4 * target_z - 1, len(word) - 1)[0]
        require(
            affine(word, 8, -1) == affine(output_word, 4, -1),
            'affine(word, 8, -1) == affine(output_word, 4, -1)',
        )
        gate_length = len(bridge) + extra
        gate_x = affine(word[:gate_length], 8, -1)
        gate_y = affine(output_word[: gate_length - 1], 4, -1)
        require(
            gate_y == (3 * gate_x[0], 3 * gate_x[1] + 2),
            'gate_y == (3 * gate_x[0], 3 * gate_x[1] + 2)',
        )
        source_bits = h + 3 + u.bit_length() - (u == 1)
        entry = h + len(bridge) + extra
        require(entry > source_bits, 'entry > source_bits')
        require(
            (F(9, 2), F(7, 2)) == (3 * F(3, 2), 3 * F(1, 2) + 2),
            '(F(9, 2), F(7, 2)) == (3 * F(3, 2), 3 * F(1, 2) + 2)',
        )
        rows.append(
            dict(
                u=u,
                h=h,
                extra_odd_steps=extra,
                input_word=word,
                output_word=output_word,
                Z_residue=target_z,
                modulus_bits=bits,
                source=f'{u}*2^{h + 3}-1',
                prefix=f'{u}*2^{h + 2}-1',
                prices=[[u, h + 3], [u, h + 2]],
                gate_clocks=[entry, entry - 1],
                source_bits=source_bits,
                after_bit_boundary=entry - source_bits,
                complete_orbits_expanded=False,
            )
        )
    return rows


def auxiliary_forms():
    h = 3088
    values = (
        173654016,
        14038596381612258492094717403681372,
        14038596381612258492094717403681371,
    )
    out = []
    for n in values:
        height = 2404971 * 3**h * (n + 1) + 8854825 * (1 << h + 3)
        require(
            height > 0 and price(n)[1] != h + 3, 'height > 0 and price(n)[1] != h + 3'
        )
        out.append(
            dict(
                original_N=str(n),
                in_selected_domain=False,
                gate_form=0,
                merger_form=0,
                height_numerator_zero=False,
                height_sign=1,
                height_exact=f'2404971*3^3088*{n + 1}+8854825*2^3091',
            )
        )
    for n, row in zip(values, out):
        second_height = 801657 * 3**28012 * (n + 1) + 4707479 * (1 << 28015)
        require(
            second_height > 0 and price(n)[1] in (0, 2),
            'second_height > 0 and price(n)[1] in (0, 2)',
        )
        row.update(
            second_bridge_gate=0,
            second_bridge_merger=0,
            second_bridge_height_zero=False,
            second_bridge_height_sign=1,
            second_bridge_height_exact=f'801657*3^28012*{n + 1}+4707479*2^28015',
            outside_every_delayed_gate_domain=True,
        )
    require((81 * F(3, 16) - 1) / 64 > 0, '(81 * F(3, 16) - 1) / 64 > 0')
    return dict(
        coordinate='unchanged original N, formal M=(N-1)/2',
        domain='N=2^3091*u-1, u odd positive, u*3^3088=615493 mod 2^21',
        gate='Y_entry-3*X_entry-2, identically zero',
        merger='X_return-Y_return, identically zero',
        height='2^3112*(X_return-Y_entry)',
        delayed_family_height='(9897*X_gate+243*c1+128*c2-32768)/16384 > 0',
        delayed_family_gate_and_merger='identically zero',
        evaluations=out,
    )


def run():
    result = dict(
        local_gate=local_gate(),
        fixed=fixed_source(),
        controls=native_controls(),
        constant_block_barrier=anchor_barrier(),
        bank_first_test=bank_first_test(),
        switch_anchor_first_test=switch_anchor_first_test(),
        unmatched_clock_first_test=unmatched_clock_first_test(),
        retained_history_gates=retained_history_gates(),
        second_bridge=second_bridge(),
        delayed_gate_lifts=delayed_gate_lifts(),
        ordinary_constant_block_tests=[postbit_word([0] * k) for k in (4, 8, 16)],
        auxiliary_forms=auxiliary_forms(),
    )
    return result
