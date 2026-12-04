---
name: theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_proof
desc: "Complete argument and precise scope for L7842."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7842_top_window_ancestor_concentration/_proof

***

Use the shortcut map and counts of the statement. An unbounded positive
integer orbit never repeats, since repetition implies eventual periodicity
and boundedness. It has a minimum m by well ordering. This minimum is odd,
since an even minimum would be followed by m/2. Set a=T(m); then a>0 and
a=2 modulo 3. This is one fixed point on the given divergent orbit.

For N>=a take p_N to be the last orbit value at most N. Such a last
value exists because the orbit is injective and [1,N] is finite. Its
successor exceeds N, so p_N is odd and (2N-1)/3<p_N<=N. It is noncyclic.
Every source whose orbit visits a subsequently visits p_N. Therefore

    pi_p_N(N) >= pi_a(N).

[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|Krasikov-Lagarias Theorem 6.1 supplies the single-target predecessor lower bound]]:
for each positive a not divisible by three, pi_a(x)>=x^(21/25) once
x exceeds a target-dependent unspecified threshold. Apply it to this
fixed a. This proves the statement. One can instead use the first exit
predecessor after a; the same ancestor inclusion holds.

The imported result is attributed to the published Krasikov-Lagarias
theorem. The held statement record uses arXiv:math/0205002v1, Theorem 6.1,
printed/file page 16; its journal edition is not compared and its source
proof is not verified there. Those qualifications remain. The argument
here verifies the consumer, not the source proof or numerical LP input.
The direct single-target theorem is consumed, not merely L83(b)'s stated
lower bound on the whole bad set. No uniform threshold, confined-tree
bound, time bound or numerical LP constant is imported.

This deduction uses one actual positive integer orbit and its fixed
anchor. Neither density of a word family nor changing anchors supplies
the same conclusion. The theorem's three-map input is not assigned to
the five map or to a growing affine ray. Positive cycles are not excluded.
