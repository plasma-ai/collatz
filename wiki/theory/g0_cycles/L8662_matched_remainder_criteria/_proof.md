---
name: theory/g0_cycles/L8662_matched_remainder_criteria/_proof
desc: Odd denominators and two-ended integrality retain every shared integer and propagate positivity.
created: 2026-10-28T05:01:44Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L8662_matched_remainder_criteria/_proof

***

Use the notation of [[theory/g0_cycles/L8662_matched_remainder_criteria/_index|L8662]].
Composing the K rows gives

$$
2^E x_K=3^K x_0+C_t.
$$

For a closed word, the unique rational starting value is C_t/D. The
same calculation at each rotation shows that every denominator divides
the odd integer D. If x_0 is integral, the next row makes x_1 a dyadic
rational, while its rotated formula gives an odd denominator. Hence
x_1 is integral. Continue around the entire matched cycle.

Every rotated numerator is odd: its first summand is odd and all its
other summands contain a positive power of two. Since D is odd, every
integral value is odd. If x_j>0, then

$$
x_{j+1}=(3x_j+1-18t_j)/2^{e_j}>-1,
$$

because 18t_j<2^{e_j}. An odd integer greater than -1 is at least one.
Thus positivity propagates. Reducing a row modulo three gives
2^e_j x_(j+1)=1 modulo three, so every successor is prime to three.
The only allowed positive odd successor of one is one, with e=2 and
t=0. A closed path meeting one is therefore entirely this trivial
path. Otherwise all values are at least five. Necessity of C_t>0 and
D dividing C_t is immediate from x_0=C_t/D. Repeated vertices are
allowed: the object is a connected closed walk with the given word.

For an endpoint m, composition instead gives x_0=N/3^K. Necessity
of N>0 and v_3(N)=K follows from positivity and x_0 prime to three.
For sufficiency, start at this integer x_0 and solve the affine rows
over the rationals. The composed equation makes the endpoint exactly
m. Every intermediate value has a power-of-two denominator from its
forward expression and a power-of-three denominator from its backward
expression. It is therefore integral. In every row the left side is
even, so its source is odd; the endpoint is odd by hypothesis.
The remainder bound propagates positivity as above, and successors
are prime to three. The source is prime to three by the exact valuation
condition. A value one would force all later values, including m, to be
one, contrary to m>=5. This proves the full integer path criterion.

The use of one actual integer source is substantive: the two expressions
for an intermediate value refer to the same fixed word and endpoint.
Unrelated locally integral rows do not meet these hypotheses. Full
forcing one also matters; replacing it by c changes C_t to
sum_j W_j(c-18t_j). Signed and changed-forcing cycles must retain that
physical c and are not excluded by this equivalence.
