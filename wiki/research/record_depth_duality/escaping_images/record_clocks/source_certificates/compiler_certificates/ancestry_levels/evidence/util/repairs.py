"""Retained finite tests separating failed ancestry repairs and their scopes."""

from fractions import Fraction as F
from itertools import product

from . import capital, common, cycle_lattices, optimizer, passage, shared_cycles
from .resonance import image, macro_offset, need


def interface_failures():
    for length in range(1, 6):
        for code in map(''.join, product('01', repeat=length)):
            need(image(common.native(code), F(-7)) <= -7, 'input invariant half-line')
    for length in range(1, 11):
        for word in map(''.join, product('01', repeat=length)):
            need(image(word, F(-1)) >= -1, 'output invariant half-line')
    rows = []
    for code in ('0', '1', '1111', '01'):
        optimum = optimizer.optimum(code)
        need(not optimum['capped'], 'complete small optimizer')
        modulus = 8 ** len(code)
        residue = -macro_offset(code) * pow(9 ** len(code), -1, modulus) % modulus
        rows.append(
            dict(
                input=code,
                floor=optimum['g_floor'],
                least_source=residue or modulus,
                capital_level=capital.envelope(code)[1],
            )
        )
    need(
        rows[0]['floor'] == '3'
        and rows[0]['least_source'] == 8
        and rows[0]['capital_level'] == 5,
        'false covering equivalence',
    )
    pumps = []
    for n in (0, 1, 2, 3, 4, 8, 16, 32):
        code, word = '0' * n + passage.S, '1' * (2 * n) + passage.V
        a, c = optimizer.predecessor(code, word)
        need((a, c) == (F(1, 2**n), F(5, 2**n) - 1), 'arbitrary-integer pump index')
        need(((1 - c) / a + 5) / 2 == 2**n, 'exact pump floor')
        pumps.append(
            dict(n=n, input=code, output=word, replay=optimizer.replay(code, word))
        )
    return dict(
        input_halfline_tests=62,
        output_halfline_tests=2046,
        source_vs_ancestry=rows,
        pumps=pumps,
    )


def cycle_relations():
    periods = []
    for length in range(1, 10):
        for word in map(''.join, product('01', repeat=length)):
            if '000' in word * 3 or not shared_cycles.primitive(word):
                continue
            if word != min(word[i:] + word[:i] for i in range(length)):
                continue
            _, _, offset = common.affine(common.native(word))
            pole = -F(offset, 9**length - 8**length)
            periods.append(dict(period=word, D=pole.denominator, pole=str(pole)))
    denominators = sorted({row['D'] for row in periods})
    need(len(periods) == 66 and len(denominators) == 17, 'complete input-period domain')
    relations = []
    for length in range(1, 33):
        for odds in range(2 * length // 3 + 1, length + 1):
            compatible = [
                d for d in denominators if d > 1 and (3**odds - 2**length) % d == 0
            ]
            if compatible:
                relations.append(dict(length=length, odds=odds, D=compatible))
    need(
        {d for row in relations for d in row['D']} == {17, 145, 217},
        'exact compatible denominators in the stated range',
    )
    expected = {
        2465: (12915, {(8, 12), (16, 24), (48, 72)}),
        10657: (76633, {(16, 24), (32, 48)}),
        15841: (93082, {(12, 18), (24, 36), (36, 54)}),
        181169: (1228757, {(16, 24), (32, 48), (48, 72)}),
    }
    classifications = []
    for denominator, (vertices, clocks) in expected.items():
        result = cycle_lattices.classify(denominator)
        need(not result['incomplete'], 'every exceptional orbit classified')
        need(result['classified_vertices'] == vertices, 'complete visited domain')
        need(
            {(cycle['odds'], cycle['length']) for cycle in result['cycles']} == clocks,
            'complete cycle-clock set',
        )
        need(
            not any(cycle['faster_than_input'] for cycle in result['cycles']),
            'no faster cycle at this exact denominator',
        )
        classifications.append(result)
    return dict(
        periods=periods,
        denominators=denominators,
        relations_through_native_32=relations,
        classifications=classifications,
    )
