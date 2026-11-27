---
name: theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_proof
desc: "A uniform slope majorant leaves only a finite set of sources and exact integer comparisons."
tags: []
sources: []
created: 2026-10-27T08:41:12Z
updated: 2026-10-27T08:41:12Z
---

# theory/models_computation/pair_trace/L7754_coefficient_area_through_64/_proof

***

This is an author-recorded computational proof, with its infinite source
range reduced analytically before enumeration.
Put $s_u=\log(3^{o_u}/2^u)$. Since $o_u\le u$,

$$
\sum_{u=0}^{H-1}s_u\le\frac{H(H-1)}2\log(3/2).
$$

Consequently the claimed bound holds whenever

$$
2^{H-1}(m+1)^2\ge3^{H-1}. \tag{1}
$$

The exact integer inequalities

$$
2^{63}\,352269^2<3^{63}\le2^{63}\,352270^2
$$

show that (1) handles every $m\ge352269$ and every $H\le64$.
Thus it remains to check $1\le m\le352268$.

The retained program follows the actual shortcut orbit of each such $m$.
Before testing a horizon $H$, it verifies that no coefficient dip occurred
through $H-1$. This is exactly the condition $H\le\sigma(m)$, including
the possible first dip at $H$ itself. It accumulates
$A_H=\sum_{u<H}o_u$ by adding $o_{H-1}$, and checks (1) again using
the current $H$. When (1) does not apply, it compares the two integers

$$
3^{A_H}\quad\hbox{and}\quad
2^{H(H-1)/2}(m+1)^H.
$$

After a dip, no later horizon is eligible. Before a dip, the loop continues
through horizon 64. There is no heuristic stopping or floating-point
decision in this enumeration.

The full computation covers 352,268 sources and 1,217,799 eligible prefixes;
4,011 of those prefixes require the final integer comparison. All pass.
The other comparisons are certified by (1). These counts are replay
diagnostics, not replacements for executing the checker.

The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|evidence instructions]]
give the command, arithmetic model, runtime and optimization-safe failure
behavior. The proof establishes only the displayed bounded-horizon claim.
