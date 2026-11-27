---
name: research/g0_cycles/higher_support_literal_descent/source_transport/phase_transport
desc: "Two literal phase transports, actual-boundary certificates, maximum comparisons and their rotational exceptions."
tags: []
sources: []
created: 2026-10-28T14:14:46Z
updated: 2026-10-28T14:14:46Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/phase_transport

***

Write the actual source equations as

    2^e_j x_(j+1) = 3x_j + 1,
    D = 2^A - 3^K > 0.

For a cyclic binary selection delta_j supported where e_j>=2, set

    v_j = e_j + delta_(j+1) - delta_j.

Every v_j is positive. Let h be the unique periodic solution

    2^e_j h_(j+1) = 3h_j + delta_j.

Then the target defined from the source by

    y_j = (x_j+h_j)/2^delta_j

satisfies every equation 2^v_j y_(j+1)=3y_j+1, including the seam.
Its counts are the original (K,A); no repeated source is used.

At the cut zero, with T_j=3^(K-1-j)2^S_j,

    U = sum_j T_j delta_j,
    h_0 = U/D,
    y_0 = (C(w)+U)/(2^delta_0 D).

For one ordinary unit source, the whole target is ordinary if and only
if D divides U. This is a full determinant condition, including all prime
powers. The apparent dyadic denominator cancels because the literal word
has odd reduced conductor. The same condition may equivalently be checked
at any source phase.

There is an actual-boundary certificate, not merely a target carry:

    D h_0 =
      (2^A delta_(K-1) - 3^K delta_0) x_0
      +sum_(j=1)^(K-1)
          3^(K-j) 2^S_j (delta_(j-1)-delta_j) x_j.

It follows by replacing each 1 in U by its incident source equation and
telescoping. Thus the support is exactly the cyclic changes of the selected
phase mask, together with the cut. For general forcing b, the same formula
gives h from Lh=b*delta and the target has forcing b. Coefficients and
values come from one source; a separate hypothetical source is not used.

The first choice is delta_j=1 when e_j>=2. It moves each eligible odd
parity symbol one shortcut position to the right. Positivity of the inverse
periodic operator L, where (Lz)_j=2^e_j z_(j+1)-3z_j, gives

    0 <= h_j <= x_j,
    h_j <= (x_j+1)/2.

For the second inequality, L((x+1)/2)=2^(e_j-1)-1, which is at least
delta_j. It is strict somewhere if some e_j>=3, and then it is strict at
every phase after applying the positive inverse. If e_j=1, this bounds
y_j by x_(j+1), strictly when there is a gap at least three. At a moved
phase y_j=(x_j+h_j)/2<=x_j, strictly when there is a gap one. Consequently,
if the source has both a gap one and a gap at least three, every target
phase is below the original maximum.

In the ordinary nontrivial count band 3^K<2^A<4^K, a word with a gap
at least three necessarily also has a gap one. If every gap is at most
two, h=(x+1)/2 exactly and y_j=x_(j+1): the operation is only rotation.
If every gap is at least two, delta is constant and y=x. These exact
degeneracies are not counted as descent.

The second choice applies to words with gaps one and two:

    delta_j = 1 exactly when e_(j-1)=1 and e_j=2.

It changes all disjoint gap pairs 12 to 21. Here

    L(h+delta/3)_j = (2/3) 1_(e_j=1,e_(j+1)=2),
    L((x-1)/3)_j = (2/3) 1_(e_j=1).

Therefore h_j+delta_j/3 <= (x_j-1)/3, strictly at every phase if
there is a pair 11. For delta_j=1 this gives y_j< x_j. For
delta_j=0,e_j=1 it gives y_j<x_(j+1). For
delta_j=0,e_j=2, necessarily e_(j-1)=2, and it gives
y_j<=x_(j-1), strictly when 11 occurs. Thus the maximum strictly
drops if 11 occurs. When all one-gaps are isolated, equality gives
y_j=x_(j-1), again only a rotation.

The exact parity census tested 8,947 primitive necklaces in the coprime
positive-band cells with K<=10. There were 8,911 changed
first-rule outputs, all with smaller maximum. Reversing the motion is not
a valid unconditional repair: 3,144 of 8,911 changed reverse outputs
increased maximum. For example, 1123 to 2113 raises it from 223/47
to 259/47.

The second-rule census tested all 4,630 primitive cyclic binary gap words
with K<=17 and 3^K<2^A<4^K. Its 4,036 changed outputs all decreased
maximum. For example, 11222 to 12122 gives 653/13 to 557/13.
These counts test the arguments; they do not supply their quantifiers.

The [[theory/g0_cycles/L2579_monotone_literal_block_path/_index|recursive block theorem]] extends these two explicit rules. Its ordinary admission condition is separate from its maximum comparison.
