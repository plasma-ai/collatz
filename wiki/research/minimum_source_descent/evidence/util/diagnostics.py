"""Finite source-incidence tests, with no infinite-domain inference."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

from .words import A, B, info, source
from .inverse import inverse, native_source
from .normal_form import families
from . import catalogue, negative_reservoir, positive_reservoir, zero_reservoir, switching


def need(ok, message):
    if not ok:
        raise ValueError(message)


def brute(word, residue, q, companion):
    admission = word + '1' if companion else word
    n = native_source(admission, residue, q) + 2 ** len(admission) * 3 ** q
    N, O, C = info(word)
    K = O + q
    incoming = F(3 ** O, 2 ** N)
    if companion:
        target = ''.join(A if word[i:i + 3] == A else '011' for i in range(0, N, 3))
        _, _, c = info(target)
        tau = F(3 ** O * (5 * (n + 3) // 2) + c, 2 ** N)
        incoming *= F(5, 2)
    else:
        tau = F(3 ** O * n + C, 2 ** N)
    need(tau.denominator == 1, 'brute native endpoint')
    s = 0
    while F(3 ** K, 2 ** s) > incoming:
        for bits in product('01', repeat=s):
            _, h, c = info(''.join(bits))
            if h > K or F(3 ** h, 2 ** s) <= incoming:
                continue
            numerator = 2 ** s * int(tau) - c
            if numerator > 0 and numerator % 3 ** h == 0:
                return True
        s += 1
    return False


def inverse_brute_checks():
    for word, companion in [('1101', False), ('111', False), ('10001', False),
                            (A * 3, False), (A * 3, True)]:
        for residue in range(9):
            fast = not inverse(word, residue, 2, companion=companion).get('no_hit')
            need(fast == brute(word, residue, 2, companion),
                 ('brute versus inverse', word, residue, companion))
    return 45


def run():
    result = {'brute_cells': inverse_brute_checks()}
    catalogue.selfcheck()
    cc = {}
    for K, expected in [(9, 9666), (12, 269155)]:
        cat = catalogue.catalogue(K)
        for blocks in ['AAABB' + 'A' * 20, 'AAABABBAABAAAAA']:
            bits, targets = catalogue.targets(blocks)
            least = source(bits + '1')
            need(all(F(aa * least + cc, den) > F(3, 2) ** K
                     for _, _, aa, cc, den, _ in targets),
                 'catalogue heads positive on the whole input cylinder')
        hard = catalogue.cover('AAABB' + 'A' * 20, K, cat)
        positive = catalogue.cover('AAABABBAABAAAAA', K, cat)
        need(hard['covered'] == expected and hard['equal_price_hits'] == [],
             ('bounded head catalogue', K, hard))
        need(positive['covered'] == 3 ** K, 'catalogue positive control')
        cc[K] = {'hard_count': hard['covered'], 'denominator': 3 ** K,
                 'positive_count': positive['covered']}
    result['catalogue'] = cc
    print('  diagnostics: bounded catalogues checked', flush=True)
    solved = switching.solve(['A', 'AB', 'ABB'], 3)
    need(len(solved) == 39 and all(p is not None and not 0 < p < 1
                                  for p, _ in solved), 'lookahead-three families')
    result['lookahead_three_families'] = len(solved)
    expected = [1, 5, 6, 29, 37, 174, 771, 1068, 4745, 6657]
    for q, count in enumerate(expected, 1):
        ff = [f for delta in range(q + 1) for f in families(q, delta)]
        need(len(ff) == count and all(f['residue'] != 0 for f in ff),
             ('bounded normal-form high-zero probe', q, len(ff)))
    result['normal_form_family_counts_q1_to_q10'] = expected
    samples = ['AAABBAAAAAAAAAAA', 'AAABBABAABABBABB',
               'AAABBABBABABAABA', 'AAABBBAABBAAAABB']
    common = {45, 60, 141, 159, 180, 222, 273, 303, 330, 384, 465, 507, 546, 627, 708}
    rows = []
    for i, blocks in enumerate(samples):
        word = ''.join(A if b == 'A' else B for b in blocks)
        for q in (3, 6):
            covered = set()
            for residue in range(0, 3 ** q, 3):
                for comp in (False, True):
                    row = inverse(word, residue, q, companion=comp)
                    if not row.get('no_hit'):
                        need(row['whole_cell_positive'], 'whole-cell positive inverse head')
                        covered.add(residue)
            expected_cells = set() if q == 3 else common | (
                {114, 123, 360, 615} if i == 2 else set())
            need(covered == expected_cells, ('fixed-word native incidence', blocks, q, covered))
            rows.append({'blocks': blocks, 'q': q, 'covered': sorted(covered)})
    result['fixed_word_cells'] = rows
    print('  diagnostics: four fixed-word native cell searches checked', flush=True)
    arrivals = []
    for length, q, expected_standard in [(6, 3, 8), (9, 6, 64)]:
        standard = additional = 0
        for tail in product('AB', repeat=length):
            word = ''.join(A if b == 'A' else B for b in 'AAABB' + ''.join(tail))
            if any(not inverse(word, 0, 0, companion=c).get('no_hit') for c in (False, True)):
                standard += 1
                continue
            residues = range(0, 27, 3) if q == 3 else [0]
            if any(not inverse(word, r, q, companion=c).get('no_hit')
                   for r in residues for c in (False, True)):
                additional += 1
        need(standard == expected_standard and additional == 0,
             ('finite first arrivals', length, standard, additional))
        arrivals.append({'tail_blocks': length, 'q': q, 'word_heads': standard,
                         'new_word_cylinders': additional, 'total': 2 ** length})
    result['arrivals'] = arrivals
    print('  diagnostics: finite first-arrival word tests checked', flush=True)
    samples = json.loads((Path(__file__).parents[1] / 'assets/tail_words.json').read_text())
    need(len(samples) == 62, 'declared full tail corpus')
    fixed_zero = negative = positive = 0
    negative_hits, positive_hits = [], []
    for row in samples:
        blocks = row['blocks']
        found_zero = False
        for k in range(5, len(blocks) + 1):
            word = ''.join(A if b == 'A' else B for b in blocks[:k])
            if zero_reservoir.scan(word):
                found_zero = True
                break
        fixed_zero += found_zero
        for label, module in [('negative', negative_reservoir), ('positive', positive_reservoir)]:
            hits = []
            for k in range(5, min(40, len(blocks)) + 1):
                word = ''.join(A if b == 'A' else B for b in blocks[:k])
                for comp in (False, True):
                    hits.extend(module.scan(word, comp))
                if hits:
                    break
            if hits:
                need(any(not inverse(word, 0, 0, companion=c).get('no_hit')
                         for c in (False, True)), 'reservoir hit already word-certified')
                brief = {'name': row['name'], 'blocks': blocks[:k],
                         'prices': [h['p'] for h in hits], 'q': [h['q'] for h in hits]}
                if label == 'negative':
                    negative += 1
                    negative_hits.append(brief)
                else:
                    positive += 1
                    positive_hits.append(brief)
    need((fixed_zero, negative, positive) == (0, 1, 2),
         ('formal-source-zero models', fixed_zero, negative, positive))
    result['formal_source_zero'] = {'fixed_point_hits': fixed_zero,
        'negative_cycle_hits': negative_hits, 'positive_integer_hits': positive_hits}
    return result
