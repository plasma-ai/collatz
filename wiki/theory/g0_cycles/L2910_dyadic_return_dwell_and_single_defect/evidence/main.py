"""L2910: complete finite inputs and controls for the qualified uniform proof."""
from fractions import Fraction as F
import json


def require(p, message):
    if not p:
        raise AssertionError(message)


def strip_words(length, b):
    states = [(F(1), F(1), F(1), '')]
    for _ in range(length):
        next_states = []
        for x, lo, hi, word in states:
            for label, slope in (('P', F(9, 8)), ('Q', F(27, 32))):
                y = x*slope
                new_lo, new_hi = min(lo, y), max(hi, y)
                # exp(length/b) <= b/(b-length); this uses a wider exact strip.
                if 3*(b-length)*new_hi <= 4*b*new_lo:
                    next_states.append((y, new_lo, new_hi, word+label))
        states = next_states
    return [state[-1] for state in states]


require(1 << 128 > 720*3**14*43**15, 'initial uniform spacing threshold')
require(2*43**15 > 44**15, 'threshold monotone at every next height')
require(9 > 8, 'transport divisor grows faster than the interval')

counts = []
for H in (*range(6, 128), 128, 256, 512, 1024):
    length = (H+2)//3
    words = strip_words(length, 1 << H)
    require(len(words) == length+1, 'complete exact strip word count')
    counts.append({'H': H, 'L': length, 'word_count': len(words),
                   'edge_bound': 2*length+1})

paths = []
for H, count in ((128, 20), (512, 100), (1024, 200)):
    b, z = 1 << H, F(25, 16)
    start_z, labels, physical = z, [], []
    for _ in range(count):
        if z < F(128, 81):
            labels.append('P')
            physical.extend((1, 2))
            z *= F(9, 8)
        else:
            labels.append('Q')
            physical.extend((1, 1, 3))
            z *= F(27, 32)
    modulus = 1 << (sum(physical)+2)
    residue = 3
    for e in reversed(physical):
        residue = ((1 << e)*residue-1)*pow(3, -1, modulus) % modulus
    target = start_z*b
    h = residue + ((target.numerator//target.denominator-residue)//modulus)*modulus
    start = h
    for label in labels:
        require(b <= h < 2*b and h % 4 == 3 and 3*h+1 >= 4*b, 'literal source hole')
        word = (1, 2) if label == 'P' else (1, 1, 3)
        for j, e in enumerate(word):
            n = 3*h+1
            require(n & -n == 1 << e, 'literal physical valuation')
            h = n >> e
            if j+1 < len(word):
                require(2*b <= h < 4*b, 'new odd intermediate')
        require(b <= h < 2*b and h % 4 == 3 and 3*h+1 >= 4*b, 'literal target hole')
    require(count <= 2*((H+2)//3)+1, 'dwell comparison on long ordinary path')
    paths.append({'H': H, 'edges': count, 'start': start, 'end': h,
                  'physical_odd_steps': len(physical), 'word': ''.join(labels)})


def hole(h, b):
    return b <= h < 2*b and h % 4 == 3 and 3*h+1 >= 4*b


def ordinary_return(h, label, b):
    if not hole(h, b):
        return None
    physical = {'P': (1, 2), 'Q': (1, 1, 3), 'R': (1, 3, 1)}[label]
    trace = [h]
    for e in physical:
        n = 3*h+1
        if n & -n != 1 << e:
            return None
        h = n >> e
        trace.append(h)
    if not hole(h, b) or any(hole(x, b) for x in trace[1:-1]):
        return None
    if label in ('P', 'Q') and not all(2*b <= x < 4*b for x in trace[1:-1]):
        return None
    if not all(0 < x < 4*b for x in trace):
        return None
    return trace


small_graphs = []
for H in range(6):
    b = 1 << H
    edges = {}
    for h in range(b, 2*b):
        if hole(h, b):
            targets = [trace[-1] for label in 'PQ' if (trace := ordinary_return(h, label, b))]
            require(len(targets) <= 1, 'ordinary deterministic first return')
            edges[h] = targets[0] if targets else None
    longest = 0
    for start in edges:
        seen, h, length = set(), start, 0
        while edges[h] is not None:
            require(h not in seen, 'small P/Q graph is acyclic')
            seen.add(h)
            h = edges[h]
            length += 1
        longest = max(longest, length)
    require(longest <= 2*((H+2)//3)+1, 'complete small-height dwell bound')
    small_graphs.append(longest)
require(small_graphs == [0, 0, 0, 0, 1, 1], 'declared small graph values')


def affine(letters):
    p, q, c = 1, 1, 0
    for letter in letters:
        pp, qq, cc = {'P': (9, 8, 5), 'Q': (27, 32, 19), 'R': (27, 32, 31)}[letter]
        p, q, c = pp*p, qq*q, pp*c+cc*q
    return p, q, c


remainder_count, language_count = 0, 0
for n in range(84):
    Hmin = max(4, (3*n-6)//2)
    words = [''] if n == 0 else [w+last for w in strip_words(n-1, 1 << Hmin) for last in 'PQ']
    language_count += len(words)
    for word in words:
        physical = (1, 3, 1)+tuple(e for label in word for e in ((1, 2) if label == 'P' else (1, 1, 3)))
        k, exponent_sum = len(physical), sum(physical)
        if k >= 256:
            continue
        p, q, c = affine('R'+word)
        require(p == 3**k and q == 1 << exponent_sum, 'physical composition counts')
        prefix, direct_c = 0, 0
        for i, e in enumerate(physical):
            direct_c += 3**(k-1-i)*(1 << prefix)
            prefix += e
        require(c == direct_c, 'independent full-numerator summation')
        d = q-p
        if d > 0:
            require(c % d != 0, 'every positive one-R candidate is nonintegral')
            remainder_count += 1

require(F(26)+F(143, 5)*8 < 256, 'one-defect period cutoff')
require(F(8)+F(143, 10)*8 == F(612, 5), 'height cutoff 122.4')
require(2*((122+2)//3)+1 == 83, 'complete P/Q run cutoff')

q_path = ordinary_return(439, 'Q', 256)
r_path = ordinary_return(467, 'R', 256)
require(q_path == [439, 659, 989, 371], 'literal Q decoration control')
require(r_path == [467, 701, 263, 395], 'literal R decoration control')
require(all(x % 3 for x in (439, 371, 467, 395)), 'control endpoints prime to three')
require(32*(395-371)-27*(467-439) == 12, 'nonzero hidden carry correction')
require((395-371) % 27 != 0, 'skeleton-only spacing fails')

controls = []
for multiplier, offset, start in ((3, 1, 1), (3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
    x, values = start, []
    while x not in values:
        require(len(values) < 30, 'control terminates')
        values.append(x)
        n = multiplier*x+offset
        require(n > 0, 'positive control image')
        x = n//(n & -n)
    require(x == start, 'named signed or multiplier control closes')
    controls.append({'multiplier': multiplier, 'offset': offset, 'values': values})

print(json.dumps({'threshold_checks': 3, 'small_graphs': small_graphs,
                  'complete_low_height_strip_counts': len(counts)-4,
                  'large_strip_samples': counts[-4:],
                  'long_literal_path_lengths': [row['edges'] for row in paths],
                  'one_R_language_size': language_count,
                  'one_R_positive_conductors': remainder_count,
                  'decoration_control': [q_path, r_path], 'controls': controls}, indent=2))
