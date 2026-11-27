"""Literal counterexamples and the rank-few absorption check."""

from fractions import Fraction as F
from itertools import product
import json
from math import gcd
from pathlib import Path

from . import clearing, joint
from .checks import need


def main():
    data = json.loads((Path(__file__).resolve().parents[1] /
                       'assets/primitive_words.json').read_text())
    need(len(data) == 5, 'five primitive counterexample words')
    results = []
    for record in data:
        word, q, d = record['word'], record['q'], record['d']
        z, denominator, content, determinant = clearing.reduced(word)
        need(q == denominator == determinant == 871429 and content == 1,
             'primitive denominator reconstructed from the word')
        need(d == 72619 and q == 12*d+1 and min(z) > q,
             'unit congruence and minimum above forcing')
        need(gcd(q, *z) == 1 and all(v % 2 for v in z), 'primitive odd integers')
        need(clearing.apply_A(word, z, q) == [0]*len(z), 'all literal rows')
        order, a = clearing.rank_excess(z)
        need(min(a) >= 0 and clearing.central(a, d), 'nonzero old central state')
        h = clearing.profile(z, d)
        need(h != z, 'nonzero tail')
        need(all(x >= x % (6*d) for x in a), 'all original rank floors')
        src = joint.exact_source('primitive_counter', word, 3, q)
        repaired = joint.state(src, d)
        need(repaired['joint'] == 'strict' and repaired['R'] >= 2*d,
             'the prefix repair is strict on every primitive counterexample')
        results.append(repaired)
    need([r['J'] for r in results] == [32240, 24194, 9631, 12522, 12522],
         'five exact repaired areas')
    word = [1, 1, 1, 4, 2]
    z = [323, 619, 1063, 1729, 341]
    v = [24, 36, 54, 81, 32]
    need(clearing.apply_A(word, z) == [269]*5, 'unit rational witness')
    need(clearing.apply_A(word, v) == [0, 0, 0, 269, 0], 'positive auxiliary forcing')
    need(min(z) > 269 and 3*max(v) < 269, 'auxiliary height bound')
    need(sorted(range(5), key=z.__getitem__) == sorted(range(5), key=v.__getitem__),
         'identical actual orders')
    states = 0
    for size in range(1, 5):
        for a in product(range(10), repeat=size):
            for d in (1, 2, 4):
                if sum(x >= 2*d for x in a) > 1:
                    continue
                left = [F(x//(2*d)) for x in a]
                right = [F(x//(3*d)) for x in a]
                need(joint.gram(left, right) == 0, 'rank-few quotients are dependent')
                states += 1
    need(states > 10000, 'rank-few test coverage')
    for control in clearing.controls():
        need(control['central'], 'retained congruent clearing is central')
        need(all(all(row[:3]) and row[3] == control['minY_gt_c']
                 for row in control['k_shift_invariant']),
             'residues, order, centrality and relative minimum persist')
    return {'primitive': results, 'rank_few_states': states}


def word_box():
    stats, hits = clearing.search(12, 3, 7)
    need(stats['words'] == 911100 and stats['above'] == 22611,
         'complete specified word-box coverage')
    need(stats['eligible_above'] == 16324 and stats['R_counterexamples'] == 5,
         'all eligible primitive states and old central survivors')
    need(not any(hit.get('kind') == 'ordinary' for hit in hits),
         'no ordinary source omitted by the divisor enumeration')
    survivors = []
    for hit in hits:
        if hit.get('above'):
            src = joint.exact_source('primitive_word', hit['word'], 3, hit['q'])
            state = joint.state(src, hit['d'])
            need(state['joint'] == 'strict', 'no repaired central hit in the box')
            survivors.append(state)
    need(len(survivors) == 5, 'five fully reconstructed survivors')
    return stats
