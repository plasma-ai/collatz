"""Exact bounded-rounding certificates and peak-extraction counterexamples.

The nearest-power boxes are completely enumerated. Wider boxes use positive
certificates, not a census. No numerical optimization is imported or trusted.
The general maximum theorem is proved in prose, not inferred from these tests.
"""

import json
from fractions import Fraction as Q
from pathlib import Path

from . import literal_mixtures as lm

HERE = Path(__file__).resolve().parents[1]
CHECKS = 0


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(message)


def floorlog(x):
    n = x.numerator.bit_length()-x.denominator.bit_length()
    if Q(2)**n > x:
        n -= 1
    need(Q(2)**n <= x < Q(2)**(n+1), 'exact dyadic bracketing')
    return n


def bounds(V, A, radius):
    K = len(V)
    result = [[0]]
    for i in range(1, K):
        h = floorlog(V[i]/V[0])
        result.append(list(range(max(i, h-radius),
                                 min(A-K+i, h+1+radius)+1)))
    return result


def box_words(V, A, radius):
    box = bounds(V, A, radius)
    K = len(V)

    def visit(B):
        if len(B) == K:
            full = B+[A]
            yield tuple(full[i+1]-full[i] for i in range(K))
            return
        for b in box[len(B)]:
            if b > B[-1]:
                yield from visit(B+[b])

    yield from visit([0])


def mixture(e, c, V, J, terms, box=None):
    K, A = len(e), sum(e)
    D = 2**A-3**K
    total_v = [Q(0)]*K
    total_j = [Q(0)]*K
    for term in terms:
        f, coefficient = term['word'], Q(term['coefficient'])
        need(coefficient > 0 and len(f) == K and sum(f) == A
             and min(f) >= 1, 'positive same-count literal component')
        need(lm.rank(f) < lm.rank(e), 'strict original primitive rank')
        need((c*lm.rho(f)) % D == 0, 'whole determinant admission')
        xs, W = lm.states(f, c), lm.powers(f)
        if box is not None:
            B = [w.bit_length()-1 for w in W]
            need(all(B[i] in box[i] for i in range(K)), 'every widened prefix')
        for i in range(K):
            total_v[i] += coefficient*W[i]
            total_j[i] += coefficient*W[i]*xs[i]
    need(total_v == V and total_j == J, 'complete forcing and cofactor mixture')


def geometric_data(e, c):
    K, A = len(e), sum(e)
    E = 2**(A-K)-1
    W, xs = lm.powers(e), lm.states(e, c)
    H, current = [Q(0)]*K, W[:]
    for j in range(K):
        H = [x+Q(y, 2**(j+1)) for x, y in zip(H, current)]
        current = lm.shift(current, A)
    JH = [E*w*x-c*h for w, x, h in zip(W, xs, H)]
    M = max(xs)
    Z = [M*h-j for h, j in zip(H, JH)]
    need(all(z > 0 for z in Z), 'strict positive maximum defect')
    critical = max(x/y for x, y in zip(lm.shift(Z, A), Z))
    return xs, W, H, JH, critical


def main():
    data = json.loads((HERE/'assets/rounding_peak_inputs.json').read_text())
    need(len(data['cases']) == 16, 'sixteen non-elementary rounding cases')
    box_counts = []
    empty = []
    for row in data['cases']:
        e, c, G = row['word'], row['forcing'], row['G']
        K, A = len(e), sum(e)
        D, E = 2**A-3**K, 2**(A-K)-1
        need(set(e) == {1, 2} and D > 0 and A < 2*K and E % G,
             'non-elementary mixed binary domain')
        from math import gcd
        need(G == D//gcd(D, c), 'full native admission modulus')
        V, J = lm.shadow(e, c, 3)
        admitted, tested = [], 0
        for f in box_words(V, A, 0):
            tested += 1
            if lm.rho(f) % G == 0 and lm.rank(f) < lm.rank(e):
                lm.states(f, c)
                admitted.append(f)
        nearest = row['nearest']
        need(len(admitted) == nearest['strict_targets'], 'complete nearest-box count')
        if not admitted:
            need(nearest.get('no_strict_target'), 'empty-box certificate type')
            empty.append([K, A, G])
        else:
            dual = list(map(Q, nearest['separator']))
            need(len(dual) == K, 'whole separating functional')
            value = sum(a*b for a, b in zip(dual, V))
            values = [sum(a*b for a, b in zip(dual, lm.powers(f))) for f in admitted]
            need(value < 0 and min(values) >= 0, 'exact complete-box separation')
            need(value == Q(nearest['shadow_pairing'])
                 and min(values) == Q(nearest['minimum_target_pairing']),
                 'retained exact dual values')
        mixture(e, c, V, J, row['widened_terms'], bounds(V, A, 1))
        box_counts.append(dict(K=K, A=A, G=G, all_words=tested,
                               admitted_strict=len(admitted)))
    need(empty == [[18, 30, 91595], [21, 34, 200063]], 'two empty nearest boxes')

    # Exercise the proved cyclic quadratic certificate on every retained source.
    sources = json.loads((HERE/'assets/literal_mixture_inputs.json').read_text())['binary_pole_eight']
    for row in sources:
        e, c = row['word'], row['forcing']
        xs, W, H, _, critical = geometric_data(e, c)
        M, E, K = max(xs), 2**(sum(e)-len(e))-1, len(e)
        a = Q(c, M-c)
        p = 9/(9-4*(1-a)**2)
        z = [Q(x-c, M-c) for x in xs]
        r = [2*h/(E*w)-1 for h, w in zip(H, W)]
        d = [rr-p*(zz*zz-Q(1, 8)) for rr, zz in zip(r, z)]
        need(0 < a < 1 and min(r) > 0 and min(d) >= 0, 'cyclic quadratic bound')
        need(p*(1+2*a) >= Q(9, 5), 'uniform quadratic coefficient bound')
        for i, letter in enumerate(e):
            j = (i+1) % K
            if letter == 1:
                need(r[j] == r[i]+1 and z[j] == Q(3, 2)*z[i]+a,
                     'coupled source-one row')
                need(d[j] >= d[i], 'source-one quadratic defect')
            else:
                need(r[j] == r[i]/2 and z[j] == Q(3, 4)*z[i],
                     'coupled source-two row')
                need(d[j]-d[i]/2 == p*(1-z[i]**2)/16 >= 0,
                     'exact source-two quadratic defect')
            need(3*(1+2*a)*r[i]-5*z[i]+2 > 0, 'strict peak margin')
        V, J = lm.shadow(e, c, 3)
        need(max(j/v for j, v in zip(J, V)) < M and critical < 8,
             'strict pole-eight maximum bound')
    need(Q(53, 40)-Q(27, 5)*Q(25, 54)**2 == Q(181, 1080),
         'completed-square constant')

    # All six words, including the non-strict rotations, are examined.
    e, c = [1, 2, 2], 5
    V, J = lm.shadow(e, c, 3)
    need(lm.states(e, c) == [23, 37, 29] and V == [9, 36, 96]
         and J == [285, 900, 2880], 'minimal peak-extraction control')
    full = list(lm.words(3, 5))
    need(len(full) == 6, 'complete minimal same-count domain')
    maxima = [max(lm.states(f, c)) for f in full]
    need(sorted(maxima) == [37, 37, 37, 49, 49, 49], 'no smaller-maximum target')
    mixture(e, c, V, J, [dict(word=f, coefficient=str(a)) for f, a in
                        [([1, 1, 3], 4), ([1, 3, 1], 2), ([3, 1, 1], 3)]])
    need(max(j/v for j, v in zip(J, V)) == Q(95, 3) < 37,
         'shadow bound does not pass to a component')

    e, c = [1, 2, 1, 2, 2, 1, 2, 2, 2], 2617
    full = list(lm.words(9, 15))
    targets = [f for f in full if lm.rho(f) % 5 == 0 and lm.rank(f) < lm.rank(e)]
    need(len(full) == 3003 and len(targets) == 495, 'complete E9 strict domain')
    need(max(lm.states(e, c)) == 21209
         and min(max(lm.states(f, c)) for f in targets) == 23897,
         'nontrivial-modulus peak trap')

    e, c = [1, 1, 2, 3], 47
    xs, _, _, _, critical = geometric_data(e, c)
    need(xs == [73, 133, 223, 179] and critical == Q(689, 82),
         'exact nonbinary pole threshold')
    V8, J8 = lm.shadow(e, c, 3)
    V16, J16 = lm.shadow(e, c, 4)
    need(J8[0]/V8[0] == Q(925, 4) > max(xs), 'nonbinary pole-eight failure')
    need(max(j/v for j, v in zip(J16, V16)) == Q(357, 2) < max(xs),
         'source-dependent pole repair')
    print(json.dumps(dict(checks=CHECKS, nearest_boxes=box_counts,
                          widened_certificates=16, quadratic_sources=len(sources),
                          peak_guards=['minimal_native5', 'E9', 'nonbinary_native47'])))
