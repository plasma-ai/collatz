---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/adaptive_windows
title: Fixed-span rank failure and the two-transition repair
desc: |
  An exact one-transition relation refutes formal fixed-span four-zero rank occurrence; two transitions restore rank with a growing formal conductor and charged finite lifts.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T04:52:48Z
---

# Fixed-span rank failure and the two-transition repair

***

These are author-recorded arguments and finite exact checks, without independent review or a change to any claim tier. The shared [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/_index|model and open target]] fixes the source, coefficient price and nonzero first-failure requirements.

The rank obstruction below concerns all ten polynomial coordinates.
It does not obstruct the image after imposing four evaluated zeros with
free root multipliers. [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_index|L10253 gives uniform paid four-zero sections on one-transition words]],
and [[theory/g2_divergence/L10254_eight_level_complete_evaluated_images/_index|L10254 gives their complete evaluated images on eight whole source cylinders]].
These results preserve the formal rank statement and remove rank10 as
a necessary proxy for this evaluated construction. The remaining price,
occurrence and useful-height questions are stated in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/paid_sections/_index|the evaluated-section sketch]].

## Fixed-span failure for formal DIV+H2

The tempting extension "increase the delay to4 and keep some fixed
bounded span on every bounded-run DIV+H2 word" fails as a formal-word
assertion. Enlarging the span by a few constants does not repair it.
The following exact identity explains the failure, beyond the finite
avoidance graphs found in the first tests.

Write polynomials with coefficients indexed i=0,...,4:

    beta(t)=t^4+2t^3-8t-16=(t^2-4)*(t^2+2t+4),
    gamma(t)=15+9t-3t^3-(5/3)t^4,
    delta(t)=-81-39t+9t^3+(13/3)t^4.

For the one-transition word (EC)^r (EEC)^infinity, q=(4/3)^r,

    alpha=2*beta+q*gamma,
    sum_(i=0)^4 [alpha_i*a_(j+i)+beta_i*E_(j+i)]=0      (P5.1)

for every j. For (EEC)^r (EC)^infinity, q=(8/9)^r, the same statement
holds with alpha=-4*beta+q*delta.

Proof: gamma=-(t^2-3)*(5t^2+9t+15)/3 and
delta=(t^3-9)*(13t/3+9). In the first word, before the boundary,
a has recurrence t^2-3 and E+2a has recurrence t^2-4. After it,
a has recurrence t^3-9 and E-(6q-2)a has recurrence t^3-8.
For the reverse transition the corresponding shifted constants are
4 before the boundary and 4-6q after it. Beta annihilates each
two-power periodic component; alpha plus its transported constant
times beta is q*gamma or q*delta. This proves the relation away
from the boundary without replacing a transported deposit by a local one.
The prefix at the boundary, after dividing by its leading coefficient,
is (1,2q-2) in the first case and (1,4-4q) in the second. Reversing
the last four prefix steps and advancing the first four steps verifies
the four crossing positions identically in the symbol q. All eight
symbolic boundary identities are retained and checked exactly.

Thus every finite window containing at most one such regime transition
has four-zero full-stack rank at most9, whereas full rank would be10.
Reanchoring changes the pair coordinates by a fixed invertible matrix
and does not remove this relation. When both regimes contain at least
three complete blocks the rank is exactly 9: the fixed subwords
(EC)^3(EEC)^3 and (EEC)^3(EC)^3 have respective 9x9 minors 158818039234560 and -146652577429192704. Use rows 0,...,8 in both; the columns are 0,...,8 in the first and 0,1,2,3,4,5,7,8,9 in the second.

Now use the infinite formal word

    product_(j>=1) (EC)^j (EEC)^(10j).                  (P5.2)

It avoids CC and EEE. Its multiplier at round ends is
[(3/4)*(9/8)^10]^(j*(j+1)/2); the O(j) logarithmic contraction in the
next EC segment is dominated by this positive quadratic growth. Hence
its multiplier tends to infinity throughout the word. The depth data
have cofinal pd depth<=2. Both regime lengths tend to infinity, so,
for ANY fixed finite span, every sufficiently late window contains at
most one transition. Its four-zero stack is then rank at most9.

This refutes the FORMAL fixed-span full-rank occurrence proposal even
with positive real drift and bounded depth. It does not exhibit an
ordinary positive integer following (P5.2), and does not refute a
source-sensitive integer supplier. Its regime lengths are O(sqrt(T)),
so an early-repetition bound linear in T does not already dispose of it.

## Two transitions restore rank with an explicit conductor

For W=(EC)^r(EEC)^s(EC)^t, r,s,t>=3, let
q1=(4/3)^r, q2=(8/9)^s. The two one-transition null relations, expressed
in the SAME original polynomial coordinates and with beta normalized
identically, have

    alpha1=2*beta+q1*gamma,
    alpha2=(2-6q1)*beta+q1*q2*delta,
    alpha1-alpha2=q1*(1-q2)*delta.                    (P6.1)

The identity uses 6*beta+gamma=delta. Since q2!=1, the relations differ.
Each transition contains a rank9 fixed subwindow; the left nullspace
of the whole stack must lie in both distinct one-dimensional spaces.
It is zero. The whole stack therefore has rank10. This proves the
growing-span formal repair; five exact tests through length 132 also pass.

The price issue is not erased by that rank. Multiply the first relation
by 3^(r+1) to obtain a primitive integral row ell. Its beta_4 coordinate
is 3^(r+1), while its alpha_4 is not divisible by3, so the row is
primitive. For the complete column lattice of W, with t>=2, its exact
image is

    ell(Lambda_W)=G Z,
    G=2*4^r*3^(r+1)*(9^s-8^s).                      (P6.2)

To verify the gcd, put b=2r+3s. Earlier columns give zero. At the
second transition the delta(a) profile, in units of a_b, is -26,-54
at j=b-2,b-1. Later EC columns have profiles -78,-162 followed by
their powers of 3. Their gcd is2. Combining this with (P6.1) gives
(P6.2), including its complete power of two. Since ell is primitive,
Z^(10)/Lambda_W surjects onto Z/G. Every annihilator of the formal
quotient must therefore be divisible by the odd factor

    3^(r+1)*(9^s-8^s).                               (P6.3)

This is a lower bound on the FORMAL quotient conductor, not the content
of every selected output. Sixteen exact (r,s) cases check the complete
gcd. At (r,s,t)=(2,4,3) and (3,6,4), the computed odd quotient
exponents are respectively 66555 and 21813057, equal to (P6.3).
Yet the paid selected rows in these two ordinary finite cylinders have
full output content 9 and 1 respectively. Substituting the formal index
for their numerical content would give a false accounting.

After reduction in the zero-output kernel, the explicit original prices
are 446853 at source 43682 and 46790099 at source 540599170. The primitive
directions are (393295,-43006) and (8530693857,-190910786), with
precisions34 and 62 respectively. Their full raw contents are 9 and 1.
Both have Q at least three quarters of their respective source, with
four earlier zero evaluations and nonzero failure checked exactly.
They are two finite ordinary-source controls, not a cofinal sequence on
one claimed divergent integer. The reduced prices are upper bounds,
not minima; the enormous unreduced Bezout prices imply no obstruction.

**What remains open in the repair.** Full rank and the exact factor
9^s-8^s do not estimate the original minimum price of a USEFUL selected
primitive direction uniformly as r,s,t grow, and do not force such
two-transition banks with a useful rate on arbitrary integer H2.
The two charged tests have open genuine output images. A complete
parameterized dyadic image and all-scalar price classification for the
whole growing two-transition family is not proved here.
The first paid lifts are genuine nonzero four-zero rows, but their
existence and high finite ceiling fraction do not provide Q>z.
The next inequality must concern the same chosen direction, root
multipliers, scalar content and coefficient norm. The exact price formula in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/joint_images|the coupled image argument]] remains applicable; the two-transition construction identifies a concrete growing-span family on which to
derive or refute that inequality.

## Controls

At the signed vanishing fixed point z=0 the all-E stack has rank1, so
the nonzero/full-rank hypotheses are visibly absent. The negative
ordinary ternary EEC cycle remains one of the allowed periodic
exceptions in the bounded-run occurrence argument; no argument here excludes its positive 3x-1 counterpart.
For the native quinary realization of the prototype, y=5068 is1 modulo 3;
its full stack has rank8 but its Smith data are
(1,4,4,4,4,300,300,2400000), not the ternary data. The first-return
growth is5/4 for EC, not3/4. The finite price mechanism can also exist
for the control map; it has not been promoted into a DIV exclusion.
