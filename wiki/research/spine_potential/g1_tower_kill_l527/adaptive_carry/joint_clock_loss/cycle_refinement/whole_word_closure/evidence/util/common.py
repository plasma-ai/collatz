"""Integer closure and rational logarithmic enclosures for retained inputs."""

import importlib.util
from fractions import Fraction
from math import gcd, prod
from pathlib import Path

from tools import log2_enclosure


def require(condition, message):
    if not condition:
        raise ValueError(message)


def parent_arithmetic():
    path = Path(__file__).resolve().parents[3]/'evidence/util/arithmetic.py'
    spec = importlib.util.spec_from_file_location('cycle_refinement_arithmetic', path)
    require(spec is not None and spec.loader is not None, 'parent arithmetic module')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def compose(parameters, q):
    A = B = S = 0
    for d, k, c in parameters:
        d, k, c = int(d), int(k), int(c)
        S = q**d*S+(1 << B)*c
        A += d
        B += k
    return A, B, S


def close_integer(parameters, q, sign, h):
    require(bool(parameters), 'nonempty cycle')
    A, B, S = compose(parameters, q)
    delta = (1 << B)-q**A
    require(sign*delta > 0 and S % abs(delta) == 0, 'positive integral closure')
    initial = S//abs(delta)
    m = initial
    edges = []
    for d, k, c in parameters:
        d, k, c = int(d), int(k), int(c)
        require(min(d, k) >= h and c > 0, 'exponents and positive toll')
        numerator = q**d*m+sign*c
        require(numerator % (1 << k) == 0, 'prefix integer bank')
        n = numerator >> k
        require(min(m, n) > 0 and gcd(m*n*c, 2*q) == 1, 'positive natural units')
        edges.append(dict(m=m, n=n, D=d, K=k, C=c))
        m = n
    require(m == initial, 'exact cyclic return')
    return edges


def log_bounds(n):
    require(n > 0, 'positive logarithm input')
    if n & (n-1) == 0:
        return Fraction(n.bit_length()-1), Fraction(n.bit_length()-1)
    shift = max(0, n.bit_length()-129)
    top = n >> shift
    upper = top+int(n != top << shift)
    lo = log2_enclosure(top, 80)[0]+shift
    hi = log2_enclosure(upper, 80)[1]+shift
    return lo, hi


def check_mean(edges, interval):
    N = sum(e['K'] for e in edges)
    P = prod(e['C'] for e in edges)
    lo, hi = log_bounds(P)
    low, high = (Fraction(99*N, 100)-hi)/len(edges), (Fraction(99*N, 100)-lo)/len(edges)
    require(Fraction(interval[0]) < low <= high < Fraction(interval[1]),
            'reported rational mean enclosure')
    return N, P


def check_one_toll(edges, q, sign):
    parameters = [[e['D'], e['K'], e['C']] for e in edges[:-1]]
    A, B, S = compose(parameters, q)
    d, k = edges[-1]['D'], edges[-1]['K']
    modulus = abs((1 << (B+k))-q**(A+d))
    C = (-q**d*S*pow(1 << B, -1, modulus)) % modulus if modulus != 1 else 0
    while C <= 0 or gcd(C, 2*q) != 1:
        C += modulus
    require(C == edges[-1]['C'], 'minimum unrestricted-bank closing toll')


def check_two_tolls(edges, i, j, q, sign):
    from .modular import min_product

    N, D = sum(e['K'] for e in edges), sum(e['D'] for e in edges)
    modulus = abs((1 << N)-q**D)
    prefix, suffix = 0, D
    weights = []
    for edge in edges:
        suffix -= edge['D']
        weights.append(q**suffix*(1 << prefix))
        prefix += edge['K']
    T = sum(w*e['C'] for pos, (w, e) in enumerate(zip(weights, edges)) if pos not in (i, j))
    inverse = pow(weights[j], -1, modulus) if modulus != 1 else 0
    alpha, gamma = (-weights[i]*inverse) % modulus, (-T*inverse) % modulus
    answer = min_product(modulus, alpha, gamma, 2*q)
    require(answer['complete'], 'modular product search completed')
    require(answer['product'] == edges[i]['C']*edges[j]['C'], 'complete two-toll product minimum')
    return answer['boxes']


def check_cluster(edges, q, sign, block):
    t, r = len(edges), len(block)
    d, k = edges[0]['D'], edges[0]['K']
    a, b = q**d, 1 << k
    require(all(e['D'] == d and e['K'] == k for e in edges), 'constant exponents')
    require(abs(b-a) > 1 and sign*(b-a) > 0, 'gap and sign hypotheses')
    require(all(e['C'] == 1 for i, e in enumerate(edges) if i not in block), 'unit tolls outside block')
    require(all((block[i]+1) % t == block[i+1] for i in range(r-1)), 'consecutive cyclic block')
    G = abs(b**t-a**t)//abs(b-a)
    H = sum(a**(r-1-i)*b**i*(edges[j]['C']-1) for i, j in enumerate(block))
    require(H > 0 and H % G == 0, 'positive geometric-sum divisibility')
    require(prod(e['C'] for e in edges) > max(a, b)**(t-r), 'strict clustered product bound')


def check_repetitions(word, q, sign):
    A, B, S = compose([[e['D'], e['K'], e['C']] for e in word], q)
    a, b = q**A, 1 << B
    fixed = Fraction(sign*S, b-a)
    e, d = fixed.numerator, fixed.denominator
    for r in (1, 2, 3, 4, 8, 16):
        ar, br = a**r, b**r
        Sr = S*(br-ar)//(b-a)
        require(Fraction(sign*Sr, br-ar) == fixed, 'repeated affine fixed point')
        z = (-e*pow(br, -1, d)) % d if d > 1 else 0
        lower = max((-e)//br+1, (-e)//ar+1)
        z += max(0, (lower-z+d-1)//d)*d
        m, rem = divmod(e+br*z, d)
        n, rem2 = divmod(e+ar*z, d)
        require(rem == rem2 == 0 and min(m, n) > 0, 'positive integral repeated endpoints')
        require(br*n == ar*m+sign*Sr, 'repeated word relation')
        if d > 1:
            require(z != 0, 'nonintegral fixed-point coordinate')
        if br > abs(e) and z != 0:
            require(z >= 1 and d*m >= br-abs(e), 'repeated-word bank height')
