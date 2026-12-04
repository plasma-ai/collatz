"""Reconstruct the complete inverse cut in two exact encodings."""
from fractions import Fraction

from .common import need


def main():
    constant = 366562937207
    integer_states = {(0, constant)}
    rational_states = {(Fraction(3**23, 2**34), Fraction(constant, 2**34))}
    for depth in range(35):
        encoded = {(Fraction(3**23 * 2**depth, 2**34 * 3**k),
                    Fraction(b, 2**(34-depth))) for k, b in integer_states}
        need('complete cut encodings agree', encoded == rational_states)
        need('all pre-cut states are noncontracting and nonnegative',
             all(a >= 1 and b >= 0 for a, b in encoded))
        if depth == 34:
            break
        next_integer = set(integer_states)
        for k, b in integer_states:
            numerator = b - 2**(33-depth)
            if numerator % 3 == 0:
                next_integer.add((k+1, numerator//3))
        next_rational = set()
        for a, b in rational_states:
            next_rational.add((2*a, 2*b))
            candidate = (2*a/3, (2*b-1)/3)
            if candidate[1].denominator % 3:
                next_rational.add(candidate)
        integer_states, rational_states = next_integer, next_rational
    need('complete cut cardinality', len(rational_states) == 38567)
    need('integer cut intercepts and powers of three',
         all(k <= 23 for k, _ in integer_states)
         and all(a.denominator == b.denominator == 1 for a, b in rational_states))
    low = sorted((int(a), int(b)) for a, b in rational_states if a <= 9)
    need('complete low-coefficient cut',
         low == [(1, 0), (3, 1), (3, 2), (9, 5), (9, 7), (9, 9), (9, 10)])
    finite_orbit = set()
    for start in (1, 2, 3):
        x = start
        while x not in finite_orbit:
            finite_orbit.add(x)
            x = (3*x+1)//2 if x & 1 else x//2
    need('complete positive orbit set for all-depth extension',
         finite_orbit == {1, 2, 3, 4, 5, 8})
    need('all relevant cut states have coefficient at least intercept',
         all(a >= b for a, b in rational_states if b in finite_orbit))
    need('ratio bound for all-depth extension', Fraction(constant, 3**23) < 4
         and all(b < 4*a for a, b in rational_states))
    print('38,567-state inverse cut reconstructed twice; extension predicates checked')
