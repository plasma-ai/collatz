---
name: theory/g0_cycles/L1098_near_far_cycle_dichotomy/_proof
title: "Near-cell positivity and a far-cell minimum bound: proof"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Near-cell positivity and a far-cell minimum bound: proof

***

For a valuation word w=(a_0,...,a_(K-1)), each a_i>=1, put
q_0=0, q_i=sum_(j<i) a_j, A=sum_i a_i, and

    rho_w=sum_(i=0)^(K-1) 3^(K-1-i)2^q_i,
    Delta_w=2^A-3^K.

Composition of x -> (3x+1)/2^a gives the periodic point
rho_w/Delta_w. Its odd-denominator rational trajectory has this actual
valuation word. It is an original positive integer cycle exactly when
Delta_w>0 and Delta_w divides rho_w. For the empty word, both rho and
Delta are zero. All proofs here have author standing only.

Use C_i=floor(Ai/K), d_i=q_i-C_i, g=gcd(A,K), S=2^(-min d_i),
and Ah-Ku=g with 1<=h<K. Let y_i be the actual odd entries and put

    ell_i=q_i-q_(i-h mod K)+A*1_(i<h),
    x_i=2S*2^d_i [y_i-2^(u-ell_i)y_(i-h mod K)].

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies
this all-cell transform and its integer clearing]]. The sign alternatives
are exhaustive because 2^u cannot equal 3^h.


## Far bound

Let alpha=log_2(3). If u/h>alpha, then

    Lambda=A ln 2-K ln 3 > g ln 2/h.

The product identity, positivity, and ln(1+t)<t give

    Lambda=sum_i ln(1+1/(3y_i)) < K/(3 y_min).

Consequently

    y_min < Kh/(3g ln 2) < K^2/(3g ln 2).

The weaker bound K^2/(3 ln 2) is valid. The exact denominator is 3 ln 2. This statement does not use integrality.

## Near positivity: proved

For j=i-h modulo K put

    ell_i=q_i-q_j+A*1_(i<h).

The actual h-step odd block gives

    2^ell_i y_i=3^h y_j+c_i,       c_i a positive integer.

The all-cell transform of L1090 is therefore

    x_i=2S*2^(d_i-ell_i)[(3^h-2^u)y_j+c_i].              (N)

If 3^h>2^u, every x_i is positive. For integer y_i, integrality also
follows directly. Write eta_i=C_i-C_j-u+A*1_(i<h). Since Ah=Ku+g,
eta_i=floor(Ai/K)-floor(Ai/K-g/K) is either zero or one. Therefore
d_i+u-ell_i=d_j-eta_i and

    x_i=2S*2^d_i y_i - 2S*2^(d_j-eta_i) y_j

is an integer. Both coefficients are integers by the choice of S.
These facts concern the same orbit; no independent choices of a head
or quotient are made.

The executable sample covers 1,299 sampled words with A<=60, every
permitted h in each sampled cell, and three seeded words per choice.
There are 867 noncoprime words and 99 near words, of which 87 are
noncoprime. It checks the block carry c_i is a positive integer, the
coordinate identity (N), and positivity of all 2,142 near coordinates.
The proof, rather than this sample, supplies the universal statement.

## Elementary far-cell refinement

The far gap gives an elementary replacement for the A^14 factor in
the general head bound. Put W=sum|b_i|, H=|Q|, and let s be the
number of nonzero b_i outside i=0, for the actual integral transform.

For t=g/h>0,

    Delta/2^A = 1-exp(-Lambda) > 1-2^(-t) > t/(t+2).

The last inequality follows from exp(t ln 2)>1+t/2. As each weighted
source monomial has size at most 2^A/3,

    H < (W/3)(1+2h/g),
    3H+W < 2W(1+h/g).                                  (F1)

The elementary head chain in
[[theory/g0_cycles/L1092_cycle_jump_complexity_bound/_index|L1092 supplies
the nonzero-head inequalities used here]], before its application of Rhin:

    3^(K-1)<H[2(3H+W)]^s  for s>=1,
    3^(K-1)<=H             for s=0.

It gives

    3^(K-1) < [4W(1+h/g)]^(s+1).                       (F2)

The s=0 case follows from 3^(K-1)<=H and (F1). For s>=1,
use 3^(K-1)<H[2(3H+W)]^s. No logarithmic-forms theorem is used
in (F1)--(F2).

With h coprime to K and J_h>0, the existing height/support bounds
then give

    3^(K-1)
      < [4(J_h+g)2^J_h(1+h/g)]^(J_h+g).                (F3)

For J_h=0 use W=g and obtain
3^(K-1)<[4(g+h)]^g instead. A far rational-lattice control at
(A,K)=(9,5), q=(0,1,2,3,4), offset 269 checks (F1) with
H=232, W=9684, g=1,h=4.

These inequalities still allow arbitrarily large K when J_h grows.
For example, the right side of (F3) with J_h=K-1 is already larger
than its left side for every K>=2, even before using its polynomial
factors. The estimate supplies finiteness at fixed complexity, not
an upper bound on complexity. A scan of cells up to 10^4 cannot
remedy this missing implication.

The further fact that a cycle meeting y<K^2/(3 ln 2) is the actual
orbit of a short binary integer description does not supply a
bound on J_h, g, period, or first return time. Determinism alone is
not such a bound. This is the exact unproved input of the far-cell exclusion. No
integer counterexample is known here; the requested uniform
arithmetic exclusion remains open.
