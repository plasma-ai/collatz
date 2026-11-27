"""Guarded affine forks with a complete slope bound at fixed odd budget.

The test family is n=3**d. A forward word has value (3**q*n+B)/2**t.
For d large enough, inverse odd legality is decided exactly by B modulo 3.
This is a finite mechanism test, not an orbit-coverage theorem.
"""

from fractions import Fraction as F

from .stages import c, check, rho
from .packets import lift_target


def inverse_forks(q, t, carry, odd_budget, eta=F(8, 9)):
    den = 2**t
    initial_slope = F(3**q, den)
    answers = []
    visited = 0

    def visit(count, even_total, b, path):
        nonlocal visited
        visited += 1
        slope = initial_slope * F(2**even_total, 3**count)
        if count and slope < eta:
            answers.append({'inverse_exponents': path, 'odd_count': count,
                            'slope': slope, 'intercept': F(b, den)})
            # A certificate was found. Deeper paths are unnecessary here.
            return
        if count == odd_budget:
            return
        # Every remaining inverse odd step has exponent >=1. An extension
        # with <=odd_budget odd letters can contract only below this bound.
        ell = 1
        while initial_slope * F(2**(even_total+ell+odd_budget-count-1),
                                3**odd_budget) < eta:
            numerator = 2**ell*b-den
            if numerator % 3 == 0:
                visit(count+1, even_total+ell, numerator//3, path+(ell,))
            ell += 1

    visit(0, 0, carry, ())
    answers.sort(key=lambda row: (row['odd_count'], row['slope'], row['inverse_exponents']))
    return answers, visited


def forward_prefix(n, length):
    value, q, carry, word = n, 0, 0, ''
    result = []
    for t in range(length+1):
        check(2**t*value == 3**q*n+carry, ('forward_formula', t))
        if value % 2:
            result.append((t, q, carry, word, value))
        if value % 2:
            carry = 3*carry+2**t
            q += 1
            word += 'O'
        else:
            word += 'E'
        value = c.step(value)
    return result


def certify(n, t, q, carry, target, row):
    m = target
    for ell in row['inverse_exponents']:
        numerator = 2**ell*m-1
        check(numerator % 3 == 0, 'inverse nonintegrality')
        p = numerator//3
        check(p > 0 and p % 2, 'inverse positive odd')
        v = c.step(p)
        for _ in range(ell-1):
            check(v % 2 == 0, 'inverse valuation mismatch')
            v //= 2
        check(v == m, 'inverse target')
        m = p
    check(F(m) == row['slope']*n+row['intercept'], 'inverse affine identity')
    return m


def run():
    results = []
    for length in (3, 4):
        s = 3*length+1
        residue = 31*pow(9**length, -1, 32) % 32
        d = lift_target(s+5, 2**s*residue-5)
        n = 3**d
        first_exit = 3*length+2
        rows = []
        first_forward_reduction = None
        for t, q, carry, word, target in forward_prefix(n, first_exit+24):
            if t < first_exit:
                continue
            if 9*rho(c.pi(target)) <= 8*rho(c.pi(n)) and first_forward_reduction is None:
                first_forward_reduction = t
            answers, visited = inverse_forks(q, t, carry, 18)
            best = answers[0] if answers else None
            entry = {'forward_length': t, 'forward_odds': q, 'forward_word': word,
                     'forward_slope': str(F(3**q, 2**t)), 'forward_intercept': str(F(carry, 2**t)),
                     'visited': visited, 'certificates': len(answers)}
            if best:
                m = certify(n, t, q, carry, target, best)
                entry.update({key: str(value) if isinstance(value, F) else value
                              for key, value in best.items()})
                entry['literal_smaller'] = 9*(m+1) <= 8*(n+1)
                entry['source_rank'] = c.pi(n)[0]
                entry['destination_rank_index'] = c.pi(m)[0]
                entry['source_guard_bits'] = max(s+5, t+1)
                entry['before_forward_reduction'] = first_forward_reduction is None
            rows.append(entry)
        results.append({'packet_length': length, 'd': d, 'odd_budget': 18,
                        'first_forward_reduction': first_forward_reduction,
                        'meeting_points': rows})
    return results
