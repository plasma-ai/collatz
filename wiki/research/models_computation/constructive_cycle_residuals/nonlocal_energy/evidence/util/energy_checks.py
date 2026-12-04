"""Finite audits and exact witnesses for the energy statements."""

from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from .core import (affine, balanced_weights, compositions, energy, even_image,
                   full_list, margin, numerators, require, word_of)


def families(data):
    u, v = (tuple(data['macros'][key]) for key in ('U', 'V'))
    require(word_of(165, 17) == (u, 167), 'U ordinary segment')
    require(word_of(171, 17) == (v, 175), 'V ordinary segment')
    require(margin(u)[-2:] == (165, -1), 'U least realizer rises')
    require(margin(v)[-2:] == (171, -2), 'V least realizer rises')
    d = 2**27-3**17
    width, threshold = F(298900846, d), F(526715782, d)
    require(width < threshold, 'uniform mixed-macro interval')
    count = 0
    for length in range(2, 10):
        for labels in product((0, 1), repeat=length):
            if len(set(labels)) == 1:
                continue
            blocks = tuple(u if label == 0 else v for label in labels)
            cert, _ = energy(blocks)
            require(cert is not None and cert['certificate'], 'mixed macro certificate')
            require(max(cert['p'])-min(cert['p']) == width, 'macro fixed-point width')
            require(2*min(cert['alpha']) == threshold, 'macro energy threshold')
            require(cert['mass'] == 2 and cert['height'] == 1, 'macro literal costs')
            count += 1
    require(count == 1004, 'complete binary interleaving domain')
    cert, delta = energy((u, v))
    require(delta[0] == -F(298900846, 263357891), 'UV signed residual')
    print('mixed macros: 1004 complete interleavings, original conductors')


def weights(data):
    for case in data['weighted_cases']:
        blocks = tuple(tuple(w) for w in case['blocks'])
        cert, delta = energy(blocks, case['weights'])
        require(cert is not None and cert['certificate'], 'fixed weighted certificate')
        require(delta == [F(*pair) for pair in case['delta']], 'fixed signed differences')
        require((cert['mass'], cert['height']) == (case['mass'], case['height']),
                'fixed literal coefficient costs')
    e, c = (1, 2), (2,)
    blocks = (e, e, c)
    low, high, cutoff = F(9827, 10000), F(9828, 10000), 2001
    require(low**3 < F(243, 256) < high**3, 'exact cube-root enclosure')
    r1 = 8*low/9-F(1, cutoff)
    r2 = (8*low/9)**2-F(1, cutoff)
    mu0 = high+F(9, 8*cutoff)
    mu2 = F(3, 4)/r2
    require(0 < mu0 < 1 and 0 < mu2 < 1, 'tail multiplier upper bounds')
    p0 = F(5, 8)*r1/(1-9*r1/8)
    p2 = F(1, 4)/(1-mu2)
    alpha = (1+mu0)/(1-mu0)+(1+mu2)/(1-mu2)
    require(cutoff*(p0-p2) > alpha, 'all-scale interval-separation reduction')
    for scale in range(1, cutoff, 2):
        cert, _ = energy(blocks, balanced_weights(blocks, scale))
        require(cert is None or not cert['certificate'], 'finite geometric remainder')
    tested, hit = 0, None
    for h0 in range(1, 414, 2):
        for h1 in range(1, 8*h0//9+1, 2):
            if 32*h1 <= 27*h0 or 9*h1 >= 8*h0:
                continue
            for h2 in range(1, 8*h1//9+1, 2):
                if 4*h2 <= 3*h0 or 9*h2 >= 8*h1:
                    continue
                tested += 1
                cert, _ = energy(blocks, (h0, h1, h2))
                require(cert is not None, 'enumerated strict contraction cone')
                if cert['certificate']:
                    hit = h0, h1, h2
                    break
            if hit:
                break
        if hit:
            break
    require(hit == (413, 359, 313) and tested == 2654, 'complete least-height cone search')
    print('odd weights: three witnesses, all-scale failed selector, direct cone repair')


def graph():
    e, c = (1, 2), (2,)
    edges = {11: ((9, e),), 9: ((7, e), (11, c)), 7: ((9, c),)}
    centres, intervals, mus = [], [], []
    for h, choices in edges.items():
        for k, block in choices:
            lam, beta = affine(block)
            mu = lam*F(k, h)
            require(0 < mu < 1, 'graph edge contracts')
            p, alpha = beta*k/(1-mu), (1+mu)/(1-mu)
            require(abs(p-48) < alpha, 'graph common centre')
            centres.append(p)
            intervals.append((p-alpha, p+alpha))
            mus.append(mu)
    require(len(set(centres)) == 4, 'graph fixed points distinct')
    require(max(a for a, b in intervals) == F(326, 7) and
            min(b for a, b in intervals) == 50, 'graph strict common interval')
    require(max(mus) == F(27, 28), 'graph maximal multiplier')

    def walks(start, left, current, path):
        if left == 0:
            if current == start:
                yield path
            return
        for nxt, block in edges[current]:
            yield from walks(start, left-1, nxt, path+((current, block),))

    count = 0
    for length in range(2, 13):
        for start in edges:
            for walk in walks(start, length, start, ()):
                blocks = tuple(w for h, w in walk)
                hs = tuple(h for h, w in walk)
                cert, _ = energy(blocks, hs)
                require(cert is not None and cert['certificate'], 'graph cycle certificate')
                require(cert['mass'] <= 20 and cert['height'] <= 11, 'graph residual costs')
                word = sum(blocks, ())
                require(F(2**sum(word), 3**len(word))**2 >= F(28, 27)**len(word),
                        'fixed graph exponent-surplus bound')
                count += 1
    require(count == 252, 'complete graph closed-walk domain')
    require(F(2**65, 3**41)**2 < F(28, 27)**41, 'thin word outside fixed graph')
    print('finite weight graph: 252 cycles; thin-word obstruction retained')


def thin_and_saturation(data):
    fixture = data['thin']
    k, a = fixture['length'], fixture['weight']
    prefixes = [(3**j).bit_length()-1 for j in range(k)]+[a]
    word = tuple(prefixes[j+1]-prefixes[j] for j in range(k))
    require(all(any(word[i] != word[(i+p) % k] for i in range(k))
                for p in range(1, k) if k % p == 0), 'thin word primitive')
    d, bs = full_list(word)
    distinct = sorted(set(bs))
    gap = min(b-a for a, b in zip(distinct, distinct[1:]))
    require(d == fixture['conductor'], 'thin original conductor')
    require(distinct[0] == fixture['minimum_numerator'] > d, 'thin complete-list minimum')
    require(gap == fixture['minimum_positive_gap'] > 2*d, 'thin full-list minimum gap')
    cert, _ = energy(((word[0],), word[1:]), fixture['weights'])
    require(cert is not None and cert['certificate'], 'thin weighted calibration')
    require(cert['residual'] == F(fixture['residual_numerator'], d), 'thin literal residual')
    count = 0
    for length in range(2, 8):
        minimum = (3**length).bit_length()
        for weight in range(minimum, minimum+2):
            for w in compositions(weight, length):
                d, rs = numerators(w)
                g = gcd(d, rs[0])
                require(gcd(rs[0], rs[1]) == g, 'adjacent primitive gcd')
                if g == d:
                    continue
                r, s = rs[0]//g, rs[1]//g
                h1 = (r+2)*pow(s, -1, 2*r) % (2*r)
                h0 = (h1*s-2)//r
                h0, h1 = h0+8*s, h1+8*r
                require(7 <= h0 < 10*s and 7 <= h1 < 10*r, 'Bezout coefficient bounds')
                cert, delta = energy(((w[0],), w[1:]), (h0, h1))
                require(cert is not None and cert['certificate'], 'saturation certificate')
                require(delta == [F(2*g, d), -F(2*g, d)], 'saturation literal value')
                count += 1
    require(count == 1944, 'complete nonintegral saturation domain')
    print('thin mass-two failure and 1944 saturation calibrations')


def contraction_and_controls(data):
    for length in range(2, 7):
        minimum = (3**length).bit_length()
        for weight in range(minimum, minimum+2):
            for word in compositions(weight, length):
                blocks = tuple((e,) for e in word)
                p, q = 3**length, 2**weight
                lambdas = [affine(b)[0] for b in blocks]
                heights = []
                for s in range(length):
                    term, total = F(1), F(1)
                    for j in range(1, length):
                        term *= lambdas[(s+j-1) % length]
                        total += term
                    require((q*total).denominator == 1, 'integer cyclic contraction sum')
                    heights.append(int(q*total))
                require(all(heights[s]-lambdas[s]*heights[(s+1) % length] == q-p
                            for s in range(length)), 'cyclic contraction telescope')
                hs = [2*p*h+1 for h in heights]
                cert, _ = energy(blocks, hs)
                require(cert is not None, 'uniform odd contraction')
                require(max(hs) <= 2*length*q*p*p+1, 'uniform contraction cost')
                d, rs = numerators(word)
                common = prod(rs)
                cert, delta = energy(blocks, [common//r for r in rs])
                require(cert is not None and len(set(cert['p'])) == 1,
                        'zero weights within contraction cone')
                require(all(value == 0 for value in delta), 'exact zero-weight fibre')
    for row in data['native_cycles']:
        p, c, word = row['multiplier'], row['offset'], tuple(row['word'])
        for rep in data['repetitions']:
            d, bs = full_list(word*rep, p, c)
            require([n//d for n in bs[:len(word)*rep]] == row['orbit']*rep,
                    'complete native cycle reproduced')
            require(all(n > 0 and n % d == 0 and (n//d) % 2 for n in bs),
                    'native complete list positive odd integral')
            require(even_image(bs) == 2*d, 'native strict band empty')
            cert, delta = energy((word,)*rep, multiplier=p, offset=c)
            require(all(value == 0 for value in delta), 'native whole-cycle zero fibre')
            require(cert is None or not cert['certificate'], 'native energy guard rejects')
    for word, gap in [((1, 1, 5), 20), ((1, 3, 3), 26)]:
        repeated = word*100
        cert, delta = energy((repeated[:121], repeated[121:]), multiplier=5)
        require(cert is not None and not cert['certificate'], 'native unequal-cut guard fails')
        require(all(abs(value) == gap for value in delta), 'native joined integer gap')
    for blocks, hs, common in [(((1, 1), (5,)), (83, 13), 1079),
                               (((1,), (3, 3)), (43, 17), 731)]:
        cert, delta = energy(blocks, hs, multiplier=5)
        require(cert is not None and cert['p'] == [common, common], 'native weighted collision')
        require(delta == [0, 0], 'native weighted zero')
    for k in range(2, 101):
        a = (3**k).bit_length()
        d, bs = full_list((1,)*(k-1)+(a-k+1,))
        require(0 < bs[-1] < d, 'dilute one-block literal mass two')
    print('uniform contraction, four native cycles, terminal repetitions, dilute family')
