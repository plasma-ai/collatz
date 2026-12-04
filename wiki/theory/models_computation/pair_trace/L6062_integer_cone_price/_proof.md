---
name: theory/models_computation/pair_trace/L6062_integer_cone_price/_proof
desc: "Proof and exact scope of L6062."
tags: []
sources: []
created: 2026-10-28T03:50:00Z
updated: 2026-10-28T03:50:00Z
---

# theory/models_computation/pair_trace/L6062_integer_cone_price/_proof

***

## Notation

Use the original positive source and carry series of
[[theory/models_computation/pair_trace/L6058_original_source_positive_forms/_index|L6058, which supplies the error and sign identities]].
Write z=2/3, P=[QF]_(<=d), C_(ell,i)=c_(d+ell-i),
E(q)=3^d(P(z)+3nQ(z)), U0=3^d P(z),V0=3^d Q(z).
Remove the full positive gcd of U0,V0 to obtain the primitive pair U,V.
The weighted tail is sum_(i>0)|q_i|z^i. Coefficient dominance means
q_0 exceeds this tail. All minima below use every column 0,...,d.

## Exact rational row-extension cost

Fix d and m, and write the exact cancellation matrix as C=[a A], separating
the constant coefficient. Normalize rationally to q_0=1. Suppose u is an
old tail with Au=-a. Write the new row as [alpha ell], put

    r=alpha+ell*u,  ||h||_w=sum_(i=1)^d |h_i|(2/3)^i,
    delta=max { |ell*h| : Ah=0, ||h||_w<=1 }.

Then the least possible additional weighted norm of a correction is

    min { ||h||_w : Ah=0, ell*h=-r }=|r|/delta,        (P1)

when delta>0. If delta=0, the new row either costs zero (r=0) or has no
correction retaining q_0=1 (r!=0). Scaling a maximizer of delta proves
(P1); compactness of the finite-dimensional norm ball gives the maximizer.
The dual form is

    delta=min_lambda max_i
             |ell_i-(lambda*A)_i|/(2/3)^i.            (P2)

For one inequality, annihilate Ah and apply the weighted l1/l-infinity
bound. For equality, a supporting functional of the restricted norm
ball extends ell from ker A with the same norm; extensions differ by a
row of A. Equivalently this is finite polyhedral linear-programming
duality. The retained tests provide both rational sides of the equality.

The metric is exact for rational corrections. It does not assert an
integral q_0=1 correction. Nor does it bound the content or the odd
cofactor of the resulting numerical error. Finally, minimizing ||h||_w
need not minimize ||u+h||_w; reoptimization can cancel old coefficients.
These distinctions matter in the next two sections.

For actual 27, d=20, extend the L6058 m=10 witness normalized to q_0=1.
The residual and capacity are exactly

    r=-29696/9,
    delta=65012257418112/6648666643,
    minimum correction norm=1542490661176/4571174349711.

The least-norm correction produces a strictly dominant form: its weighted
tail is 238224721640/240588123669<1. After clearing coefficients it has
q_0=3933, full content one, and

    (U,V)=(80188919712107,11661184165125),
    U+81V=233*2^42.

Reoptimizing the entire rational cone, rather than only the correction,
has the exactly certified minimum tail

    25160583808/26732013741<1.

Its cleared integer form has q_0=69, content one, and

    (U,V)=(1374287567323,200220968853),
    U+81V=2^44.

Thus a least-norm row repair is available and positive, but its odd error
cofactor loses the precision/height objective. This is a failure of that
particular greedy objective, not of row extension or of the full lattice.
The integer construction below avoids this odd cofactor entirely.

## Exact integer-cone price

Let K_C=ker_Z C, and let e(C)>0 generate the image E(K_C), where

    E(q)=sum_i q_i 2^(i+a_(d+1-i))y_(d+1-i).

Let B(C) be the maximum of E(q) over the closed rational cone

    Cq=0, q_0=1, sum_(i>0)|q_i|(2/3)^i<=1.            (P3)

Every strictly dominant integer form has E(q)>0, by the positive P,Q
argument in L6058, and hence

    e(C)<=E(q)<=q_0 B(C).

Therefore

    q_0 >= ceil(e(C)/B(C)).                            (P4)

This combines the *entire* saturated integer kernel with the *entire*
dominance cone. It is not a statement about a chosen stencil or basis.
A crude but useful bound is

    B(C)<=E_0+max_(i>0) E_i/(2/3)^i,

because all E_i are positive. Here the crude bound is 607469436928.
The full polyhedral bound is substantially sharper.

At actual n=27,d=20 the exact results are:

| Cancellation rows m | Image of q_0 on K_C | e(C) | B(C) | Minimum integer q_0 under strict dominance |
| ---: | --- | ---: | --- | ---: |
| 10 | Z | 2^39 | 4611280401166197850112/15042439627 | 2 |
| 11 | Z | 2^41 | 41039727301862791053312/133919906677 | 8 |

For the lower bounds, saturation and the image generators are checked
exactly. Each B(C) has matching rational primal and dual certificates.
In the dual, with tail variables split into positive and negative parts,
lambda multiplies the cancellation equalities and mu<=0 multiplies the
norm budget. The inequalities

    [A,-A]^T lambda + mu*(w,w) <= (-E_tail,E_tail)

give E<=E_0-lambda*(-a)-mu on (P3). The retained primal attains that
bound. This proves the cone bound for every rational vector, including
every integer vector after division by q_0. It does not rely on a solver's
infeasibility or optimality report.

The upper bounds on the minimum q_0 are furnished by these explicit
integer coefficient lists, indexed 0,...,20:

    m=10:
    [2,0,0,0,1,0,0,0,1,9,-1,-8,0,-52,16,-144,-8,16,
     400,-592,-112]

    m=11:
    [8,0,0,0,1,-2,0,0,17,40,-2,-28,-8,-184,152,-448,
     -208,32,1392,-2496,-416].

Their weighted tails are respectively
6384774928/3486784401<2 and 26555377616/3486784401<8. Their polynomial
coefficients are primitive. Their *numerical* contents are 2 and 8, and
their primitive evaluation pairs are respectively

    (21596477719,3126931225),
    (21512688565,3127965659).

Both have primitive error U+81V=2^38. Thus the raw error period gains
two bits on adding the row, while these attaining constructions consume
those two bits in numerical content. Their primitive qualities are
274877906944/21596477719 and 274877906944/21512688565. This finite
example proves neither deterioration nor improvement at all later widths.

The important mathematical distinction is exact: the algebraic constant
coefficient ideal is Z in both cases, and rational dominance is feasible,
yet integer dominance with q_0=1 is impossible. In the second case it is
impossible for every 1<=q_0<=7. This is a finite impossibility of unit-constant dominance; it gives no growing-width conclusion.
No arbitrary upper bound on the other coefficients was used in the lower
bound. The bounded integer search was used only to propose the displayed
attaining witnesses, all of whose assertions are checked exactly.

## Degree, sign and leading-factor repairs

Take K=2^h>=16, n=2^K-1, B=4K, and Y=(3^K-1)/(4K). Then

    c_0=...=c_(K-1)=1,
    c_K=B, c_(K+1)=c_(K+2)=4B.                         (P5)

Here Y is the first odd endpoint after the initial K odd steps. The
recurrence Y_(2K)=Y_K+2K*Y_K^2 and Y_16=672605 give Y=29 modulo 32.
Consequently v2(3Y+1)=3 and the next odd endpoint is 3 modulo 4,
giving exactly the last two entries of (P5). The endpoints in this test
are before descent: already Y_16 exceeds (8/3)n, the ratio grows with
K, and the next smallest odd endpoint is (3Y+1)/8>n. Intermediate
halvings end at these odd endpoints and introduce no smaller value.

At d=K-2, the first cancellation row is all ones; the second differs
only by B-1 in its constant column. It forces (B-1)q_0=0. The row
extension has delta=0 and nonzero residual at q_0=1. This is exact
infeasibility at the stated normalization, not a claim that every useful
form vanishes.

**Leading-factor repair.** Q=X(1-X) satisfies those two rows. Factoring
X and using the actual polynomial degrees gives P=1,Q=1-X, d=1,
order H=K. Its primitive pair is (3,1) and its error is 3*2^K, so
its quality is 2^K/3. The source pays for this apparent long-order gain:
2^K=n+1. More generally an initial all-odd word of length K requires
2^K|(n+1), and hence 2^K<=n+1<=L+1 under a physical source bound L.
Letting K grow in this family changes the positive integer. It is not
a growing-quality construction on one fixed source. This is precisely
where the word-level repair must retain the original positive integer.

At d=K-1, the first two cancellation equations are

    B q_0+sum_(i>=1)q_i=0,
    4B q_0+B q_1+sum_(i>=2)q_i=0.

Thus (B-1)q_1=-3Bq_0. The full-support integer q_0 ideal is exactly

    [(B-1)/gcd(B-1,3)] Z,                              (P6)

an unbounded odd ideal. Sufficiency follows by taking q_1 as specified
and putting the remaining required sum in q_(K-1). This is intrinsic to
these full cancellation equations, not the earlier support-r=1 example.

Normalize rationally to q_0=1. Then q_1=-3B/(B-1), while the other
coefficients sum to -B(B-4)/(B-1). Their smallest weight is z^(K-1),
where z=2/3, so the exact minimum tail is

    rho=2B/(B-1)+[B(B-4)/(B-1)]z^(K-1)>2.             (P7)

Concentrating the remaining sum at the last column attains it. Therefore
coefficient dominance fails for every rational or integer q with nonzero
constant coefficient at this window.

**Evaluation-sign repair.** The minimizing rational Q has both numerical
evaluations negative; change their common sign. A common integer scaling
by B-1 gives the positive raw pair

    U_s=(B+1)3^K+2^(K-1)(B^2-8B-2),
    V_s=(B+1)3^(K-1)+B(B-4)2^(K-1).

Their common content is odd and divides (B-1)^2, since
U_s-3V_s=-2^K(B-1)^2 and V_s is odd. This repairs the sufficient
coefficient cone by using the actual evaluation signs. It does not yet
pay the asymptotic price.

**Degree repair.** At d=K the two leading entries in (P5) agree. The
integer unit-constant form Q=1-4B X^K cancels both rows and has weighted
tail 4Bz^K<1. Its positive raw pair is

    U_d=3^(K+1)-(12K+3)2^K,
    V_d=3^K-16K2^K.

The content is odd and divides 12K-1. Thus increasing degree repairs
both unit constant and dominance in this family; a fixed-degree failure
does not exclude the adaptive method.

For h>=6, Y+3 has exact valuation 6: Y_64=61 modulo 128, and subsequent
increments 2K Y^2 are multiples of 128. Direct substitution gives exact
error valuation K+h+8 for both repairs. With *all* numerical content
retained, their primitive qualities satisfy respectively

    quality_s <= [256K(B-1)^2/(B+1)](2/3)^K -> 0,
    quality_d <= [512K(12K-1)/3](2/3)^K -> 0.          (P8)

For the second estimate use U_d>=3^(K+1)/2, valid for K>=16. For
the first use U_s>=(B+1)3^K. The first two smaller cases K=16,32
are checked separately with exact extra valuations 27 and 46. The
general formulas were checked at K=16,32,64,128.

These are the prices of the displayed repairs, not bounds excluding all
forms at those windows. Full projective freedom can permit other output
pairs at another coefficient cost. In addition n and any completion
bound grow with K here. The family therefore cannot refute a theorem
whose constant depends on the fixed source or its completion bound.

## Controls and limits

- On the 3x-1 cycle at 5, Q=1-2X^2,P=1+X cancels every later row,
  has weighted tail 8/9<1 and primitive pair (15,1). Its *signed* error
  15V-U is zero. The positive-error step in (P4) is unavailable.
- On the 5x+1 cycle at 13, Q=1-16X^3,P=1+X+X^2 gives primitive pair
  (65,-1), weighted tail 128/125>1, and zero error U+65V. No same-sign
  or finite-real-completion conclusion transfers.

All rows use actual positive trajectories and the maximal-lowbit rule.
The finite examples are not minimum-completion divergent representatives.
A low rational correction cost, an integer unit image, or a larger raw
error period alone does not pay the full primitive price. Unknown is a
cofinal growing-width choice, under finite real completion, simultaneously
controlling the integer cone, degree changes, coefficient norm, full
numerical content and extra error precision on the same fixed source.
