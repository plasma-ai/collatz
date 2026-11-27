"""Exact finite obligations; no stored success output is consumed."""

import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from .model import (
    EVIDENCE, THRESHOLDS, actual_cycle, closure, cylinder, first_empty_prefix,
    load_module, need, prepare, rational_values, residue, scan,
)


def words():
    return json.loads((EVIDENCE / 'assets/packing_words.json').read_text())


def fixtures():
    return json.loads((THRESHOLDS / 'evidence/assets/closure_words.json').read_text())


def native():
    graph_module = load_module(
        'ordered_capacity_graph', THRESHOLDS / (
            'rank_lifts/mixed_residual_area/cyclic_intervals/'
            'unit_cuts/evidence/util/graph.py'
        )
    )
    counts, native_counts = [], []
    for d in [1 << j for j in range(8)]:
        vertices, edges = graph_module.graph(d)
        count = native_count = 0
        for source in vertices:
            if source >= 4 * d:
                continue
            for target, exponent in edges[source].items():
                if target >= 4 * d:
                    continue
                defect = (1 << exponent) * target - 3 * source - 1
                need(defect >= 0 and defect % (12 * d) == 0, 'nonnegative carry')
                count += 1
                native_count += defect == 0
            raw = 3 * source + 1
            exponent = (raw & -raw).bit_length() - 1
            target = raw >> exponent
            if 7 <= target < 4 * d and target != source:
                need(edges[source].get(target) == exponent, 'native least label')
        counts.append(count)
        native_counts.append(native_count)
    need(counts == [0, 0, 2, 7, 23, 66, 133, 361], 'complete restricted graphs')
    need(native_counts == [0, 0, 1, 6, 13, 31, 66, 136], 'native row counts')


def packing():
    records = words()
    need(len(records) == 6, 'six retained words')
    depths = []
    for number, record in enumerate(records):
        word = list(map(int, record['word']))
        need((len(word), sum(word)) == (record['K'], record['E']), 'word budgets')
        values = rational_values(word)
        need(min(values) >= 7 and values[0].denominator > 1, 'noninteger positive source')
        cores = []
        for left, right in combinations(values, 2):
            difference = abs(left - right)
            need(gcd(difference.denominator, 6) == 1, 'denominator prime to six')
            cores.append(F(closure.core(difference.numerator), difference.denominator))
        need(min(cores) >= 1, 'all-pair dyadic and ternary packing')
        empty = first_empty_prefix(word, values)
        depths.append(empty['depth'])
        if number == 0:
            need(min(cores) == F(743267488705703647, 420491770248316829), 'first pair core')
            need(empty == dict(depth=5, phase=34, residue=139637, modulus=262144,
                               lower=165, upper=88767), 'anchored separating certificate')
    need(depths == [5, 7, 10, 10, 13, 19], 'first empty anchored depths')


def inversions():
    records = fixtures()
    for name, depth, left, right, expected, overlap_counts in [
        ('patch306', 5, 12, 301, (263, 257), (0, 183)),
        ('bridge1277', 10, 21, 22, (198877031, 177383195), (37, 885)),
    ]:
        data = prepare(records[name]['word'])
        need(data['rotation'] == 0, 'retained record phase')
        cells = [cylinder(data, i, depth, depth) for i in range(len(data['word']))]
        need(all(cell['count'] for cell in cells), 'every individual cylinder inhabited')
        lcell, rcell = cells[left], cells[right]
        expected_cells = (
            [(20, 809563, 263, 124416, 7), (25, 840538, 257, 995328, 1)]
            if name == 'patch306' else
            [(2571, 265554542, 198877031, 241864704, 1),
             (3857, 398331814, 177383195, 241864704, 1)]
        )
        for cell, expected_cell in zip((lcell, rcell), expected_cells):
            need(tuple(cell[key] for key in ('lower', 'upper', 'residue', 'modulus', 'count'))
                 == expected_cell, 'displayed full cylinder certificate')
        need(data['numerators'][left] < data['numerators'][right], 'actual source order')
        need((lcell['least'], rcell['least']) == expected, 'exact inversion values')
        need(rcell['count'] == 1 and lcell['least'] > rcell['least'], 'forced inversion')
        need(not scan(data, depth, depth)['feasible'], 'ordered rejection')
        choices = [cell['least'] for cell in cells]
        forced = nonzero = 0
        hn, hd = data['height_num'], data['height_den']
        for i, (a, _, s) in enumerate(data['rows']):
            exponent = data['word'][i]
            defect = (1 << exponent) * choices[(i + 1) % len(choices)] - 3 * choices[i] - 1
            modulus = cells[i]['modulus']
            need(defect % modulus == 0, 'overlap row divisibility')
            if i + 1 < len(choices):
                numerator, denominator = 3 * a * (hn - hd), hd << s
            else:
                numerator, denominator = (1 << exponent) * (hn - hd), hd
            need(abs(defect) * denominator < numerator, 'strict transported row bound')
            if modulus * denominator >= numerator:
                forced += 1
                need(defect == 0, 'size-forced exact row')
            nonzero += defect != 0
        need((forced, nonzero) == overlap_counts, 'specified independent row counts')


def fixed():
    data = prepare([1] * 6475 + [2] * 9126)
    result = scan(data, 5, 5, complete=True)
    need(result['feasible'], 'complete fixed-depth ordered assignment')
    choices, word = result['assignment'], data['word']
    order = data['order']
    need(all(choices[i] < choices[j] for i, j in zip(order, order[1:])), 'full strict order')
    for i, value in enumerate(choices):
        cell = cylinder(data, i, 5, 5)
        need(cell['lower'] <= value <= cell['upper'], 'transported interval')
        need((value - cell['residue']) % cell['modulus'] == 0, 'largest joint cylinder')
        for forward in range(1, 6):
            for backward in range(1, 7 - forward):
                r, modulus = residue(word, i, forward, backward)
                need((value - r) % modulus == 0, 'same assignment for every budget-six window')
    defects = [(1 << word[i]) * choices[(i + 1) % len(word)] - 3 * choices[i] - 1
               for i in range(len(word))]
    need(sum(defect != 0 for defect in defects) == 11121, 'nonzero literal rows')
    denominator = data['denominator']
    need(F(data['numerators'][0], denominator).denominator > 1, 'noninteger source')
    need(data['height_num'] // data['height_den'] == 285820186, 'height floor')
    need(data['budget'] == 31, 'exact height budget')
    failure = scan(data, 10, 10)['failure']
    need(failure == dict(rank=5, phase=15598, previous=526215167, chosen=1247114881),
         'higher fixed-depth rank rejection')
    values = sorted(data['numerators'])
    excesses = [(values[0] - 3 * denominator) // 2]
    excesses += [(right - left) // 2 - denominator for left, right in zip(values, values[1:])]
    need(min(excesses) // denominator == 5623, 'minimum rational rank excess')
    for d in [1 << j for j in range(9)]:
        need(all(a >= denominator * (a * pow(denominator, -1, 12 * d) % (12 * d))
                 for a in excesses), 'original rank floors')
    for d in [1 << j for j in range(10)]:
        reference, total, strict = None, 0, False
        for a in excesses[:64]:
            total += a
            quotients = []
            for modulus in (2 * d, 3 * d):
                r = total * pow(denominator, -1, modulus) % modulus
                quotients.append((total - denominator * r) // modulus)
            q2, q3 = quotients
            if reference is None and (q2 or q3):
                reference = (q2, q3)
            elif reference is not None and q2 * reference[1] != q3 * reference[0]:
                strict = True
                break
        need(strict, 'two prefix coordinates certify strict residual area')


def supplier():
    records = fixtures()
    inputs = [records[key]['word'] for key in ('coarse37', 'patch306', 'bridge1277')]
    inputs += [list(map(int, record['word'])) for record in words()]
    inputs += [[1] * 127 + [2] * 179, [1] * 6475 + [2] * 9126]
    need(len(inputs) == 11, 'eleven core hard instances')
    for word in inputs:
        data = prepare(word)
        budget = data['budget']
        need(not scan(data, budget // 2, budget - budget // 2)['feasible'], 'balanced rejection')
        need(not scan(data, budget - 1, budget - 1)['feasible'], 'joint-budget rejection')
    bridges = json.loads((EVIDENCE / 'assets/bridge_words.json').read_text())
    need(len(bridges) == len({row['word'] for row in bridges}) == 75, 'distinct bridge coverage')
    for row in bridges:
        word = list(map(int, row['word']))
        need((len(word), sum(word)) == (row['K'], row['E']), 'bridge word budgets')
        data = prepare(word)
        need(min(data['numerators']) > data['denominator'], 'bridge values above one')
        budget = data['budget']
        need(not scan(data, budget // 2, budget - budget // 2)['feasible'], 'bridge rejection')


def controls():
    cases = [(3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17),
             (3, 5, 19), (3, 5, 23), (3, 5, 187), (3, 5, 347), (3, 59, 217)]
    for multiplier, offset, seed in cases:
        values, word = actual_cycle(seed, multiplier, offset)
        for forward, backward in [(1, 1), (5, 5), (19, 19)]:
            for phase, value in enumerate(values):
                r, modulus = residue(word, phase, forward, backward, multiplier, offset)
                need((value - r) % modulus == 0, 'literal control residue')
        if offset > 0:
            data = prepare(word, multiplier, offset)
            budget = data['budget']
            need(scan(data, budget - 1, budget - 1)['feasible'], 'positive literal control order')
        else:
            need(multiplier ** len(word) > 1 << sum(word), 'negative control expands')


def ancillary():
    """Retain the bounded context-complexity and first-contraction tests."""
    width, mask = 11, (1 << 10) - 1
    chosen = {x for x in range(1 << width) if x.bit_count() in (6, 7)}
    value = int('00011111111', 2)
    for _ in range(width):
        chosen.add(value)
        value = ((value << 1) & ((1 << width) - 1)) + (value >> (width - 1))
    adjacency = defaultdict(list)
    for edge in sorted(chosen):
        adjacency[edge >> 1].append(edge & mask)
    stack, circuit = [next(iter(adjacency))], []
    while stack:
        vertex = stack[-1]
        if adjacency[vertex]:
            stack.append(adjacency[vertex].pop())
        else:
            circuit.append(stack.pop())
    circuit.reverse()
    need(len(circuit) == len(chosen) + 1 and circuit[0] == circuit[-1], 'Euler coverage')
    word = [1 + (vertex & 1) for vertex in circuit[1:]]
    patterns = {tuple(word[(i + j) % len(word)] for j in range(width))
                for i in range(len(word))}
    need((len(word), sum(word), len(patterns)) == (803, 1273, 803), 'distinct cyclic contexts')
    need(min(rational_values(word)) > 1, 'positive simple rational context example')
    root = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
    retained = json.loads((root / (
        'wiki/theory/g0_cycles/L2184_fixed_rank_linear_core_obstruction/'
        'evidence/assets/irregular.json'
    )).read_text())['word']
    values = rational_values(retained)
    need((len(retained), sum(retained)) == (306, 485), 'retained binary budgets')
    need(3152 < min(values) < 3153 < len(retained) ** 2, 'subquadratic minimum')
    for left, right in combinations(values, 2):
        difference = abs(left - right)
        need(F(closure.core(difference.numerator), difference.denominator) >= 1,
             'retained binary pair packing')
    checked = 0
    for start in range(3, 200001, 2):
        value, power, total = start, 1, 0
        for _ in range(1000):
            raw = 3 * value + 1
            exponent = (raw & -raw).bit_length() - 1
            value, total, power = raw >> exponent, total + exponent, 3 * power
            if (1 << total) > power:
                need(value < start, 'first contracting coefficient gives finite descent')
                checked += 1
                break
        else:
            raise ValueError('first-contraction step cap exhausted')
    need(checked == 99999, 'complete finite first-contraction domain')
