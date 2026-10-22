---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors
title: Paired parity conductors and the integer-transfer gap
desc: |
  Complementary periodic words have two exact carry systems. Their
  common-conductor consumer needs only the qualified Rhin input and
  an exact small-cell check. Product closure, shifted integer rows and
  reciprocal normalization do not supply the positive-integer transfer.
tags: []
sources: []
created: 2026-10-21T21:26:17Z
updated: 2026-10-21T21:26:17Z
---

# Paired parity conductors and the integer-transfer gap

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/evidence/_index|evidence/]]: Reconstructs the named rational and signed controls, complete paired
carry identities, reciprocal denominator cost, the 320-row finite
conductor comparison and the literal two-period word at (20,21).

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/paired_parity_conductors/rational_controls|rational_controls]]: Positive primitive rational words defeat complementary content transport,
even when both carry gcds are almost their full conductors. The explicit
two-period family loses more than 2^(A/2) of its original gcd.

***

This attempt by Plasma AI asks whether a positive integral cycle forces
its original complete carry gcd through the complementary parity word.
The deciding obligation is an operation using exact positive integer
states and cyclic closure, retaining every original prime power. A
relation valid on arbitrary positive rational cycles cannot supply that
step: the [rational controls](rational_controls.md) defeat it. The
universal supplier is equivalent to
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
nontrivial-cycle exclusion]], including its vacuous direction. It has
no logical slack. The supplier remains unproved.

The elementary constructions and finite checks here are author-recorded.
The conductor comparison alone consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's explicit
irrationality measure]], at tier 1 with its retained qualification:
Rhin's published source proof and computation are not verified by that
tier. No Hercher period floor is needed for this particular consumer.
No new class is removed from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|combined
sketch's exact integral complement]].

## The complete paired object

Encode an odd exponent word by concatenating \(1\,0^{e_i-1}\).
The chronological binary word \(w=(b_0,\ldots,b_{A-1})\) has
length \(A\), weight \(K\), and carry

\[
 C(w)=\sum_{i:b_i=1}2^i3^{K-1-\sum_{j<i}b_j}.
\]

Its affine map is \((3^Kx+C(w))/2^A\). At cut \(i\), let

\[
 \begin{aligned}
 D&=2^A-3^K,& C_i&=C(b_i\cdots b_{A-1}b_0\cdots b_{i-1}),\\
 E&=2^A-3^{A-K},& F_i&=C(\overline{b_i\cdots b_{i-1}}),\\
 g&=\gcd(D,C_0),& h&=\gcd(E,F_0).
 \end{aligned}                                                   \tag{1}
\]

The bar complements every bit; it does not reverse time. The scalar
\(E\) here is distinct from the combined sketch's excluded union
\(\mathcal E\). Both letters occur on the proposed source domain.
Directly rotating the affine equation gives

\[
 2C_{i+1}=3^{b_i}C_i+b_iD,\qquad
 2F_{i+1}=3^{1-b_i}F_i+(1-b_i)E.                                \tag{2}
\]

All indices are cyclic. Since \(D,E\) are prime to 6, propagation in
(2), and a row with nonzero forcing in each system, prove

\[
                 \gcd_i C_i=g,\qquad \gcd_i F_i=h.              \tag{3}
\]

For example, a common divisor of all \(C_i\) divides \(D\) at an
odd source row. Conversely \(g\) divides every \(C_i\) by (2).
This uses every cut, with no normalized cofactor substituted for \(g\).

On a hypothetical nontrivial positive integer cycle, \(g=D\) and
\(K<A<2K\). Positivity gives \(2^A>3^K\); the product identity
\(2^A=\prod_{b_i=1}(3+1/x_i)<4^K\) gives the strict upper bound.
Equality would force an odd state to be 1, hence the trivial cycle.
Thus \(E>D>0\), and the complementary fixed points \(y_i=F_i/E\)
are positive rationals.

## Two sufficient transfers, neither supplied

One proposed transfer is \(g\mid h\). It would suffice to have
\(g\mid F_j,F_{j+1}\) at one row with \(b_j=0\): (2) first gives
\(g\mid E\), then propagates \(g\mid F_i\) around the whole word.
Two adjacent multiples at a row with \(b_j=1\) do not suffice,
because the complementary forcing there is zero.

In fact the weaker output \(g\mid E\) already suffices. Put
\(t=2K-A>0\). Since \(D,E\) are prime to 3,

\[
 \gcd(D,E)=\gcd(D,3^t-1).                                     \tag{4}
\]

The next section proves, on the qualified L328 input,

\[
          D>3^t-1\quad(K\ge2,\ K<A<2K,\ D>0).                \tag{5}
\]

Consequently \(g\mid E\) gives \(g\le3^t-1<D\), contradicting
source integrality. This is a whole-conductor upper bound against the
full \(D\), not a bound on an unrelated factor. The associated binomial
relation is \(3^t=1\pmod g\), of determinant \(At<AK/2\),
also within the combined sketch's fixed-margin consumer.

A different sufficient transfer is \(E\mid F_0\). This makes the
complementary fixed point an integer, and makes its entire itinerary
an actual positive integer cycle. Here is the sufficiency argument,
separately from L2's necessary equation. At an intermediate cut the
candidate state has a denominator dividing a power of 2. Applying
the remaining affine suffix to reach the integer endpoint shows that
an odd multiple of this state is an integer, so the state is integral.
Equation (2) divided by \(D\) or \(E\) then gives its prescribed
parity. Positivity follows along the affine steps from the positive
fixed point.

In the paired integer cycles exactly one input \(u_i\) is odd at
each step, and

\[
 \frac{x_{i+1}y_{i+1}}{x_i y_i}=\frac{3+1/u_i}{4}\le1.
\]

Closure forces equality at every step, hence every odd input equals 1
and the source cycle is trivial. This consumer is elementary and uses
no outside period or height bound. The two transfers \(g\mid h\)
and \(E\mid F_0\) differ away from the proposed integral source
domain. Neither is established on that domain.

## Complete conductor comparison

The width argument in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|one-defect
closure]] gives, from the qualified L328 input and for every positive
cell,

\[
                \log_2D>A-10-14\log_2K.                        \tag{6}
\]

For clarity, if \(d=A-K\log_2 3>0\), the measure gives
\(d>1/(360K^{133/10})\), and
\(2^A/D=1+1/(2^d-1)<1+720K^{133/10}<1024K^{14}\).

Since \(9>8\), positivity also gives \(A>3K/2\), hence
\(0<t<A/3\). If \(A\ge512\), choose \(j\ge9\) with
\(2^j\le A<2^{j+1}\). Then

\[
 A/3\ge2^j/3>10+14(j+1)>10+14\log_2K.
\]

The middle inequality holds at \(j=9\), since \(512>450\), and
doubling its left side dominates the increment 14. Therefore (6)
gives \(D>2^{2A/3}>3^t-1\).

For \(A<512\), use exact integers only. For fixed \(K\), the least
positive-cell height is
\(a_K=\operatorname{bitlength}(3^K)\). As \(A\) increases,
\(2^A-3^K\) strictly increases and \(3^{2K-A}-1\) decreases.
It is therefore enough to check (5) at \(A=a_K\), whenever
\(a_K<\min(2K,512)\). These are exactly the 320 integers
\(3\le K\le322\); the endpoint comparisons are checked by the
[exact evidence](evidence/_index.md). All 320 comparisons are strict.
This completes the finite remainder of (5). It does not check cycle
words, assume an empirical period floor, or certify the supplier.

## Attempted integer transport

The natural product lift is exact but supplies no new congruence.
Direct multiplication gives

\[
 4x_{i+1}y_{i+1}=3x_i y_i+(1-b_i)x_i+b_i y_i.                  \tag{7}
\]

Put \(B=4^A-3^A\) and \(W_i=3^{A-1-i}4^i\). Closing and
clearing both complete denominators yields

\[
 BC_0F_0=\sum_iW_i\big((1-b_i)C_iE+b_iF_iD\big).             \tag{8}
\]

Modulo \(g\), every term is already zero. Modulo \(E\), writing
\(S_i=\sum_{j<i}b_j\) gives
\(F_i\equiv2^{-i}3^{i-S_i}F_0\). The odd-source terms in (8)
are consequently \(D3^{A-K}C_0F_0\pmod E\); the apparent
additional condition vanishes because

\[
                 B-3^{A-K}D=2^AE.                            \tag{9}
\]

No nonunit was canceled in this calculation. The real inequality
from (7) forces some complementary odd value below 1 when all source
odd values exceed 1. It does not make that value integral.

To expose the integer input explicitly, put \(u_i=2x_i+1\),
\(v_i=2y_i+1\), let \(Pz\) have coordinates \(z_{i+1}\), and set

\[
 L=2P-\operatorname{diag}(3^{b_i}),\qquad
 M=2P-\operatorname{diag}(3^{1-b_i}).
\]

Then \(Lu=\mathbf1\), \(Mv=\mathbf1\), and
\(L+M=4(P-I)\). Source integrality is the existence of the
odd integer vector \(u_i\ge3\), with the exact rows \(Lu=1\).
The matrix identity alone does not transport membership of
\(\mathbf1\) in one integer image to the other. Its congruence
version already fails on the denominator-59 control: \(g=5\),
the source system is soluble modulo 5 with positive integer
representatives of the correct parities, but \(5\nmid E=943\).
Those representatives have nonzero row errors divisible by 10;
they are explicitly not a unit-forcing integer cycle.

Nor can integer preservation be imposed on all positive integer
trajectories before using closure. The trivial pair gives complementary
values 2 at source 1 and 1 at source 2. The edge \(4\mapsto2\)
would then force the complementary value at 4 to be \(1/3\).
The signed integral cycle \((-5,-7,-10)\) separately has the
nonintegral complement \((4/5,2/5,1/5)\). These defeat,
respectively, a local positive-integer lift and a sign-free cycle
lift. Neither defeats the positive periodic supplier itself.

**Post-mortem.** Closing the product retains both original equations
without adding an integer constraint. Shifting to constant right-hand
side 1 identifies where exact integrality lives, but gives no operation
transporting it. Congruence solvability, local integer trajectories,
and signed integer cycles each omit a required hypothesis. The first
unjustified step would be replacing any of these by an exact positive
integer complementary cycle or by \(g\mid E\). A retry needs an
operation using positivity and complete unit-forcing closure together.
Changing the weights of (8) supplies no demonstrated route to it.

## Attempted descent on the complementary denominator

Write \(y_i=z_i/q\) in lowest terms, where \(q=E/h\) is common
to all cuts and \(\gcd(z_i,q)=1\). If the source is nontrivial,
the product argument gives an odd complementary cut with \(z_i<q\).
At a minimum let \(r=z_j<q\). Reciprocal normalization appears to
decrease the denominator from \(q\) to \(r\) at that cut.

The complete transformed maps show the failure. With
\(a_i=3^{1-b_i}\), \(c_i=1-b_i\), the complementary projective
matrix and its reciprocal conjugate are

\[
 \begin{pmatrix}a_i&c_i\\0&2\end{pmatrix},\qquad
 \begin{pmatrix}2&0\\c_i&a_i\end{pmatrix}.
\]

Thus \(R_i=q/z_i\) satisfies

\[
                     R_{i+1}=\frac{2R_i}{c_iR_i+a_i}.         \tag{10}
\]

An odd complementary row has a nonconstant denominator. These are
not affine Collatz rows with a common forcing. The least denominator
clearing the whole reciprocal cycle is
\(\operatorname{lcm}_i z_i\), not \(r\). In the retained
denominator-59 source control, the complementary denominator is 943,
its minimum numerator is 65, and another numerator is 4160. The local
decrease at 65 therefore fails even the global denominator test.

At the closed cut the conjugated monodromy is

\[
 \begin{pmatrix}2^A&0\\F_j&3^{A-K}\end{pmatrix}.
\]

It retains the eigenvalue difference \(E\); the source conductor
\(D\) is unchanged. Arbitrary unimodular Euclidean changes of chart
likewise preserve this characteristic data, while changing the
admissible branch class. A strictly smaller coordinate is insufficient.

Keeping the original complementary affine rows does not repair this
descent. If periodic phase-dependent coordinates
\(\widetilde y_i=s_i y_i+t_i\), with \(s_i\ne0\), conjugate
each affine row to that same row, coefficient comparison forces
\(s_i=s\) for every \(i\). The offsets then satisfy
\(2t_{i+1}=a_it_i+(1-s)c_i\). The unique periodic solution is
\(t_i=(1-s)y_i\), so \(\widetilde y_i=y_i\) on the cycle.
No denominator changes. Uniqueness uses \(E\ne0\).

**Post-mortem.** Reciprocal normalization loses the common affine
class and charges all numerator denominators, despite its local
decrease. An affine repair preserving the same literal word is the
identity on its unique fixed cycle. A valid descent must change the
itinerary and exhibit a closed admissible class with a complexity
pricing every chart, denominator, and recovery condition. No such
descent is supplied. More Euclidean reductions at one cut do not
establish one.

## Remaining obligation and source boundary

The paired construction has complete conductors, actual carry
recurrences and two sufficient consumers. The common-conductor
consumer has its finite remainder closed without a period floor.
The positive-integer transfer is still the equivalent hardest link;
neither it nor the surviving integral complement has moved.

The mechanism is already proposed in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/unexplored_leads_cycles/_index|complement-duality
entry]]. Monks and Yazinski's
[[../library/monks_yazinski_2004_autoconjugacy/_index|autoconjugacy
paper]] supplies related rational and self-conjugacy formulations.
Its self-conjugate-cycle theorem does not assert that every positive
integer cycle is self-conjugate or has an integral complement.
The finite-word arguments here are derived above; no additional
source theorem or proof standing is imported. No novelty claim is made.
