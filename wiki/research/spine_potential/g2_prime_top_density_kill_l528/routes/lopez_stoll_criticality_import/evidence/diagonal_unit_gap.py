#!/usr/bin/env python3
"""The forward-identification test the grave page's parenthetical asserts.

Grave page (lopez_stoll_criticality_import/_index.md):
  "Equations (15)-(16) establish only the forward identification (if the real
   limit is in Q_odd, the two agree); the converse the theorem needs is false."

"The two" = the real limit Phi_R(v) and the 2-adic diagonal
(Phi_R(u^(l)) mod 2^l)_l.  Test it on the T15 witnesses, whose real limit IS
in Q_odd.
"""
from fractions import Fraction


def build_word(y0, blocks):
    y, word = y0, []
    for _ in range(blocks):
        if y <= 7:
            word.extend((1, 1, 0)); y = (9 * y - 5) / 8
        else:
            word.extend((1, 0)); y = (3 * y - 1) / 4
    return word


def phi_partial(word, upto):
    tot, ones = Fraction(0), 0
    for pos in range(upto):
        if word[pos] == 1:
            ones += 1
            tot -= Fraction(2**pos, 3**ones)
    return tot


def v2(n):
    k = 0
    while n % 2 == 0:
        n //= 2; k += 1
    return k


def residue(x, k):
    return (x.numerator * pow(x.denominator, -1, 2**k)) % 2**k


for zeta in (Fraction(-6), Fraction(-44, 7), Fraction(-16, 3),
             Fraction(-34, 5), Fraction(-62, 11)):
    word = build_word(-zeta, 200)
    print(f"zeta = {zeta}")
    agree_any = False
    for ell in (1, 5, 50, 200, 400, 590):
        d = phi_partial(word, ell)
        gap = d - zeta                      # = (2^l/3^h) * y_l
        num2 = v2(gap.numerator) if gap.numerator % 2 == 0 else 0
        den2 = v2(gap.denominator) if gap.denominator % 2 == 0 else 0
        agree = residue(d, ell) == residue(zeta, ell)
        agree_any = agree_any or agree
        print(f"  l={ell:4d}  diagonal==zeta mod 2^l ? {agree}   "
              f"v2(diagonal - zeta) = {num2 - den2}")
    print(f"  ANY AGREEMENT AT ANY TESTED l: {agree_any}")
    print(f"  first prescribed bit = {word[0]}, zeta mod 2 = {residue(zeta,1)}, "
          f"so they already differ mod 2\n")
print("DIAGONAL CHECK COMPLETE")
