---
name: theory/g1_tower/L3873_conditional_selection_floor/_proof
desc: Conditional reward floor, finite positive motifs, and the exact limit of the sparse-selection conclusion.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# theory/g1_tower/L3873_conditional_selection_floor/_proof

***

For a nonzero integer a, let out_q(a) be the positive factor left after removing
all powers of 2 and q. Normalize each zero-sum triple by its full positive gcd,
and let H be its largest absolute coordinate. The hypothesis is

    Pi_q: for every eta>0 there is C(q,eta)>=0 such that
          Phi(T)<=eta log2 H(T)+C(q,eta)
          for every primitive nonzero integral zero-sum triple T.

Fix epsilon>0. Write f(T)=Phi(T)-epsilon log2 H(T). The hypothesis at eta=epsilon
gives f(T)<=C(q,epsilon). For any finite selection T_1,...,T_m, with repetitions
allowed, and any real original norm Phi_I, the exact price definition gives

    D+epsilon S = Phi_I-sum_j f(T_j)
                >= Phi_I-m C(q,epsilon),
    D=Phi_I-sum_j Phi(T_j),  S=sum_j log2 H(T_j).

The triple phases, signs and selection rule do not enter this deduction.
Nevertheless D must actually be the difference from the complete original norm;
discarding a connector or residual changes the price and invalidates its use.

Apply Pi_q at eta=epsilon/2. If f(T)>=0, then

    0<=f(T)<=C(q,epsilon/2)-(epsilon/2)log2 H(T),
    log2 H(T)<=2 C(q,epsilon/2)/epsilon.

There are finitely many integral triples in this box. Their maximal reward is
finite, and every other triple has negative reward. Thus if K tends to infinity
and m(K)=o(K), the sum of selected rewards is at most o(K). In particular, if
Phi_I>=delta K-o(K), such a sparse selection cannot itself establish a price
at most (delta-c)K+o(K) with c>0. This generalizes the specified pure-power
family in [[theory/g1_tower/L3872_pure_phase_reward_bound/_index|L3872]] only
under the displayed conditional premise.

This conclusion does not make an H1-specific contradictory upper bound
illegitimate. Deriving that upper bound from additional H1 structure is precisely
a possible contradiction argument. It also says nothing about an unbounded
number of coupled coordinates unless their constants and normalization are paid.
Taking epsilon to zero with K requires uniform control of C(q,epsilon), which
is not supplied here.

## Boundary repair for a small selected vertex

Suppose x=q^P U, P>=1, and x+t=z is a primitive arc with x,t,z nonzero.
The split h=(q-1)x/q makes (x,-h,h-x) a scalar multiple of
(q,-(q-1),-1). If h=z, use h=x/q instead; it cannot equal z for q=3 or 5.
The primitive triple is then (q,-1,-(q-1)). Both have Phi=log2 q because q-1
is a power of two, and reward (1-epsilon)log2 q. Neither split is 0 or x.
The alternative formula (q^2-1)q^(P-2)U is not integral when q=3,P=1,U=1;
x=3,t=-1,z=2 is its exact boundary witness. This repair produces one bounded
motif, not a cofinal accumulated gain.

## Verification scope

The proof is the conditional summation and finite-height argument above. The
shared evidence recomputes the boundary witness and complete-source normalization.
No finite test establishes Pi_q, an H1 height supplier, or a whole-pillar result.
