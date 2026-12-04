"""Geometric gap interpolation: exact divisor and whole-height first tests."""
from .common import require
from itertools import product
from fractions import Fraction as F
from math import gcd
from .common import data, phases, cycle, word_of

def word(gaps):
    return ''.join(('1' + '0' * (a - 1) for a in gaps))

def odd_phases(gaps, d=1, m=3):
    w = word(gaps)
    v = phases(w, d, m)
    return [v[i] for i, b in enumerate(w) if b == '1']

def primitive(a):
    return not any((len(a) % h == 0 and a == a[:h] * (len(a) // h) for h in range(1, len(a))))

def check(gaps, r, d=None, m=3):
    k = len(gaps)
    b = [(gaps[i] + gaps[(i + r) % k]) // 2 for i in range(k)]
    require(all(((gaps[i] + gaps[(i + r) % k]) % 2 == 0 for i in range(k))), 'all(((gaps[i] + gaps[(i + r) % k]) % 2 == 0 for i in range(k)))')
    A, S, Q = data(word(gaps), m)
    _, S2, Q2 = data(word(b), m)
    require(Q == Q2, 'Q == Q2')
    D = Q - A
    if d is None:
        d = abs(D) // gcd(abs(D), S)
    x = odd_phases(gaps, d, m)
    z = odd_phases(b, d, m)
    require(all((t > 0 for t in x + z)), 'all((t > 0 for t in x + z))')
    strict = any((x[i] != x[(i + r) % k] for i in range(k)))
    require(all((z[i] ** 2 <= x[i] * x[(i + r) % k] for i in range(k))), 'all((z[i] ** 2 <= x[i] * x[(i + r) % k] for i in range(k)))')
    if strict:
        require(all((z[i] ** 2 < x[i] * x[(i + r) % k] for i in range(k))), 'all((z[i] ** 2 < x[i] * x[(i + r) % k] for i in range(k)))')
        require(max(phases(word(b), d, m)) < max(phases(word(gaps), d, m)), 'max(phases(word(b), d, m)) < max(phases(word(gaps), d, m))')
    return dict(gaps=gaps, r=r, new=b, m=m, d=d, D=D, S=S, S2=S2, paid=gcd(abs(D), S), remainder=S2 % gcd(abs(D), S), native_integral=d * S2 % D == 0, max_before=str(max(phases(word(gaps), d, m))), max_after=str(max(phases(word(b), d, m))))

def main():
    for g in ([1, 1, 5], [1, 3, 3]):
        print('5x+1 control', check(g, 1, 1, 5))
    print('negative-offset height control', check([1, 1, 1, 1, 3], 1, -1, 3))
    counts = dict(primitive_sources=0, nontrivial_paid=0, pass_paid=0, fail_paid=0)
    failures = []
    successes = []
    for k in range(2, 8):
        for tup in product((1, 3, 5), repeat=k):
            a = list(tup)
            if sum(a) > 23 or 2 ** sum(a) <= 3 ** k or (not primitive(a)):
                continue
            if tuple(a) != min((tuple(a[i:] + a[:i]) for i in range(k))):
                continue
            counts['primitive_sources'] += 1
            A, S, Q = data(word(a))
            D = Q - A
            paid = gcd(D, S)
            if paid == 1:
                continue
            counts['nontrivial_paid'] += 1
            for r in range(1, k):
                rec = check(a, r)
                if rec['native_integral']:
                    counts['pass_paid'] += 1
                    if len(successes) < 5:
                        successes.append(rec)
                else:
                    counts['fail_paid'] += 1
                    if len(failures) < 8:
                        failures.append(rec)
    print('all-odd-gap finite test', counts)
    print('first failures', failures)
    print('first successes', successes)
