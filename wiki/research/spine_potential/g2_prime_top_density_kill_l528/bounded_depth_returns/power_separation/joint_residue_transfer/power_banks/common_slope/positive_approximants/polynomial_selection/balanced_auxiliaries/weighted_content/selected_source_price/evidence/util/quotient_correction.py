"""Fully paid correction in a fixed nonzero source coset.

Construct the complete source kernel, then minimize the actual price exactly
along each tested integral kernel direction. This is coordinate descent, not
a global closest-vector claim. One-dimensional minimization is exhaustive:
the price is convex piecewise linear with known integral breakpoints.
"""
from checks import require
import json
import sys
from fractions import Fraction as F
from math import gcd, lcm, log
from pathlib import Path
from arithmetic import Case, dot, kernel_lattice, orbit, trace_word

def bezout(vals):
    coeff = [0] * len(vals)
    g = 0
    for i, v in enumerate(vals):
        aa, bb, x0, x1, y0, y1 = (g, v, 1, 0, 0, 1)
        while bb:
            t = aa // bb
            aa, bb = (bb, aa - t * bb)
            x0, x1 = (x1, x0 - t * x1)
            y0, y1 = (y1, y0 - t * y1)
        if aa < 0:
            aa, x0, y0 = (-aa, -x0, -y0)
        coeff = [c * x0 for c in coeff]
        coeff[i] += y0
        g = aa
    require('dot(vals, coeff) == g', dot(vals, coeff) == g)
    return (g, coeff)

def combine(c, rows):
    return [sum((z * row[j] for z, row in zip(c, rows))) for j in range(len(rows[0]))]

def Q(v):
    return (sum(map(abs, v)) + abs(sum(v))) // 2

def line_minimum(v, w, q, qw, A, T):
    cand = {0}
    for u, z in list(zip(v, w)) + [(q, qw), (sum(v), sum(w))]:
        if z:
            k = -u // z
            cand.update((k, k + 1))
    best = (A * abs(q) + T * Q(v), 0, v)
    for m in cand:
        vv = [x + m * y for x, y in zip(v, w)]
        value = A * abs(q + m * qw) + T * Q(vv)
        if value < best[0]:
            best = (value, m, vv)
    return best

def check_line_solver():
    import random
    rng = random.Random(11090)
    for _ in range(300):
        v = [rng.randrange(-10, 11) for _ in range(7)]
        w = [rng.randrange(-3, 4) for _ in range(7)]
        q, qw = (rng.randrange(-30, 31), rng.randrange(-8, 9))
        A, T = (rng.randrange(1, 8), rng.randrange(1, 8))
        value, m, vv = line_minimum(v, w, q, qw, A, T)
        brute = min((A * abs(q + k * qw) + T * Q([x + k * y for x, y in zip(v, w)]) for k in range(-100, 101)))
        require('value == brute', value == brute)
    print(json.dumps(dict(test='exact_line_minimization', cases=300)), flush=True)

def run_case(name, y, a, b, M, guard, cuts):
    ys, e = orbit(y, a, b, M, guard)
    require('len(e) == guard', len(e) == guard)
    x, c = (F(b, a), F(M, a - b))
    xi = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e))) + c * x ** guard
    C = Case(name, e, ys, a, b, M, xi)
    for h, K in cuts:
        ell = h + K + 1
        require('ell <= guard', ell <= guard)
        L = C.weighted(kernel_lattice(C.contact(h, K), h + 1), h, K)
        charges = [F(dot(v, C.src(h)), b ** K) for v in L]
        require('all((u.denominator == 1 for u in charges))', all((u.denominator == 1 for u in charges)))
        charges = list(map(int, charges))
        gamma, co = bezout(charges)
        if not gamma:
            print(json.dumps(dict(case=name, h=h, K=K, branch='source_zero')), flush=True)
            continue
        v = combine(co, L)
        initial = C.price(v, h, K)[0]
        Rc = kernel_lattice([charges], len(L))
        R = [combine(z, L) for z in Rc]
        require('len(R) == len(L) - 1', len(R) == len(L) - 1)
        require('all((dot(z, C.src(h)) == 0 for z in R))', all((dot(z, C.src(h)) == 0 for z in R)))
        if R:
            R = C.weighted(R, h, K)
        value_coefficient = xi * a / b ** ell
        tail_coefficient = c / a ** K
        den = lcm(value_coefficient.denominator, tail_coefficient.denominator)
        A = int(value_coefficient * den)
        T = int(tail_coefficient * den)
        q = C.q(v, h)
        qR = [C.q(w, h) for w in R]
        changes = 0
        for sweep in range(6):
            changed = False
            for w, qw in zip(R, qR):
                val, m, vv = line_minimum(v, w, q, qw, A, T)
                if m:
                    v = vv
                    q += m * qw
                    changed = True
                    changes += 1
            if not changed:
                break
        require('all((dot(v, row) == 0 for row in C.contact(h, K)))', all((dot(v, row) == 0 for row in C.contact(h, K))))
        require('dot(v, C.src(h)) == gamma * b ** K', dot(v, C.src(h)) == gamma * b ** K)
        require('gcd(*v) == 1', gcd(*v) == 1)
        price, value, tail = C.price(v, h, K)
        require('price >= gamma and price <= initial', price >= gamma and price <= initial)
        stationary = all((line_minimum(v, w, q, qw, A, T)[1] == 0 for w, qw in zip(R, qR)))
        xi0 = y + F(M, a) * sum((z * x ** j for j, z in enumerate(e)))
        tails = [F(M, a) * sum((e[j] * x ** (j - ell + i) for j in range(ell - i, guard))) for i in range(h + 1)]
        negative = -sum((z for z in v if z < 0))
        tailgap = c * (Q(v) - negative)
        tailgap += sum((z * t for z, t in zip(v, tails) if z > 0))
        tailgap += sum((-z * (c - t) for z, t in zip(v, tails) if z < 0))
        signgap = xi0 * a * (abs(q) - q) / b ** ell
        envelopegap = (xi - xi0) * a * abs(q) / b ** ell
        require('price - gamma == signgap + tailgap / a ** K + envelopegap', price - gamma == signgap + tailgap / a ** K + envelopegap)
        row = dict(case=name, source=str(y), guard=guard, h=h, K=K, rank=len(L), source_kernel_rank=len(R), source_generator=gamma, primitive_divisor=gcd(*v), initial_price=str(initial), price=str(price), price_float=float(price) if price.numerator.bit_length() - price.denominator.bit_length() < 1000 else None, price_log=log(price.numerator) - log(price.denominator), exact_excess=str(price - gamma), value=str(value), tail=str(tail), signgap=str(signgap), tailgap=str(tailgap / a ** K), envelopegap=str(envelopegap), coordinate_stationary=stationary, sweeps=sweep + 1, correction_changes=changes, beta=v, q=str(q), global_minimum_claimed=False)
        print(json.dumps(row), flush=True)

def fixtures():
    yield ('GE', 2608289966896035103518189240573311, 243, 128, 115, 18, [(8, 4), (8, 7), (9, 7), (10, 7), (11, 6), (12, 5)])
    yield ('T1', 1, 3, 2, 1, 250, [(120, k) for k in (70, 80, 90, 100, 110, 115, 118)])
    yield ('literal9', 61132856, 9, 8, 1, 8, [(4, 3)])
    yield ('literal2187', 1701280529502199655554463744, 2187, 2048, 1, 8, [(4, 3)])
    base = trace_word()
    target = [0, 1, 1] * 2 + [1]
    phase = next((i for i in range(127) if [base[(i + j) % 127] for j in range(7)] == target))
    w = [base[(phase + j) % 127] for j in range(254)]
    a, b, M = (243, 128, 115)
    mod = b ** len(w)
    forcing = sum((d * a ** (len(w) - 1 - j) * b ** j for j, d in enumerate(w)))
    residue = -M * forcing * pow(a, -len(w), mod) % mod
    y = residue + mod * ((106 - residue) * pow(mod, -1, 115) % 115)
    require('orbit(y, a, b, M, 254)[1] == w', orbit(y, a, b, M, 254)[1] == w)
    yield ('nested_trace', y, a, b, M, 254, [(2, 1), (126, 100), (126, 120), (127, 120)])
if __name__ == '__main__':
    check_line_solver()
    for spec in fixtures():
        if len(sys.argv) < 2 or spec[0] == sys.argv[1]:
            run_case(*spec)
