"""Exact witnesses for the refuted zero-capital and fixed-pole envelopes.

Literal inputs are retained here. The 4374-macro witness is replayed on two
lifts of its original source cylinder. Twelve huge placements stay compressed:
rational logarithm intervals certify their positions, with no floating-point
decisions. The infinite conclusions require the separate written proof.
"""

import sys
from fractions import Fraction as F
from itertools import product

from . import capital, common, level_oracle, optimizer, passage


def need(value, reason):
    if not value:
        raise ArithmeticError(reason)


def macro_offset(code):
    offset = 0
    for i, bit in enumerate(code):
        offset = 9 * offset + int(bit) * 8**i
    return offset


def ceil(value):
    return (value.numerator + value.denominator - 1) // value.denominator


def image(word, value):
    length, odds, offset = common.affine(word)
    return (3**odds * value + offset) / 2**length


def splice():
    s, v = passage.S, passage.V
    need(optimizer.predecessor(s[1:], v[3:]) == (3, 14), 'commuting splice state')
    rows = []
    for repeats in (1, 2, 3, 8):
        sp = '0' + '1' * repeats + s[1:]
        vp = '111' + '101' * repeats + v[3:]
        need(optimizer.predecessor(sp, vp) == (1, 4), 'spliced affine identity')
        for n in (0, 1, 2, 4, 8):
            code, word = '0' * n + sp, '1' * (2 * n) + vp
            a, c = optimizer.predecessor(code, word)
            b = len(code) - len(code.lstrip('0'))
            m = len(code) - b
            leading = len(word) - len(word.lstrip('1'))
            h = word.count('1') - leading
            deficit = 2 * len(code) - word.count('1')
            need(c - 5 * a == -1 and deficit >= 0, 'fixed pole and odd budget')
            need(len(word) - leading == 3 * m - 1, 'reduced dyadic exponent')
            need(h <= 2 * m - 1, 'remaining output odd budget')
            need(
                a * 2**b == 2 ** (2 * m - h - 1) * F(3, 2) ** deficit,
                'exact fixed-pole budget',
            )
            need(a * 2**b >= 1, 'initial-zero floor bound')
            rows.append(
                dict(input=code, output=word, replay=optimizer.replay(code, word))
            )
    code = '0000' + '01' + s[1:]
    word = '1' * 8 + '111101' + v[3:]
    largest, level = capital.envelope(code)
    need((largest, level) == (F(404128, 6561), 11), 'CE maximum and ceiling')
    need(
        optimizer.predecessor(code, word) == (F(1, 16), F(-11, 16)),
        'CE counterexample inverse',
    )
    optimum = optimizer.optimum(code)
    need(not optimum['capped'] and optimum['g_floor'] == '16', 'complete optimum')
    swaps = 0
    for length in range(1, 13):
        for tail in map(''.join, product('01', repeat=length - 1)):
            word0 = '0' + tail
            h = word0.count('1')
            e = length - h
            need(
                image(word0, F(-1)) >= F(3**h, 2**length) - F(1, 2 ** (e - 1)),
                'odd-first swap lower bound',
            )
            swaps += 1
    need(swaps == 4095, 'complete swap-test domain')
    return dict(
        input=code,
        output=word,
        optimum=optimum,
        capital=str(largest),
        ceiling=level,
        replay=optimizer.replay(code, word),
        fixed_pole_witnesses=rows,
        swap_tests=swaps,
    )


def fixed_pole_domination():
    code = '011000000000001111111110011'
    word = '111110100111111111111111111111111101110001111011100011110111011100001100'
    a, c = optimizer.predecessor(code, word)
    need((a, c) == (F(3, 512), F(-833, 512)), 'changing-pole inverse')
    floor = ((1 - c) / a + 5) / 2
    need(floor == F(680, 3), 'changing-pole floor')
    special = {3: 256, 4: 128, 5: 64}
    decisions = []
    for start, level in special.items():
        result = level_oracle.oracle(code[start:], level)
        need(not result['capped'] and not result['witness'], 'complete suffix bound')
        need(result['nodes'] == 8724, 'exact suffix decision domain')
        decisions.append(result)
    rows = []
    for start in range(len(code)):
        tail = code[start:]
        zeros = len(tail) - len(tail.lstrip('0'))
        local = min(2**zeros, special.get(start, 2**zeros))
        offset = F(macro_offset(code[:start]), 9**start)
        bound = F(8, 9) ** start * local - offset
        rows.append(dict(start=start, zeros=zeros, local=local, root_bound=str(bound)))
    maximum = max(F(row['root_bound']) for row in rows)
    need(maximum == F(130936, 729) < floor, 'all translated fixed-pole bounds')
    replay = optimizer.replay(code, word)
    need(replay['g_residue'] == 283081407009358675337272, 'unchanged source residue')
    need(replay['modulus'] == 2417851639229258349412352, 'unchanged source modulus')
    return dict(
        input=code,
        output=word,
        floor=str(floor),
        ceiling=str(maximum),
        suffix_decisions=decisions,
        bounds=rows,
        replay=replay,
    )


def lift_resonance(exponent):
    n, modulus, order = 0, 3, 2
    need((5 * pow(2, n, modulus) + 16) % modulus == 0, 'initial resonance')
    for _ in range(1, exponent):
        modulus *= 3
        choices = [
            n + i * order
            for i in range(3)
            if (5 * pow(2, n + i * order, modulus) + 16) % modulus == 0
        ]
        need(len(choices) == 1, 'unique ternary lift')
        n = choices[0]
        order *= 3
    if n < 1:
        n += order
    return n, order


def literal_resonance():
    # Exact fraction strings in this one fixture exceed Python's default limit.
    sys.set_int_max_str_digits(100000)
    length, s, n, prefix = 12, 6, 4352, '111001'
    kernel = '1' * length + '0100'
    modulus, numerator = 3**length, 3**length + 5 * 2**length
    offset = macro_offset(prefix)
    need(
        common.affine(kernel)
        == (length + 4, length + 1, 3 ** (length + 1) - 2**length),
        'kernel affine formula',
    )
    need((modulus, numerator, offset) == (531441, 551921, 190961), 'exact fixture')
    need(
        (offset - numerator * pow(2, s + n - 4, modulus)) % modulus == 0,
        'original ternary resonance',
    )
    debt = (numerator * 2 ** (s + n - 4) - offset) // modulus
    floor = debt + 2 ** (s + n - 4)
    code = prefix + '0' * n + passage.S
    word = kernel + '1' * (2 * n - 1) + passage.V
    a, c = optimizer.predecessor(code, word)
    need(
        (a, c) == (F(1, 2 ** (n + 3)), F(5 - 2 * debt, 2 ** (n + 3))),
        'exact original native inverse',
    )
    need(((1 - c) / a + 5) / 2 == floor, 'normalized resonant floor')
    need(
        (len(code), len(word), word.count('1')) == (4374, 8767, 8748),
        'full input and output clocks',
    )
    need(word.count('1') == 2 * len(code), 'full original odd budget')
    replay = optimizer.replay(code, word)
    largest = F(9, 5) * (4 * F(8, 9) ** (s + n + 3) + F(8, 9) ** s * 2 ** (n + 3))
    # Before the main run the maximum is below 17; all later runs have length <=2.
    need(capital.envelope(prefix)[0] < 17 < largest, 'main run dominates prefix')
    need('000' not in passage.S[3:], 'remaining runs have length at most two')
    level = 3 + ceil(largest)
    need(floor > level, 'CE* counterexample')
    relative = F(floor) / largest
    need(relative > F(11479, 10000), 'exact ratio lower bound')
    family = []
    for ss in range(1, 9):
        nn, period = lift_resonance(2 * ss)
        ratio = (F(5) + 2 * F(9, 4) ** ss) / 16
        need((5 * pow(2, nn, 9**ss) + 16) % 9**ss == 0, 'all-ones resonance')
        family.append(dict(s=ss, n=nn, period=period, gain_ratio=str(ratio)))
    return dict(
        prefix=prefix,
        n=n,
        S=passage.S,
        kernel=kernel,
        V=passage.V,
        source_floor=str(floor),
        capital=str(largest),
        ceiling=str(level),
        relative=str(relative),
        replay=replay,
        all_ones_family=family,
    )


def log_bounds(z, terms=64):
    low = 2 * sum((z ** (2 * k + 1) / F(2 * k + 1) for k in range(terms)), F(0))
    return low, low + 2 * z ** (2 * terms + 1) / (F(2 * terms + 1) * (1 - z * z))


def balanced_placements():
    lr, ur = log_bounds(F(1, 17))
    l2, u2 = log_bounds(F(1, 3))
    alo, ahi = lr / u2, ur / l2
    need(F(1, 6) < alo < ahi < F(1, 5), 'coarse logarithmic bounds')
    end, rows = 0, []
    for s in range(1, 13):
        n, period = lift_resonance(2 * s)
        while True:
            vlo, vhi = ceil(F(n + 3) / ahi), ceil(F(n + 3) / alo)
            need(vlo == vhi, 'certified exact placement')
            v = vlo
            u = v - s
            if u >= end:
                break
            n += period
        need((5 * pow(2, n, 9**s) + 16) % 9**s == 0, 'placed native resonance')
        need(alo * v >= n + 3 and ahi * (v - 1) < n + 3, 'capital and bill bounds')
        need(alo * (v + n + 12) >= 2, 'second zero run has nonpositive excess')
        ratio = (F(5) + 2 * F(9, 4) ** s) / 16
        rows.append(
            dict(
                s=s,
                n=n,
                period=period,
                ones_padding=u - end,
                block_start=u,
                long_run_start=v,
                long_run_length=n + 3,
                end=v + n + 16,
                gain_ratio=str(ratio),
                original_floor_lower=str(ratio / 9 - 1),
                capital_maximum=9,
            )
        )
        end = v + n + 16
    need(
        F(rows[8]['original_floor_lower']) == F(369201481, 18874368) > 19,
        'compressed finite counterexample',
    )
    return dict(
        alpha_lower=str(alo),
        alpha_upper=str(ahi),
        blocks=rows,
        scope='formal code; no ordinary positive integer realization',
    )
