---
name: theory/g0_cycles/L7911_positive_equal_total_half_words/_proof
desc: "A sign-crossing cut equalizes the half totals, and the two conductor congruences exactly reconstruct ordinary source values."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# theory/g0_cycles/L7911_positive_equal_total_half_words/_proof

***

The half heights obey
$$h_{i+t}=-h_i,\qquad
h_i-h_{i-1}=e_{i+t-1}-e_{i-1}.$$
If all h vanish, any cut works. Otherwise both signs occur, so
choose i with $h_{i-1}<0\le h_i$. Then
$$h_i=e_{i+t-1}+h_{i-1}-e_{i-1}<e_{i+t-1}.$$
Subtracting h_i from the last letter of the first half preserves
positivity and changes its total from a+h_i to a. Adding h_i to
the other half's last letter changes its total from a-h_i to a.
Neither numerator changes because rho uses only proper prefix sums.
The stated converse reverses these two changes; its inequality
is exactly the positivity condition on the second half's last letter.

Rotate this cut to zero and put h=h_i, L=2^h and c=3^t. The two
unrolled half recurrences are
$$2^{a+h}x_t=c x_0+dA,\qquad
2^{a-h}x_0=c x_t+dB.$$
After multiplying the second by L, they are a pair of equations
for x_0 and L*x_t with the same multiplier 2^a. Adding and
subtracting gives the two stated conductor identities, including
the sign $M(x_0-Lx_t)=d(LB-A)$.

An ordinary cycle plainly implies both divisibilities. Conversely,
$$x_0=\frac{d(cA+2^{a+h}B)}{DM}.$$
The numerator is congruent to $dc(A+LB)$ modulo D and to
$dc(A-LB)$ modulo M. Both vanish under the stated congruences.
The odd numbers D and M are coprime: any common divisor divides
both $2^{a+1}$ and $2\cdot3^t$. Hence x_0 is an integer.

Every rational cyclic value has an odd denominator dividing DM,
by its rotated cyclic numerator formula. If x_j is integral,
$x_{j+1}=(3x_j+d)/2^{e_j}$ has a denominator dividing a power
of two as well. Thus it is integral; induction covers the cycle.
The rotated numerator and d are odd, so each value is odd.
The numerators and DM are positive, so the values are positive,
and oddness makes each prescribed e_j its exact valuation.
No argument here forces the word to be primitive or its absolute
half-height to vary.

The cut argument works for any multiplier and sign because it
concerns only exponent words. The conductor calculation specializes
to multiplier 3 and forcing d but is not a unit-forcing distinction.
At d=1, ordinary reconstruction uses both complete congruences;
neither one alone constructs an ordinary half target.
