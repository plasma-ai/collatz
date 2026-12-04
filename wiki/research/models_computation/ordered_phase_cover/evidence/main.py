"""Exact evidence for ordered phase covers and signed full-conductor filters.

Default: complete binary replay through length 16, all finite sparse and
period-two exceptions, retained positive, Green and nonzero endpoint filters,
native controls, exhaustive triple and pruned interval obstructions, exact
window images, signed equations, joint fibers, certified band periods,
ordinary cylinders, common residue lifts and complete common-level covers.
It also covers the conditional native shell-envelope consumer and all 16
finite shell certificates, including the upper-convergent monotonicity failure.
--quick reduces the declared word, image and subset domains and omits the
large word, triple loop and first-eighteen-column marginal enumerations.
It also reduces the continued-fraction enclosure to 2048 bits and omits
the two large streamed common-level covers and the three largest shell
certificates. It does not warrant the upper-convergent counterexample.
It is a smoke check, never the finite warrant for the complete claims.
"""
from __future__ import annotations

import itertools
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser
from util.core import (
    compression, egcd, levels, max_valuation, numerators, projected,
    radix, require, root, shift_poly, window_check,
)

ASSETS = Path(__file__).resolve().parent / 'assets'


def word(name):
    return tuple(json.loads((ASSETS / (name + '.json')).read_text())['word'])


def controls():
    cases = [
        ((2,), 3, 1, (1,)),
        ((1, 1, 3), 3, 1, (F(19, 5), F(31, 5), F(49, 5))),
        ((1, 3), 3, 1, (F(5, 7), F(11, 7))),
        ((1, 2), 3, -1, (5, 7)),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1, (17, 25, 37, 55, 41, 61, 91)),
        ((1, 1, 5), 5, 1, (13, 33, 83)),
        ((1, 3, 3), 5, 1, (17, 43, 27)),
    ]
    for w, m, offset, expected in cases:
        D, C = numerators(w, m)
        x = tuple(F(offset*c, D) for c in C)
        require(x == expected, 'complete native control vector')
        require(all(m*x[j]+offset == (1 << a)*x[(j+1) % len(w)] for j, a in enumerate(w)), 'native multiplier and offset')
        if all(v.denominator == 1 for v in x):
            require(all(int(v) > 0 and int(v) % 2 for v in x), 'ordinary control phases')
    D, C = numerators((1, 3, 3), 5)
    c = sorted(C)
    N = c[0]-2*c[1]+c[2]
    require(D == 3 and radix(N, (2, 5))[-1] == 9 and radix(N)[-1] == 1, 'unsafe multiplier-five stripping is rejected')


def binary_replay(quick):
    counts = [0, 0, 0]
    for r in range(2, (10 if quick else 16)+1):
        bases = {}
        for t in range(1, r):
            w = tuple(1+(j+1)*t//r-j*t//r for j in range(r))
            bases[t] = {w[j:]+w[:j] for j in range(r)}
        for w in itertools.product((1, 2), repeat=r):
            if (1 << sum(w)) <= 3**r:
                continue
            D, C = numerators(w)
            counts[0] += 1
            if min(C) > D and max(C) < 2*min(C):
                counts[1] += 1
                require(w in bases[sum(w)-r], 'narrow binary mechanical profile')
                if len(set(C)) == r:
                    counts[2] += 1
                    require(math.gcd(r, sum(w)) == 1, 'primitive fixed-shift coprimality')
                    ranks = {x: i for i, x in enumerate(sorted(C))}
                    require(len({(ranks[C[(i+1) % r]]-ranks[C[i]]) % r for i in range(r)}) == 1, 'narrow complete successor shift')
                    require(math.gcd(D, C[0]) == 1, 'mechanical original gcd')
    if not quick:
        require(counts == [32737, 427, 347], 'complete binary profile counts')
    print('  binary profiles / narrow / primitive:', counts, flush=True)


def compositions(total, count, prefix=()):
    if count == 1:
        yield prefix+(total,)
    else:
        for a in range(1, total-count+2):
            yield from compositions(total-a, count-1, prefix+(a,))


def jumps_replay(quick):
    count = one = 0
    for r in range(2, (7 if quick else 10)+1):
        for A in range(r+1, 2*r):
            if math.gcd(r, A) != 1:
                continue
            mechanical = tuple((j+1)*A//r-j*A//r for j in range(r))
            rotations = {mechanical[j:]+mechanical[:j] for j in range(r)}
            for w in compositions(A, r):
                lev = levels(w)
                kap = [F(1, 2)**(lev[q-1]+(q == 0))-F(1, 2)**lev[q] for q in range(r)]
                s = sum(bool(x) for x in kap)
                count += 1
                require(s != 2, 'no two jumps with positive letters')
                if s == 1:
                    one += 1
                    require(w in rotations, 'single jump is mechanical')
    if not quick:
        require((count, one) == (87916, 216), 'complete positive-composition counts')
    print('  positive compositions / one-jump words:', count, one, flush=True)


def coupled_filters(w):
    r, A = len(w), sum(w)
    g = math.gcd(r, A)
    p, q = r//g, A//g
    _, s, t = egcd(p, q)
    D, C = numerators(w)
    mod = abs(D)
    Y = pow(pow(2, s, mod)*pow(3, t, mod) % mod, -1, mod)
    U = pow(3, p, mod)*pow(2, -q, mod) % mod
    require(pow(U, g, mod) == 1 and pow(Y, p, mod) == pow(2, -1, mod)*pow(U, -t, mod) % mod, 'noncoprime root and seam')
    B = [0]*p
    prefix = 0
    for j, a in enumerate(w):
        e = q*j-p*prefix
        rho, n = e % p, e//p
        B[rho] += pow(2, -n, mod)*pow(U, -s*j-t*(prefix+n), mod)
        B[rho] %= mod
        prefix += a
    S = sum(v*pow(Y, i, mod) for i, v in enumerate(B)) % mod
    require(pow(3, r-1, mod)*S % mod == C[0] % mod, 'native full numerator from coupled coordinates')
    f0, f1 = (Y-1)*S % mod, (Y*U-1)*S % mod
    kap0 = [(B[i-1]*(pow(2, -1, mod)*pow(U, -t, mod) if i == 0 else 1)-B[i]) % mod for i in range(p)]
    kap1 = [(B[i-1]*(pow(2, -1, mod)*pow(U, 1-t, mod) if i == 0 else U)-B[i]) % mod for i in range(p)]
    require(sum(v*pow(Y, i, mod) for i, v in enumerate(kap0)) % mod == f0, 'first seam filter')
    require(sum(v*pow(Y, i, mod) for i, v in enumerate(kap1)) % mod == f1, 'second seam filter')
    require(math.gcd(f0, f1, mod) == math.gcd(C[0], mod), 'full conductor gcd, all prime powers')
    return math.gcd(C[0], mod), math.gcd(f0, mod), math.gcd(f1, mod)


def noncoprime_replay(quick):
    require(coupled_filters((1, 2)+(1,)*11+(2,)*19) == (1, 5, 1), 'single-filter false-factor example')
    coupled_filters((1, 3))
    count = 0
    for r in range(2, (5 if quick else 7)+1):
        for w in itertools.product((1, 2, 3), repeat=r):
            if math.gcd(r, sum(w)) <= 1 or any(w >= w[j:]+w[:j] for j in range(1, r)):
                continue
            coupled_filters(w)
            count += 1
    if not quick:
        require(count == 149, 'complete noncoprime primitive census')
    print('  noncoprime primitive words:', count, flush=True)


def band_word(r, A, J):
    b = tuple((j+1)*A//r-j*A//r for j in range(r))
    k = [int(j*A % r in J) for j in range(r)]
    return tuple(b[j]+k[j]-k[(j+1) % r] for j in range(r)), b, k


def band_replay(quick):
    rng = random.Random(11002)
    cells = ((5, 8), (17, 27)) if quick else ((5, 8), (17, 27), (41, 65), (306, 485))
    for r, A in cells:
        t = A-r
        require(3**r < 2**A and 2**(r*A-1) < 3**(r*r), 'exact good-cell condition')
        if t <= 10:
            sets = ({q+1 for q, bit in enumerate(bits) if bit} for bits in itertools.product((0, 1), repeat=t-1))
        else:
            sets = ({q for q in range(1, t) if rng.randrange(2)} for _ in range(100))
        count = maxg = 0
        for J in sets:
            w, b, k = band_word(r, A, J)
            D, C = numerators(w)
            _, Cb = numerators(b)
            require(set(w) <= {1, 2, 3}, 'literal native branch bounds')
            deduct = sum(3**(r-1-j)*2**(j*A//r-1) for j in range(1, r) if k[j])
            require(C[0] == Cb[0]-deduct, 'single correlated subset numerator')
            ks, bs, ranks = projected(w, C)
            require(ks == k and bs == list(b) and all(ranks[j] == j*A % r for j in range(r)), 'all scales and successor ranks recovered')
            require(min(C) == C[0] and max(C) < 3*C[0]+D and 12*C[0] > r*r*D, 'complete rational band and height')
            if r >= 9 and t-1 not in J:
                require(max(C) < 3*C[0], 'strict-band subfamily')
            Y = root(r, A, D)
            f = (1+(Y-1)*sum(pow(Y, q, D) for q in J)) % D
            require(math.gcd(f, D) == math.gcd(C[0], D), 'weighted full-conductor gcd')
            require(math.gcd(C[0], D) < D, 'finite sample nonintegrality')
            maxg = max(maxg, math.gcd(C[0], D))
            count += 1
        print('  band cell', (r, A), 'profiles', count, 'max gcd', maxg, flush=True)
    D, C = numerators((1, 1, 2, 1, 3, 1, 1, 3))
    require(D == 1631 and math.gcd(D, C[0]) == 7, 'weighted gcd-one counterexample')


def single_interval():
    require(3**2560 > 3138**30*256**399, 'infinite-tail exact base')
    require(257**399 < 9*256**399, 'infinite-tail monotonicity')
    require(69+36000 < 523*69, 'normalized logarithmic constant')
    bypass = checked = maxg = 0
    exceptions = []
    for r in range(2, 256):
        for A in range(r+1, 2*r):
            D = 2**A-3**r
            if D <= 0 or math.gcd(r, A) != 1 or A-r < 2:
                continue
            L = r-(r+2)//3
            if 6*3**L*2**A <= D*3**r:
                bypass += 1
                continue
            count = 0
            for l, d in itertools.combinations(range(1, A-r+1), 2):
                w, _, _ = band_word(r, A, set(range(l, d)))
                _, C = numerators(w)
                coeff = [0]*r
                coeff[0], coeff[l], coeff[d] = 1, -1, 1
                N, _, span = compression(coeff, A)
                require(N.denominator == 1 and N and N.numerator % 3, 'nonzero terminal signed monomial')
                N = int(N)
                require(span <= L and abs(N)*3**r < 6*3**span*2**A, 'three-term strict size estimate')
                g = math.gcd(D, C[0])
                require(g == math.gcd(D, N) and g < D, 'finite full-conductor exclusion')
                maxg = max(g, maxg)
                checked += 1
                count += 1
            exceptions.append((r, A, count))
    require(exceptions == [(3, 5, 1), (4, 7, 3), (5, 8, 3), (5, 9, 6), (6, 11, 10), (8, 13, 10)], 'all exceptional cells')
    require((bypass, checked, maxg) == (8220, 33, 7), 'complete finite one-interval closure')


def triple_and_pair_obstruction(quick):
    w = word('correlation_word')
    D, C = numerators(w)
    require(len(w) == 306 and sum(w) == 485 and math.gcd(D, C[0]) == 1 and len(set(C)) == 306, 'complete correlation profile')
    require(1651*D < min(C) < 1652*D and (min(C) << 80) < max(C) < (min(C) << 81), 'exact correlation height and range')
    cs = sorted(C)
    for i, x in enumerate(cs):
        for y in cs[:i]:
            require(radix(x-y)[-1] >= D, 'unscaled pair obstruction')
    if not quick:
        best = None
        count = 0
        for i in range(304):
            for j in range(i+1, 305):
                start = cs[i]-2*cs[j]
                for k in range(j+1, 306):
                    N = start+cs[k]
                    require(N != 0, 'nonzero triple')
                    red = radix(N)[-1]
                    best = red if best is None else min(best, red)
                    count += 1
        require(count == 4728720 and 1507*D < 1000*best < 1508*D, 'all triple minimum above conductor')
    ranks = {j: q for q, j in enumerate(sorted(range(len(C)), key=C.__getitem__))}
    require(ranks[303] == ranks[7]+1 and ranks[302] == ranks[13]+1, 'adjacent original-rank endpoint pairs')
    a, b, red = radix((C[303]-C[7])-(C[302]-C[13]))
    require((a, b) == (4, 3) and 79*D < 10000*red < 80*D, 'four-phase repair certificate')


def valuation_self_test():
    rng = random.Random(11004)
    for count in range(2, 40):
        vals = [rng.randrange(1, 10**20) for _ in range(count)]
        for p in (2, 3):
            brute = 0
            for i, x in enumerate(vals):
                for y in vals[:i]:
                    n, z = 0, abs(x-y)
                    while z and z % p == 0:
                        n += 1
                        z //= p
                    brute = max(brute, n)
            require(max_valuation(vals, p) == brute, 'valuation bound versus brute force')
    vals = [7, 7+2**193, 7+3**179, 7]
    require(max_valuation(vals, 2) == 193 and max_valuation(vals, 3) == 179, 'deep residues and duplicates')


def tall_interval_obstruction():
    w = word('interval_word')
    D, C = numerators(w)
    r, A = len(w), sum(w)
    require((r, A) == (15601, 24727) and math.gcd(D, C[0]) == 1 and len(set(C)) == r, 'complete tall original profile')
    h, M = min(C), max(C)
    require(74043*D < h < 74044*D and (h << 524) < M < (h << 525), 'exact tall height and spread')
    require(2*r*D < 3**r, 'sufficient exact good-cell inequality')
    ks, bs, ranks = projected(w, C)
    require(max(ks) == 524 and set(bs) == {1, 2}, 'tall exact scales and effective alphabet')
    require(all((ranks[(j+1) % r]-ranks[j]) % r == A-r for j in range(r)), 'tall complete fixed rank shift')
    cs = sorted(C)
    gaps = [cs[i+1]-cs[i] for i in range(r-1)]
    a, b, best, zeros, tested = window_check(gaps, D, 16)
    require((a, b, zeros, tested) == (33, 24, 0, 45288), 'all adjacent-gap window bounds and counts')
    require(6308*D < 1000*best < 6309*D, 'global adjacent-gap minimum including all omitted pairs')
    intervals = [cs[j]-cs[i] for i in range(r-1) for j in range(i+1, min(i+3, r))]
    a, b, best, _, tested = window_check(intervals, D)
    require(len(intervals) == 31199 and (a, b, tested) == (43, 24, 205917), 'all length-two interval bounds and count')
    require(best is not None and best >= D, 'length-two intervals fail throughout')
    ranks = {j: q for q, j in enumerate(sorted(range(r), key=C.__getitem__))}
    require(0 < ranks[8]-ranks[6] <= 4 and 0 < ranks[15591]-ranks[22] <= 4, 'length-four rank intervals')
    a, b, red = radix((C[8]-C[6])-(C[15591]-C[22]))
    require((a, b) == (8, 11) and 1619*D < 10000*red < 1620*D, 'length-four exact repair certificate')


def retained_wide_profiles_and_filters():
    filters = json.loads((ASSETS/'kernel_filters.json').read_text())
    for name, expected_gcd, expected_scale, qnorm in [('wide_word', 1, 22, 2826), ('prime_word', 929, 17, 581)]:
        original = word(name)
        D, C = numerators(original)
        r, A = len(original), sum(original)
        require((r, A) == (306, 485) and math.gcd(D, C[0]) == expected_gcd, 'mandatory complete word and reduced conductor')
        require(len(set(C)) == r, 'mandatory distinct rational phases')
        k, b, ranks = projected(original, C)
        require(max(k) == expected_scale and set(b) == {1, 2}, 'mandatory native and normalized scale data')
        require(all((ranks[(j+1) % r]-ranks[j]) % r == 179 for j in range(r)), 'mandatory complete successor order')
        require(all(radix(C[i]-C[j])[-1] >= D for i in range(r) for j in range(i)), 'mandatory unscaled pair obstruction')
        triple = (167, 186, 152) if name == 'wide_word' else (256, 17, 19)
        i, j, k = triple
        require(C[i] < C[j] < C[k] and radix(C[i]-2*C[j]+C[k])[-1] < D, 'triple repair for mandatory witness')
        data = filters[name]
        rotation = data['source_rotation']
        w = original[rotation:]+original[:rotation]
        D, C = numerators(w)
        require(C[0] == min(C), 'recorded filter rotation is actual minimum')
        lev = levels(w)
        H = 1+max(lev)
        scale = 1 << H
        Q = data['Q']
        require(len(Q) == 96 and sum(abs(v) for v in Q) == qnorm, 'retained exact filter coefficients')
        coeff = [sum(v*2**(H-lev[(q-j) % r]-(q < j)) for j, v in enumerate(Q)) for q in range(r)]
        require(all(coeff[A*j % r] == 0 for j in range(data['window'])), 'exact cancelled temporal window')
        N, start, span = compression(coeff, A)
        require(N.denominator == 1 and N == data['N'] and N != 0, 'independent nonzero integer compression')
        N = int(N)
        Y = root(r, A, D)
        pval = sum(pow(2, -v, D)*pow(Y, q, D) for q, v in enumerate(lev)) % D
        qval = sum(v*pow(Y, j, D) for j, v in enumerate(Q)) % D
        require(pow(3, r-1, D)*pval % D == C[0] % D, 'original source numerator retained')
        unit = pow(3, span+start, D)*pow(2, -(start*A//r), D) % D
        require(N % D == unit*scale*pval*qval % D, 'full conductor filter congruence')
        red = radix(N)[-1]
        require(0 < red < D, 'kernel certificate without trusting lattice discovery')
        if name == 'wide_word':
            require(3794*D < 100000*red < 3795*D, 'wide kernel ratio')
        else:
            require(4231*D < 100000000*red < 4232*D, 'prime kernel ratio')


def signed_collisions(quick):
    require(128*(36-7) > 100*(36+1) and 513 < 2**10 and 3**10 > 2**15, 'forced-zero pigeonhole constants')
    require(8368*128 < 2**21 and 7*(36+1) > 210, 'forced-zero compression constants')
    r, A = 17, 27
    p = [F(1)]*r
    q = [0]*r
    q[0], q[1], q[10], q[11] = 4, -4, -6, 6
    coeff = [sum(q[j]*shift_poly(p, j)[i] for j in range(r)) for i in range(r)]
    target = [0]*r
    target[0], target[10] = 2, -3
    N, _, span = compression(coeff, A)
    require(coeff == target and N == 0 and span == 1, 'nonzero spatial polynomial with zero compression')
    rng = random.Random(11006)
    count = cert = 0
    for r, A in ((17, 27), (41, 65)):
        for _ in range(2 if quick else 12):
            J = {q for q in range(1, A-r) if rng.randrange(2)}
            w, _, _ = band_word(r, A, J)
            D, _ = numerators(w)
            P = [F(1, 2) if q in J else F(1) for q in range(r)]
            cols = [shift_poly(P, j) for j in range(r)]
            W = [A*j % r for j in range(3)]
            buckets = {}
            for i, j in itertools.combinations(range(r), 2):
                key = tuple(cols[i][q]+cols[j][q] for q in W)
                if key not in buckets:
                    buckets[key] = (i, j)
                    continue
                a, c = buckets[key]
                Q = [0]*r
                Q[i] += 1
                Q[j] += 1
                Q[a] -= 1
                Q[c] -= 1
                require(any(Q) and min(Q) >= -1 and max(Q) <= 1, 'restricted signed collision')
                coeff = [cols[i][q]+cols[j][q]-cols[a][q]-cols[c][q] for q in range(r)]
                require(all(coeff[q] == 0 for q in W), 'collision cancels the selected window')
                N, _, _ = compression(coeff, A)
                require(N != 0, 'finite restricted collisions have nonzero compression')
                count += 1
                cert += radix(N.numerator)[-1] < D
    if not quick:
        require((count, cert) == (10719, 4628), 'complete first-test collision counts')
    print('  signed subset collisions / certificates:', count, cert, flush=True)



def digit_cells(quick):
    from util.digits import one
    cases = [(5, 8, 24, 11, 3, 4, 2), (17, 27, 108, 53, 7, 6, 3),
             (41, 65, 867, 433, 11, 8, 4), (306, 485, 72058, 36028, 16, 15, 7)]
    for r, A, hmax, count, forward, backward, both in cases[:2] if quick else cases:
        d = one(r, A)
        require(not d['closed'], 'no ordinary closed phase vector in this complete cell')
        require((d['ordinary_minimum_bound'], d['starts'], d['forward_longest'],
                 d['backward_longest'], d['both_longest']) ==
                (hmax, count, forward, backward, both), 'exact two-end propagation counts')


def gap_structure():
    cases = [((1, 2), 3, -1), ((1, 1, 1, 2, 1, 1, 4), 3, -1),
             ((1, 1, 5), 5, 1), ((1, 3, 3), 5, 1), ((1, 1, 3), 3, 1),
             (word('wide_word'), 3, 1), (word('prime_word'), 3, 1)]
    for w, m, offset in cases:
        D, C = numerators(w, m)
        x = [F(offset*v, D) for v in C]
        r = len(w)
        order = sorted(range(r), key=x.__getitem__)
        ranks = {j: q for q, j in enumerate(order)}
        sigma = [w[j] for j in order]
        tau = [w[(j-1) % r] for j in order]
        pi = [ranks[(j+1) % r] for j in order]
        queues = {a: [q for q in range(r) if tau[q] == a] for a in set(w)}
        counts = dict.fromkeys(queues, 0)
        for q, a in enumerate(sigma):
            require(pi[q] == queues[a][counts[a]], 'complete monotone subsequence matching')
            counts[a] += 1
        breaks = {q for q in range(r-1) if sigma[q] != sigma[q+1] or pi[q+1] != pi[q]+1}
        B = 1+len(breaks)
        gaps = [x[order[q+1]]-x[order[q]] for q in range(r-1)]
        beta = {q: pi[q] for q in range(r-1) if q not in breaks}
        require(len(set(beta.values())) == len(beta), 'gap partial injection')
        starts = set(range(r-1))-set(beta.values())
        require(len(starts) == B-1, 'chain count')
        covered = set()
        for q in starts:
            chain = [q]
            while chain[-1] in beta:
                nxt = beta[chain[-1]]
                require(nxt not in chain, 'no multiplicative gap cycle')
                chain.append(nxt)
            covered.update(chain)
            S = sum(sigma[j] for j in chain[:-1])
            u = gaps[chain[0]] / (1 << (S+1))
            prefix = 0
            for i, j in enumerate(chain):
                require(gaps[j] == (1 << (S+1-prefix))*m**i*u, 'exact full gap chain')
                if i < len(chain)-1:
                    prefix += sigma[j]
            if all(v.denominator == 1 for v in x):
                require(u.denominator == 1 and u > 0, 'ordinary even spacing factor')
        require(len(covered) == r-1, 'complete chain partition')
        runs_s = 1+sum(a != b for a, b in zip(sigma, sigma[1:]))
        runs_t = 1+sum(a != b for a, b in zip(tau, tau[1:]))
        require(B-1 <= runs_s-1+runs_t-len(set(w)), 'input/output run bound')
        for n in range(1, min(r, 20)+1):
            factors = [tuple(w[(j+i) % r] for i in range(n)) for j in range(r)]
            require(len(set(factors)) <= 1+n*(B-1), 'factor complexity from complete rank cuts')


def fixed_filter_failures():
    for name in ('wide_word', 'prime_word'):
        w = word(name)
        D, C = numerators(w)
        r, A = len(w), sum(w)
        coeff = [F(1, 2)**n for n in levels(w)]
        for depth in range(1, 5):
            coeff = [coeff[q-1]*(F(1, 2) if q == 0 else 1)-coeff[q] for q in range(r)]
            N, _, _ = compression(coeff, A)
            require(N != 0 and math.gcd(D, N.numerator) == math.gcd(D, C[0]), 'repeated Abel full-conductor gcd')
            red = radix(N.numerator)[-1]
            require(red >= D, 'specified fixed Abel filter fails to exclude')
            if depth == 2:
                require(red > (21 if name == 'wide_word' else 1)*D, 'depth-two scope')
        if name == 'prime_word':
            a, b, red = radix(C[21]-4*C[233])
            require((a, b) == (0, 8) and red < D, 'scaled-pair repair retains the complete conductor')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    tests = [
        ('complete native controls', controls),
        ('original-rank shuffle and complete gap chains', gap_structure),
        ('binary narrow-profile replay', lambda: binary_replay(args.quick)),
        ('positive-word twisted jump restriction', lambda: jumps_replay(args.quick)),
        ('noncoprime coupled full-conductor filters', lambda: noncoprime_replay(args.quick)),
        ('correlated band subsets', lambda: band_replay(args.quick)),
        ('complete ordinary two-end cells', lambda: digit_cells(args.quick)),
        ('one-interval finite closure and tail constants', single_interval),
        ('exact valuation pruning self-test', valuation_self_test),
        ('triple obstruction and adjacent repair', lambda: triple_and_pair_obstruction(args.quick)),
        ('mandatory full words and explicit kernel filters', retained_wide_profiles_and_filters),
        ('fixed Abel failures and scaled-pair repair', fixed_filter_failures),
        ('signed subset first test and zero-compression counterexample', lambda: signed_collisions(args.quick)),
    ]
    from util.filters import tests as filter_tests
    tests.extend(filter_tests())
    from util.lifts import tests as lift_tests
    tests.extend(lift_tests(args.quick))
    if not args.quick:
        tests.append(('complete tall interval obstruction and length-four repair', tall_interval_obstruction))
    from util.integer_checks import tests as integer_tests
    tests.extend(integer_tests(args.quick))
    from util.native_checks import tests as native_tests
    tests.extend(native_tests(args.quick))
    from util.joint_checks import tests as joint_tests
    tests.extend(joint_tests(args.quick))
    from util.shell_envelope import tests as shell_tests
    tests.extend(shell_tests(args.quick))
    for name, run in tests:
        try:
            run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(name, True)
    if args.quick:
        print('QUICK scope: large witness and census tails omitted; no complete finite warrant.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
