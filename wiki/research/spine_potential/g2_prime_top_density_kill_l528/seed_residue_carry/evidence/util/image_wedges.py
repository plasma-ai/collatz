"""Check exact projected wedges, global in-wedge minima and retained lifts.

The discovery optimizer is unnecessary: endpoint polynomials certify the
whole wedge by convexity, and the two height counts certify the minimum.
"""

import json
import random
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat

from .checks import require
from .counting import count_pairs, first_tests
from .finite import common_image, data, integer_partials, kernel, pullback, record
from .lifting import coordinates
from .words import affine, orbit_tape, valuation


def witness(row):
    w = row['witness']
    blocks = [[int(v) for v in word] for word in w['blocks']]
    prefix = [int(v) for v in w['prefix']]
    require(len(blocks) == w['r'] == row['r'], 'full wedge block domain')
    d = data(blocks, w['ell'], w['odd'], w['a'], w['b'])
    source = None if w['n'] is None else int(w['n'])
    A0, B0, q0 = affine(prefix, w['a'], w['b'])
    local = None if source is None else (A0*source+B0)//q0
    if source is not None:
        word = prefix+[v for block in blocks for v in block]
        actual, _ = orbit_tape(source, len(word), w['a'], w['b'])
        require(actual == word, 'wedge input is the declared actual history')
    basis = kernel(d, w['p'], w['r'])
    pairs, precision = common_image(basis, d, w['p'], w['r'], prefix)
    matrix = fmpz_mat(pairs)
    hnf, transform = matrix.hnf(transform=True)
    require(hnf == transform*matrix and abs(int(transform.det())) == 1,
            'wedge image HNF with unimodular transformation')
    rows = [[int(x) for x in row] for row in hnf.tolist() if any(row)]
    require(len(rows) == 2 and rows[1][0] == 0, 'rank-two triangular image')
    h11, h12, h22 = rows[0][0], rows[0][1], rows[1][1]
    require([h11, h12, h22] == list(map(int, w['hnf'])), 'reconstructed image index')
    require(h11 % 2 == 1, 'odd first image pivot')
    N = valuation(h22)
    q = 2**N
    phase = (-h12*pow(h11, -1, q)) % q
    require(phase == int(w['local_residue']) and N == row['local_index2'],
            'complete odd-local image congruence')
    require(precision == row['precision'], 'uniform precision distinct from index')
    lo, hi = F(row['lo']), F(row['hi'])
    require(0 <= lo < hi, 'nonempty positive wedge')
    for poly, slope in zip(w['endpoint_Q'], (lo, hi)):
        poly = list(map(int, poly))
        rec = pullback(record(poly, d, w['p'], w['r'], local), prefix, w['a'], w['b'])
        require(rec['cone'] and rec['A'] > 0 and F(rec['B'], rec['A']) == slope,
                'endpoint polynomial certifies its projected slope')
        parts = integer_partials(poly, d['alpha'])
        basis_parts = [integer_partials(v, d['alpha']) for v in basis]
        require(all(value > 0 or all(v[i] == 0 for v in basis_parts)
                    for i, value in enumerate(parts)), 'relative-interior endpoint')
    target = tuple(map(int, row['raw_target']))
    A, B = target
    H = A+B
    require(A > 0 and lo*A <= B <= hi*A and (phase*A+B) % q == 0,
            'selected image in the certified wedge and arithmetic class')
    require(count_pairs(H-1, lo, hi, phase, q) == 0 and
            count_pairs(H, lo, hi, phase, q) > 0, 'global in-wedge minimum')
    poly = list(map(int, w['Q']))
    coords = coordinates(basis, poly)
    require(all(c.denominator == 1 for c in coords), 'integer kernel preimage')
    image = [sum(c*v[j] for c, v in zip(coords, pairs)) for j in range(2)]
    scale = image[0]/A
    require(scale > 0 and scale.denominator == 1 and scale.numerator % 2 and
            image[1] == scale*B, 'retained lift has only odd image multiplier')
    rec = pullback(record(poly, d, w['p'], w['r'], local), prefix, w['a'], w['b'])
    content = gcd(A, B)
    require(rec['cone'] and (rec['A'], rec['B']) == (A//content, B//content),
            'primitive target preserved by the cone lift')
    require(rec['precision'] >= precision-valuation(content), 'all binary losses charged')
    gain = F(2)**rec['precision']/(rec['A']+rec['B'])
    base = F(B0, A0)+F(q0, A0)*d['sums'][w['r']-w['p']]
    require(F(rec['B'], rec['A']) >= base, 'earliest forcing gives image slope bound')
    if source is not None:
        require(gain <= (source+base)/(1+base), 'refined original-source cap')
        first_A = q//(source+lo)
        require(source > 1 and target == (first_A, q-source*first_A),
                'actual minimum agrees with the source-phase formula')
    return dict(label=row['label'], r=w['r'], uniform_precision=precision,
                image_index_valuation=N, primitive=rec,
                surplus=log2(gain.numerator)-log2(gain.denominator))


def bit_tests():
    rng = random.Random(47033)
    for _ in range(500):
        N = rng.randrange(1, 7)
        q = 2**N
        phase = rng.randrange(q)
        lo = F(rng.randrange(5), rng.randrange(1, 5))
        hi = lo+F(rng.randrange(1, 5), rng.randrange(1, 5))
        H = rng.randrange(1, 45)
        def odd_count(h, r, modulus):
            return (count_pairs(h, lo, hi, r, modulus)-
                    count_pairs(h//2, lo, hi, r % (modulus//2), modulus//2))
        direct = sum(1 for A in range(1, H+1) for B in range(H-A+1)
                     if (A % 2 or B % 2) and lo*A <= B <= hi*A and
                     (phase*A+B) % q == 0)
        require(odd_count(H, phase, q) == direct, 'odd-primitive wedge subtraction')
        require(direct == odd_count(H, phase, 2*q)+odd_count(H, phase+q, 2*q),
                'exact partition between the two next source bits')
    require(count_pairs(6, F(4), F(6), 3, 8) == 1 and
            count_pairs(6, F(4), F(6), 3, 16) == 0 and
            count_pairs(6, F(4), F(6), 11, 16) == 1,
            'source-three zero-bit child loses the sole short image')
    for source in (1, 3, 27):
        for N in (10, 14, 18):
            q = 2**N
            H = q//(2*(source+1))
            require(count_pairs(H, F(0), F(1), source, q) == 0,
                    'fixed-source area/index counterexample')
    return dict(split_tests=500, zero_bit_counterexample=[1, 5])


def critical_tests():
    inputs = json.loads((Path(__file__).resolve().parents[1]/'assets'/'critical_words.json').read_text())
    words = {row['label']: row['depth_choices'] for row in inputs if 'depth_choices' in row}
    output = []
    for row in inputs:
        if 'depth_choices' in row:
            require(len(row['depth_choices']) == 2048 and set(row['depth_choices']) <= {'1', '2'},
                    'explicit critical depth choices')
            numerator, denominator = (0, 1) if row['label'] == 'bounded_multiplier' else (9, 10)
            multiplier = F(1)
            greedy = []
            for j in range(1, 2049):
                target = F(100+j, 100)**numerator
                depth = 1
                candidate = multiplier*F(3, 4)
                if candidate**denominator < target:
                    depth = 2
                    candidate *= F(3, 2)
                require(target <= candidate**denominator < F(3, 2)**denominator*target,
                        'critical multiplier comparison uses exact powers')
                multiplier = candidate
                greedy.append(str(depth))
            require(all(sorted(greedy[j:j+2]) == sorted(row['depth_choices'][j:j+2])
                        for j in range(0, 2048, 2)), 'retained word is an allowed mixed-pair swap')
            continue
        depths = list(map(int, words[row['label']][:2*row['r']]))
        atoms = [[1]*v+[0] for v in depths]
        blocks = [atoms[2*j]+atoms[2*j+1] for j in range(row['r'])]
        require([''.join(map(str, w)) for w in blocks] == row['blocks'],
                'critical cone uses the same retained depth sequence')
        d = data(blocks, *row['gauge'])
        rec = record(list(map(int, row['Q'])), d, row['p'], row['r'])
        require(rec['cone'] and [rec['A'], rec['B']] == list(map(int, row['image'])) and
                rec['precision'] == row['primitive_precision'], 'critical finite cone image')
        gain = F(2)**rec['precision']/(rec['A']+rec['B'])
        require(gain > 1, 'critical fixture has a strictly positive finite surplus')
        output.append(dict(label=row['label'], r=row['r'],
                           surplus=log2(gain.numerator)-log2(gain.denominator)))
    return output


def run():
    first_tests()
    inputs = json.loads((Path(__file__).resolve().parents[1]/'assets'/'image_wedges.json').read_text())
    require(len(inputs) == 6, 'six complete wedge witnesses')
    return dict(wedges=[witness(row) for row in inputs], bits=bit_tests(), critical=critical_tests())
