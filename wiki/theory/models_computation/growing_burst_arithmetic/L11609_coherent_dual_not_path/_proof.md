---
name: theory/models_computation/growing_burst_arithmetic/L11609_coherent_dual_not_path/_proof
title: "Proof of L11609"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11609

***

The complete original normalization and 140 ordinary parity guards are those in L11608's witness; the checker recomputes them independently. The perturbation preserves 0<u_j<=y_j and changes only the two recurrence equations at indices 4 and 5.

Let f_N be the actual source functional. At N8 the difference g_N-f_N is -128^2 times one integral coordinate functional on K_N; at N10 it is -128 times the corresponding coordinate functional. Thus both new functionals are integral and differ from f_N by multiples of 128. The actual source obeys the next-window congruence, so g_N obeys it too. The positive coordinate envelope gives the same upper bound (y0+1)(243/128)^b/128^L for the intrinsic dual norm. The one unchanged u provides literal overlap, and L10=7<=8 meets the gluing scale condition.

For a fixed word and carry, the difference between any two rational paths solves 128v_(j+1)=243v_j. Hence every such path has the form y_j+t(243/128)^j. Its functional on K_N belongs to the rational span of the actual source functional and the homogeneous functional.

At each of N8 and N10 the exact saturated kernel basis gives rank three for the values of the actual source, the homogeneous vector and the perturbed functional. For the homogeneous vector the checker uses the integer multiple 243^(b-i)128^i, which has the same ray. The exact rank is a certificate that g_N lies outside the two-dimensional rational-path span. This rules out an alternative rational path representative even though the coordinate vector u itself already fails the recurrence.

The exact inputs and recomputation are in `source_repairs.coherence` of the terminal-lift evidence; `assets/source_repairs.json` retains the corresponding rational values. The conclusion concerns the listed finite conditions. Adding all actual recurrence identities would reconstruct the assumed path but would not exclude it. Stronger all-scale absolute norm and compatibility hypotheses require a new statement and are open here.
