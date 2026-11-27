---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/epoch_banks
desc: |
  Exact epoch defect, a fixed-window bank budget without a burst bound, and the remaining thin-spike gap.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/epoch_banks

***

This develops the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/epoch_price|complete epoch price]] while keeping the ordinary original source fixed.
The bank theorem is [[theory/g1_tower/L11706_complete_window_bank_budget/_index|L11706]]. Every logarithm below has base two;
alpha=log2(3), delta=1-3alpha/5 and beta=(5-3alpha)/2 are positive.

## Complete rows and the exact defect

Let d_i be the depth at a selected dominant anchor, G_i the length from
its exit to the next selected anchor, and o_i the number of internal odd
letters. The full odd exponent D_i differs from d_i:

    D_i=d_i+o_i, k_i=G_i+d_(i+1),
    3^D_i u_i+A_i=2^k_i u_(i+1),
    3^o_i<=A_i<3^o_i 2^(G_i-o_i), 0<=o_i<G_i.       (1)

The first even letter contributes one to the numerator and all subsequent
odd letters multiply it by three, proving the lower bound. For the upper
bound the y=x+1 even maps send y to (y+1)/2 and odd maps to 3y/2;
the first even map starts at 1/2, and subsequent maps give
A_i/2^G_i<(3/2)^o_i. Thus (1) includes every internal burst.

Put P_N=sum D_i, K_N=sum k_i, Gamma_N=alpha P_N-K_N and
lambda_i=k_i-log2 A_i. Write out(x)=x/(2^v2(x)3^v3(x)) for positive
integers. The original primitive N+2-column quality is

    Q_N=sum lambda_i-log2 out(u_0)+R_N,
    R_N=alpha(sum v3(A_i)+v3(u_N)-v3(g_N))
         +(N+1)log2 out(g_N)>=0,                    (2)

where g_N is the whole original content. For a block [a,b), retain

    X=3^(P_b-P_a)u_a,
    Y=sum_(a<=i<b)3^(P_b-P_(i+1))2^(K_i-K_a)A_i,
    Z=2^(K_b-K_a)u_b=X+Y, g=gcd(X,Y,Z),
    T=alpha(v3(Y)+v3(u_b)-v3(g))+2log2 out(g).

Its primitive triple quality is
Phi=Delta K-log2 Y-log2 out(u_a)+T. Hence a partition gives exactly

    Dcal=Q_N-sum_j Phi_j
        =sum lambda_i+R_N+sum_j(log2 Y_j-Delta K_j)
         +sum_(j>=1)log2 out(u_(a_j))-sum_j T_j.     (3)

The last and first positive carry summands, respectively, give

    log2 Y-Delta K>=-lambda_(b-1),
    log2 Y-Delta K>=Delta Gamma-alpha d_a.           (4)

The second bound uses A_a>=3^(D_a-d_a). Replacing initial depth by
full odd exponent would lose precisely this internal-burst contribution.
Since sum lambda_i>delta K on a positive-clearance tail, a successful
full price Dcal+epsilon S_height+m C(3,epsilon)<=(delta-c)K+o(K)
necessarily has

    sum_j T_j+sum_(j>=1)(alpha d_(a_j)-log2 out(u_(a_j)))
        >=Gamma_N+cK_N-o(K_N).                      (5)

The fixed initial depth is absorbed into o(K); the height sum and
block-count constant are nonnegative and still due. This is necessary,
not sufficient and not a selector.

Ordinary positivity gives u_(i+1)>=1. With
r_i=A_i/(2^k_i u_(i+1))<2^(-delta k_i), the additive bank increment is
-log2(1-r_i). Its cumulative sum Z_N=O(N)=o(K_N), since k_i tends to
infinity. Therefore Gamma_N=log2 u_N-log2 u_0-Z_N>=-o(K_N). A linear
negative phase cannot silently pay (5). The stronger occupation bound at
bank records does not estimate the outside factors in (3).

## A fixed-window bank restriction

Fix r and epsilon before varying the starting anchor a. Put
F=sum_(i=a)^(a+r-1)d_(i+1). Positive clearance gives G_i<3d_(i+1)/2.
From (1),

    sum lambda_i>F-(alpha-1)sum G_i>beta F,
    Delta K<(5/2)F.                                 (6)

The full original relation has quality at least sum lambda_i-log2 u_a.
Its primitive height H satisfies

    log2 H<=alpha(Delta K+d_a)+log2 u_a.              (7)

Indeed actual elapsed time is Delta K+d_a-d_(a+r), and every shortcut
letter increases x+1 by at most 3/2. Primitive division lowers the height.
The fixed-dimensional S-part inequality, in the specialization proved and
sourced with [[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|L1452]], yields

    [beta-(5/2)alpha epsilon]F
       <=(1+epsilon)log2 u_a+alpha epsilon d_a+C_(r,epsilon). (8)

The constant is ineffective and depends on the fixed number of terms.
No estimate as r grows is asserted. All outside factors are retained in
its application. The theorem consumed is Evertse (1984), Theorem 2,
printed page 228, display (14), with S={infinity,2,3} and T={2}.

If a fixed kappa>0 has d_(a+l)>=kappa d_a for each fixed l eventually,
then log2 u_a/d_a tends to infinity along those anchors. Choose r first,
then epsilon small, then a large; d_a tends to infinity and absorbs the
fixed constant. This applies cofinally at future-minimum depths
(d_a=min_(i>=a)d_i). No bound on internal burst counts is required.

For log2 u_a<=alpha d_a, some of the next 28 depths must eventually be
less than d_a/2. Otherwise (8), with r=28 and epsilon=1/1000, gives

    [35-(22+37/1000)alpha]d_a<=C_(28,1/1000).

The coefficient is positive: 3^200<2^317 certifies alpha<317/200.
The onset is ineffective. Arbitrary H1 does not supply local depth
comparability or a negligible clock-weighted mass of these thin spikes.

This controls the full bank, not its outside part. In (5) the start credit
is exactly

    alpha d_a-log2 out(u_a)
       =(alpha d_a-log2 u_a)+alpha v3(u_a).

At comparable depths only the first, geometric term becomes nonpositive.
Start-bank ternary orders remain an arithmetic resource to be paid along
with T. Their negligibility is used only under the additional raw-row
hypothesis below, never inferred from the bank bound alone.

## Exact refund resources

Let t=Delta P+v3(u_a), w=v3(u_b), and let chi=v3(Y)-w when t=w,
and chi=0 otherwise. Unequal ternary orders cannot cancel; equal orders
can only increase valuation. Since g=gcd(3^DeltaP u_a,2^DeltaK u_b),

    T=alpha(w+chi)+2log2 gcd(out(u_a),out(u_b)), chi>=0. (9)

Endpoint contact and equal-order resonance are separate resources.
Seed21819 has rows (2,1,3),(2,63,11), banks5455,6137,27 and Y=513.
Here v3(A_last)=2 but v3(Y)=3; w=3,t=4,chi=0. Seed4053 has consecutive
dominant anchors (d,u)=(1,2027),(5,3) with

    3*2027+63=2^11*3.

Its gap is 6 and clearance 3. Here t=w=1, g=3 and chi=1, disproving
vanishing resonance even on a native positive-clearance row.

For raw rows A_i=2^g_i-1, suppose v3(A_i)<d_i eventually. Every block
ending at row i then satisfies

    v3(Y)=v3(u_(i+1))=v3(g)=v3(A_i).                 (10)

Earlier summands contain 3^d_i, so the last term has unique lowest
valuation. Also v3(2^g-1) is zero for odd g and 1+v3(g) for even g.
All selected endpoint refunds and block-start bank valuations therefore
total O(sum log2(k_i+1))=o(K_N), uniformly over partitions. The assumption
follows from log(g_i+1)=o(d_i); it is not proved for arbitrary complete
carries. With comparable depths, (5) now requires

    2 sum_j log2 gcd(out(u_(a_j)),out(u_(b_j)))
        >=Gamma_N+cK_N-o(K_N).                     (11)

For unit gaps and carry one, every bank after the first is a ternary
unit. Ternary refunds cannot pay (11). Outside-gcd supply remains open.

Exact integer dynamic programming maximizes the refund product over
**all** partitions of each fixed fixture. Display values are approximate:

| Complete fixture | K | Gamma, approximately | Maximum refund bits, approximately |
| --- | ---: | ---: | ---: |
| seed21819, two rows | 14 | -7.6602 | 4.7549 |
| alternating gaps, 42 rows | 1659 | 770.7475 | 123.5522 |
| nonlinear depths, 82 rows | 5259 | 2802.1193 | 117.2391 |

The latter two retain one source of 1660 and 5260 bits respectively.
They are finite tests of the accounting and are not cofinal counterexamples.

## Why the remaining thin-spike input is arithmetic

There is a positive rational-bank model starting at u_0=1 with literal raw
carries but positive clock-weighted thin excess. Its first next bank is
365/64, so it is not an ordinary integer orbit.

At stage h>=6 put s=h^3. Begin at depth h and take gap-one depth-h rows
until Gamma first reaches (7/2)s. Then go from h to s with gap
floor((3s-h)/2), and from s to h+1 with gap one. Each edge satisfies
3d_next>2g and 3d_next<5d+2g; the minimum clearance tends to infinity.
There is one raw run per row. All banks stay at least one. The additive
logarithm Z is bounded by a convergent sum of order sum h^2 2^-h.

Writing A=(5/2-alpha)/(alpha-1), exact threshold comparisons give

    L_h=A h^2+O(h),
    log2 u_at_spike=s+O(h),
    Gamma_after_spike=(1+alpha)s+O(h).

The thin excess is (alpha-1)h^3+O(h); the stage clock is
(A+5/2)h^3+O(h^2). Consequently the sum of spike thin excess divided
by K tends to (alpha-1)/(A+5/2)=0.1439281695..., while Gamma/K tends
to zero and Gamma tends to infinity. These asymptotics hold between
stage endpoints as well, since one stage has order h^3 clock and the
accumulated clock has order h^4.

Every fixed-r coarse budget (8) holds asymptotically in this model.
A window seeing the next spike begins with log2 u=(7/2)h^3+O_r(h)
and beta F/log2 u tends to 2beta/7<1. Other windows have future depths
O_r(h) against bank logarithm of order h^3. Starting at the spike itself
only sees subsequent small depths. Thus those inequalities, after
ordinary integrality is discarded, cannot force negligible weighted spikes.

The exact finite replay through h=18 has 6059 rows and K=159952.
Its single ordinary integer realizer has 159948 bits and makes **every**
tested spike fat. The infinite rational model and the changing finite
integer realizers are not an H1 counterexample. The missing input is an
ordinary-integral obstruction to thin spike mass, or a different complete
epoch construction paying (5).

## Controls and standing

Equations (3)--(8) use positive ternary carries. They do not transfer to
negative tolls; beta is negative after replacing alpha by log2(5).
The multiplier-five chart still requires 2^d u=1 modulo3. The source-zero
control Delta(u)=9(u-7)/4096 is retained. All finite checks replay the
negative-toll cycle, complete native carries and both endpoints.

The identities and conditional bank theorem have author proofs; the
rational model isolates the integrality boundary. None closes the selector
or supplies another pillar. The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/_index|evidence]] verifies exact finite formulas,
not ineffective constants or the infinite argument.
