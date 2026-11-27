"""Check exact literal-mixture witnesses and complete finite separators.

The positive inputs are certificates, not saved LP answers: every coefficient,
source, target row, primitive rank, forcing coordinate and cofactor coordinate
is reconstructed with integers and fractions. No numerical solver is imported.
"""

import itertools
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def words(K, A):
    if K == 1:
        yield (A,)
    else:
        for a in range(1, A-K+2):
            for tail in words(K-1, A-a):
                yield (a,)+tail


def powers(e):
    value, result = 1, []
    for a in e:
        result.append(value)
        value *= 2**a
    return result


def rho(e, multiplier=3):
    return sum(multiplier**(len(e)-1-i)*w for i, w in enumerate(powers(e)))


def rank(e):
    e = tuple(e)
    for d in range(1, len(e)+1):
        if len(e) % d == 0 and e[:d]*(len(e)//d) == e:
            return sum(e[:d])-d, sum(a > 1 for a in e[:d])
    raise RuntimeError('missing primitive period')


def states(e, c, multiplier=3):
    x = Q(c*rho(e, multiplier), 2**sum(e)-multiplier**len(e))
    result = []
    for a in e:
        need(x.denominator == 1 and x > 0 and x.numerator % 2 == 1,
             'actual positive odd integer state')
        result.append(int(x))
        x = (multiplier*x+c)/2**a
    need(x == result[0], 'complete literal cyclic seam')
    return result


def shift(v, A):
    return v[1:]+[2**A*v[0]]


def shadow(e, c, r):
    K, A = len(e), sum(e)
    w = powers(e)
    h, z = [Q(0)]*K, w[:]
    orbit = []
    for j in range(K):
        orbit.append(z[:])
        h = [a+Q(b, 2**(j+1)) for a, b in zip(h, z)]
        z = shift(z, A)
    E = 2**(A-K)-1
    v = [2**r*a-b for a, b in zip(h, shift(h, A))]
    cofactor = [(2**r-3)*E*a*b-c*(2**r-2)*d
                for a, b, d in zip(w, states(e, c), h)]
    need(all(x > 0 and x.denominator == 1 for x in v+cofactor),
         'positive integral source-paid shadow')
    need(shift(cofactor, A) == [3*a+c*b for a, b in zip(cofactor, v)],
         'source-paid whole cofactor equation')
    coeff = [Q(2**(r-1)-2**(A-K))]
    coeff += [Q(2**r-2, 2**(j+1)) for j in range(1, K)]
    need(all(sum(coeff[j]*orbit[j][i] for j in range(K)) == v[i]
             for i in range(K)), 'exact old-rotation expansion')
    return v, cofactor


def necklace(e):
    e = tuple(e)
    return min(e[i:]+e[:i] for i in range(len(e)))


def main():
    data = json.loads((HERE/'assets/literal_mixture_inputs.json').read_text())
    positive = data['binary_pole_eight']
    need(len(positive) == 30, 'declared thirty-source witness set')
    seen = set()
    beyond_one_exit = 0
    for row in positive:
        e, c = row['word'], row['forcing']
        K, A = len(e), sum(e)
        D, G = 2**A-3**K, row['G']
        need(set(e) == {1, 2} and D > 0 and A < 2*K and row['pole'] == 3,
             'mixed binary pole-eight domain')
        need(rank(e) == (A-K, A-K), 'primitive binary source')
        need(G == gcd(D, rho(e)) and c*G == D and c > 1,
             'minimal changed forcing, not ordinary admission')
        key = necklace(e)
        need(key not in seen, 'distinct source necklaces')
        seen.add(key)
        v, cofactor = shadow(e, c, 3)
        E = 2**(A-K)-1
        # Each ray has its only excess at s.
        one_exit = [tuple(A-K+1 if i == s else 1 for i in range(K))
                    for s in range(K)]
        need(all((rho(f) % G == 0) == (E % G == 0) for f in one_exit),
             'exact one-exit admission criterion')
        beyond_one_exit += E % G != 0
        forcing_sum, cofactor_sum = [Q(0)]*K, [Q(0)]*K
        need(0 < len(row['terms']) <= K, 'nonempty sparse exact certificate')
        for term in row['terms']:
            f, a = term['word'], Q(term['coefficient'])
            need(len(f) == K and sum(f) == A and min(f) >= 1 and a > 0,
                 'positive same-count literal component')
            need(rank(f) < rank(e), 'strict original primitive rank')
            need(rho(f) % G == 0, 'whole native admission modulus')
            target = states(f, c)
            w = powers(f)
            forcing_sum = [s+a*t for s, t in zip(forcing_sum, w)]
            cofactor_sum = [s+a*t*x for s, t, x in zip(cofactor_sum, w, target)]
        need(forcing_sum == v and cofactor_sum == cofactor,
             'all exact forcing and cofactor coordinates, including the seam')

    complete_small = set()
    for K in range(3, 13):
        for e in itertools.product((1, 2), repeat=K):
            A, D = sum(e), 2**sum(e)-3**K
            if D <= 0 or A >= 2*K or rank(e) != (A-K, A-K):
                continue
            if e == necklace(e) and gcd(D, rho(e)) > 1:
                complete_small.add(e)
    actual_small = {e for e in seen if len(e) <= 12}
    need(len(complete_small) == 24 and actual_small == complete_small,
         'complete declared small-source coverage')
    expected_large = {
        (2,2,1,2,2,1,2,2,2,2,1,2,2,1,2,2,1,1),
        (2,1,2,2,2,1,2,2,2,1,2,2,1,2,1,1,1),
        (2,1,2,1,2,2,2,2,2,2,1,2,2,1,1,1,1),
        (2,2,2,1,1,2,2,2,2,2,2,1,1,2,2,2,1,1,1,1),
        (2,1,2,1,2,2,2,2,2,2,2,2,2,2,1,1,2,1,1,1,1),
        (2,2,2,2,2,2,2,2,2,2,1,2,2,1,1),
    }
    need(seen-actual_small == {necklace(e) for e in expected_large},
         'six explicit large-conductor sources')
    need(beyond_one_exit == 16, 'sixteen tests beyond the one-exit family')

    negative_counts = {}
    need({row['name'] for row in data['negative_pole_four']} == {'E9', 'E10'},
         'both low-pole separators retained')
    for row in data['negative_pole_four']:
        e, c = row['word'], row['forcing']
        K, A = len(e), sum(e)
        D = 2**A-3**K
        need(row['pole'] == 2 and D % c == 0, 'negative witness domain')
        G = D//c
        v, _ = shadow(e, c, 2)
        sep = list(map(Q, row['separator']))
        need(len(sep) == K and sum(a*b for a, b in zip(sep, v)) == -1,
             'exact separating shadow pairing')
        dots = []
        for f in words(K, A):
            if rank(f) < rank(e) and rho(f) % G == 0:
                states(f, c)
                dots.append(sum(a*b for a, b in zip(sep, powers(f))))
        need(len(dots) == row['strict_targets'] and min(dots) == 0,
             'complete strict-target separator domain')
        need(all(z >= 0 for z in dots), 'every exact separating target pairing')
        negative_counts[row['name']] = len(dots)

    guard = data['nonbinary_guard']
    e, c = guard['word'], guard['forcing']
    need(e == [3,2,1,1,1,1,4,1,1] and c == 2617, 'complete nonbinary guard')
    states(e, c)
    count = strict = 0
    D = 2**sum(e)-3**len(e)
    need(D % c == 0, 'guard whole admission modulus')
    for f in words(len(e), sum(e)):
        count += 1
        strict += rank(f) < rank(e) and rho(f) % (D//c) == 0
    need((count, strict) == (3003, 0), 'no same-count strict native target')

    # A positive integral cofactor without an additional literal source is
    # insufficient for the proposed convex-hull argument.
    z, cofactor = [11,32,100], [59,188,596]
    need(shift(cofactor, 5) == [3*x+y for x,y in zip(cofactor,z)]
         and all(y > 2*x for x,y in zip(z,shift(z,5))),
         'primitive positive integral shadow control')
    need(all(rho(f) % 5 for f in words(3,5)), 'six literal words are not ordinary')

    # At (17,27), three geometric smoothings already lie in the cone of
    # the old source rotations, independently of any strict target.
    a = [Q(4-2**10)]+[Q(6,2**(j+1)) for j in range(1,17)]
    first_old_cone = None
    for n in range(4):
        if min(a) >= 0:
            first_old_cone = n
            break
        out, z = [Q(0)]*17, a[:]
        for j in range(17):
            out = [x+y/2**(j+1) for x,y in zip(out,z)]
            z = [2**27*z[-1]]+z[:-1]
        a = out
    need(first_old_cone == 3 and min(a) == Q(501625341,131072),
         'complete finite smoothing control')

    for e, c, multiplier in [((1,2),-1,3), ((1,1,1,2,1,1,4),-1,3),
                             ((1,1,5),1,5), ((1,3,3),1,5)]:
        states(e, c, multiplier)
    print(json.dumps(dict(checks=CHECKS, positive_sources=30,
                          small_sources=24, beyond_one_exit=beyond_one_exit,
                          negative_counts=negative_counts,
                          nonbinary_guard_words=count, nonbinary_guard_strict=strict)))


if __name__ == '__main__':
    main()
