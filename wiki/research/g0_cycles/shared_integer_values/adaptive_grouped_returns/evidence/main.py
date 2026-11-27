"""Exact certificates for L8690--L8694 and the grouped-return research page.

Checks six two-chart edges and seven extra groups; seven H repeat certificates
and their mixed transition; the J repeat, boundary and variable-chart identities;
two exact virtual-orbit obstructions; five full rational sources, their literal
targets and matching; one uncovered source against 35 listed charts at all cuts;
native signed/changed-forcing controls; and the complete necessary two-label hub
enumeration (2,704,156 second-loop words). Infinite families follow from the
coefficient identities in the proofs, not from sample powers. Fraction and int
arithmetic only. No independent verification tier or general source supplier.

From the repository root: uv run --no-sync python
wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/evidence/main.py
Dependencies: Python standard library and the repository tools.Checker harness.
The full check takes tens of seconds; no reduced mode. Writes no output files.
"""

from fractions import Fraction as Q
import json
from math import gcd
from pathlib import Path
from time import perf_counter

from tools import Checker, evidence_parser
from util.arithmetic import (
    at, core6, decode, normalized_orbit, orbit, padsmap, physical_word,
    self_word, source, then, word,
)
from util.census import check_two_label

ASSETS = Path(__file__).resolve().parent / 'assets'
CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def load(name):
    return json.loads((ASSETS / name).read_text())


def chart(raw):
    result = tuple(map(Q, raw))
    require(len(result) == 2 and result[0] > 0, 'increasing affine chart')
    require(all(core6(value.denominator) == 1 for value in result),
            'localized affine coefficients')
    return result


def totals(pads, target):
    length, total, _ = source(pads)
    require(all(exponent >= 1 for exponent in target), 'positive literal exponents')
    require(len(target) == length and sum(target) == total, 'source and target totals')


def identity(start, pads, end, target, label):
    require(then(padsmap(pads), end) == then(start, word(target)), label)


def repeat_certificate(base, row):
    front, loop, back = (row[key] for key in ('front', 'loop', 'back'))
    prefix, repeat, suffix = (row[key] for key in ('prefix', 'repeat', 'suffix'))
    middle = chart(row['chart'])
    identity(base, front, middle, prefix, 'repeat entry identity')
    identity(middle, loop, middle, repeat, 'repeat loop identity')
    identity(middle, back, base, suffix, 'repeat exit identity')
    totals(loop, repeat)
    totals(front + back, prefix + suffix)
    for power in (0, 1, 2, 13):
        identity(base, front + loop * power + back, base,
                 prefix + repeat * power + suffix, 'sample checks temporal convention')


def two_chart():
    data = load('two_chart.json')
    charts = {name: chart(raw) for name, raw in data['charts'].items()}
    require(len(data['edges']) == 6 and len(data['groups']) == 7, 'two-chart certificate domains')
    require({tuple(row['pads']) for row in data['groups']} == {
        (2, 0, 0, 0, 0, 1), (2, 0, 0, 0, 0, 2), (2, 1, 1, 2, 0, 4),
        (2, 1, 2, 1, 0, 4), (2, 1, 2, 1, 1, 3), (4, 0, 0, 0, 0, 1),
        (4, 0, 0, 0, 0, 2),
    }, 'all seven claimed B groups are present')
    require({(r['start'], r['padding']) for r in data['edges']} ==
            {(state, padding) for state in ('A', 'B') for padding in (0, 1, 5)},
            'all two-chart transitions present')
    clock = {'A': 1, 'B': 0}
    for row in data['edges']:
        start, end, padding, target = (row[key] for key in ('start', 'end', 'padding', 'word'))
        require(end == ('A' if padding == 0 else 'B'), 'state follows padding label')
        identity(charts[start], [padding], charts[end], target, 'two-chart edge identity')
        require(len(target) == padding + 4 and
                sum(target) == padding + 8 + clock[start] - clock[end], 'edge clocks telescope')
    for row in data['groups']:
        identity(charts['B'], row['pads'], charts['B'], row['word'], 'additional B group identity')
        totals(row['pads'], row['word'])
    require(all(at(value, 5) > 1 for value in charts.values()), 'two-chart positive anchors')
    for first in (2, 4):
        for last in (1, 2):
            require(self_word(charts['B'], [first] + [0] * 5 + [last]) is None,
                    'five-zero extrapolation fails')
    print('Two-chart edges and seven joined groups checked.')


def repeated_groups():
    data = load('repeated_groups.json')
    base = chart(data['chart'])
    require(len(data['base']) == 5 and len(data['repeats']) == 7, 'H certificate domains')
    require({tuple(row['pads']) for row in data['base']} ==
            {(3,), (3, 1), (3, 2), (3, 1, 2), (3, 1, 4)}, 'all H boundary cases')
    require({tuple(tuple(row[key]) for key in ('front', 'loop', 'back'))
             for row in data['repeats']} == {
        ((3, 0), (0, 0, 0), (4,)), ((3, 0, 0, 0), (0, 0, 0), (4,)),
        ((3, 1, 1), (1,), ()), ((3, 1, 1), (1,), (2,)),
        ((3, 1, 1), (1,), (4,)), ((3, 2), (2,), ()),
        ((3, 0, 0, 0), (0, 0, 0), (1,)),
    }, 'all seven claimed H families are present')
    for row in data['base']:
        identity(base, row['pads'], base, row['word'], 'short H group identity')
        totals(row['pads'], row['word'])
    for row in data['repeats']:
        repeat_certificate(base, row)
    charts = {'H': base, 'one': (Q(8062, 729), Q(-2717, 729)),
              'two': (Q(4031, 2916), Q(-3181, 2916)),
              'zero3': (Q(64496, 243), Q(-30241, 243)),
              'zero1': (Q(4031, 81), Q(-1804, 81))}
    require(len(data['mixed_edges']) == 16, 'sixteen retained H-component edges')
    for row in data['mixed_edges']:
        identity(charts[row['start']], [row['pad']], charts[row['end']], row['word'],
                 'H-component literal edge')
    prefix = [1, 1, 2, 2, 3, 1, 2, 2, 2, 1, 1, 1]
    one = [4, 2, 1, 1, 1]
    switch = [3, 1, 1, 1, 1, 6]
    two = [1, 1, 1, 1, 2, 4]
    suffix = [2, 1, 1, 1, 2]
    identity(base, [3, 1, 1], charts['one'], prefix, 'mixed entry')
    identity(charts['one'], [1], charts['one'], one, 'mixed first repeat')
    identity(charts['one'], [2], charts['two'], switch, 'mixed switch')
    identity(charts['two'], [2], charts['two'], two, 'mixed second repeat')
    identity(charts['two'], [], base, suffix, 'mixed exit')
    totals([1], one)
    totals([2], two)
    totals([3, 1, 1, 2], prefix + switch + suffix)
    require(self_word(base, [3, 1, 2, 4]) is None, 'H-boundary 3124 failure')
    length, total, constant = source([3, 1, 2, 4])
    require((length, total, base[0] * constant + base[1] * (2**total - 3**length)) ==
            (26, 42, Q(46054630730209)), '3124 exact forced numerator')
    print('Seven all-power certificates and the mixed-run supplier checked.')


def variable_padding():
    data = load('variable_padding.json')
    k, j, o = (chart(data[key]) for key in ('K', 'J', 'O'))
    identity(k, [], j, data['entry'], 'empty-source K-to-J entry')
    identity(j, [1], o, data['first_one'], 'first one')
    identity(o, [1], j, data['second_one'], 'second one')
    identity(j, [2], k, data['close_two'], 'b=2 closing boundary')
    identity(j, [1, 2], k, data['close_one_two'], '12 closing boundary')
    # The b>=3 identity is affine in t=(3/2)**(b-3).
    prefix, suffix = word([1, 1, 2]), word([2, 1])
    rho = Q(3**7, 2**11)
    require(suffix[0] * prefix[0] * j[0] == k[0] * rho, 'uniform boundary tX coefficient')
    require(suffix[0] * (prefix[0] * j[1] + prefix[1] + 1) == k[0] * rho,
            'uniform boundary t coefficient')
    require(suffix[1] - suffix[0] == k[0] / 128 + k[1], 'uniform boundary constant')
    identity(k, [], (Q(59, 24), Q(35, 24)), [1, 3, 1, 1, 2], 'K overlaps the existing 59 chart')
    require(len(data['loops']) == 3 and len(data['repeats']) == 3 and
            len(data['recoveries']) == 2, 'variable-padding certificate domains')
    require({tuple(row['pads']) for row in data['loops']} ==
            {(1, 1), (1, 4, 2, 0, 0, 3), (1, 6, 0, 0, 2, 0, 0, 3)},
            'all three claimed finite J loops')
    require({tuple(tuple(row[key]) for key in ('front', 'loop', 'back'))
             for row in data['repeats']} == {
        ((0, 0, 0, 0), (0, 0, 0), (1,)), ((0, 1, 0, 0), (0, 0, 0), (1,)),
        ((1, 0, 1), (0, 1), (1,)),
    }, 'all three claimed J repeat families')
    require({(row['padding'], tuple(row['pads'])) for row in data['recoveries']} ==
            {(4, (2, 0, 0, 3)), (6, (0, 0, 2, 0, 0, 3))}, 'actual recovery tails')
    for row in data['loops']:
        identity(j, row['pads'], j, row['word'], 'J finite loop')
        totals(row['pads'], row['word'])
    for row in data['repeats']:
        repeat_certificate(j, row)
    # E_b P_b and T_(5,3,b-3) O both equal 59(X+1)/(3*2**(b+1)).
    pre = then(o, word([5, 3]))
    require(pre == (Q(59, 144), Q(11, 144)), 'variable-chart symbolic prefix')
    require(3 * pre[0] == Q(59, 48) and 3 * pre[1] + 1 == Q(59, 48),
            'variable-chart two equal coefficients before final division')
    require(Q(7552, 256 * 3) == Q(59, 6) and Q(7552, 128) == 59,
            'variable-chart symbolic source cancellation')
    for b in (4, 5, 6, 32, 128):
        variable = (Q(7552, 3**(b + 5)), Q(-59, 3**(b + 5)))
        identity(o, [b], variable, [5, 3, b - 3], 'variable-chart convention sample')
    for row in data['recoveries']:
        b = row['padding']
        variable = (Q(7552, 3**(b + 5)), Q(-59, 3**(b + 5)))
        identity(variable, row['pads'], j, row['word'], 'actual mixed recovery')
        fullpads = [1, b] + row['pads']
        fullword = data['first_one'] + [5, 3, b - 3] + row['word']
        totals(fullpads, fullword)
        identity(j, fullpads, j, fullword, 'variable repair closes at J')
    require(at(k, 5) > 1 and at(j, 5) > 1, 'K and J positive anchors')
    for b in (3, 4, 5, 8, 32, 128):
        numerator = 361 * 3**(b - 1) - 2**(b + 5)
        require(decode(numerator, b + 2, b + 7) is None, 'odd-one direct closing failure sample')
        if b >= 4:
            n1 = (numerator - 3**(b + 1)) // 2**5
            n2 = (n1 - 3**b) // 2**3
            require(n2 - 3**(b - 1) == -2**(b - 3), 'direct-closing residual formula')
    print('Uniform large-padding boundary, J languages and variable-chart repairs checked.')


def source_fixture(row, folded):
    pads = row['pads']
    length, total, constant = source(pads)
    denominator = 2**total - 3**length
    value = Q(constant, denominator)
    physical = physical_word(pads)
    values, last = orbit(value, physical)
    require((len(pads), sum(pads), length, total) == (61, 173, 417, 661), 'source counts')
    require(last == value and len(values) == len(set(values)) == 834, 'connected least source period')
    require(min(values) > row['minimum_lower'], 'source minimum lower bound')
    require(denominator % 43 == 0 and denominator % 43**2 != 0, 'exact resonant denominator power')
    require((constant + denominator) % 258 == 0 and
            ((constant + denominator) // 258) % 43 != 0, 'missing 43 numerator power')
    q = value.denominator
    require(q.bit_length() == 652 and gcd(q, 6) == 1, 'source denominator domain')
    require(((40 * value - 3) / 43).denominator == 43 * q, 'uniform chart needs missing 43')
    require(all(v.denominator == q and v.numerator % 2 for v in values), 'one ordinary odd rational orbit')
    anchors = []
    current, position = value, 0
    for padding in pads:
        anchors.append(current)
        require(sorted((values[position], values[position + length])) == [current, 2 * current + 1],
                'actual opposite-phase shared pair')
        current = at(padsmap([padding]), current)
        position += padding + 4
    require(current == value and position == length, 'actual return closure')
    normalized = [(128 * x - 1) / 3**(pads[i - 1] + 5) for i, x in enumerate(anchors)]
    for i, padding in enumerate(pads):
        previous_power = pads[i - 1] + 4
        require(2**(padding + 8) * normalized[(i + 1) % len(pads)] ==
                3**previous_power * normalized[i] + 43, 'normalized transport keeps forcing 43')
        require(previous_power >= 4 and 3**previous_power - 2**previous_power > 43,
                'normalized single row is below the literal numerator minimum')
    require(all(v > 0 for v in normalized), 'positive normalized shared values')
    pairs = [(physical, values)]
    if folded:
        h = chart(row['chart'])
        target = row['target']
        target_values, end = orbit(at(h, value), target)
        identity(h, pads, h, target, 'closed fixture affine identity')
        totals(pads, target)
        require(end == target_values[0] and min(target_values) > 0,
                'positive closed literal target')
        require(all(v.denominator == q for v in target_values), 'target has same denominator')
        pairs.append((target, target_values))
    for letters, points in pairs:
        integers = [q * point for point in points]
        require(all(point.denominator == 1 and point.numerator % 2 for point in integers),
                'same-q clearing gives odd integers')
        require(all(3 * integers[i] + q == 2**exponent * integers[(i + 1) % len(integers)]
                    for i, exponent in enumerate(letters)), 'clearing retains full forcing q')
    return pads


def sources_and_failures():
    data = load('sources.json')
    require(len(data['folded']) == 5, 'five retained folded source fixtures')
    for row in data['folded']:
        source_fixture(row, True)
    hard = data['uncovered']
    pads = source_fixture(hard, False)
    length, total, constant = source(pads)
    require(((constant + 2**total - 3**length) // 258) % 43 == 23,
            'hard-source residue is 23 modulo 43')
    require(len(hard['charts']) == 35, 'scope of fixed-chart hard-source test')
    for row in hard['charts']:
        h = chart(row['chart'])
        require(all(self_word(h, pads[cut:] + pads[:cut]) is None for cut in range(61)),
                'listed fixed chart fails at every source block cut')
    for cut in range(61):
        b = pads[cut - 1]
        variable = (Q(7552, 3**(b + 5)), Q(-59, 3**(b + 5)))
        require(self_word(variable, pads[cut:] + pads[:cut]) is None,
                'phase-matched variable chart fails the direct whole-word fold')
    row = data['failed_variable_guess']
    length, total, constant = source(row['pads'])
    numerator = Q(118, 81) * constant + Q(13, 81) * (2**total - 3**length)
    require((length, total, numerator) == (54, 94, Q(row['numerator'])), 'failed b=8 recovery numerator')
    require(decode(numerator.numerator, length, total) is None, 'failed b=8 recovery decode')
    residual = numerator.numerator
    for index, exponent in enumerate(row['failure']['prefix']):
        residual -= 3**(length - 1 - index)
        require(residual > 0 and (residual & -residual) == 2**exponent,
                'failed recovery forced prefix')
        residual //= 2**exponent
    residual -= 3**(length - 1 - len(row['failure']['prefix']))
    require(residual == int(row['failure']['residual']) == -840233374776477820,
            'failed recovery exact negative residual')
    print('Five folded sources and the remaining 834-step rational source checked.')


def virtual_and_controls():
    # Virtual-basin failures used by the fixed-chart run-boundary discussion.
    def basin_terminal(value):
        seen = set()
        for _ in range(1000):
            require(value != -1, 'stated virtual point never enters the minus-one basin')
            if value > 0 or value == 0 or value in seen:
                return value
            seen.add(value)
            following = 3 * value + 1
            if following == 0:
                return Q(0)
            absolute = abs(following.numerator)
            exponent = (absolute & -absolute).bit_length() - 1
            require(exponent >= 1 and following.denominator % 2 == 1,
                    'virtual-basin path has a full positive division')
            value = following / 2**exponent
        raise ValueError('virtual-basin witness exceeded its finite bound')

    require(basin_terminal(Q(-937, 729)) == 0, 'G virtual point reaches zero')
    require(basin_terminal(Q(-2279, 729)) > 0 and basin_terminal(Q(-2117, 729)) > 0,
            'A and B virtual points enter the positive half-line')
    require(basin_terminal(Q(-218663, 19683)) in (Q(-5), Q(-7)), 'K zero-prelude virtual cycle')
    require(basin_terminal(Q(-493621, 59049)) == 0, 'K one-prelude virtual point reaches zero')
    k_chart = (Q(1888, 729), Q(-197, 729))
    require(at(k_chart, -1 - Q(258, 3**4)) == Q(-218663, 19683)
            and at(k_chart, -1 - Q(516, 3**5)) == Q(-493621, 59049),
            'K inverse-source virtual evaluations')
    for length, total, constant, numerator, denominator, expected_core in (
        (3, 7, 25, 63, 64, 7), (4, 8, 83, 129, 128, 43),
        (6, 12, 923, 2145, 2048, 715), (6, 13, 1819, 4641, 4096, 1547),
        (6, 16, 3635, 34221, 32768, 11407),
    ):
        offset = Q(constant - 3**length, 2**total) + 1
        require(offset == Q(numerator, denominator) and core6(offset.numerator) == expected_core,
                'virtual offset gives only the stated possible factor core')
    h2 = (Q(4031, 2916), Q(-3181, 2916))
    fixed4 = Q(-6593, 2465)
    require(at(padsmap([4]), fixed4) == fixed4 and at(h2, fixed4) == Q(-407, 85),
            'four-repeat virtual anchor')
    values, letters, start = normalized_orbit(Q(-407, 85))
    require(start == 12 and len(values) - start == 56 and sum(letters[start:]) == 100,
            'virtual four orbit exact preperiod, least period and exponent sum')
    require(56 * 12 != 100 * 8, 'virtual four repeat slope mismatch')
    fixed2 = Q(737, 295)
    e4 = (Q(7552, 3**9), Q(-59, 3**9))
    k = (Q(1888, 729), Q(-197, 729))
    require(k[0] / e4[0] == Q(27, 4), 'recovery slope forces the extra three steps and two divisions')
    require(at(padsmap([2]), fixed2) == fixed2 and at(e4, fixed2) == Q(43, 45)
            and at(k, fixed2) == Q(31, 5), 'two-repeat virtual anchors')
    values, letters, start = normalized_orbit(Q(43, 45))
    arrival = values.index(Q(31, 5))
    require(arrival == 7 and sum(letters[:arrival]) == 10 and len(values) - start == 3
            and sum(letters[start:]) == 5, 'two-repeat exact arrival and clock')
    require(5 * arrival - 3 * sum(letters[:arrival]) == 5 and 5 * 3 - 3 * 2 == 9,
            'arrival clock differs from required affine clock')
    controls = [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 5, 19),
                (3, 5, 23), (3, 5, 187), (3, 59, 133), (3, 59, 217)]
    for multiplier, forcing, initial in controls:
        current, values = initial, []
        while current not in values:
            require(len(values) < 1000, 'native control finite bound')
            values.append(current)
            next_value = multiplier * current + forcing
            require(next_value > 0 and next_value % 2 == 0, 'native forcing retained')
            exponent = (next_value & -next_value).bit_length() - 1
            current = next_value // 2**exponent
        require(current == initial, 'native control closes')
        if multiplier == 3 and len(values) % 2 == 0:
            require(all(values[(i + len(values) // 2) % len(values)] != 2 * value + forcing
                        for i, value in enumerate(values)), 'native control lacks required opposite pair')
    value, total = 27, 0
    for _ in range(16):
        next_value = 3 * value + 1
        exponent = (next_value & -next_value).bit_length() - 1
        value = next_value // 2**exponent
        total += exponent
    require(value == 593 and 2**total * (27 - value) == -1186988032,
            'ordinary transient has nonzero boundary')
    print('Virtual-repeat obstructions, nine native cycles and the 27 transient checked.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    start = perf_counter()
    try:
        two_chart()
        repeated_groups()
        variable_padding()
        sources_and_failures()
        virtual_and_controls()
        check_two_label(require)
    except (ValueError, KeyError, ZeroDivisionError) as error:
        CHECKER.check('evidence completed without invalid input', False, str(error))
        print('Evidence stopped:', error)
    print(f'Runtime: {perf_counter() - start:.1f} seconds')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
