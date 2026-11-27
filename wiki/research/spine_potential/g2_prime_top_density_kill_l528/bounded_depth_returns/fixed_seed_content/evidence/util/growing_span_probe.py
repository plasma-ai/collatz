"""Growing full primitive periods on contact-avoiding and slow-depth fixtures.

The slow fixture uses the specified Thue-Morse choice of middle-depth order.
It is not an arbitrary-selector test or a positive integer realization.
"""
from .checks import require
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path
import json

def three_valuation(value, cap):
    if not value:
        return cap
    low, high = (0, 1)
    while high <= cap and value % 3 ** high == 0:
        low, high = (high, 2 * high)
    high = min(high, cap + 1)
    while high - low > 1:
        middle = (high + low) // 2
        if value % 3 ** middle == 0:
            low = middle
        else:
            high = middle
    return low

def inverse_odd(a, bits):
    x = 1
    current = 1
    while current < bits:
        current = min(2 * current, bits)
        modulus = 2 ** current
        x = x * (2 - a % modulus * x) % modulus
    return x

def local_stage(depths, even_run):
    t = o = e = 0
    for depth in depths:
        e = 3 ** depth * e + 2 ** (t + depth)
        t += depth + 1
        o += depth
    r = min(depths) + 1
    e = 9 ** r * e + 2 ** t * 4 * (9 ** r - 8 ** r)
    t += 3 * r
    o += 2 * r
    e += 2 ** t * (2 ** even_run - 1)
    t += even_run
    word = ''.join(('1' * d + '0' for d in depths)) + '110' * r + '0' * even_run
    require(len(word) == t and word.count('1') == o, "growing_span_probe.py:52: len(word) == t and word.count('1') == o")
    return (t, o, e, word)

def de_bruijn(order):
    """Euler tour of the binary overlap graph; verify the returned cycle."""
    if order == 1:
        return [0, 1]
    mask = (1 << order - 1) - 1
    next_edge = [0] * (mask + 1)
    stack = [(0, None)]
    reversed_labels = []
    while stack:
        vertex, label = stack[-1]
        if next_edge[vertex] < 2:
            bit = next_edge[vertex]
            next_edge[vertex] += 1
            stack.append(((vertex << 1 | bit) & mask, bit))
        else:
            stack.pop()
            if label is not None:
                reversed_labels.append(label)
    cycle = list(reversed(reversed_labels))
    require(len(cycle) == 2 ** order, 'growing_span_probe.py:75: len(cycle) == 2 ** order')
    doubled = cycle + cycle
    require(len({tuple(doubled[i:i + order]) for i in range(len(cycle))}) == len(cycle), 'growing_span_probe.py:77: len({tuple(doubled[i:i + order]) for i in range(len(cycle))}) == len(cycle)')
    return cycle

def make_slow(stages, selector='thue_morse'):
    result = []
    orders = {}
    for j in range(stages):
        m = isqrt(j)
        d = 8 + m
        if selector == 'thue_morse':
            bit = j.bit_count() % 2
        else:
            if m not in orders:
                length = 2 * m + 1
                order = max(1, (length - 1).bit_length())
                orders[m] = de_bruijn(order)[:length]
                require(len({tuple(orders[m][i:i + order]) for i in range(max(0, length - order + 1))}) == max(0, length - order + 1), 'growing_span_probe.py:94: len({tuple(orders[m][i:i + order]) for i in range(max(0, length - order + 1))}) == max(0, length - order + 1)')
            bit = orders[m][j - m * m]
        offsets = (0, 2, 1, 3) if bit else (0, 1, 2, 3)
        so = 6 * d + 8
        pre = 7 * d + 13
        maximum = (3 ** (so + 1)).bit_length() - 1 - pre - 2
        even = maximum - (maximum - 2) % 6
        result.append(local_stage([d + x for x in offsets], even))
    return result

def certificates(stages, pairs, mode):
    wanted = {cut for pair in pairs for cut in pair}
    times = [0]
    prefix = {}
    t = o = e = 0
    power = 1
    for j, (length, odds, deposit, _) in enumerate(stages):
        if j in wanted:
            prefix[j] = (t, o, power, e)
        scale = 3 ** odds
        e = scale * e + 2 ** t * deposit
        power *= scale
        t += length
        o += odds
        times.append(t)
    if len(stages) in wanted:
        prefix[len(stages)] = (t, o, power, e)
    tape = ''.join((row[3] for row in stages))
    rows = []
    for j, end in pairs:
        start_t, start_o, start_power, start_deposit = prefix[j]
        end_t, end_o, end_power, end_deposit = prefix[end]
        length = end_t - start_t
        odds = end_o - start_o
        local_power = 3 ** odds
        numerator = end_deposit - local_power * start_deposit
        require(numerator % 2 ** start_t == 0, 'growing_span_probe.py:131: numerator % 2 ** start_t == 0')
        local_e = numerator // 2 ** start_t
        local_a = local_power - 2 ** length
        local_g = gcd(local_a, local_e)
        require(local_a > 0 and local_g % 6 not in (0, 2, 3, 4), 'growing_span_probe.py:135: local_a > 0 and local_g % 6 not in (0, 2, 3, 4)')
        aa = local_a // local_g * start_power
        bb = local_a // local_g * start_deposit + 2 ** start_t * (local_e // local_g)
        exponent = three_valuation(bb, start_o)
        g3 = 3 ** exponent
        aa //= g3
        bb //= g3
        require(aa > 0 and bb > 0, 'growing_span_probe.py:142: aa > 0 and bb > 0')
        h = aa + bb
        precision = end_t
        while precision < len(tape) and tape[precision] == tape[start_t + (precision - start_t) % length]:
            precision += 1
        require(precision < len(tape), 'growing_span_probe.py:148: precision < len(tape)')
        if mode == 'slow_thue_morse':
            m = isqrt(j)
            require(m & m - 1 == 0 and j == m * m + m // 2 and (end == j + m // 2), 'growing_span_probe.py:151: m & m - 1 == 0 and j == m * m + m // 2 and (end == j + m // 2)')
            require(precision == times[j + m] + 2 * (m + 8) + 2, 'growing_span_probe.py:152: precision == times[j + m] + 2 * (m + 8) + 2')
        cut = end
        check_t, check_o, check_power, check_e = prefix[end]
        while cut < len(stages) and check_t + stages[cut][0] <= precision + 1:
            ll, oo, ee, _ = stages[cut]
            scale = 3 ** oo
            check_e = scale * check_e + 2 ** check_t * ee
            check_power *= scale
            check_t += ll
            check_o += oo
            cut += 1
        for bit in tape[check_t:precision + 1]:
            if bit == '1':
                check_e *= 3
                check_power *= 3
                check_o += 1
            else:
                check_e += 2 ** check_t
            check_t += 1
        require(check_t == precision + 1, 'growing_span_probe.py:173: check_t == precision + 1')
        modulus = 2 ** (precision + 1)
        seed = -check_e * inverse_odd(check_power, precision + 1) % modulus
        value = aa * seed + bb
        require(value and (value & -value).bit_length() - 1 == precision, 'growing_span_probe.py:177: value and (value & -value).bit_length() - 1 == precision')
        lower = precision - h.bit_length()
        raw_h = h * local_g * g3
        rows.append(dict(start_stage=j, end_stage=end, span=end - j, precision=precision, forward_match=precision - end_t, surplus_interval=[lower, lower + 1], raw_surplus_interval=[precision - raw_h.bit_length(), precision - raw_h.bit_length() + 1], v3_content=exponent, coprime_three_content=local_g))
    return rows

def rotation_bounds():
    require(3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485, 'growing_span_probe.py:189: 3 ** 665 > 2 ** 1054 and 3 ** 306 < 2 ** 485')
    gamma_low = 6 * Q(1054, 665) - 7
    gamma_high = Q(128, 51)
    require(gamma_high - gamma_low == Q(1, 33915), 'growing_span_probe.py:192: gamma_high - gamma_low == Q(1, 33915)')
    require(152 * (gamma_high - gamma_low) < Q(2, 51), 'growing_span_probe.py:193: 152 * (gamma_high - gamma_low) < Q(2, 51)')
    require(gcd(128, 306) == 2, 'growing_span_probe.py:194: gcd(128, 306) == 2')
    require(Q(468, 153) == Q(52, 17), 'growing_span_probe.py:195: Q(468, 153) == Q(52, 17)')
    require(4 * Q(1054, 665) - Q(86, 17) > 0, 'growing_span_probe.py:196: 4 * Q(1054, 665) - Q(86, 17) > 0')
    require(1 + Q(256, 3) * (Q(1, 22) + Q(4, 12 ** 4)) < 5, 'growing_span_probe.py:198: 1 + Q(256, 3) * (Q(1, 22) + Q(4, 12 ** 4)) < 5')
