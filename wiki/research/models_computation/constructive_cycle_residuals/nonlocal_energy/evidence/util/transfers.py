"""Exact scope checks for image fibres, return transfers and rotation traces."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd

from .core import (compositions, even_image, first_passage_words, full_list,
                   margin, numerators, require, word_of)


def image_and_guards(data):
    for case in data['finite_fibres']:
        d, bs = full_list(tuple(case['word']))
        require(d == 37 and bs == case['numerators'], 'same-conductor fibre fixture')
        zero = band = 0
        for vector in product((-1, 0, 1), repeat=len(bs)):
            if sum(vector) % 2:
                continue
            n = sum(v*b for v, b in zip(vector, bs))
            zero += n == 0
            band += 0 < abs(n) < 2*d
        require((zero, band) == (case['zero'], case['band']), 'word-dependent finite fibre')
    count = 0
    for k in range(1, 8):
        for word in product(range(1, 5), repeat=k):
            if 2**sum(word) <= 3**k:
                continue
            d, bs = full_list(word)
            require(even_image(bs) == 2*gcd(d, bs[0]), 'all-edge even image')
            count += 1
    require(count == 21393, 'complete image audit domain')
    require(2**1000 > 1080**10*100**133, 'one-block large-length threshold')
    require(101**14 < 2*100**14, 'one-block monotone threshold ratio')
    for k in range(1, 101):
        ell = (3**k).bit_length()-k
        d = 2**(k+ell)-3**k
        require(d > 2**ell-1 or (k, ell) == (1, 1), 'one-block finite threshold')
    for k in range(2, 161):
        d = 2**((3**k).bit_length())-3**k
        require(2*d*d > 3**(k-1), 'conductor finite guard')
    require((2*3**161)**5 > 540**10*160**133, 'conductor large-length threshold')
    require(161**27 < 3*160**27, 'conductor threshold monotonicity')
    print('even image: 21393 words; unequal finite fibres; exact conditional guard thresholds')


def transfers():
    counts = Counter()
    words = 0
    for k in range(2, 14):
        a = (3**k).bit_length()
        for w in first_passage_words(k, a):
            d, rho, modulus, r, c = margin(w)
            require(c > 0, 'finite first-passage margin')
            words += 1
            prefix = 0
            for j in range(k-1):
                prefix += w[j]
                if w[j+1] < 2 or 2**(prefix+1) >= 3**(j+1):
                    continue
                v = list(w)
                v[j] += 1
                v[j+1] -= 1
                dd, rrho, mm, rr, cc = margin(tuple(v))
                t = 3**(k-j-2)*2**prefix
                q = t*pow(d, -1, modulus) % modulus
                wrap = (r+q)//modulus
                delta = (d*q-t)//modulus
                require(dd == d and mm == modulus and rrho-rho == t, 'source-dependent increment')
                require(0 < delta < d, 'positive unwrapped increment')
                require(rr == r+q-wrap*modulus and cc == c+delta-wrap*d,
                        'literal transfer and wrap identities')
                counts[(wrap, (cc > c)-(cc < c))] += 1
    require(words == 12447, 'first-passage census domain')
    require(counts == {(0, 1): 22392, (1, -1): 25872}, 'wrapped and unwrapped move counts')
    require(margin((1, 1, 3))[-1] == 4 and margin((1, 2, 2))[-1] == 3,
            'scalar monotonicity counterexample')
    overshoots = 0
    for k in range(2, 15):
        minimum = (3**k).bit_length()
        for a in range(minimum, minimum+4):
            for w in first_passage_words(k, a):
                d, rho, modulus, r, c = margin(w)
                require(6*rho < k*modulus and 6*c > -k and c > 0,
                        'finite danger strip and sign')
                overshoots += 1
    require(overshoots == 120336, 'overshoot domain')
    for start, length, end in [(27, 37, 23), (63, 34, 61)]:
        w, actual = word_of(start, length)
        require(actual == end, 'ordinary first-passage endpoint')
        require(all(2**sum(w[:j]) < 3**j for j in range(1, length)), 'first-passage prefixes')
        d, rho, _, r, c = margin(w)
        require(r == start and c > 0 and rho < d*r < length*3**(length-1),
                'coarse fixed-point bound not a realizer floor')
    print('first passage: 48264 transfers and 120336 overshoot cases; sign remains finite scope')


def offset_controls():
    chain = [(1, 1, 1, 1, 6), (1, 1, 1, 2, 5), (1, 1, 1, 3, 4),
             (1, 1, 2, 2, 4), (1, 2, 1, 2, 4)]
    require([margin(w, 71)[-1] for w in chain] == [710, 142, 568, 497, 0],
            'offset-71 positive-base zero path')
    require(2*781**2 > 71**2*3**4, 'offset-71 scaled guard')
    d, bs = full_list(chain[-1], 3, 71)
    require([n//d for n in bs[:5]] == [29, 79, 77, 151, 131], 'offset-71 native cycle')
    w = (1, 2, 1, 2, 1, 1, 2, 3)
    d, bs = full_list(w)
    require(d == 1631 and min(bs) == 2303 > d, 'offset-233 normalized full height')
    require(margin(w, 233)[-2:] == (1651, 0), 'offset-233 integral closed source')
    zeros, moves, increments = 0, 0, set()
    for w in first_passage_words(8, 13):
        d, rho, modulus, r, c = margin(w, 233)
        require(c >= 0, 'offset control cell margins')
        zeros += c == 0
        for j in range(7):
            prefix = sum(w[:j+1])
            if w[j+1] < 2 or 2**(prefix+1) >= 3**(j+1):
                continue
            t = 233*3**(6-j)*2**prefix
            q = t*pow(d, -1, modulus) % modulus
            delta = (d*q-t)//modulus
            require(0 < delta < d, 'offset-cell positive transfer')
            moves += 1
            increments.add(delta)
    require((moves, zeros) == (194, 13), 'complete offset control domain')
    require(increments == {233*j for j in range(1, 7)}, 'offset-cell increments')
    print('offset controls: positive signs and final full height do not prevent exact zero')


def trace(word):
    d, rs = numerators(word)
    modulus = 2**(sum(word)+1)
    realizer = [r*pow(d, -1, modulus) % modulus for r in rs]
    cs = [(d*r-rho)//modulus for r, rho in zip(realizer, rs)]
    require(all(3*rho < d*modulus for rho in rs), 'rotation source height below M/3')
    require(sum(cs) >= 0, 'rotation trace nonnegative')
    require((sum(cs) == 0) == (gcd(d, rs[0]) == d), 'rotation trace exact zero fibre')
    for i, e in enumerate(word):
        j = (i+1) % len(word)
        num = 2**e*realizer[j]-3*realizer[i]-1
        require(num % modulus == 0, 'integer rotation carry')
        t = num//modulus
        require(2**e*cs[j]-3*cs[i] == d*t, 'rotation-margin carry recurrence')
        if cs[i] < 0 and cs[j] < 0:
            require(t == 0, 'negative-chain carry zero')
        if cs[i] > 0 > cs[j]:
            require(t <= -1 and cs[i] > F(d, 3)-F(rs[i], modulus),
                    'positive boundary dominates negative trace')
    return cs


def trace_bound(k, a):
    d, modulus = 2**a-3**k, 2**(a+1)
    h = F(2*(2**(a-k)-1)*(3**k-2**k)-k*d, modulus)
    b = F(3**(k-1)+2**(a-k+1)*(3**(k-1)-2**(k-1)), modulus)
    return d, h, b


def traces():
    require(trace((1, 1, 1, 4)) == [26, 39, 35, 29], 'trace monotonicity source')
    require(trace((1, 1, 2, 3)) == [1, 25, 14, 34], 'trace monotonicity target')
    require(4**14 > 54*3**14, 'trace large-length reduction')
    exceptions = []
    for k in range(1, 14):
        a = (3**k).bit_length()
        d, h, b = trace_bound(k, a)
        require(d > 3*b, 'small uniform individual height')
        if d <= 3*h:
            exceptions.append((k, a))
        dd, hh, bb = trace_bound(k, a+1)
        require(dd > d and hh < h and bb < b and dd > 3*hh, 'overshoot guard improves')
    require(exceptions == [(5, 8)], 'complete trace guard exceptions')
    exceptional = [(sum(trace(w)), w) for w in compositions(8, 5)]
    require(len(exceptional) == 35 and min(exceptional) == (25, (1, 1, 3, 1, 2)),
            'entire exceptional trace cell')
    count = 0
    for k in range(1, 9):
        minimum = (3**k).bit_length()
        for a in range(minimum, minimum+3):
            d, bound_h, bound_b = trace_bound(k, a)
            max_h = max_b = F(0)
            for w in compositions(a, k):
                _, rs = numerators(w)
                h, b = F(sum(rs), 2**(a+1)), F(max(rs), 2**(a+1))
                require(h <= bound_h and b <= bound_b, 'convex extremal numerator bounds')
                max_h, max_b = max(max_h, h), max(max_b, b)
                trace(w)
                count += 1
            require((max_h, max_b) == (bound_h, bound_b), 'one-block extremizer attained')
    require(count == 10270, 'complete trace audit domain')
    for start, k, minimum in [(165, 17, -1), (257, 17, -3), (1071, 46, -9)]:
        w, _ = word_of(start, k)
        cs = trace(w)
        require(min(cs) == minimum and sum(cs) > 0, 'signed-margin fixture')
    for k in (1, 2, 3, 5, 8, 20, 100):
        require(trace((2,)*k) == [0]*k, 'terminal trace zero fibre')
    print('rotation traces: 10270 words, 35 exceptions, signed margins and terminal controls')


def thin_returns():
    for k, a in [(17, 27), (29, 46), (41, 65)]:
        require(all((3**j).bit_length()+(3**(k-j)).bit_length() > a
                    for j in range(1, k)), 'thin word has no proper contracting two-cut')
    w, end = word_of(1071, 46)
    require(end == 1079 and sum(w) == 73, 'nonthin rising integer fixture')
    good = []
    for i in range(len(w)):
        for length in range(1, len(w)):
            part = (w+w)[i:i+length]
            rest = (w+w)[i+length:i+len(w)]
            if 2**sum(part) <= 3**len(part) or 2**sum(rest) <= 3**len(rest):
                continue
            left, right = margin(part), margin(rest)
            if left[-2]*left[0] > left[1] and right[-2]*right[0] > right[1]:
                good.append((i, length))
    require(any(length in (5, 41) for _, length in good), '1071 good 5+41 parsing')
    print('proper-return obstruction and a nonthin rising source with a good parsing')
