"""Exact literal data and symbolic nonlinear rows for finite source-conditioned bridges.

Real powers are justified by the proof, not by floating-point acceptance.
Each coefficient is represented as r*s**(-gamma), gamma=log Lt/log Ls.
"""
from pathlib import Path
HERE = Path(__file__).resolve().parents[1] / 'assets'
import json
from fractions import Fraction as Q
from pathlib import Path
from centred import orbit
from carry_surgery import cycle

def literal(seed, m, d, cap=1000):
    xs, w, t = orbit(seed, m, d, cap)
    if not t == 0:
        raise ValueError('t == 0')
    if not len(xs) == len(set(xs)):
        raise ValueError('len(xs) == len(set(xs))')
    for i, e in enumerate(w):
        if not m * xs[i] + d == xs[(i + 1) % len(xs)] << e:
            raise ValueError('m * xs[i] + d == xs[(i + 1) % len(xs)] << e')
    return (xs, w)

def bridge(xs, w, ys, f, m, d):
    K, k = (len(w), len(f))
    A, B = (sum(w), sum(f))
    if not (1 <= k <= K and all(xs) and all(ys)):
        raise ValueError('1 <= k <= K and all(xs) and all(ys)')
    Ls = Q(m ** K, 2 ** A)
    Lt = Q(m ** k, 2 ** B)
    if not (Ls != 1 and Lt != 1):
        raise ValueError('Ls != 1 and Lt != 1')
    if not (Ls < 1) == (Lt < 1):
        raise ValueError('(Ls < 1) == (Lt < 1)')
    r, s = (Q(1), Q(1))
    rows = []
    emitted = []
    for j in range(K):
        n = j * k // K
        nn = (j + 1) * k // K
        emit = nn - n
        if not emit in (0, 1):
            raise ValueError('emit in (0, 1)')
        e = w[j]
        a = Q(m, 2 ** e)
        b = Q(m, 2 ** f[n]) if emit else Q(1)
        x = xs[j]
        xn = xs[(j + 1) % K]
        y = ys[n % k]
        yn = ys[nn % k]
        if not Q(m * x + d, 2 ** e) == xn:
            raise ValueError('Q(m * x + d, 2 ** e) == xn')
        if emit:
            if not Q(m * y + d, 2 ** f[n]) == yn:
                raise ValueError('Q(m * y + d, 2 ** f[n]) == yn')
            emitted.append(f[n])
        elif not y == yn:
            raise ValueError('y == yn')
        nr, ns = (r * b, s * a)
        if not (nr == r * b and ns / a == s):
            raise ValueError('nr == r * b and ns / a == s')
        rows.append(dict(state=j, source=x, target=y, source_e=e, emit=emit, target_e=f[n] if emit else None, coefficient_r=str(r), coefficient_s=str(s)))
        r, s = (nr, ns)
    if not (emitted == list(f) and r == Lt and (s == Ls)):
        raise ValueError('emitted == list(f) and r == Lt and (s == Ls)')
    proportional = A * k == B * K
    gamma = None
    if proportional:
        gamma = Q(k, K)
        if not Ls ** gamma.numerator == Lt ** gamma.denominator:
            raise ValueError('Ls ** gamma.numerator == Lt ** gamma.denominator')
    rank_down = all((x > 0 for x in xs)) and all((y > 0 for y in ys)) and (k > 1) and ((k, max(ys)) < (K, max(xs)))
    return dict(m=m, d=d, source=dict(word=w, phases=xs, counts=[K, A]), target=dict(word=f, phases=ys, counts=[k, B]), multiplier_source=str(Ls), multiplier_target=str(Lt), gamma=str(gamma) if gamma is not None else 'irrational', determinant=K * B - k * A, rows=rows, positive_nonconstant_rank_down=rank_down, ordinary_source=m == 3 and d == 1 and all((x > 0 for x in xs)))

def main():
    cases = []
    q = 2428309
    for name, w in [('prime', (1,) * 12 + (2, 3, 7)), ('gap_terminal', (1, 1, 1, 1, 3, 2, 1, 2, 1, 2, 1, 2, 1, 2, 3))]:
        xs, w = cycle(w, 3, q)
        ys, f = cycle([1, 2, 1, 2, 2], 3, q)
        cases.append((name, xs, w, ys, f, 3, q))
    xs, w = literal(899, 3, 125)
    ys, f = literal(575, 3, 125)
    cases.append(('native125', xs, w, ys, f, 3, 125))
    xs, w = literal(1445, 3, 251)
    ys, f = literal(91, 3, 251)
    cases.append(('native251', xs, w, ys, f, 3, 251))
    if not xs[:3] == [1445, 2293, 3565]:
        raise ValueError('xs[:3] == [1445, 2293, 3565]')
    if not 2 ** 726 < 3 ** 460:
        raise ValueError('2 ** 726 < 3 ** 460')
    if not 2 * Q(5, 2) ** 10 > max(ys) - min(ys):
        raise ValueError('2 * Q(5, 2) ** 10 > max(ys) - min(ys)')
    for name, m, d, x, y in [('ordinary_fixed', 3, 1, 1, 1), ('minus17_to5', 3, -1, 17, 5), ('minus5_to_fixed', 3, -1, 5, 1), ('negative17_to5', 3, 1, -17, -5), ('negative5_to_fixed', 3, 1, -5, -1), ('negative_fixed', 3, 1, -1, -1), ('five13_to17', 5, 1, 13, 17), ('five17_to1', 5, 1, 17, 1), ('forcing5_sameperiod', 3, 5, 19, 23), ('forcing5_constant', 3, 5, 23, 5)]:
        xs, w = literal(x, m, d)
        ys, f = literal(y, m, d)
        cases.append((name, xs, w, ys, f, m, d))
    result = {}
    for name, xs, w, ys, f, m, d in cases:
        out = bridge(xs, w, ys, f, m, d)
        result[name] = out
        pass
    pass
    return result
