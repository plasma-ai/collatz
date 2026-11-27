---
name: theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_proof
desc: "The convex source bound and residue five modulo twelve leave no larger ordinary target maximum."
tags: []
sources: []
created: 2026-10-28T00:05:24Z
updated: 2026-10-28T00:05:24Z
---

# theory/g0_cycles/L2552_crossing_bound_ordinary_descent/_proof

***

Let M and Y be the source and target odd-phase maxima. The weights
B_t*2^S(j-t)/Z_j are nonnegative and sum to one. At the row mapping
to the target maximum, the
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|actual source identity]]
therefore gives Y<=M+E_j<M+12. The coefficient of E_j is one because
the forcing is exactly one.

Every nontrivial positive ordinary odd cycle has maximum congruent to
five modulo twelve. Its incoming exponent is one: if it were a>=2,
the predecessor (2^a*M-1)/3 would exceed M. Hence M=2 modulo3.
Its outgoing exponent is at least two, since (3M+1)/2>M for M>1.
Thus M=1 modulo4, and M=5 modulo12.

The target is also nontrivial. Multiplying the source edge ratios gives
2^A=product_j(3+1/x_j)<4^K, since all phases of a nontrivial positive
ordinary cycle exceed one. Thus A<2K. A target consisting of repetitions
of the fixed odd phase one has every exponent two and would have A=2K.
Consequently Y=5 modulo12 as well.

Since Y<M+12 and both maxima have the same residue modulo12, Y<=M.
If equality held, the two literal cycles would share the same positive
integer. Their deterministic odd orbits would agree. Primitivity of the
source and the common presented length K would then make v a rotation
of w, contrary to the hypothesis. Therefore Y<M. The target primitive
period is at most K, proving strict original-rank descent. Shortcut
maxima are (3M+1)/2, a strictly increasing function of odd maxima.

Finite nonnegative shift support reduces to one lap without changing
the weights or correction, so the same argument applies to that form.

The integrality and unit-forcing hypotheses are substantive. For m=3,
b=1, w=223 and v=133, B=(3/16,1,2), c=(1,0,2) give
E=(0,1/2,-2/9), but the rational maximum rises from65/101 to97/101.
Scaling the phases and forcing by101 makes both cycles ordinary and
preserves E, but still raises the maximum from65 to97. The source
identity then has 101*E rather than E. Negative 3x+1 and native 3x-1
cycles also lack the positive unit-forcing maximum argument. Native
5x+1 has different maximum congruences. These controls do not satisfy
the theorem's hypotheses.
