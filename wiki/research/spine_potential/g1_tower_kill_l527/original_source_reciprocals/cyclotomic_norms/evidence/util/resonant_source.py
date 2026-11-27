"""Exact first tests for the six-term quadratic-norm elimination.

This tests finite identities and nondegeneracy controls. Evertse's finiteness
theorem and the universal nondegeneracy argument are proved/cited in the resonant_sources page,
not certified by this finite enumeration. Run from the repository root.
"""

from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, log2
from pathlib import Path
import importlib.util
import json

OWNER = Path(__file__).resolve().parents[1]
checks = 0


def require(ok, label):
    global checks
    checks += 1
    if not ok:
        raise AssertionError(label)


def mul(x, y):
    a, b = x
    c, d = y
    return a * c - 3 * b * d, a * d + b * c - b * d


def conj(x):
    a, b = x
    return a - b, -b


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(c, x):
    return c * x[0], c * x[1]


def norm(x):
    return mul(x, conj(x))[0]


def vp(x, p):
    if not x:
        raise ValueError("valuation at zero")
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def power(x, n):
    y = (1, 0)
    while n:
        if n & 1:
            y = mul(x, y)
        x = mul(x, x)
        n //= 2
    return y


def six_terms(y, r, m):
    z = 2**r
    q = min(vp(y, 3), vp(z - 1, 3))
    u, w = y // 3**q, (z - 1) // 3**q
    eta = power((0, 1), m)
    eta_bar = conj(eta)
    alpha = add(scale(u, eta), scale(w, eta_bar))
    P = mul(eta_bar, eta_bar)
    Q = conj(P)
    U = scale(3**q, mul(alpha, eta_bar))
    V = conj(U)
    terms = [U, scale(-1, V), scale(-z, P), scale(z, Q), P, scale(-1, Q)]
    require(U == add((3**m * y, 0), scale(z - 1, P)), "complete source elimination")
    require(sum(t[0] for t in terms) == sum(t[1] for t in terms) == 0, "six-term sum")
    require(P[1] != 0, "nonreal period power")
    t_m = add(P, Q)[0]
    require(t_m % 3 != 0 and abs(t_m) < 2 * 3**m, "unit trace and strict size")
    require(norm(alpha) == 3**m * (u*u + w*w) + t_m*u*w, "entire local norm")
    return terms, norm(alpha)


def proper_zero_subsets(terms):
    zeros = []
    for size in range(1, 6):
        for I in combinations(range(6), size):
            if all(sum(terms[j][k] for j in I) == 0 for k in (0, 1)):
                zeros.append(I)
    return zeros


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def compute():
    global checks
    checks = 0
    count = 0
    for r in range(1, 13):
        for after in range(3, 34, 2):
            for m in range(1, 33):
                y = 2**r * after + 1
                terms, R = six_terms(y, r, m)
                require(not proper_zero_subsets(terms), "all 62 proper subsums nonzero")
                require(R > 0, "positive local norm")
                count += 1
    degenerate = []
    for r in range(1, 25):
        for m in range(1, 49):
            terms, _ = six_terms(2**r + 1, r, m)
            zeros = proper_zero_subsets(terms)
            if zeros:
                degenerate.append((r, m, zeros))
    require(degenerate == [(2, 1, [(0, 3, 5), (1, 2, 4)])], "terminal x=4 exception")
    source = load("literal_source", OWNER / "main.py")
    phases = load("literal_phases", OWNER / "util/unit_phases.py")
    phases.m = source
    ts = [2, -5]
    for m in range(2, 65):
        ts.append(-5*ts[-1]-9*ts[-2])
    checked_values = 0
    resonances = 0
    bounded_core = []
    for x0 in [7, 19, 26, 27, 38, 62, 305, 30206] + [2**d-k for d in (16, 32, 64) for k in (1, 2, 3, 9)]:
        C = x0+1
        blocks = source.orbit_blocks(x0, 180)
        seen = set()
        for i, block in enumerate(blocks):
            if block['before'] in seen:
                break
            seen.add(block['before'])
            y, r = block['before']+1, block['r']
            after = (y-1)//2**r
            a, tail = source.window_data(blocks, i, i)
            b = sum(tail.values(), F(0))
            if a.denominator == 1 or b.denominator == 1:
                continue
            q = min(vp(y, 3), vp(2**r-1, 3))
            u, w = y//3**q, (2**r-1)//3**q
            for m in range(1, 65):
                form = phases.unit_form(a, b, m, ts)
                R = 3**m*(u*u+w*w)+ts[m]*u*w
                k2, k3 = vp(R, 2), vp(R, 3)
                Z = R//2**k2//3**k3
                content = form['c']
                kappa = vp(content, 3)
                value = source.evaluate(form['J'], C)
                v2value = vp(value, 2)
                require(Z % 2 and Z % 3, "complete part coprime to six")
                require(kappa <= k3, "content cap keeps whole residual three-part")
                require(value//2**v2value == 3**(k3-kappa)*Z, "exact unchanged-source odd quotient")
                ratio = F(value, sum(map(abs, form['J'])))/(3**(k3-kappa)*Z)
                require(ratio == F(2**v2value, sum(map(abs, form['J']))), "full original primitive gain")
                require(ratio <= F(C*C, Z), "cofactor gain ceiling with original C")
                if a >= b:
                    angle = F(ts[m], 3**m)
                    numerator = (C+a)**2+b*b+angle*b*(C+a)
                    denominator = (1+a)**2+b*b+angle*b*(1+a)
                    require(ratio == numerator/denominator/(3**(k3-kappa)*Z), "positive coefficient exact gain")
                if form['resonance']:
                    resonances += 1
                    if Z <= 100 and len(bounded_core) < 6:
                        bounded_core.append(dict(C=C, block=i, y=y, r=r, m=m, core=Z, kappa=kappa, k3=k3))
                checked_values += 1
    a, tail = source.window_data(source.orbit_blocks(27, 180), 3, 3)
    witness = phases.unit_form(a, sum(tail.values(), F(0)), 2, ts)
    require(witness['J'] == [2925200,7380360,4782969] and witness['c'] == 3**8, "C28 full content guard")
    return dict(checks=checks, local_cases=count, source_forms=checked_values,
                          resonances=resonances, terminal_degeneracy=degenerate,
                          bounded_core_examples=bounded_core)
