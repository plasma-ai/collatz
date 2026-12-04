---
name: theory/models_computation/unit_return_trace/L8151_mechanical_word_denominator/_proof
title: "A denominator divisor for mechanical exponent words — proof"
desc: "Exact argument, hypotheses, and limitations."
created: "2026-10-28T02:56:41Z"
updated: 2026-10-28T02:56:41Z
---

# A denominator divisor for mechanical exponent words — proof

***

For any word w the affine composition is (m^r*x+C_w)/2^A. The phase
numerators of its cyclic rotations obey

    2^a_j*C_(j+1)=m*C_j+D.

Since 2 and m are units modulo D, their common gcd with |D| is a
single number g. Every phase has original-unit denominator |D|/g.

For an arc U, put P_U=2^sum(U) and define C_U by the same numerator
formula; the empty arc has C_U=0,P_U=1. Direct composition gives

    C_(a U b)-C_(b U a)=(2^a-2^b)*(m*C_U+P_U).

Common prefixes and suffixes multiply this difference by units modulo
D. Thus, if two rotations differ only by exchanging letters a,b,
with intervening arcs U,V, then g divides both
(2^abs(a-b)-1)*(m*C_U+P_U) and the same expression for V.
If the exchanged letters are cyclically adjacent, one arc is empty,
so g divides 2^abs(a-b)-1.

For the word in the statement choose k=-b^(-1) modulo r. Its rotation
by k differs only at positions 0 and r-1: the first letter changes
t to t+d, and the last changes t+d to t. Indeed k*b=-1 modulo r,
and no interior j*b/r is integral. Cutting at r-1 makes the exchange
adjacent. The difference of the corresponding numerators is

    2^t*(2^d-1)*m^(r-2).

All factors except 2^d-1 are units modulo D. This proves the divisor
assertion. At m=3,d=1 or 2, coprimality of D with 6 gives g=1.

## Positive integral production-three exclusion

A positive original-unit profile has D>0. Integrality would imply g=D,
so for d=1 or 2 it would require 2^A-3^r=1. This last equation has
only A=2,r=1: modulo eight forces A=2 for odd r and A=1 for even r;
substitution then settles both cases. It contradicts r>=2.

If p=2^d-1 is prime, d=2 is covered. Otherwise d is odd and at least
three. Integrality forces D=1 or D=p. The former is impossible as
above. In the latter case A=t*r+d*b>=5. Reduction modulo eight forces
r even, and modulo three forces A even. Thus

    (2^(A/2)-3^(r/2))*(2^(A/2)+3^(r/2))=p.

Both factors are positive integers, so they must be 1,p. It follows
that 2^(d-1)-3^(r/2)=1. The preceding elementary calculation forces
d=3,r=2,A=4, contradicting A=t*r+d*b>=5. This proves the assertion
without importing an exponential-Diophantine result.

Constant words reduce to the one-phase equation (2^a-3)x=1, whose
only positive integer solution is a=2,x=1. If gcd(r,b)>1, the mechanical
word repeats a shorter word. A positive-slope affine map has no finite
period greater than one, so repeating the word creates no new primitive
cycle. These observations do not extend the divisor assertion to arbitrary
nonmechanical words.

## Controls and original integrality

The rational words (1,1,3) and (1,3) have original denominators five
and seven. The production-five cycles (1,1,5),(1,3,3) have D=g=3,
permitted since 3 divides 2^4-1 and 2^2-1. Production five does not
make D coprime to three. The small minus-sign cycles have D=-1 and
do not satisfy the positive-D conclusion for input +1. The larger
minus-sign control has no two-mismatch rotation pair. Threshold ten
has no dyadic exponent word; its general swap factor is q_a-q_b and
cannot be replaced by the dyadic factor above. All controls remain.
