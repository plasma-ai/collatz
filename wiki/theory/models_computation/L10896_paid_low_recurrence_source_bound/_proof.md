---
name: theory/models_computation/L10896_paid_low_recurrence_source_bound/_proof
title: "A paid source bound for low recurrence complexity: proof"
desc: "Minimum binary recurrence height pays a growing-degree filter and gives a clock floor only when the complete inverse word has degree at most B/10."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-10-28T22:54:28Z
---

# A paid source bound for low recurrence complexity: proof

***

[[theory/models_computation/L10895_finite_binary_recurrence_height/_index|L10895 supplies the full minimum recurrence height]].

Suppose one fixed positive integer y0 supplies integral endpoints

    q y_(j+1)=p y_j+(p-q)b_j, 0<=j<B,

with p=243,q=128 and binary b_j. Let F be the minimum recurrence from L10895,
h=deg F, J=B-h, H=||F||_1, lambda=p/q, and N=F(S)y0. Then q^J divides N. An arbitrary real
binary completion is used only for estimates, not for arithmetic: it
gives y_i=beta lambda^i-tau_i with y0<=beta<=y0+1 and 0<=tau_i<=1.
Explicitly, beta=y0+sum_(j>=0) b_j(lambda-1)lambda^(-j-1).
The homogeneous propagation of N through all J fitted residuals yields

    |N-beta F(lambda)| <= H lambda^(-J),
    |N| <= (y0+1) H lambda^h.                             (MC1)

No endpoint is replaced by a free unit; their whole sizes are bounded
by the displayed recurrence and paid through y0+1.

**Removing an exact geometric root, with its price.** If F(lambda)=0,
Gauss's lemma gives F=(qX-p)G over Z. The triangle inequality gives
H(G)<=H/(p-q). The integers u_j=G(S)b_j, 0<=j<=J, obey
q u_(j+1)=p u_j and |u_j|<=H(G). If q^J>H/(p-q), divisibility forces
u0=0, then every u_j=0. G would be a lower-degree recurrence on the
same full prefix. Thus minimum degree excludes this root under the
stated paid inequality. No zero subsum is discarded for free.

**Uniform B>=10h threshold.** MH implies H<2^(5h/4). Indeed, for B=10h,
M=9h+1<=10^h, m=8h+1, and log(M)/m decreases as B increases. Use
10<16. Also lambda^9>2^(33/4), which follows from the exact integer
inequality 3^36>2^57. Thus q^J>H/(p-q) and

    lambda^J > H q^h.

The exact rational bound |F(lambda)|>=q^(-h), together with y0>=1,
makes N nonzero in MC1. Its divisibility now gives

    log2(y0+1) >= 7B-(7+log2 lambda)h-log2 H
                 >7B-37h/4 >=243B/40 >6B.                 (MC2)

If h=0, all b_j=0 and q^B divides y0, so log2(y0+1)>7B directly.
This proves, uniformly in growing term count, that a hypothetical fixed
positive source eventually has rational recurrence complexity h(B)>B/10.
It is a lower-complexity restriction, not the upper-complexity or forced-repetition supplier needed for a p-adic subspace argument.

**Exact clock consequence on the complete inverse history.** Let s be
the unique positive inverse root of t and let B,r be that entire history's
depth and switches. Apply MC2 to y0=115s-9, not to a later convenient cut.
Whenever h(B)<=B/10 (including the zero word),
log2 s>6B-log2(115). The endpoint identity gives
t>=(106/115)lambda^B s. Since bitlen(t^100)>100log2(t),

    R_*(t) >(400+100log2 lambda)B+105r
              -100log2(115^2/106) > -700.                 (MC3)

The last constant uses 115^2<128*106. The B=0 case has R_*>0.
Thus R_*>=-700 is a common bound on the low-recurrence-complexity subset
of all actual endpoints. It is NOT yet a common bound on all endpoints.
Any remaining counterexample to the global clock floor has h(B)>B/10.
The proof uses minimum recurrence complexity of the complete inverse
word, not merely the supplied suffix and not its switch count.

## General expanding chart

For general coprime integers p>q>=2, take an integer kappa>=3. Define

    C_kappa=1+log2(kappa)/(2(kappa-2)).

For B>=kappa*h, MH gives H<2^(C_kappa*h). If

    (p/q)^(kappa-1)>2q*kappa^(1/(2(kappa-2))),              (MC4)

the same root removal and nonvanishing proof gives the source floor

    log2(y0+1) >= (log2 q)B-(log2 p+C_kappa)h.

For kappa>=3, C_kappa<kappa-1, so q^J>H/(p-q) as required. The inequality (kappa-1)h+1<=kappa^h and monotonicity of log(M)/m give the displayed height bound.

## Normal orders

MH also repairs part of the failed index-density shortcut, with an
explicit original-source price. Write D_h=det(b_(i+j))_(0<=i,j<h).
Take consecutive positive normal orders h<k. The rational recurrence
defined by D_h fits the first B=h+k-1 bits and has order h.

To see the index relation directly, suppose its first discrepancy is
at N=2h+j. For every new column, subtract the corresponding recurrence
combination of earlier columns. In the Hankel determinant of order
h+j+1, the top-right block is zero and the bottom-right block has zero
entries before its antidiagonal, with the same nonzero discrepancy
delta on that antidiagonal. Hence

    D_(h+j+1)=(-1)^(j(j+1)/2) D_h delta^(j+1),

while the intervening orders h+1,...,h+j have zero determinant. This
proves k=h+j+1 and B=h+k-1. The infinite no-discrepancy case is the
already excluded eventual-periodic positive source.

If k>=9h+1, then B>=10h, so MC2 forces log2(y0+1)>60h. Consequently
every normal order h>=log2(y0+1)/60 has successor k<=9h. This is a
source-conditioned finite-ratio density statement. The stronger finite
word-only index-density shortcut remains false, and the high-rank
weighted spanning estimate is still missing.

The inverse history used for the clock is unique because at most one
d in {8,9} makes (128t+d)/243 integral; that positive predecessor is
smaller than t. No source lift is chosen after the root. An infinite
positive y-source cannot have a periodic tail: matching UV^infinity
through N bits gives q^N<=p^a(p^b-q^b)(y_0+1), a=|U|, b=|V|.
The periodic rational source lies in [-1,0] and differs from y_0>0.
The first-discrepancy determinant argument proves that a final nonzero
normal order would force a rational, hence eventually periodic, binary
word. Therefore the hypothetical infinite source has infinitely many
normal orders. This is a coarse source-paid density bound, not a bound
on the weighted spanning minimum at those orders.
