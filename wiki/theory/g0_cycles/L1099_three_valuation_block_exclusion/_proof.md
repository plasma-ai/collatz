---
name: theory/g0_cycles/L1099_three_valuation_block_exclusion/_proof
title: "Exclusion of the valuation family 3^p 1^q 2^r: proof"
desc: "Complete author argument with its hypotheses, controls, and remaining scope limits."
tags: []
sources: []
created: "2026-10-24T00:00:00Z"
updated: 2026-10-24T13:00:36Z
---

# Exclusion of the valuation family 3^p 1^q 2^r: proof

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

[[theory/g0_cycles/L1100_fixed_conductor_residual_transport/_index|L1100 supplies constant-block stripping]] for R_c(w)=(c-3)rho_w-Delta_w.

## Exact three-block formulas

For p,q,r>=1 put K=p+q+r and A=3p+q+2r. Direct composition gives

    rho = 3^(q+r)(8^p-3^p)/5
          +8^p 3^r(3^q-2^q)
          +8^p 2^q(4^r-3^r),
    Delta=2^(3p+q+2r)-3^(p+q+r),
    5rho-Delta=2*8^p E(q,r),
    E(q,r)=2^(q+2r+1)+3^(q+r+1)-5*2^q 3^r.              (T)

Hence integer closure implies Delta|E(q,r). The converse need not
hold when the pivot 5 is nonunit modulo Delta.

Rotate instead to the initial 2^r block and set v=3^p 1^q. Since
c=4 has c-3=1, integer closure is equivalent to

    Delta | R_4(v) = rho_v-Delta_v,
    rho_rotated-Delta=4^r R_4(v).                       (U)

These are exact identities and tests, not a new smaller-conductor
cycle. For p=1,q=3,r=1:

    n=601/13,       Delta=13,
    R_8(1^3 2)=374,
    R_4(3 1^3)=196,
    Delta_(3 1^3)=-17,       n_(3 1^3)=-179/17.

Both stripped residuals exceed Delta; the stripped word in (U)
has negative conductor and negative point. The next-block identity
of L1100 gives

    374=8*4+342.

The correction 342 is not divisible by 13. Thus the next congruence
must carry its inhomogeneous target. This rational witness refutes
positive-word closure inferred only from the stripping formulas;
it is not a counterexample under the extra original-integrality
hypothesis.

## Uniform exclusion of this restricted family

This proof uses Rhin's published bound

    |A ln 2-K ln 3| >= A^(-13.3),       A>=K, A>=2.

The consumed result is
[[../library/rhin_1987_pade_effective_measures/proposition|the published
Proposition on p. 160, display (7)]]. Its recorded read status is
**claims checked; proof not verified**. Its proof and external
computation are not reverified here. This qualification is inherited
by the exclusion; no stronger source standing is claimed.

Suppose an integer cycle has the displayed three-block word. It
cannot be the trivial cycle since p,q are positive, so all its odd
entries are >=3. The valuation-1 maps strictly increase, and all
valuation-2 and valuation-3 maps strictly decrease at these entries.
Consequently the least odd entry z is at the start of the 1^q block.
There are q+1 consecutive odd shortcut steps there, including the
odd step at the start of the following valuation-2 letter. Literal
integer parity gives

    z+1 >= 2^(q+1).                                    (H1)

Also

    2^A=product_i(3+1/y_i) <= (10/3)^K < 2^(7K/4),

where the last strict inequality follows from 10^4<3^4*2^7.
Since A=2K+p-q, this implies q>p+K/4>K/4.

The product identity and Rhin give

    z < K A^13.3/3 < K(2K)^14/3,
    z+1 < 2^13 K^15.

Combining with (H1) and weakening slightly gives

    K < 52+60 log_2 K.

At K=1024 the right side is 652. The difference
K-60 log_2 K increases for K>=1024, using ln 2>1/2, so K<1024.

The executable check freshly follows every integer start 1,...,1024
to 1. It therefore supplies z>1024 for a nontrivial cycle, without
using a published large verification bound. Then

    0<Lambda<K/(3z)<1024/3075<1/2<ln 2.

For each K=3,...,1023 the only possible A is

    A=bit_length(3^K)=ceil(K log_2 3).

All positive triples at this cell are exactly

    1<=p<=floor((A-K-1)/2),
    q=p+2K-A,       r=A-K-2p.

The checker evaluates (T) and the original rho modulo Delta for
all **152,683** such triples. None has Delta|rho. It also compares
the closed formula with direct word arithmetic on 3,000 seeded
triples, and checks (U) with the original gcds retained. The finite count is pinned by the checker, so a missing or duplicated
case fails. This closes the stated family with the stated published input.

This proof is a bounded structural base case. It does not decrease
the number of constant-valuation blocks of an arbitrary word, and
does not provide the missing uniform supplier for L526.
