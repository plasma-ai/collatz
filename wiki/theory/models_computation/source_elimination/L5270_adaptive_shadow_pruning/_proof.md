---
name: theory/models_computation/source_elimination/L5270_adaptive_shadow_pruning/_proof
title: "Proof: adaptive pruning by a finite shadow budget"
desc: "An exact shadow count safely removes whole interrupted inverse branches while retaining complete minima; its required width is unbounded."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: adaptive pruning by a finite shadow budget

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 supplies the complete inverse recurrence and canonical attainment]].

Interrupt an Obar chain at a shifted value a=3^m u, m>=1, 3 not dividing
u. Completing the chain directly gives the admissible canonical rank
c=2^m u. Instead choose Ebar and allow any legal continuation with at
most d Ebar in total, counting that first one.

After e>=1 Ebar and k<=m Obar the exact shifted state is

    a_w=2^(e+k)3^(m-k)u-b,                                 (4)

where b starts at 1 after the first Ebar and follows

    E_shadow(b)=2b+1,       O_shadow(b)=2b/3.

Before each of the first m Obar steps, the leading term in (4) is
divisible by 3. Actual legality therefore makes the shadow division
integral too. Through the m-th cut b is a positive integer. Induction
gives b<=2^e-1, since O_shadow contracts. Therefore for k<=m,

    a_w >= 2^e(2^k3^(m-k)u-1)+1
        >= 2^e(2^m u-1)+1
         > 2^m u=c.                                       (5)

The strict inequality uses c>=2 and e>=1. A winner must take MORE than
m Obar; no terminal head before or at reserve exhaustion beats the tail.
At the m-th Obar cut b is positive and even, hence at least 2. Each
E_shadow after the first multiplies positive b by at most 3, so

    2<=b<=3^(e-1)(2/3)^m<=3^(d-1)(2/3)^m.                  (6)

The integer inequality 2*3^m>2^m*3^(d-1) thus discards this entire
interrupted branch with all continuations. It is not a same-word or
fixed-precision comparison between intermediate heads.

For a sharper cutoff let H(d), d>=1, be the maximum O_shadow count from
b=1 with at most d-1 E_shadow. It is finite: b<=2^d-1, O_shadow strictly
decreases b, and E_shadow spends allowance. For b_j=(2/3)^j b,
0<=j<=v3(b), an exact recurrence is

    K(0,b)=v3(b),
    K(r,b)=max(v3(b), max_j[j+K(r-1,2b_j+1)]),
    H(d)=K(d-1,1).                                        (7)

If m>H(d), an interrupted branch cannot reach the m-th Obar cut; (5)
dominates every earlier terminal head. Hence the complete recurrence may retain only

    j>=max(0,v3(z+1)-H(d))                               (8)

before Ebar, while B still uses the complete direct tail. Applying this
rule recursively with the remaining allowance computes EXACTLY F_d.
With q_j=2^j(z+1)/3^j-1, for v>H(d),

    F_d(z)=F_d(q_(v-H(d))).                              (9)

For d=1,...,16 the exact H values are

    0,1,1,1,2,2,3,4,5,6,9,9,12,13,13,14.

Thus final-two-position pruning is universally safe through d=4, whereas
this proof retains five positions at d=8. H is exact for shadow feasibility;
it is not claimed to be the smallest cutoff after comparing against every
other retained branch.

This is explicitly a control-map shadow: x=b+1 changes its maps to
x->2x and x->(2x+1)/3, the inverse 3x-1 maps. This valid finite comparison
gives no theorem forcing a positive 3x+1 original across the reserve.

H is unbounded. For m>=1 put k=2*3^(m-1). From b=1, k-1 E_shadow steps
give 2^k-1, whose ternary valuation is m by v3(4^r-1)=1+v3(r). Then
m O_shadow are legal, so H(k)>=m. Growing D_t cannot be replaced by a
fixed finite state space using this theorem.
