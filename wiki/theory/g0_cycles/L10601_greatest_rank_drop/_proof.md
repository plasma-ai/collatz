---
name: theory/g0_cycles/L10601_greatest_rank_drop/_proof
desc: "Strict source-clock maximum and edge constraints admit a greatest feasible integer drop below any cap; modular admission requires a separate join."
tags: []
sources: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:11:44Z
---

# theory/g0_cycles/L10601_greatest_rank_drop/_proof

***

Let R_M={q>0:Gq<Mq}, coordinatewise. If q,q' belong to R_M,
then G min(q,q')<=Gq and <=Gq'. At coordinate i choose whichever vector
supplies min(q_i,q'_i); its strict inequality proves membership of the
minimum. Positive scaling is immediate. For positive-exponent heights,
choose the vector supplying the successor minimum. The predecessor
minimum is at most its predecessor, so the edge inequality is preserved.
Exponentiation is increasing; hence feasible drops from a fixed base
are closed under coordinatewise maximum. The path statement follows by
taking the minimum of the strict height p and the uniformly shifted h+l.

For completeness of the elimination algorithm, maintain the invariant
that every feasible drop under the original cap is still <=u. At an edge
violation, a feasible t must have

    t_(i+1)<=v0_i+t_i-1<=v0_i+u_i-1.

The prescribed lowering loses none. At a rank violation, if a feasible t
had t_i=u_i, then q(t)_i=q(u)_i, while q(t)_j>=q(u)_j for every j.
Positivity gives (Gq(t))_i>=(Gq(u))_i>=Mq(t)_i, a contradiction.
Every feasible t therefore has t_i<=u_i-1. This justifies that lowering.
All steps strictly decrease an integral nonnegative cap. A negative cap
contradicts the invariant; a fixed point is itself feasible and dominates
every feasible drop. There can only be one greatest point, independently
of elimination order.

The distinction from a downset and from modular admission is concrete.
For the ordinary 5x+1 source e=(1,3,3), x=(17,43,27), use the source
matrix G, M=43 and p=(2,3,2). At binary depth the exact feasible set is

    {000,100,110,111}.

It is not a downset, since 010<=110 is absent. The full-modulus admitted
binary masks are {010,101}, disjoint from it. This finite example is
independently enumerated, including all edges.

The native source through 347 in L10600 has a useful further failure of
greedy admission. With p_i=w, U_i=w, for w=1,2,3, elimination returns
u_i=w except u_9=w-1. The height is the single-coordinate bump at the
original maximum. Let W be the original carry weights and let d>1 be a
source-admitting divisor of D. That bump changes C(e) by W_9, which is
a unit modulo D: D is odd and coprime to m. It cannot preserve admission.
For a hypothetical nontrivial positive unit source D>1, since D=1
would require 2^A=3^K+1; modulo eight excludes A>=3, and the remaining
positive case (K,A)=(1,2) is trivial.

This failure does not affect elimination as a pruning procedure. After
finding the greatest cap, the finite constructor joins every retained
half-profile modulo d and rechecks every edge and strict-rank inequality.
The recheck is necessary because the feasible set is not a downset.
At the native source the constant-clock depths one and two have no
accepted target, while depth three returns the literal cycle through 187.
The theorem proves correctness of pruning; the finite success does not
prove that some depth always contains an admitted point.
