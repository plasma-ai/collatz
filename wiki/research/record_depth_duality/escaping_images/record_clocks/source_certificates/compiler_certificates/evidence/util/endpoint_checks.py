"""Exact finite checks for endpoint histories, carry witnesses and barriers.

No finite equality is extrapolated to arbitrary lookahead. The all-scale
statements have separate written proofs. Every source is the original input
cylinder, and every constructed inverse word is replayed with integer guards.
"""

import gc
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from util import (
    bounded_histories,
    dyadic_crossing,
    dyadic_safety,
    endpoint_cycles,
    extension_sieve,
    hybrid_bills,
    initial_compilers,
    initial_palette,
    inverse_enumeration,
    inverse_thresholds,
    mixed_carries,
    periodic_windows,
    signed_carries,
)

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def need(ok, detail):
    if not ok:
        raise ArithmeticError(detail)


def affine(word):
    a, c = F(1), F(0)
    for bit in word:
        need(bit in '01', 'binary native word')
        a, c = (3 * a / 2, (3 * c + 1) / 2) if bit == '1' else (a / 2, c / 2)
    return a, c


def actual(word, y):
    y = F(y)
    need(y.denominator == 1, 'integer native start')
    for bit in word:
        need(y % 2 == int(bit), 'literal native parity')
        y = (3 * y + 1) / 2 if bit == '1' else y / 2
    return y


def source(bits, p, q, d):
    carry = 0
    for i, bit in enumerate(bits):
        carry = p * carry + (d + int(bit)) * q**i
    modulus = q ** len(bits)
    residue = (-carry * pow(p ** len(bits), -1, modulus)) % modulus or modulus
    return residue, carry


def compiler_extensions():
    out = {}
    for t, cores in ((3, 19), (4, 1)):
        row = extension_sieve.run(t)
        need(len(row['surviving_cores']) == cores, 'complete cycle core intersection')
        need(len(row['compilers']) == 1, 'unique complete compiler')
        compiler = row['compilers'][0]
        need(compiler['max_slope'] == '153/16', 'finite minimax')
        need(
            compiler['native_replays'] == 2 ** (t + 5), 'complete finite replay domain'
        )
        for s, slope in compiler['u'].items():
            need(
                slope == ('17/2' if s[0] == '0' else '153/16'), 'inherited state slopes'
            )
        out[str(t)] = row
    # The two proposed congruences alone do not prove the whole graph result.
    rows = extension_sieve.state_data(4)
    bound = 153 * 128**4 // 16
    pools = []
    for word, U, B in [('0001', 3603204, 5678490025), ('0111', 600534, 5028084721)]:
        row = rows[tuple(map(int, word))]
        pool = extension_sieve.solve_state(row, bound)
        need((U, B) in pool, 'two-state counterexample return word')
        pools.append({extension_sieve.strip23(v)[0] for v, _ in pool})
    need(len(pools[0] & pools[1]) == 5747, 'two-state congruence intersection')
    # Complete minimax tests do not imply an all-scale collapse theorem.
    extension_sieve._OFF.clear()
    gc.collect()
    return out


def initial_state_floors():
    out = {}
    for e, expected in ((0, '17/2'), (1, '153/16')):
        row = initial_compilers.solve(e)
        need(row['count'] == 8, 'complete one-symbol pointwise compiler count')
        need(row['compilers'][0]['u'][e] == expected, 'one-symbol pointwise minimum')
        out[str(e)] = row
    counts = {'00': 826, '01': 658, '10': 1270, '11': 1258}
    for word, count in counts.items():
        row = initial_palette.run(tuple(map(int, word)))
        need(row['compilers'] == count, 'complete two-symbol pointwise compiler count')
        need(
            row['minimum'] == ('17/2' if word[0] == '0' else '153/16'),
            'pointwise minimum',
        )
        out[word] = row
    extension_sieve._OFF.clear()
    gc.collect()
    return out


def cycle_bounds():
    rows = [
        endpoint_cycles.check(*args)
        for args in (
            (115, 422, 5, 7),
            (115, 439, 5, 7),
            (1, 5, 2, 3),
            (139, 4726, 7, 11),
        )
    ]
    need(
        [r['inverse_histories_checked'] for r in rows] == [704, 946, 690, 863],
        'cycle fixture coverage',
    )
    sharp = endpoint_cycles.sharp_e9()
    need(sharp['histories_checked'] == 4028, 'sharp cycle fixture coverage')
    return {'cycles': rows, 'sharp': sharp}


def inverse_recurrence():
    direct = [inverse_enumeration.check(h) for h in range(1, 5)]
    need(
        [r['native_words'] for r in direct] == [15, 220, 3876, 65780],
        'complete direct word domains',
    )
    rows = {}
    for name, params, depths, floor in (
        ('ge', {}, range(1, 5), '-10/17'),
        ('e9', dict(h=2, b=3, d=0, A=2, C=-5), range(1, 5), '3'),
        ('e2187', dict(h=7, b=11, d=0, A=1, C=-34), (1,), '36'),
    ):
        for t in depths:
            row = inverse_thresholds.run(t, **params)
            need(row['worst_floor'] == floor, 'unrestricted inverse floor')
            rows[f'{name}_{t}'] = row
            inverse_thresholds.value.cache_clear()
    return {'direct': direct, 'prefixes': rows}


def bounded_history_tests():
    rows, hybrids = {}, []
    for name, params, depths, minimum in (
        ('ge', {}, range(1, 5), '17/2'),
        (
            'e9',
            dict(h=2, b_clock=3, digit_offset=0, anchor_a=2, anchor_c=-5),
            range(1, 5),
            '2',
        ),
        (
            'e2187',
            dict(h=7, b_clock=11, digit_offset=0, anchor_a=1, anchor_c=-34),
            (1, 2),
            '1/2',
        ),
    ):
        for t in depths:
            row = bounded_histories.run(t, **params)
            need(
                row['max_min_slope'] == minimum,
                'bounded-slope complete history optimum',
            )
            rows[f'{name}_{t}'] = row
            if name == 'ge':
                bills = {
                    s: max(F(floor), hybrid_bills.periodic_floor(tuple(map(int, s)))[0])
                    for s, floor in row['maximum_floors'].items()
                }
                expected = F(21, 115) if t < 4 else F(87377311, 2263545)
                need(min(bills.values()) == expected, 'hybrid original-source floor')
                hybrids.append({s: str(v) for s, v in bills.items()})
    return {'histories': rows, 'hybrid': hybrids}


def complete_dyadic_tests():
    result = {}
    for name, limit, params in (
        ('ge', 7, {}),
        ('e9', 14, dict(G=3, h=2, b=3, d=0, A=2, C=-5)),
    ):
        count = 0
        for t in range(1, limit + 1):
            dyadic_crossing.cross.cache_clear()
            for bits in product((0, 1), repeat=t):
                need(
                    dyadic_crossing.check(bits, **params) is None,
                    'complete finite threshold test',
                )
                count += 1
        need(count == 2 ** (limit + 1) - 2, 'all finite prefixes tested')
        result[name] = {'through_length': limit, 'words': count}
        dyadic_crossing.cross.cache_clear()
        gc.collect()
    return result


def exact_witnesses():
    data = json.loads((ASSETS / 'endpoint_witnesses.json').read_text())
    need(len(data['closure']) == 4, 'four closure witnesses')
    for number, bit, word in data['closure']:
        x = F(number)
        need(dyadic_safety.safe(x), 'safe starting dyadic')
        a, c = affine(word)
        need(a / 2 + c == (9 * x + 5 + 2 * bit) / 8, 'unsafe image identity')
    W, V = data['no_consecutive_even']
    need('00' not in W and W.count('1') == 20, 'no consecutive even input')
    aw, cw = affine(W)
    av, cv = affine(V)
    need(av * F(3, 8) == aw and av * F(3, 8) + cv == cw, 'changed native history')
    B = int(cw * 2 ** len(W))
    residue = (-B * pow(3 ** W.count('1'), -1, 2 ** len(W))) % 2 ** len(W)
    for lift in (0, 1):
        y = F(residue + lift * 2 ** len(W))
        need(actual(V, F(3, 8) * (y + 1)) == actual(W, y), 'no-00 full cylinder')
    for n in range(1, 12):
        for bits in product('01', repeat=n):
            w = ''.join(bits)
            H = w.count('1')
            _, c = affine(w)
            need(c * 2**n / 3**H <= (F(2**n, 6) if H else 0), 'native offset bound')
    S, V = data['terminal_input'], data['terminal_output']
    expand = lambda bits: ''.join('110' if b == '0' else '101' for b in bits)
    a, c = affine(expand(S))
    av, cv = affine(V)
    need(len(S) == 16 and av == a and av * 4 + cv == c, 'positive carry base identity')
    # Reconstruct the signed carry from every transition, not only its endpoint.
    s, carry = 0, 0
    for row in data['carry_path']:
        bit, word = row['bit'], row['word']
        H = word.count('1')
        B = signed_carries.offset(word)
        K, J = max(s, 0) + 2, max(-s, 0) + H
        numerator = 3 ** max(s, 0) * (5 + 2 * bit) + 8 * carry - 3 ** max(-s, 0) * B
        need(numerator % 3 ** min(K, J) == 0, 'carry divisibility')
        s, carry = K - J, numerator // 3 ** min(K, J)
        need(list(row['state'])[:2] == [s, carry], 'literal carry transition')
    need((s, carry) == (0, 4), 'terminal carry')
    floors = []
    for k in range(7):
        bits, word = '0' * (3 * k) + S, '0' * (3 * k) + '1' * (6 * k) + V
        t = len(bits)
        a, c = affine(expand(bits))
        av, cv = affine(word)
        need(a == av and av * (5 - 8**k) + cv == c, 'pumping affine identity')
        need(len(word) == 3 * t and word.count('1') == 2 * t, 'pumping native profile')
        residue, offset = source(bits, 9, 8, 0)
        if k == 1:
            need(residue == 42138758098452480, 'original 19-symbol residue')
        for lift in (0, 1):
            g = residue + lift * 8**t
            need(
                actual(word, 2 * g - 8**k) == F(2 * (9**t * g + offset), 8**t) - 5,
                'pumped original cylinder',
            )
        floors.append(str(F(8**k + 1, 2)))
    thue = ''.join(str(n.bit_count() % 2) for n in range(4096))
    need('000' not in thue and '111' not in thue, 'formal occurrence fixture')
    r, K = F(243, 128), 9
    need(
        r**16 > 128 and F(32 * K + 96, 2**K) == F(3, 4), 'repetition counting constants'
    )
    periodic = [periodic_windows.test(bits) for bits in data['periodic_test_codes']]
    need(
        [bool(row['violations']) for row in periodic] == [False, True, False, False],
        'complete retained repetition windows',
    )
    # Real pinning must use the affine image of the prefix shadow, not c alone.
    need(
        abs(-F(211, 115) - 6) > F(17, 2) * F(128, 243) ** 4 / 115,
        'incorrect real-center counterexample',
    )
    need(F(1, 115) < F(153, 16) * F(128, 243) / 115, 'opposite parity shadow spacing')
    need(
        [affine(w)[1] * 128 for w in ('1011011', '0111110')] == [421, 422],
        'native opposite parity offsets',
    )
    return {'pumped_floors': floors, 'closure': data['closure'], 'periodic': periodic}


def carry_search_tests():
    params = dict(
        ge=dict(h=5, b=7, d=106, A=17, C=12, G=0),
        e9=dict(h=2, b=3, d=0, A=2, C=-5, G=3),
        e2187=dict(h=7, b=11, d=0, A=1, C=-34, G=36),
    )
    out = {}
    for name, avoid, count in (('ge', False, 1707), ('e9', True, 5914)):
        row = signed_carries.search(**params[name], avoid_triples=avoid)
        need(
            row['states'] == count and row['target'] is None,
            'finite equal-length carry rectangle',
        )
        out[f'signed_{name}'] = row
    for name, avoid, count in (('ge', False, 3124), ('e9', True, 10700)):
        row = mixed_carries.search(**params[name], avoid_triples=avoid)
        need(
            row['states'] == count and row['target'] is None,
            'finite variable-length carry rectangle',
        )
        out[f'mixed_{name}'] = row
    row = signed_carries.search(**params['e2187'])
    w = row['witness']
    need(
        (w['bits'], w['word'], w['u'], w['c'], w['floor'], w['original_residue'])
        == ('10', '0000000111011111011100', 27, -975, '976/27', 1958109),
        '2187/2048 source witness',
    )
    out['signed_e2187'] = row
    return out
