"""Exact retained witnesses and complete cylinder-cover checks.

Called by the owner's main.py. No discovery search or floating solver is used.
The pair partitions are checked from their initial affine numerator forms,
including every recorded prefix, rather than trusted as successful outputs.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, isqrt, prod
from pathlib import Path

from util.support import require


ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def read(name):
    return json.loads((ASSETS / name).read_text())


def valuation_two(n):
    if not n:
        return float('inf')
    return (abs(n) & -abs(n)).bit_length() - 1


def strip(n):
    n = abs(n)
    if not n:
        return 0
    n >>= valuation_two(n)
    while n % 3 == 0:
        n //= 3
    return n


def cyclic_values(word):
    require(bool(word) and all(isinstance(e, int) and e > 0 for e in word),
            'positive integer exponent word')
    H = gcd(*(e - 1 for e in word))
    require(H > 0, 'nonconstant unit-exponent word')
    K, E = len(word), sum(word)
    D, M = 2**E - 3**K, 2**H - 1
    require(D > 0, 'positive cyclic denominator')
    first, p3, S = 0, 3**(K-1), 0
    for e in word:
        first += p3 * 2**S * ((2**(e-1)-1)//M)
        p3 //= 3
        S += e
    values = [first]
    for e in word[:-1]:
        num = 3*values[-1] + D*((2**(e-1)-1)//M)
        require(num % 2**e == 0, 'ordinary cyclic numerator integrality')
        values.append(num//2**e)
    require(3*values[-1]+D*((2**(word[-1]-1)-1)//M) == 2**word[-1]*first,
            'exact closing numerator row')
    tau = gcd(D, first)
    require(gcd(*values) == tau and all(v > 0 for v in values),
            'positive cyclic values and common cancellation')
    return D, H, M, tau, values


def has_small_difference(values, threshold, t2, t3):
    """Exhaust every pair that could have stripped difference <= threshold.

    If neither valuation reaches t2 or t3, the removed factor is at most
    2^(t2-1)*3^(t3-1), so only that bounded ordinary-difference window matters.
    The other two families are complete congruence classes, not samples.
    """
    values = sorted(set(values))
    checked = 0
    for modulus in (2**t2, 3**t3):
        groups = defaultdict(list)
        for value in values:
            groups[value % modulus].append(value)
        for group in groups.values():
            for a, b in combinations(group, 2):
                checked += 1
                if strip(a-b) <= threshold:
                    return True, checked
    window = threshold*2**(t2-1)*3**(t3-1)
    for i, a in enumerate(values):
        j = i + 1
        while j < len(values) and values[j]-a <= window:
            checked += 1
            if strip(values[j]-a) <= threshold:
                return True, checked
            j += 1
    return False, checked


def union_failure():
    word = read('union_failure_word.json')
    D, H, M, tau, values = cyclic_values(word)
    require((len(word), sum(word), H, tau) == (15601, 24727, 2, 1),
            'union counterexample exact word cell')
    require(len(set(values)) == len(word) and M*min(values) > D,
            'primitive closed word and every unit-cycle value above one')
    require(gcd(D, 2*M) == 1, 'counterexample reduced denominator is D')
    cores = [strip(v) for v in values]
    require(M*min(cores) > D, 'all single stripped points fail')
    for label, candidates in [('raw', values), ('normalized', cores)]:
        hit, count = has_small_difference(candidates, D//M, 36, 18)
        require(not hit, 'all '+label+' differences exceed D/M')
        print(f'union refutation: {label} exceptional pairs {count}')
    # Complete finite four-core repairs; no claim about larger ranks or arities.
    ordered = sorted(set(cores))
    for rank, expected in [(40, 6626), (80, 17712), (160, 90579)]:
        sums = [a+b for a, b in combinations(ordered[:rank], 2)]
        hit, count = has_small_difference(sums, D//M, 12, 8)
        require(not hit and count == expected, 'complete specified four-core repair')
    # Cross-check the covering algorithm against exhaustive pairs on small sets.
    for candidates in ([1, 2, 9, 37, 81, 100], ordered[:18]):
        for threshold in (1, 7, D//M):
            exact = any(strip(a-b) <= threshold for a, b in combinations(candidates, 2))
            require(has_small_difference(candidates, threshold, 3, 2)[0] == exact,
                    'residue-window cover agrees with exhaustive pair test')


def verify_partition(record, expected_a, expected_power, target, precision):
    require((record['a'], record['power'], record['precision']) ==
            (expected_a, expected_power, precision), 'partition mathematical input')
    root = None if target is None else target.numerator*pow(target.denominator, -1, 2**precision) % 2**precision
    require(record['root'] == root, 'retained cylinder residue')
    require(not record['unresolved'] and not record['survivors'] and not record['capped'],
            'partition has no discarded or unresolved input class')
    leaves = record['leaves']
    require(sum(Fraction(1, 2**leaf['bits']) for leaf in leaves) == 1,
            'leaf cylinders cover unit dyadic measure')
    for j, leaf in enumerate(leaves):
        r, b = leaf['residue'], leaf['bits']
        require(isinstance(b, int) and b >= 0 and 0 <= r < 2**b,
                'canonical cylinder')
        for other in leaves[:j]:
            require((r-other['residue']) % 2**min(b, other['bits']) != 0,
                    'leaf cylinders are pairwise disjoint')
        if leaf['kind'] == 'return':
            require(root is not None and b >= precision and r % 2**precision == root,
                    'every retained cylinder lies in the specified return class')
            continue
        require(leaf['kind'] == 'reject' and leaf['path'] in (0, 1), 'valid rejection path')
        if leaf['path'] == 0:
            A, C = 14*2**b, 14*r-5
        else:
            A, C = 14*expected_power*2**b, 14*(expected_power*r-expected_a)-5
        for e in leaf['word']:
            require(e >= 1 and e % 3 == 1 and valuation_two(3*C+5) == e < valuation_two(A),
                    'recorded prefix has exact valuation throughout its cylinder')
            A, C = 3*A//2**e, (3*C+5)//2**e
        require((A, C) == (leaf['A'], leaf['C']), 'recomputed affine state equals certificate')
        e = valuation_two(3*C+5)
        require(e == leaf['valuation'] < valuation_two(A) and e % 3 != 1,
                'forbidden valuation throughout rejection cylinder')
    return len(leaves)


def affine_word(coefficient, constant, word):
    for e in word:
        require(e >= 1 and e % 3 == 1, 'permitted return exponent')
        coefficient, constant = 3*coefficient, 3*constant+5*((2**(e-1)-1)//7)
        require(coefficient % 2**e == constant % 2**e == 0, 'return row integral on full cylinder')
        coefficient, constant = coefficient//2**e, constant//2**e
    return coefficient, constant


def paired_returns():
    initial, recurrent = read('pair_return_partitions.json')
    require(verify_partition(initial, 2, 8, Fraction(67, 171), 5) == 10,
            'complete initial pair partition')
    require(verify_partition(recurrent, 4, 8, Fraction(11, 19), 11) == 24,
            'complete recurrent pair partition')
    for a, bits, residue, lower, upper, expected in [
        (2, 5, 9, (4, 1), (1, 4), (9, 3)),
        (4, 11, 1833, (4, 1, 1, 1, 4), (1, 1, 4, 4, 1), (243, 218)),
    ]:
        image = affine_word(2**bits, residue, lower)
        other = affine_word(8*2**bits, 8*residue-a, upper)
        require(image == expected and other == (8*image[0], 8*image[1]-4),
                'exact affine return on both whole cylinders')
    require(Fraction(243, 2048)*Fraction(11, 19)+Fraction(1045, 2048) == Fraction(11, 19),
            'noninteger rational fixed point of contracting return')
    level_two = read('pair_level_two_partitions.json')
    require(len(level_two) == 7, 'all seven level-two offsets')
    for a, record in zip(range(16, 23), level_two):
        require(verify_partition(record, a, 64, None, 0) == 1, 'whole-cylinder level-two rejection')
    require(verify_partition(read('pair_level_four_partition.json'), 1440, 4096, None, 0) == 27,
            'complete level-four offset-1440 exclusion')
    for length in (1, 2, 5, 10, 100, 500):
        modulus = 2**(4*length)
        residue = 67*pow(171, -1, modulus) % modulus
        z = residue+((1-residue)*pow(modulus, -1, 5) % 5)*modulus
        for u, head, tail in [(z, [4, 1], [4, 1, 1, 1, 4]),
                              (8*z-2, [1, 4], [1, 1, 4, 4, 1])]:
            for e in (head+tail*((length+4)//5))[:length]:
                num = 3*u+(5 if e == 4 else 0)
                require(num % 2**e == 0, 'CRT model prefix exact row')
                u = num//2**e
                require(u >= 1 and gcd(u, 5) == 1, 'CRT model prefix ordinary reduced vertex')
    print('pair covers: levels one and two, recurrent return, level-four offset 1440')


def features(n, width, aligned):
    s = bin(n)[2:]
    answer = Counter({('len',): len(s), ('head', s[:width]): 1, ('tail', s[-width:]): 1})
    for j in range(len(s)-width+1):
        phase = (len(s)-j-width) % 3 if aligned else 0
        answer[('block', phase, s[j:j+width])] += 1
    return answer


def digit_duals_and_chains():
    duals = read('digit_duals.json')
    require([(r['coord'], r['W'], r['aligned']) for r in duals] ==
            [(c, w, a) for c in ('u', 'n') for w, a in ((1, False), (2, False), (3, False), (4, False), (3, True))],
            'exact declared finite digit-potential domains')
    for record in duals:
        balance, contraction = Counter(), Fraction(0)
        for row in record['exact_dual']:
            u, v, e, n, nn = row['edge']
            weight = Fraction(row['weight'])
            require(weight > 0 and min(u, v) > 0 and gcd(u, 5) == 1 and 1 <= u <= 8192,
                    'positive dual weight on declared ordinary domain')
            require(n == 14*u-5 and nn == 14*v-5 and 3*n+5 == 2**e*nn and e % 3 == 1,
                    'dual uses actual exact all-phase rows')
            x, y = (u, v) if record['coord'] == 'u' else (n, nn)
            a, b = features(x, record['W'], record['aligned']), features(y, record['W'], record['aligned'])
            for key in set(a) | set(b):
                balance[key] += weight*(a[key]-b[key])
            if e > 1:
                contraction += weight
        require(contraction == 1 and all(v == 0 for v in balance.values()),
                'exact rational feature balance with positive contracting weight')
    count = 0
    for delta, q in ((2, 1), (3, 5), (5, 5), (5, 7), (6, 5), (7, 125)):
        M, B = 2**delta-1, 2**(delta+1)
        A = B-3
        for length in range(1, 16):
            mod = 3**length
            residue = q*pow(A, -1, mod) % mod
            if q > 1:
                residue += mod*((1-residue)*pow(mod, -1, q) % q)
            modulus = mod*q
            bits = modulus.bit_length()+1
            for pattern in ('1', '10', '101', '111000', '11010001'):
                high = (int(pattern*(240//len(pattern)), 2) >> bits) << bits
                z = high+(residue-high) % modulus
                t = (A*z-q)//mod
                nums = [q+B**(length-j)*3**j*t for j in range(length+1)]
                require(all(n % A == 0 for n in nums), 'inverse chain ordinary divisibility')
                values = [n//A for n in nums]
                require(values[-1] == z and min(values) > 1 and all(gcd(u, q) == 1 for u in values),
                        'inverse chain endpoint positivity and denominator')
                require(all(B*v == 3*u+q for u, v in zip(values, values[1:])),
                        'every inverse chain adjacent row')
                count += 1
    require(count == 450, 'declared inverse-chain finite domain')
    print('digit potentials: ten exact duals and 450 ordinary inverse chains')


def no_crossing(values, B, r):
    for lower, higher in combinations(sorted(values), 2):
        power = B
        while power*(lower-r/2) <= higher-r/2:
            a = power*lower-higher
            if r*(power-1)/3 < a < r*(power-1)/2:
                return False
            power *= B
        a = power*lower-higher
        if r*(power-1)/3 < a < r*(power-1)/2:
            return False
    return True


def small_witnesses():
    for filename in ('balanced_zero_h2.json', 'balanced_zero_h3.json', 'shifted_zero_h3.json'):
        witness = read(filename)
        D, H, M, tau, values = cyclic_values(witness['word'])
        require((D, H, values) == (witness['D'], witness['H'], witness['T']), 'subset witness reconstruction')
        require(len(set(values)) == len(values) and M*min(values) > D,
                'subset witness primitive and minimum above one')
        positive, negative = witness['positive'], witness['negative']
        require(positive and negative and not set(positive) & set(negative), 'disjoint nonempty subset supports')
        require(sum(values[i] for i in positive) == sum(values[i] for i in negative), 'exact signed subset zero')
        if 'balanced' in filename:
            require(len(positive) == len(negative) == 10, 'balanced twenty-phase zero')
    word = [1]*29+[19]
    D, H, M, tau, values = cyclic_values(word)
    factors = [(7, 2), (13, 1), (19, 1), (67, 1), (499, 1), (186793, 1)]
    require(all(all(p % j for j in range(2, isqrt(p)+1)) for p, _ in factors), 'displayed factors are primes')
    require(prod(p**a for p, a in factors) == D and all(p**a < M for p, a in factors),
            'all prime-power factors are below M')
    require(tau == 1 and M*min(values) > D and len(set(values)) == 30, 'prime-power witness full cycle hypotheses')
    D, H, M, tau, values = cyclic_values([1]*19+[13])
    require((D, H, M, tau, gcd(D, M), D//gcd(D, M)) == (808182895, 12, 4095, 1, 65, 12433583),
            'proper-modulus consumer near-control')
    require(gcd(D, M//7) == 65 and gcd(D//65, 7) == 1, 'proper-modulus all-phase condition')
    control = read('no_crossing_cancellation.json')
    D, H, M, tau, values = cyclic_values(control['word'])
    U = [v//tau for v in values]
    require((D, H, M, tau, U) == (6487, 2, 3, 13, control['U']), 'no-crossing cancellation control')
    r = Fraction(D//tau, M)
    require(len(set(U)) == len(U) and M*min(U) > D//tau,
            'no-crossing control primitive and minimum above one')
    require(no_crossing(U, 2**H, r), 'no strict crossing at any relative level on control')
    heights = []
    for u in U:
        z, height = u-r/2, 0
        while z >= 4:
            z /= 4
            height += 1
        heights.append(height)
    balanced = [(e-1)//H-heights[i]+heights[(i+1) % len(U)] for i, e in enumerate(control['word'])]
    require(heights == [5, 5, 5, 5, 6, 6, 5, 6, 5, 5] and balanced == [0, 0, 0, 1, 0, 0, 1, 0, 0, 1],
            'nonconstant height decoration and balanced word')
    print('closed controls: signed zeros, smooth denominator, proper modulus, nonunit cancellation')


def run():
    small_witnesses()
    digit_duals_and_chains()
    paired_returns()
    union_failure()
