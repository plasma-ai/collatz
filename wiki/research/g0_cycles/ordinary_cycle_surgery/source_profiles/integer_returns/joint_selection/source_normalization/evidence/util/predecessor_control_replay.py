"""Exact controls for the predecessor retraction and a paid excursion repair."""
from __future__ import annotations

import json
import sys
from fractions import Fraction

from quotient_graph_probe import HERE, OUTPUT, require, source
from quotient_two_prime_tree import core

sys.set_int_max_str_digits(0)


def S(x, m, c):
    z = m*x+c
    require(z != 0, 'nonzero accelerated numerator')
    e = (abs(z) & -abs(z)).bit_length()-1
    return z//2**e, e


def R(x, m, c):
    y, e = S(x, m, c)
    period = {3: 2, 5: 4}[m]
    a = (e-1) % period + 1
    k = (e-a)//period
    require((2**a*y-c) % m == 0, 'minimal inverse is integral')
    r = (2**a*y-c)//m
    require(r % 2 == 1, 'minimal inverse is odd')
    require(x == 2**(period*k)*r+c*(2**(period*k)-1)//m,
            'complete inverse-level identity')
    require(S(r, m, c) == (y, a), 'same literal successor')
    return r


def F(x, m, c):
    return R(S(x, m, c)[0], m, c)


def cycle(x, m, c):
    seen = {}
    xs = []
    while x not in seen:
        require(len(xs) < 1000, 'declared control clock')
        seen[x] = len(xs)
        xs.append(x)
        x = S(x, m, c)[0]
    require(seen[x] == 0, 'control starts on its cycle')
    return xs


def main():
    checks = 0
    controls = []
    for m, c, start, period in [(3, 1, 1, 1), (3, -1, 5, 2),
                              (3, -1, 17, 7), (3, 1, -1, 1),
                              (3, 1, -5, 2), (3, 1, -17, 7),
                              (5, 1, 13, 3), (5, 1, 17, 3)]:
        xs = cycle(start, m, c)
        rs = [R(x, m, c) for x in xs]
        require(len(xs) == period == len(set(rs)), 'primitive period retained')
        for i, r in enumerate(rs):
            require(F(r, m, c) == rs[(i+1) % period], 'induced cycle row')
            require(R(r, m, c) == r, 'idempotence on controls')
            require(S(F(r, m, c), m, c)[0] == S(S(r, m, c)[0], m, c)[0],
                    'control semiconjugacy')
            checks += 3
        controls.append(dict(multiplier=m, forcing=c, source=xs, induced=rs))
    for x in range(1, 20000, 2):
        r = R(x, 3, 1)
        require(0 < r <= x, 'positive ordinary retraction')
        require((r == 1) == (S(x, 3, 1)[0] == 1), 'base preimage exactly identified')
        require(R(r, 3, 1) == r, 'ordinary idempotence')
        require(S(F(x, 3, 1), 3, 1)[0] == S(S(x, 3, 1)[0], 3, 1)[0],
                'ordinary semiconjugacy')
        checks += 4
    require(R(13, 3, 1) == 3 and R(5, 3, 1) == 1
            and F(3, 3, 1) == 1 and S(3, 3, 1)[0] == 5,
            'induced edge need not be a literal edge')
    w = json.loads((HERE/'quotient_large_control_word.json').read_text())['word']
    c, xs, D = source(w)
    saved = json.loads((OUTPUT / "predecessor_cross_level_result.json").read_text())['min_pair']
    i, j = saved['i'], saved['j']
    require(saved['level_i'] == saved['level_j'] == 0, 'saved pair is original-level')
    z = core(xs[i]-xs[j])
    require(Fraction(z, c) == Fraction(saved['ratio']), 'recomputed exact pair seed')
    initial = z
    exponents = []
    normalized_path = [float(Fraction(z, c))]
    for _ in range(11):
        z, e = S(z, 3, c)
        exponents.append(e)
        normalized_path.append(float(Fraction(z, c)))
    require(exponents == [3, 1, 1, 2, 1, 3, 1, 3, 1, 1, 5], 'actual excursion word')
    require(0 < z < c, 'strict subunit endpoint after paid literal excursion')
    out = dict(controls=controls, identity_checks=checks,
               large_pair_excursion=dict(phases=[i, j], exponents=exponents,
                                         exact_initial=str(Fraction(initial, c)),
                                         exact_endpoint=str(Fraction(z, c)),
                                         normalized_path=normalized_path,
                                         below_base=True))
    (OUTPUT / "predecessor_control_result.json").write_text(json.dumps(out, indent=2)+'\n')
    print('Controls:', controls)
    print('Identity checks:', checks)
    print('Large pair excursion:', exponents, normalized_path)


if __name__ == '__main__':
    main()
