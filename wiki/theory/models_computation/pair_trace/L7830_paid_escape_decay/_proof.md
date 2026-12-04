---
name: theory/models_computation/pair_trace/L7830_paid_escape_decay/_proof
desc: "Argument and exact scope for L7830."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7830_paid_escape_decay/_proof

***

## Exact open obligation

L7826 defines the FULL finite polytope from actual source discounts,
complete first-hit paths in the physical interval \([1,64z]\), and
exact pure-dyadic birth tails. L7828 defines
\(E_N=\min_q\sum_{r\le N,S(r)>N}W_r(q)/r^2\) and
\(t_N=\sum_{y>N}y^{-2}\). Original source columns are retained on
possible cyclic components; no unknown-cycle oracle is part of the definition.

L7828 proves that \(D_N=E_N+t_N\) is nonnegative and nonincreasing,
and that its zero limit is equivalent to L529 using L6000. L7829 gives an
explicit causal optimizer on noncyclic active components. Neither result
proves the zero limit. The exact missing input is:

\[
 \text{For every }\varepsilon>0\text{, some finite }N\text{ and paid }q
 \text{ satisfy }K_N(q)+t_N<\varepsilon.
\]

No polynomial excursion bound, logarithmic time cutoff or diagonal choice
of source and physical boundary is imposed. The last of those stronger
closures is false by the 27-to-4616 witness in L7828. Generic positivity
is false as a closure by the growing affine control. L7827 shows why
repeated refunds cannot simply be treated as permanent drift.

The next arithmetic question is the original-source birth boundary in
the causal optimum and in L7826's source-prefix dual. Their exact physical
coefficients retain the information that an all-map flow argument loses.
A useful new estimate must control this boundary as the physical interval
grows; no such estimate is proved here. This is a target-equivalent
assertion, not a strictly weaker keystone. Positive cycles remain possible.

The [[research/spine_potential/reachable_pair_potential/birth_boundary|signed original-source expansion]]
makes this gap more explicit. L7836 bounds the positive endpoint-birth
tail. L7838 gives \(D_N=\sum_yB_y^{(N)}\) and the uniform absolute
tail \(69/(64R)\) beyond original source \(R\). A sufficient
remaining input is vanishing of each fixed original coefficient, or of
its nonnegative physical-column reduced cost. Neither is proved.
L7837 refutes absorption at an arbitrary future zero-price point;
L7839 refutes nonnegative original-birth charging even at the actual
complementary optimum. These failures preserve the exact signed formula
and do not refute every possible grouping or nonlocal potential.
