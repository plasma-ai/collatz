---
name: research/spine_potential/pointwise_slack/history
desc: |
  Full gcd and source accounting for joint prefix determinants, with exact multiscale failures and the remaining original-toll payment gap.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# research/spine_potential/pointwise_slack/history

***

## Target and complete consumer

Use the [[research/spine_potential/pointwise_slack/_index|positive fixed-source
path model]] with a=log2(3), theta=a-1, delta=.01,
B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i, N=B_t and X=2^N m_t.
Put Lambda=N-log M-sum log C_i. The original floor and envelope give

```text
Lambda-.01log X >=(.049-.01a)N-1.01log M-.01c.
```

Positivity gives E_t<=N+c/a; concavity then makes
sum(1+log(D_i+K_i))=o(N) when K_i tends to infinity. A bound
Lambda<=.01log X+A_h sum(1+log(K_i+1))+B_(M,c), uniform in
length on the actual paths, would contradict the displayed inequality.
This source-specific bound is **open**. The stronger
[[theory/g1_tower/pointwise_slack/L8859_finite_small_source_supplier/_index|finite
small-source supplier]] is also open, with its
[[theory/g1_tower/pointwise_slack/L8862_small_source_supplier_consequences/_index|conditional
consumer]] proved. Neither bookkeeping nor a fixed-length theorem
supplies the missing inequality.

## Exact joint history and prices

For every nonempty prefix retain the signed q_j=3^E_j-2^B_j, the
positive toll T_j=2^B_j m_j-3^E_j M, their full gcd g_j, and
(q'_j,p'_j,n_j)=(q_j,T_j,m_j-M)/g_j. The actual source value is
U'_j=Mq'_j+p'_j=2^B_j n_j. In particular n_j may vanish at a return.

[[theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_index|L8868]]
proves the complete determinant identities and primewise gcd payment.
For a span i<j of clocks (beta,e), its primitive source relation is
formed from

```text
u=q'_i 2^beta n_j, v=-q'_j n_i, w=-u-v.
```

It keeps the original banks and all signs. If the terms are nonzero,
the odd part of gcd(u,v) equals
gcd(q'_i,q'_j) odd(gcd(n_i,n_j)). The denominator gcd divides
3^e-2^beta; the common bank part cannot be spent again as a
denominator credit. In the increasing valuation order the dyadic
price is at least
B_i-log|M+p'_j/q'_j|-log gcd(q'_i,q'_j).
The reverse strict order has the corresponding B_j bound. Ties and
zero terms remain separate branches.

For a primitive nonzero triple z of sum zero, let out strip only
powers of two and three. Among the 27 choices of two of these three
forms at each of infinity, 2 and 3, the exact minimum product is
Q_all/H_all, where Q_all=product out(z_l) and H_all=max|z_l|.
Thus the optimistic full-place gain is
.99log H_all-log Q_all. A positive gain is decided by the exact
integer comparison H_all^99>Q_all^100. No extra variable-form or
arithmetic constant is credited. This is not optimization over all
possible linear forms or dimensions.

## Complete first tests

The retained slow path has source one, 256 edges, (N,E)=(10769,10715)
and envelope c=20. All individual floors are checked exactly. The
selected pairs comprise consecutive pairs, first-prefix anchored pairs
and a doubling chain, not all pairs.

| Test on the slow path | Exact scope | Result |
| --- | ---: | --- |
| Two-prefix relations | 517 nonzero triples | No positive dyadic or full-place gain |
| Refined consecutive lower bound | 255 joins | All prices certified nonnegative |
| Clock-only replacement for denominator gcd | 255 joins | 253 certified nonnegative |
| Three-prefix relations | 522 triples, 1566 nonzero scalar evaluations | No positive gain |
| Original-toll differences | 255 relations | No positive gain |

The best pair full-place gain is about -113.608 bits. The largest
logarithmic denominator gcd is about 8.922 bits. These measurements
do not prove that every possible joint-history operation fails.

For i<j<k the coupled relation is

```text
2^(B_j-B_i)J''_(j,k)v_i-J''_(i,k)v_j+J''_(i,j)v_k=0,
v_j=(q'_j,p'_j).
```

The tested three-prefix rule uses consecutive triples, first-prefix
fans and stopping chains at scales 2,4,16,60, evaluating each in q',
p' and the same U'. Every primitive coefficient height is retained.
The best full-place gain is about -187.892 bits, from the source
evaluation at (1,2,4). The long-span pair chains have the following
sums before any further nonnegative coefficient or arithmetic charge:

| Clock scale | Sum of full-place gains, approximately |
| ---: | ---: |
| 2 | -77685.209 |
| 4 | -56989.360 |
| 16 | -44855.006 |
| 60 | -27886.434 |

Zero evaluations are unpaid branches, never successful zero-cost
certificates. Nonnegative combinations of these negative gains cannot
produce a positive saving. This defeats the specified sharing rule,
not every higher-arity or higher-degree use of the history.

## Original-toll recovery charges the internal numerators

The history retains every original toll through
T_(i+1)=3^D_i T_i+2^B_i C_i. For i>=1 the full gcd of this triple
is G_i=gcd(T_i,C_i), since both T_i and C_i are prime to six.
The complete dyadic price is exactly

```text
P_i=log T_i+log T_(i+1)-2log G_i
    +delta log(T_(i+1)/G_i)-B_i.
```

The outside charge summed over differences is
log T_1+log T_t+2 sum_(1<i<t)log T_i-2 sum_i log G_i.
Every internal numerator is charged twice. The reduced-prefix gcds
give no additional rebate after the actual C_i is recovered. On the
slow path the price totals about 2,801,015.631 bits, against
Lambda-.01log X about 2468.733 bits. Its three-place variant also
has no positive gain.

On equal clocks put s_1=C_0/3^K_0. Then T_i>=s_1 3^B_i,
G_i<=C_i<=2^(.951K_i), and the nonnegative height term may be dropped
to give P_i>=(2a-1)B_i+(a-1.902)K_i+2log s_1. This explains
failure on late sublinear spans. It does not assert that all target
spans are sublinear; the [[research/spine_potential/pointwise_slack/refinements|scalar
burst control]] prevents that inference.

## Branch and floor controls

Actual source-one floor paths (D,K,C)=(9,2,1),(5,2,1) and
(17,2,1),(3,2,1) have tied and reversed nonzero valuation branches,
respectively. For A_j=B_j+v2(m_j-M), L8868 bounds any nonreturn
span with A_i>=A_j by beta<=theta B_i+log M+c-1. The estimate
does not sum itself across repeated returns or replenished banks.

The bounded test of all two-edge source-one paths with 2<=D,K<=24
finds 12302 floor paths: 9348 increasing orders, 77 decreasing orders,
86 ties and 2791 zero/degenerate triples. No nondegenerate tested
price is positive. This finite test has no asymptotic conclusion.
Removing the floor allows the exact profitable control with banks
1,5,53 and primitive triple (4,-1,-3); both tolls fail the floor.

The C=1 equal-clock words [12,13], [40,40,40,40] and [40,41,42,43]
are reconstructed at their actual CRT sources with every bank retained.
All satisfy the floors and have negative Lambda-.01log X. For [12,13],
Lambda itself is positive, about .252293, while the slack is about
-.391425. The six pairs of [40]^4 all have zero determinant.
The sources differ across words; this is no infinite ordinary path.

Both polynomial families in the [[research/spine_potential/pointwise_slack/trees|tree
controls]] are reconstructed at degrees one through four and two
clocks each, with every entry and return paid. All eight inverse
families fail their entry floor. The forward cases (degree,bump)
(1,0),(1,1),(2,0) pass; the other five fail their closing floor.
The named prefix, triple and difference rules have no positive gain
on these controls. The separate paid source-one and source-113 paths
pass all floors and also yield no gain. Unfloored controls are not
counterexamples to floor statements.

## Exact unresolved link

**[GAP history]** Replace the accumulated joining/outside factors by
a bound paid by the original M and original product of C_i, with
length-independent constants and every pointwise floor and boundary
bank retained. Neither the strict-order lower bounds nor the tested
long-span sharing identities supply it. The
[[research/spine_potential/pointwise_slack/pivots|two-pivot repair]]
recovers the original tolls exactly but also fails its complete-price
tests. There is no explicit unrefuted payment construction here.
These are scoped failures, not an impossibility theorem for
source-sensitive arithmetic.

The implication is source bound => generalized exclusion L3797 =>
L527, with the last arrow conditional on the separate author reduction
L3794. L527 excludes only its H1 divergence alternative. The additional
open L528 is needed to conclude the whole no-divergence statement L529.
Thus no implication from this gap alone to a solution of a recognized
published open problem, including the entire no-divergence question or
Mahler's Z-number problem, is established here. With L3794 and L528
also assumed, the source bound would settle the no-divergence question
surveyed in [Lagarias, The 3x+1 Problem and its Generalizations](https://doi.org/10.1080/00029890.1985.11971528).
No converse or independently confirmed strictness is asserted.

Ordinary integrality enters the one source form, gcds, valuations and
actual banks. Native minus and five retain their signed/multiplier
zero branches; their algebra is not an exclusion. Generalized finite
paths need not be realizable by a single Collatz orbit. All statements
here are at author standing. The [[theory/g1_tower/pointwise_slack/evidence/_index|portable
evidence]] reconstructs each reported finite test from retained inputs.
