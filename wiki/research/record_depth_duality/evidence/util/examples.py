"""Explicit finite witnesses; no discovery census is needed."""

from fractions import Fraction
from itertools import product

from .native import band_trace, least_endpoint, native_path, ratios, require, step, v2


def literal_witnesses(data):
    for row in data['literal']:
        word = tuple(map(int, row['word']))
        a, c, y = row['a'], row['c'], row['y']
        values = native_path(word, y, a, c)
        require(values[0] == row['start'] and len(word) == row['m'], 'literal witness data')
        require(max(values[:-1]) < y, 'literal witness strictness')
        violations = []
        for s in range(1, len(word)+1):
            k = sum(word[-s:])
            if a**k <= 2**s:
                violations.append([s, k])
        require(violations == row['nonpositive_suffixes'], 'pure-language violations')
        band_trace(word, y, a, c)
    for row in data['lanes']:
        word = tuple(map(int, row['word']))
        y, a, c = row['y'], 5, 1
        values = native_path(word, y, a, c)
        require(values[0] == row['start'] and max(values[:-1]) < y, 'lane witness native')
        heights = ratios(word, a)
        spread = max(heights)/min(heights)
        lanes = 1
        while spread >= a**lanes:
            lanes += 1
        q = (y-1).bit_length()
        require(lanes == row['width_lanes'] and q == row['q'], 'exact lane count')
        require(len(word) == row['m'] and len(word) > 2*lanes*q, 'lane-charge violation')

    # Cycle words stay native but are not strict record paths.
    for a, c, y, text in ((3, -1, 1, '1'), (3, -1, 5, '110'), (5, 1, 1, '11000')):
        values = native_path(tuple(map(int, text)), y, a, c)
        require(values[0] == y and max(values[:-1]) >= y, 'cycle control')
    require(Fraction(3, 2) > Fraction(9, 8), 'unguarded minus inner counterexample')


def crossing_witnesses():
    word = tuple(map(int, '0101110111'))
    indices, residues = band_trace(word, 593, 3, 1)
    require(indices == [0,0,0,1,0,0,1,1,0,1,0], 'saturated excursion bands')
    require(residues == [1,2,8,26,26,26,107,593,593,593,593], 'zero excursion lifts')
    require(3**sum(word[-8:]) > 593, 'prior modulus saturation')
    require(least_endpoint((1,1,1), 3, 1) == least_endpoint((0,1,1,1), 3, 1) == 26,
            'single-crossing zero charge')
    for t in (0, 1, 10, 100000):
        y = 26+27*t
        word = (0,1,1,1)
        values = native_path(word, y, 3, 1)
        require(max(values[:-1]) < y, 'fractional charge family native')
        budget = Fraction(y)
        k = 0
        budgets = [budget]
        for s, bit in enumerate(reversed(word), 1):
            budget -= Fraction(bit*3**k, 2**s)
            k += bit
            budgets.append(budget)
        require(budgets[2] == y-Fraction(5,4) and budgets[4] == y-Fraction(19,8),
                'fixed additive excursion loss')


def return_witness():
    values = [11395926]
    for _ in range(151):
        values.append(step(values[-1], 3, 1))
    require(values[-1] == 228615128 and max(values[:-1]) < values[-1], 'return path record')
    times = [i for i, x in enumerate(values) if 2**23 <= x < 2**24]
    words = [tuple(x % 2 for x in values[i:j]) for i, j in zip(times, times[1:])]
    pairs = {(len(word), sum(word)) for word in words}
    require(len(times) == 50 and len(pairs) == 10 and len(set(words)) == 14,
            'diverse return words')


def wide_swaps(data):
    epsilon = Fraction(1,16)
    for row in data['wide']:
        a, c = row['a'], row['c']
        base_word = []
        heights = [Fraction(3,2)]
        for _ in range(4096):
            bit = int(heights[-1] < 2)
            base_word.append(bit)
            heights.append(heights[-1] * Fraction(a if bit else 1, 2))
            require(1 <= heights[-1] < a, 'base mechanical interval')
        last = next(i for i in range(1500,4095)
                    if 2*(1+3*epsilon/4) < heights[i] < 2*(1+epsilon))
        word = base_word[:last]+[1]
        sites = [i for i in range(last-1) if 2 <= heights[i] < 2*(1+epsilon/2)]
        require(all(j-i >= 2 for i, j in zip(sites, sites[1:])), 'nonadjacent swaps')
        for t, i in enumerate(sites):
            if ((1103515245*(t+12345)+12345) >> 8) & 1:
                require(word[i:i+2] == [0,1], 'swap template')
                word[i:i+2] = [1,0]
        require(''.join(map(str, word)) == row['word'], 'retained wide word')
        hs = ratios(word, a, Fraction(3,2))
        require(min(hs) >= 1 and max(hs) < a*(1+epsilon), 'wider strip')
        require(hs[-1] > max(hs[:-1]), 'strict final pure maximum')
        y = least_endpoint(word, a, c)
        values = native_path(word, y, a, c)
        require(y == int(row['endpoint']) and max(values[:-1]) < y, 'wide literal realization')
        for q_text, expected in row['factor_counts'].items():
            q = int(q_text)
            count = len({tuple(word[i:i+q]) for i in range(len(word)-q+1)})
            require(count == expected, 'wide factor count', a, c, q)
        require(row['factor_counts']['32'] > 33, 'narrow bound exceeded')

        # Enumerate all choices in a small common template, checking the forced guard.
        stop = next(i for i in range(300,1000)
                    if 2*(1+3*epsilon/4) < heights[i] < 2*(1+epsilon))
        template = base_word[:stop]+[1]
        choices = [i for i in range(stop-1) if 2 <= heights[i] < 2*(1+epsilon/2)][:10]
        endpoints = set()
        for bits in product((0,1), repeat=len(choices)):
            variant = list(template)
            for bit, i in zip(bits, choices):
                if bit:
                    variant[i:i+2] = [1,0]
            yy = least_endpoint(variant, a, c)
            require(yy not in endpoints, 'swap endpoint injectivity')
            endpoints.add(yy)
            xx = native_path(variant, yy, a, c)
            if c == 1:
                require(max(xx[:-1]) < yy, 'swap variant literal')
            for bit, i in zip(bits, choices):
                z = xx[i+2]
                digit = c if bit else 2*c
                other = 2*c if bit else c
                require((4*z-digit) % a == 0 and (4*z-other) % a != 0,
                        'endpoint forces swap choice')
        require(len(endpoints) == row['variants'], 'complete finite choice family')


def pole_resets():
    centers = [Fraction(-1), Fraction(-5,3), Fraction(-17,3),
               Fraction(-65,3), Fraction(-5), Fraction(-17)]
    n = 7
    pole = -Fraction(2**(n+1)+1, 3)
    require(pole not in centers, 'untracked pole')
    for b in (9,17,33,65,129):
        y = 2**b-1
        numerator = 2**(b+n+1)-2**(n+1)-1
        require(numerator % 3 == 0, 'reset integer')
        x = numerator//3
        word = (1,)+(0,)*n
        values = native_path(word, y, 3, 1)
        require(values[0] == x and v2(Fraction(x)-pole) == b+n+1, 'native reset')
        require([v2(Fraction(x)-p) for p in centers] == [v2(pole-p) for p in centers],
                'bounded initial pole proximities')
        require(v2(y+1) == b, 'terminal resonance')
    for x in (1,27,593):
        for k in (4,8,16,32,64,128):
            a = 3**k
            s = a.bit_length()-1
            modulus = 2**s
            b0 = (-a*x) % modulus or modulus
            b = next(b0+j*modulus for j in range(3) if (b0+j*modulus) % 3)
            require(0 < b <= 3*a and b % 3 and v2(a*x+b) >= s,
                    'subcritical-height construction')
