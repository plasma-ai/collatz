"""Exact author replay of the pole-five consumer and its retained first tests.

Uses only the standard library and assets/literal_cone_inputs.json.
No optimizer, previous output, or disposable scratch input is consulted.
"""
import json
from collections import defaultdict
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

CHECKS = 0

def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(message)

def powers(e):
    v, t = [], 1
    for a in e:
        v.append(t)
        t *= 2**a
    return v

def rho(e, a=3):
    return sum(a**(len(e)-1-i)*t for i, t in enumerate(powers(e)))

def shift(v, A):
    return v[1:]+[2**A*v[0]]

def primitive_rank(e):
    e = tuple(e)
    for p in range(1, len(e)+1):
        if len(e) % p == 0 and e[:p]*(len(e)//p) == e:
            return sum(e[:p])-p, sum(a > 1 for a in e[:p])
    raise RuntimeError('no primitive root')

def cycle(e, c, a=3, integral=True, positive=True):
    x = Q(c*rho(e, a), 2**sum(e)-a**len(e))
    initial, result = x, []
    for exponent in e:
        need(exponent >= 1 and (x > 0 if positive else x < 0), 'literal cycle with declared sign')
        if integral:
            need(x.denominator == 1 and x.numerator % 2 == 1,
                 'ordinary integer phase at its declared forcing')
        result.append(x)
        x = (a*x+c)/2**exponent
    need(x == initial, 'actual complete cyclic seam')
    return result

def shadow(e, c, integral_source=True):
    K, A = len(e), sum(e)
    E, W = 2**(A-K)-1, powers(e)
    H, z = [Q(0)]*K, W[:]
    for j in range(K):
        H = [u+Q(v, 2**(j+1)) for u, v in zip(H, z)]
        z = shift(z, A)
    xs = cycle(e, c, integral=integral_source)
    C = [w*x for w, x in zip(W, xs)]
    Z = [6*h-2*E*w for h, w in zip(H, W)]
    J = [4*E*u-6*c*h for u, h in zip(C, H)]
    need(shift(J, A) == [3*j+c*z for j, z in zip(J, Z)],
         'entire paid cofactor equation')
    need(all(z > 0 and z.denominator == 1 for z in Z+J),
         'positive integer shadow and cofactor')
    r = [2*h/(E*w)-1 for h, w in zip(H, W)]
    need(all(z > 0 for z in r), 'positive binary carry')
    product = Q(1)
    for i, a in enumerate(e):
        nxt = r[(i+1) % K]
        need(nxt == (r[i]+1 if a == 1 else r[i]/2), 'binary carry row')
        if a == 1:
            product *= 1+1/r[i]
    need(product == 2**(A-K), 'full cyclic carry product')
    need(3*(A-K) > 4*(2*K-A), 'positive determinant count inequality')
    need(any(a == 1 and r[i] < Q(2, 3) for i, a in enumerate(e)),
         'literal binary cone escape')
    need(any(y > 4*z for y, z in zip(shift(Z, A), Z)),
         'explicit violated binary-cone facet')
    return Z, J, r

def floorlog2(x):
    p = x.numerator.bit_length()-x.denominator.bit_length()
    if Q(2)**p > x:
        p -= 1
    need(Q(2)**p <= x < Q(2)**(p+1), 'exact dyadic floor')
    return p

def joined_family(Z, A, G, budget):
    K, cut = len(Z), len(Z)//2
    h = [floorlog2(z/Z[0]) for z in Z]
    choices = [[0]]+[list(range(max(i, h[i]-2), min(A-K+i, h[i]+3)+1))
                    for i in range(1, K)]
    weights = [3**(K-1-i) for i in range(K)]
    def partial(start, end):
        def rec(i, prefix, residue, outside):
            if i == end:
                yield tuple(prefix), residue, outside
                return
            for v in choices[i]:
                if prefix and v <= prefix[-1]:
                    continue
                extra = int(i > 0 and not h[i]-1 <= v <= h[i]+2)
                if outside+extra <= budget:
                    yield from rec(i+1, prefix+[v],
                                   (residue+weights[i]*2**v) % G,
                                   outside+extra)
        yield from rec(start, [], 0, 0)
    right, halves = defaultdict(list), 0
    for prefix, residue, outside in partial(cut, K):
        right[residue].append((prefix, outside))
        halves += 1
    result = []
    for prefix, residue, outside in partial(0, cut):
        halves += 1
        for tail, extra in right[(-residue) % G]:
            if outside+extra > budget or prefix[-1] >= tail[0]:
                continue
            B = prefix+tail+(A,)
            f = tuple(B[i+1]-B[i] for i in range(K))
            need(rho(f) % G == 0 and min(f) >= 1 and sum(f) == A,
                 'complete joined word, including the seam')
            result.append(f)
    need(len(set(result)) == len(result), 'no duplicated joined paths')
    return result, halves

def compositions(K, A):
    if K == 1:
        yield (A,)
        return
    for a in range(1, A-K+2):
        for tail in compositions(K-1, A-a):
            yield (a,)+tail

def main():
    global CHECKS
    CHECKS = 0
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'literal_cone_inputs.json').read_text())
    need(len(data['positive']) == 30 and len(data['box_separators']) == 3,
         'exact declared witness scope')
    seen = set()
    for row in data['positive']:
        e, c, G = row['word'], row['c'], row['G']
        K, A = len(e), sum(e)
        D = 2**A-3**K
        need((K, A) == (row['K'], row['A']) and set(e) == {1, 2},
             'mixed binary source counts')
        need(primitive_rank(e) == (A-K, A-K), 'primitive source')
        need(G == gcd(D, rho(e)) and c*G == D and c > 1,
             'whole minimal native modulus, not an ordinary source')
        need(tuple(e) not in seen, 'distinct phase-indexed sources')
        seen.add(tuple(e))
        Z, J, r = shadow(e, c)
        need(Z == row['V'] and J == row['J'], 'reconstructed shadow inputs')
        need(max(2+2/r[i] for i, a in enumerate(e) if a == 1)
             == Q(row['binary_cutoff']), 'exact source-dependent cutoff')
        forcing_sum, cofactor_sum = [Q(0)]*K, [Q(0)]*K
        nonbinary = False
        if 'budget' in row:
            fs, halves = joined_family(Z, A, G, row['budget'])
            need(len(fs) == row['targets'] and halves == row['halves'],
                 'complete adaptive repair-family count')
            need(sum(max(f) <= 2 for f in fs) == row['binary_targets'],
                 'repair-family binary count')
        for term in row['terms']:
            f, coefficient = term['word'], Q(term['coefficient'])
            need(len(f) == K and sum(f) == A and min(f) >= 1 and coefficient > 0,
                 'positive same-count literal component')
            need(rho(f) % G == 0, 'component pays the complete native modulus')
            xs, w = cycle(f, c), powers(f)
            if max(f) >= 3:
                nonbinary = True
                need(primitive_rank(f) < primitive_rank(e), 'strict original primitive rank')
            forcing_sum = [s+coefficient*t for s, t in zip(forcing_sum, w)]
            cofactor_sum = [s+coefficient*t*x for s, t, x in zip(cofactor_sum, w, xs)]
            if K > 12 and 'budget' not in row:
                h = [floorlog2(z/Z[0]) for z in Z]
                B = [v.bit_length()-1 for v in w]
                need(all(h[i]-1 <= B[i] <= h[i]+2 for i in range(1, K)),
                     'four-power positive certificate')
            if 'budget' in row:
                h = [floorlog2(z/Z[0]) for z in Z]
                B = [v.bit_length()-1 for v in w]
                need(all(h[i]-2 <= B[i] <= h[i]+3 for i in range(1, K)),
                     'six-power outer repair box')
                need(sum(not h[i]-1 <= B[i] <= h[i]+2 for i in range(1, K))
                     <= row['budget'], 'per-word coordinate-widening budget')
        need(nonbinary and forcing_sum == Z and cofactor_sum == J,
             'complete positive mixture, paid cofactor, and a strict component')
    for row in data['box_separators']:
        Z, J, _ = shadow(row['word'], row['c'])
        fs, halves = joined_family(Z, row['A'], row['G'], row['budget'])
        need(len(fs) == row['targets'] and halves == row['halves'],
             'complete finite separator domain')
        need(sum(max(f) <= 2 for f in fs) == row['binary_targets'],
             'binary rays included in the separator domain')
        functional = list(map(Q, row['separator']))
        need(sum(a*b for a, b in zip(functional, Z)) == -1,
             'negative exact shadow pairing')
        for f in fs:
            cycle(f, row['c'])
            need(sum(a*b for a, b in zip(functional, powers(f))) >= 0,
                 'every admitted ray has nonnegative exact pairing')
    mask = data['mask']
    e = mask['word']
    Z, J, _ = shadow(e, 1, integral_source=False)
    need(all(x.denominator == 5 for x in cycle(e, 1, integral=False)),
         'masked source is rational, not ordinary')
    count = admitted = 0
    D = 2**sum(e)-3**len(e)
    for f in compositions(len(e), sum(e)):
        count += 1
        admitted += rho(f) % D == 0
    need((count, admitted) == (mask['compositions'], mask['admitted']),
         'complete masked-source same-count census')
    sm = data['smoothing']
    K, A = sm['K'], sm['A']
    f = [Q(5, 2)-2**(A-K)]+[Q(3, 2**(j+1)) for j in range(1, K)]
    s = [Q(1, 2**(j+1)) for j in range(K)]
    for n in range(sm['first_nonnegative']+1):
        if n == sm['first_nonnegative']:
            need(min(f) == Q(sm['minimum']) and min(f) > 0,
                 'exact old-rotation cone entry')
            break
        need(min(f) < 0, 'all earlier smoothing steps retain a negative coefficient')
        q = [Q(0)]*K
        for i, a in enumerate(f):
            for j, b in enumerate(s):
                q[(i+j) % K] += a*b*(2**A if i+j >= K else 1)
        f = q
    for row in data['controls']:
        cycle(row['word'], row['c'], row['multiplier'], positive=row.get('positive', True))
    print(f'PASS {CHECKS} active exact author checks; 30 native mixtures, '
          '3 complete separators, repetition mask and smoothing guard; L526 open')

if __name__ == '__main__':
    main()
