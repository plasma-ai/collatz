"""Construct odd-grid lifts from independently checked retained finite images."""

from fractions import Fraction as F
from math import gcd, lcm, log2

from flint import fmpq, fmpq_mat, fmpz_mat

from .checks import require
from .finite import (combine, common_image, data, integer_partials, kernel,
                     pullback, record, row_kernel, shorten)
from .words import affine, orbit_tape, valuation


def coordinates(basis, vector):
    if not basis:
        require(not any(vector), 'zero-dimensional nullspace compatibility')
        return []
    gram = [[sum(x*y for x, y in zip(a, b)) for b in basis] for a in basis]
    rhs = [[sum(x*y for x, y in zip(a, vector))] for a in basis]
    def matrix(rows):
        return fmpq_mat([[fmpq(F(x).numerator, F(x).denominator)
                          for x in row] for row in rows])
    solution = matrix(gram).solve(matrix(rhs))
    result = [F(int(solution[i, 0].numerator), int(solution[i, 0].denominator))
              for i in range(len(basis))]
    require(combine(basis, result) == list(vector), 'exact rational coordinates')
    return result


def case_data(case):
    blocks = [[int(v) for v in word] for word in case['blocks']]
    prefix = [int(v) for v in case['prefix']]
    require(len(blocks) == case['r'], 'retained finite block coverage')
    d = data(blocks, case['ell'], case['odd'], case['a'], case['b'])
    if case['source'] is not None:
        word = prefix+[v for block in blocks for v in block]
        actual, _ = orbit_tape(case['source'], len(word), case['a'], case['b'])
        require(word == actual, 'retained word is the one declared integer history')
    if case['label'] == 'tm23':
        atoms = [[1]*(2+j.bit_count() % 2)+[0] for j in range(2*case['r'])]
        expected = [atoms[j]+atoms[j+1] for j in range(0, len(atoms), 2)]
        require(blocks == expected and not prefix, 'exact Thue--Morse depth input')
    return d, prefix


def odd_lift(case, prime):
    d, prefix = case_data(case)
    p, r, source = case['p'], case['r'], case['source']
    basis = kernel(d, p, r)
    qstar = case['cone_point']
    require(all(isinstance(x, int) for x in qstar), 'retained integer cone point')
    known = pullback(record(qstar, d, p, r, source), prefix, d['a'], d['b'])
    target = list(map(int, case['target']))
    require(target == [known['A'], known['B']], 'input image independently recomputed')
    require(target[0] > 0 and target[1] >= 0 and gcd(*target) == 1,
            'primitive positive input image')
    partial_star = integer_partials(qstar, d['alpha'])
    require(min(partial_star) >= 0 and partial_star[-1] > 0,
            'input point lies in useful cone')
    rows = list(zip(*[integer_partials(q, d['alpha']) for q in basis]))
    zeros = [i for i, x in enumerate(partial_star) if x == 0]
    face_coordinates = row_kernel([rows[i] for i in zeros], len(basis))
    face = shorten([combine(basis, z) for z in face_coordinates])
    ustar = coordinates(face, qstar)
    require(all(x.denominator == 1 for x in ustar), 'saturated cone-face membership')
    pairs, precision = common_image(face, d, p, r, prefix)
    image = fmpz_mat(pairs)
    hnf, transform = image.hnf(transform=True)
    require(hnf == transform*image and abs(int(transform.det())) == 1,
            'exact unimodular image HNF')
    indices = [i for i in range(len(face)) if any(hnf[i, j] for j in range(2))]
    require(len(indices) in (1, 2), 'nonzero image rank')
    i = indices[0]
    x = F(target[0], int(hnf[i, 0]))
    particular = [x*int(transform[i, t]) for t in range(len(face))]
    if len(indices) == 2:
        j = indices[1]
        require(hnf[j, 0] == 0 and hnf[j, 1] != 0, 'triangular rank-two image basis')
        y = (target[1]-x*int(hnf[i, 1]))/int(hnf[j, 1])
        particular = [v+y*int(transform[j, t]) for t, v in enumerate(particular)]
    else:
        require(x*int(hnf[i, 1]) == target[1], 'rank-one image compatibility')
    twos = valuation(lcm(*(v.denominator for v in particular)))
    scale = 2**twos
    target = [scale*v for v in target]
    particular = [scale*v for v in particular]
    require(lcm(*(v.denominator for v in particular)) % 2 == 1,
            'particular preimage has only odd denominators')
    require([sum(pair[j]*u for pair, u in zip(pairs, particular))
             for j in range(2)] == target, 'exact particular image')
    star_image = [sum(pair[j]*u for pair, u in zip(pairs, ustar)) for j in range(2)]
    factor = star_image[0]/target[0]
    require(factor > 0 and star_image[1] == factor*target[1],
            'same target ray in relative interior')
    ustar = [v/factor for v in ustar]
    null = row_kernel([[pair[j] for pair in pairs] for j in range(2)], len(face))
    theta = coordinates(null, [x-y for x, y in zip(ustar, particular)])
    require(prime in (3, 5), 'declared odd approximation grid')
    for power in (0, 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
        denominator = prime**power
        rounded = []
        for v in theta:
            value = v*denominator
            nearest = (2*value.numerator+value.denominator)//(2*value.denominator)
            rounded.append(F(nearest, denominator))
        correction = combine(null, rounded) if null else [F(0)]*len(particular)
        u = [x+y for x, y in zip(particular, correction)]
        q = combine(face, u)
        multiplier = lcm(*(v.denominator for v in q))
        require(multiplier % 2 == 1, 'odd denominator clearing')
        integral = [int(v*multiplier) for v in q]
        pp = integer_partials(integral, d['alpha'])
        if min(pp) < 0 or pp[-1] <= 0:
            continue
        require(all(pp[i] == 0 for i in zeros), 'exact cone face equalities')
        require([sum(pair[j]*v for pair, v in zip(pairs, u))
                 for j in range(2)] == target, 'odd-grid image preservation')
        result = pullback(record(integral, d, p, r, source), prefix, d['a'], d['b'])
        require([result['A']*scale, result['B']*scale] == target,
                'primitive original image after lifting')
        require(result['precision'] >= precision-twos,
                'lifting retains precision with explicit dyadic loss')
        word = prefix+[v for block in d['blocks'] for v in block]
        A0, B0, modulus = affine(word, d['a'], d['b'])
        seed = (-B0*pow(A0, -1, modulus)) % modulus if source is None else source
        value = result['A']*seed+result['B']
        require(value == 0 or valuation(value) >= result['precision'],
                'lifted full-prefix binary divisibility')
        if source is not None and source >= 1:
            require(F(2)**(precision-twos) <= source*(result['A']+result['B']),
                    'lifted actual-source height cap')
        return dict(label=case['label'], r=r, grid_prime=prime, grid_power=power,
                    face_dimension=len(face), image_rank=len(indices),
                    dyadic_loss=twos, guaranteed_precision=precision-twos,
                    guaranteed_surplus=precision-twos-log2(sum(target)//scale),
                    actual_surplus=result['precision']-log2(result['A']+result['B']))
    raise ValueError('odd-grid lift failed within the declared finite search domain')
