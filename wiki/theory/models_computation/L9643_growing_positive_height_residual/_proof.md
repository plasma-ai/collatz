---
name: theory/models_computation/L9643_growing_positive_height_residual/_proof
desc: "Exact argument, coefficient costs, scope and controls."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# theory/models_computation/L9643_growing_positive_height_residual/_proof

***

For a nonempty exponent word W, use the native affine map
f_W(x)=(3^{|W|}x+B_W)/2^{sum W}. Its numerator is defined by
B_empty=0 and B_(W,e)=3B_W+2^{sum W}. Write T_W=2^{sum W},
Q_W=3^{|W|} and D_W=T_W-Q_W. A complete source of positive
conductor D has rotations x_i=rho_i/D with the original, unreduced D.

This family repairs the restriction to a bounded coefficient set and
produces a positive image directly, without a nearest-integer step.
For each p>=6 set

    a=3^{p-1}, t=2^a, q_0=3^p, u=(t+1)/q_0.

Induction by cubing proves 3^p divides 2^{3^{p-1}}+1. Hence u is an odd
integer and u q_0-t=1. Use either of the two prefixes

    P_0=(1,2,1^{p-3},a-p),
    P_1=(2,1,1^{p-3},a-p).

They have type (p,a), with maximum numerator

    B_max = 15*3^{p-2}-2^{p+1},
    d_p = B_max/q_0 < 5/3.

Their numerators differ by 2*3^{p-2}. At a block cut x with prefix
endpoint y, the literal two-coordinate image is

    c = u y-x = (x+u B_P)/t.                         (P4.1)

Its coefficient sum u-1 is even, mass u+1, support two and height u.

Choose an excess r from {1,2}. For each r take the largest l such that
2^{a+l+r}>3^{p+l}. If delta=A-K log_2(3) for K=p+l,A=a+l+r, then
0<delta<beta=log_2(3/2). Increasing r by one adds 1 modulo beta.
The elementary bounds 9/16<beta<5/8 show that one choice of r obeys

    1/16 < delta < 1/2.                              (P4.2)

Indeed, an initial delta in this interval works already; one at most
1/16 shifts to delta+1-beta in (3/8,1/2); one at least 1/2 shifts to
delta+1-2 beta in (1/4,7/16). Boundary equalities of the relevant
rational logarithms cannot occur for positive powers of 2 and 3.
The selection can use integer power comparisons throughout.

Allow every positive tail word of length l and weight l+r, and every
cyclic interleaving with P_0 or P_1. Put lambda=Q/T. From (P4.2) and
32^16 < 2*31^16 we have lambda<31/32. The maximum tail numerator is

    C_max = a_r 3^l-2^{l+r},
    a_r=(1+2^{r+1})/3 <= 3.

All full block maps are contractions with positive offsets. A complete
cyclic cut cannot exceed their largest fixed point X_max: applying a
contraction to a value above every fixed point strictly decreases it,
which contradicts a cyclic maximum. Equivalently each cyclic cut is a
convex combination of those fixed points. Substituting X_max into
(P4.1) gives the exact upper bound

\[
\begin{aligned}
c &\le d_p+\frac{a_r\lambda}{q_0(1-\lambda)}
          +\frac{d_p-1}{t(1-\lambda)}\\
  &<\frac53+\frac{93}{3^p}+\frac{64}{3t}<2. \tag{P4.3}
\end{aligned}
\]

For p>=6, use 93/3^p<1/4 and t>256 in the last strict inequality.
Positivity of x and B_P gives c>0. Thus every such complete source
has a literal original numerator 0<N<2D_full with the stated explicit
two-coordinate cost. Its exact zero fibre is empty by positive height.

Taking exactly two blocks, one with each prefix, makes a primitive
source: the unique large exponent in each block marks its boundary,
and the distinct prefixes rule out a one-block period. Equation (P4.2)
makes the complete surplus less than one. This supplies arbitrarily
long primitive thin sources, albeit in a specific low-tail-excess family.

Exact finite tests used p=3..8 and 1,2,5 blocks; all 18 literal sources
passed. Only p>=6 belongs to the uniform proof above; p=3..5 are extra
finite cases. Selected block types for p=3..8 were respectively
(13,21), (42,67), (131,208), (408,647), (1237,1961), (3726,5906).
At p=8 the coefficient u has 2,175 bits. Original N and D are saved
in hexadecimal when decimal conversion would exceed Python's digit
limit; the exact words and parameters reconstruct both. This is no
claim of a bounded coefficient cost or of coverage of all thin words.
