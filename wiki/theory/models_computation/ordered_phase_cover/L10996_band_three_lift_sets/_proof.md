---
name: theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_proof
desc: Proof with exact scope, original-unit arithmetic, and control checks.
tags: []
sources: []
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:00:00Z
---

# theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_proof

***

## The necessary subset and complete numerator

Use [[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995's exact cover]].
Here k is 0 or 1 and the normalized successor is a fixed shift t=A-r.
At the original minimum the native exponent is one: an exponent at least
two would give a smaller successor for h>1. Thus rank zero and its
successor at rank t both have k=0. If k=1, then 2u<=3h+1; equality is
impossible because the native phase is odd and 3h+1 is even. Hence
u<(3h+1)/2=u_t. Its rank belongs to {1,...,t-1}.
This defines one common subset J, not independent realizers for branches.
Telescoping the k-differences gives the word and C_0 in the statement.
Every subtracted T_j/2 is an integer since j>0.
For b=1 the successor rank is at least t and cannot be in J;
for b=2 subtracting a label still leaves a>=1. Thus a is in {1,2,3}.

## Full-conductor form

All modular statements are modulo the unchanged D>1. A one-phase positive
ordinary cycle has (2^a-3)x=1 and is only x=1, outside the hypothesis.
For r>=2, D=1 would require 3^r=7 modulo 8 when A>=3, which is impossible;
A<=2 cannot give positive D. Thus the modular ring here is nontrivial. Since sr+vA=1,
Y^r=1/2 and Y^A=1/3. No prime dividing D can divide Y-1, since it would
then equate 1 with 1/2. Set

\[
P(Y)=\sum_{q=0}^{r-1}Y^q-\tfrac12\sum_{q\in J}Y^q.
\]

The residue Aj mod r corresponds to time j, and
Y^{Aj mod r}=3^{-j}2^{floor(jA/r)}. Consequently
C_0=3^{r-1}P(Y) modulo D. In the ring Y^r=1/2,
(Y-1)P=-(1/2)F_J. Both multipliers are units, proving the gcd identity.
If J is a union of v intervals [l,d), then
F_J=1+sum(Y^d-Y^l), with exactly 1+2v nonzero twisted coefficients.
Empty J is the unweighted mechanical case. The congruence F_J=0 alone
has not been excluded for arbitrary J.

The word (1,1,2,1,3,1,1,3) has D=1631, gcd(D,C_0)=7 and J={2,3,4}.
Its phases are (1663,2611,4033,3083,4741,1807,2827,4357)/233.
It satisfies M<3h+1 and disproves a gcd-one conclusion for weighted lifts.
It is a complete rational profile, not an ordinary source.

## Rational converse and unbounded pieces

Choose any J as stated in a good cell. The positive letters above have
sum A, so their affine profile is positive since D>0. The error formula in
L10995 applied at time zero gives, algebraically,
log_2(x_j/x_0)=k_j+(Aj mod r)/r+E_j with k_j=1_J(Aj mod r).
The separation bound |E_j|<1/r shows x_j>x_0 for j>0, and the same bound
between cuts gives exactly the intended scales and normalized order.
Rank t is unlifted and equals (3h+1)/2; every lifted rank is smaller.
Therefore M<3h+1.

There are infinitely many upper continued-fraction convergents A/r of
log_2(3), with gcd(r,A)=1 and 0<delta=A-r log_2(3)<1/r.
This follows from the determinant identity for consecutive convergents
and their alternating bracketing of an irrational. Their denominators
are unbounded. For r>=9 restrict J to {1,...,t-2}.
Each T_j>=3^{r-1}/2 and each coefficient is at least 1/2, so
C_0>=r3^{r-1}/4. Since 2^delta-1<delta for 0<delta<1,
h>r/(12delta)>r^2/12.
A lifted rank q is at least two ranks below t. The logarithmic separation
is greater than 1/r, hence u_t-u_q>h ln(2)/r>1/2.
It follows that 2u_q<2u_t-1=3h; the unlifted phases are below 2h.
All 2^{t-2} subsets give distinct primitive words, because their recovered
labels differ and gcd(r,A)=1 precludes repetition.

For a fixed B_0 the number of covers by at most B_0 maximal original-rank
translation pieces on native alphabet {1,2,3} is at most

\[
\sum_{B=1}^{B_0}\binom{r-1}{B-1} B!3^B.
\]

Indeed the input lengths, order of their image intervals, and piece letters
determine the permutation and the word anchored at minimum rank.
The bound is polynomial in r for fixed B_0, whereas 2^{t-2} is exponential.
Thus B is unbounded among these rational strict-band profiles. This
obstruction does not discard ordinary integer spacing or prove that
ordinary sources require unbounded B.
