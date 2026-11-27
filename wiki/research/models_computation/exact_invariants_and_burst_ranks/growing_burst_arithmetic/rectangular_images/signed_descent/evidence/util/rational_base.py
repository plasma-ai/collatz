"""Exact adversarial checks of the rational-base attack; finite scope only."""

def emit(**record):
    print(json.dumps(record))
import itertools
import json
import math
import random
from fractions import Fraction as F
from pathlib import Path
from .windows import kernel, need, realize
P, Q, R = (243, 128, 115)
lam = F(Q, P)
rng = random.Random(40817)

def vprime(a, p):
    need(a != 0, 'finite valuation')
    a = abs(a)
    v = 0
    while a % p == 0:
        v += 1
        a //= p
    return v

def periodic_value(word):
    return -R * sum((F(e * Q ** i, P ** (i + 1)) for i, e in enumerate(word))) / (1 - lam ** len(word))

def run():
    periodic_count = 0
    for ell in range(1, 10):
        for word in itertools.product((0, 1), repeat=ell):
            y = periodic_value(word)
            need(-1 <= y <= 0, 'periodic values have real negative orientation')
            yy = y
            for e in word:
                yy = (P * yy + R * e) / Q
            need(yy == y, 'exact periodic return')
            periodic_count += 1
    need(periodic_value((0, 1)) == F(-128, 371), 'explicit formal real-word counterexample')
    emit(**{'periodic_words': periodic_count, 'alternating_source': str(periodic_value((0, 1))), 'alternating_errors': ['1/371', '-1/371']})
    need(1 - lam < lam, 'overlap and real interval projection')
    emit(**{'real_ifs_intervals': [['0', str(lam)], [str(1 - lam), '1']], 'solenoid_projection': '[-1/243,1/243] x Z_3'})
    two_sided = 0
    for _ in range(20):
        ell, m, J = (3, 4, 13)
        word = [rng.randrange(2) for _ in range(J + ell + m + 2)]
        ys = realize(word)
        bs = kernel([[word[i + k] for i in range(J)] for k in range(ell + m)])
        for c in bs:
            X = sum((c[i] * ys[i] for i in range(J)))
            Y = sum((c[i] * ys[i + ell] for i in range(J)))
            Z = sum((c[i] * ys[i + ell + m] for i in range(J)))
            need(Q ** ell * Y == P ** ell * X, 'past shift identity')
            need(Q ** m * Z == P ** m * Y, 'future shift identity')
            need(X % Q ** (ell + m) == 0, 'all future content')
            need(Y % (P ** ell * Q ** m) == 0, 'two-sided content')
            s = X // Q ** (ell + m)
            need(Y == P ** ell * Q ** m * s and Z == P ** (ell + m) * s, 'same integer quotient')
            two_sided += 1
    emit(**{'two_sided_rows': two_sided})
    ab = []
    for u, v, extra in ((0, 100, 5), (20, 100, 5), (20, 100, 20), (40, 200, 20), (40, 200, 40), (5, 12, 4)):
        U = [rng.randrange(2) for _ in range(u)]
        V = [rng.randrange(2) for _ in range(v)]
        if u:
            U[-1], V[-1] = (0, 1)
        else:
            V[-1] = 1
        h = u + v
        L = h + extra
        word = U + [V[i % v] for i in range(v + extra)]
        word.append(1 - V[extra % v])
        y0 = realize(word)[0]
        X, Y = (P ** h, P ** u * Q ** v)
        D = X - Y
        fper = sum((F(e) * lam ** i for i, e in enumerate(U)))
        fper += lam ** u * sum((F(e) * lam ** i for i, e in enumerate(V))) / (1 - lam ** v)
        N = F(D) * fper / P
        need(N.denominator == 1, 'full periodic denominator cleared')
        N = int(N)
        need(N > 0 and N % 3 != 0, 'primitive 3-unit numerator')
        value = y0 * D + R * N
        need(vprime(value, 2) == 7 * L, 'exact first-different-digit precision')
        need(math.gcd(math.gcd(X, Y), N) == 1, 'full primitive vector')
        arch = F(X * Y * N)
        two = F(1, Q ** v) * F(1, 2 ** vprime(value, 2))
        three = F(1, P ** (2 * u + v)) * F(1, 3 ** vprime(N, 3))
        prod = arch * two * three
        need(prod == F(N, Q ** L), 'exact three-place product')
        need(F(N) < F(P ** h, R), 'full original numerator bound')
        ab.append({'u': u, 'v': v, 'matched': L, 'source_bits': y0.bit_length(), 'primitive': True, 'N_3_unit': True, 'product_bits': math.log2(prod.numerator) - math.log2(prod.denominator), 'uncancelled_exponent': h * math.log2(P) - L * math.log2(Q)})
    emit(**{'periodic_completion_products': ab})
    shadow_count = 0
    for _ in range(50):
        word = [rng.randrange(2) for _ in range(80)]
        for j in range(30):
            u = (1 - lam) * sum((F(e) * lam ** k for k, e in enumerate(word[j + 1:])))
            hi = u + lam ** (len(word) - j - 1)
            need(0 <= u <= hi <= 1, 'full formal tail interval')
            lo_r, hi_r = ((u - word[j]) / P, (hi - word[j]) / P)
            need(-F(1, P) <= lo_r <= hi_r <= F(1, P), 'formal error bound')
            shadow_count += 1
    emit(**{'formal_error_intervals': shadow_count, 'all_checks': 'pass'})
