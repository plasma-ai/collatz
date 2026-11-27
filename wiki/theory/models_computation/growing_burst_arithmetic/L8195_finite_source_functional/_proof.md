---
name: theory/models_computation/growing_burst_arithmetic/L8195_finite_source_functional/_proof
title: "Proof of L8195"
desc: "The finite source functional at its stated scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8195

***

Put u_k=(y_(k-i))_(i=0)^N for b<=k<=M. The defining recurrence gives

    Q u_(k+1)=P u_k+e_k.

For a in K, s_k=<a,u_k> therefore satisfies Q s_(k+1)=P s_k.
Iterating over L steps gives Q^L s_M=P^L s_b. Since gcd(P,Q)=1
and s_M is an ordinary integer, Q^L divides s_b. The triangle
inequality proves the weighted lower bound. In particular,

    ||a||_infinity sum_(j=1)^b y_j < Q^L  implies  s_b=0.

The integer kernel of an integer matrix spans its rational kernel:
clear denominators in a rational basis. If s vanishes on K, it
follows that u_b belongs to E. The recurrence then puts every
u_b,...,u_M in E. There are L+1 vectors and dim(E)<=L, so choose a
nontrivial rational dependence sum c_k u_k=0. Its coordinates i-1
and i, combined as Q times the former minus P times the latter,
give sum c_k d_(k-i)=0 for 1<=i<=N.

For N=0 the last conclusion has no equations and remains valid.
The existence of one source-nonzero vector follows if this recurrence
alternative fails. Its weighted price is then at least Q^L; this
lemma gives no upper bound for that vector or a spanning family.

For the paired recurrence P=243,Q=128,d_j=115 epsilon_j, the integer
in L8194 is exactly -Q^b s_b. Thus its divisibility by Q^M is the
same ordinary-integer fact. This observation is a comparison, not an
extra premise of the proof.
