---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns
title: "Coupled integer returns with changing centers"
desc: "Literal paired excursions, scalar-fuel counterexamples, closed returns on original integer records and the remaining changing-center estimate."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-27T00:53:05Z
---

# Coupled integer returns with changing centers

***

The target is the positive-source estimate in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/_index|full transport sketch]].
The alternative supplier would give an actual smaller merger for every
unchanged original record. Neither is established here. The purpose of
the pair representation is to carry both actual integers through exits
and re-entry of a fractional-carry region. All results are author-recorded.

## Literal recurrence and the failed scalar return laws

Let X,Y be actual positive integers, h an integer and B=X-3^hY.
Negative h is allowed, so B can have a ternary denominator. With
e=X mod2 and f=Y mod2, one paired shortcut step gives

\[
h'=h+e-f,\qquad
B'=\frac{3^eB+e-3^{h'}f}{2}.
\tag{1}
\]

A negative integral B remains negative while both old and new h are
nonnegative. At h=0 an EO step instead gives h'=-1 and
B'=(B-1/3)/2. That denominator cannot be discarded. Opposite-parity
blocks admit exact maximal compression:

\[
\begin{array}{ll}
(O,E)^q:&q=\min(\nu_2(X+1),\nu_2(Y)),\quad
h'=h+q,\quad B'=[3^q(B+1)-2^q]/2^q;\\
(E,O)^q:&q=\min(\nu_2(X),\nu_2(Y+1)),\quad
h'=h-q,\quad B'=(B-3^h)/2^q+3^{h-q}.
\end{array}
\tag{2}
\]

These follow by iterating the legal odd and even branches. Their first
test covers 24500 actual pairs, including negative h.

For the explicit smaller-prefix family put
H=2^j v-1, beta_d=(2^(d+1)-1)/3 and p=(H-beta_d)/2, where d
is positive odd and d<j. The literal prefix O E^(d-1) O^(j-1-d)
of p reaches Y=3^(j-d)v-1 at clock j-1, while H reaches
X=3^j v-1 at clock j. Canonical payment is checked separately.
At j=26,v=11,d=3 this gives

\[
H=738197503,\quad p=369098749,\quad
(T^{39}H,T^{38}p)=(2488186288742,2488186288763).
\]

Here h=0 and B=-21. The next EOO/OOE words first return to h=0
at clocks 42,41 with pair (2799209574836,2799209574859), B=-23.
There is no H-side original-rank decrease through the return. Thus
strict |B| contraction fails on an admissible original smaller companion.

The exact growing macro under X=6 mod8,Y=3 mod8 is

\[
X'=(9X+10)/8,\quad Y'=(9Y+5)/8,\quad B'=(9B+5)/8.
\tag{3}
\]

For any q>=1 and positive u<v with 8^q u>10, the start
(8^q u-10,8^q v-5) supports q copies, ending at
(9^q u-10,9^q v-5). Every intermediate guard follows from the
remaining powers of eight in X+10,Y+5. This is a genuine family of
growing negative-region returns, not a freely chosen rational word.

The shifted candidate F(B)=v2(|B+5|)+v3(|B+5|) drops by one
on (3), when defined, but fails across different phases. At
j=13,v=13,d=1, H=106495,p=53247,

\[
(T^{26}H,T^{25}p)=(5533228,5533231),\quad B=-3,
\]

first returns to h=0 at clocks 47,46 with pair
(1402184,1402181), B=3. It is still before original-rank payment,
and F rises from 1 to 3. A complete finite panel j=3,...,80,
v in {1,5,7,11,13}, all eligible d, and only strict prepayment
returns finds 831 returns, 170 noncontracting |B| and 150 increases
of defined F. The exact two witnesses refute the scalar laws independently
of the panel counts. The growing macro is checked for q=1,...,40,
2<=u<=6 and u<v<=8, giving 800 cases.

For the narrower unit-defect case,
[[theory/models_computation/sparse_transport/L5168_adjacent_pair_cone/_index|L5168 supplies an integer cone]]:
from X even,Y=X+1,h=0, a negative excursion obeys
Y+1<=3^(-h)(X+1). Its first return has X>=Y if it occurs.
This sign theorem neither forces a return nor makes it a merger.
The 10000 even adjacent starts X=2,...,20000 have 8376 returns
and 1624 exact periodic nonreturns in (X,Y,h), with no timed-out case.
The native 3x-1 and 5x+1 controls fail the cone's return conclusion.

## Closed return phases and original records

[[theory/models_computation/sparse_transport/L5169_closed_pair_return/_index|L5169 closes an entire paired phase with exact guards]].
For k>=7, r=k-6, start X=3Y+2 and use

\[
W_X=EOEEE\,E O^r E\,EEOEOEO\,EOO,\qquad
W_Y=EEEOO\,O^{r+1}E\,OEEOEEE\,OEE.
\tag{4}
\]

Their common length is k+11 and each has k odd letters. They are
legal exactly when k=v2(Y+8) and 3^(k-6)(Y+8)/2^k=1025
mod2048, equivalently when

\[
F_k(Y)=\frac{3^k(Y+8)+295\cdot2^k}{2^{k+11}}
\tag{5}
\]

is integral. The output is (3F_k(Y)+2,F_k(Y)), so h=1,B=2 returns
to itself. Its second component is 5 mod9. For k>=19 it grows.

[[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 preserves a single original pair through every prescribed finite sequence]]
of k>=19. Compose (5) as (AY+C)/D and impose AY+C=0 modD,
then impose Y=3^14-1 mod3^15 by CRT. With an extra terminal k=19
guard, v=(Y+1)/3^14 defines H=2^15v-1 and p=2^14v-1 of
original ranks R and R/2. They reach the paired phase at clocks 15,14.
Throughout the subsequent prescribed finite sequence the H-side rank is
at least (Y+8)/16>R. The proof checks all intermediate ranks, not only
the endpoints. No source is replaced during the path.

One k=19 example, with the extra terminal guard, has

\[
v=3413755989315389569,\quad
R=111861956257886685396992,\quad
Y=16327889070459839531450360.
\]

Its companion rank is 55930978128943342698496, its output second
component is 17673965826673358174420984, and its minimum
post-initial H-side rank is 1020493066903739970715648. The checker
also constructs 32 k=19 returns on a single 1006-bit original source,
with final literal clocks 975,974, as well as changing-k sequences.
The finite sequence determines its source. This does not give one
positive integer executing an infinite expanding sequence.

[[theory/models_computation/sparse_transport/L5171_fixed_period_binary_reserve/_index|L5171 bounds repetition of each fixed compound period]].
For F(Y)=(AY+C)/D, put S(Y)=(A-D)Y+C. Then S is positive and
S(F(Y))=(A/D)S(Y), so v2(S) drops by log2(D) each time.
Every eventually periodic expanding return code is therefore finite on
a positive integer. A single active-center quantity is insufficient:
an actual 19->20 switch raises its valuation from 49 to 50, and a
19->32 switch raises it from 49 to 62. A fixed compound period retains
extra precision omitted by the single-center statistic.

The ternary guard survives at a shifted center. Writing Z=Y+8, (5)
is exactly

\[
Z'=\frac{3^k(Z/2^k)+16679}{2^{11}},\qquad
k=\nu_2(Z),\qquad
\nu_3(2^{11}Z'-16679)=k
\tag{6}
\]

when Z is a 3-unit, as on the original families. The reset
v3(Fk(Y)+1)=1 does not mean that all ternary compatibility was lost.

## Actual meetings in the captured-prefix windows

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_prefixes|captured-cycle prefix grammar]]
has phases 1,5,7,10,17,25,37,55,82,41,61,91,136,68,34.
At every quotient root before the original canonical descent, the wider
test compares actual integers X,Y, without requiring h=B=0. For
every q0<j with positive Y0=3^q0v-c, all compatible original inverse
prefixes in that grammar are reconstructed with their fractional head,
original rank and quotient clocks. The exact finite result is:

| Original (j,v) | Roots | Paired tests | Actual matches | Nonzero-h matches | Compatible original prefixes | Smaller original partners |
|---|---:|---:|---:|---:|---:|---:|
| (16,28223) | 21 | 1005 | 68 | 0 | 37 | 0 |
| (24,1104508127) | 22 | 1380 | 97 | 0 | 48 | 0 |

Neither window contains a guarded site of (4). The wider numerical
meeting criterion produces no new certificate here. This is complete
only for the stated grammar and strict prepayment windows. Unrestricted
fractional excursions, transient endpoints and later clocks remain open.
The constructed CRT examples do not replace either of these originals.

## A primitive fractional head and its cost interface

There are useful local rules outside exact integer-shadow cuts. Let
D=3^33=5559060566555523, N=31225341618187427, B=3l+1 with
l>=1, and C positive odd satisfying 2^(B+52)C=N modD. Set

\[
n=2^B C-5,\qquad p=(2^{B+52}C-N)/D.
\tag{7}
\]

The word for n is OOEO and that for p is

    OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE

of length 56 with 36 odd letters. Reversing the latter from -7 gives
-N/D; its inverse coefficient is 2^56/3^36. Since
T^4(n)=27*2^(B-4)C-7, this proves T^4(n)=T^56(p).
Final inverse integrality forces each earlier inverse odd branch to be
integral: a negative ternary valuation cannot be removed by any later
inverse E or O. Integral inverse steps from a positive integer remain
positive and have their required parity. Both n and p are positive.

The exact margins

\[
8D-9\cdot2^{52}=3940087886109720>0,\qquad
9N-45\cdot2^{52}-D=72807030765459000>0
\]

give 9(p+1)<8(n+1). The congruence gives 3|n, so n+1 is its
canonical rank. For l>=2 the quotient clocks are 1 and 12: count
the completed even blocks in the two literal words, whose final endpoint
is odd. Thus the signed correction cost is at most 13. The literal
witness n=1203195,p=974751 reaches 2030393 at clocks 4,56.
The finite check replays 102 guarded examples. This is one rule under
its own congruence, not coverage of the complementary parameters.

## The remaining implication

The local representation is exact. Scalar defect contraction and active
single-center monotonicity are false. Fixed-period fuel and the unit
cone are true but do not force payment on arbitrary changing paths.
The missing input is a source-dependent estimate for compositions with
changing centers, or an actual paid exit or merger among the complementary
literal phases, strong enough to sum over all original positive atoms.
Equation (6) keeps both prime conditions for such an attempt.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|arithmetic seed analysis]]
proves exclusions for lacunary, Thue-Morse, affine and sufficiently sparse
affine-defect codes. Its later-window estimate retains the same original
source and the exact previous exponent K_t. It still does not close the
fast-switching case `k_(i+1)=20+i+(-1)^i` or the all-source occupation
gap. The linked page retains the failed approximation inequalities and
the proposed positive-form height supplier at their exact scopes.

Arbitrarily long compatible finite paths require an estimate to retain
original source size; they do not refute every such estimate. The unchanged
source (16,28223), of rank 1849622528, still lacks a certificate in
the indicated restricted windows. This is a terminating finite hard
instance for the representation, not a counterexample to the conjecture.
No assertion of acyclicity, all-source selection or sublinear occupation
energy follows from any of these finite exclusions.

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/_index|exact excursion suite]]
retains every required witness, guard, finite domain and control. Native
3x-1 burst cycles through 5 and 17,41, and 5x+1 cycles through 13
and 17,27 remain positive-source quadratic-energy controls. The local
words fail there literally; the unproved global estimate must continue
to distinguish their integer arithmetic.
