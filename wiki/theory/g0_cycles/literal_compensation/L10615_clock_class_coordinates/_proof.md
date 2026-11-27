---
name: theory/g0_cycles/literal_compensation/L10615_clock_class_coordinates/_proof
desc: "Normalized integer source clocks parameterize admitted words at the same counts; the identity does not rule out source-conditioned selection."
tags: []
sources: []
created: 2026-10-29T03:34:08Z
updated: 2026-10-29T03:34:08Z
---

# theory/g0_cycles/literal_compensation/L10615_clock_class_coordinates/_proof

***

The relation f-e=Delta h determines h up to an additive integer.
Its cyclic consistency is exactly equality of the total exponents.
Subtracting the minimum gives the displayed unique normalization and cap.
Since S_0=F_0=0, c<=0. Substitution in C_h gives

    C_h = sum m^(K-1-i) 2^(S_i+F_i-S_i-c) = 2^(-c) C(f).

Iterating all clock rows, including the seam, gives r_0=b C_h/D.
Substitute r_i=2^h_i y_i in every row. The resulting equations are
2^f_i y_(i+1)=m y_i+b and have unique periodic rational solution
y_i=b C(rot^i f)/D. Every carry and D is odd. Thus an integral
clock yields a target with denominator both a power of two and odd,
hence an integer. Conversely, D|b C(f) propagates around all rotated
phases since 2 is a unit modulo D. The quotient of odd integers makes
each target odd. Multiplying by 2^h_i gives the required integer clock
with valuation h_i. Positivity follows from b/D>0 and positive carries.
The displayed divisibility is equivalent to D|b C(f).

The set of all admitted same-count words is independent of the chosen
source. Alignment, cap, the known admitted source zero and rank are not.
An identity of target sets is therefore not an impossibility theorem for
a selector using those correlations. Nor does it supply such a selector.

The forcing ideal is g(e)=abs(D)/gcd(abs(D),C(e)): integer admission
is equivalent to g(e)|b. In particular gcd(b,D)=1 makes every admitted
b-cycle b times an ordinary unit cycle. This does not remove the
full-conductor 3x-1 and 5x+1 controls from the problem.

Finite comparisons of word enumeration and literal seed search cover
caps 0,1,2 on the fixed point, 3x-1 through 5 and 17, 5x+1 through
13 and 17, offset 59 through 181 and 217, and offset 281 through 19.
Negative ordinary controls are separately checked by exact conjugacy.
The algebra, not these finite comparisons, proves the universal identity.
