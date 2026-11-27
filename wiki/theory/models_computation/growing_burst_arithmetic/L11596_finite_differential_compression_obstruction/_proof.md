---
name: theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction/_proof
desc: "Complete author argument for a finite obstruction to constant differential compression."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11596_finite_differential_compression_obstruction/_proof

These are four exact finite rational linear-algebra statements. The
[[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_index|L11594's differential escape]] construction is alternating and bilinear in its two input
pairs. Consequently all pairwise outputs from any basis of \(V_0\)
span exactly the space in the statement; no basis-selection heuristic
is part of the claim.

Since \(M>N\), the polynomial \(P\) is determined by the coefficients
of \(AE_M\) through degree \(N\). Construct the integer matrix of its
remaining coefficient constraints through \(M-1\) and its source
constraint, clearing powers of \(p\). Hermite normal form with a
unimodular transform supplies a saturated integer basis, hence a
rational basis of \(V_0\).

Equivalently, the endpoint bank identifies the source row by
\[
 p^N\bigl(p y_0A(\beta)+P(\beta)\bigr)
   =q^{N+1}\sum_{i=0}^N a_i y_{N+1-i}.
\]
Thus the implementation's reversed state row imposes exactly the same
source condition as the displayed polynomial evaluation.

Form all pairwise differential outputs. Record each as two coefficient
vectors, pad to degree \(2N-1\), and order the columns by decreasing
degree, breaking a tie by the component. Exact integer echelon form
preserves the rational span. In that echelon basis the least leading
degree is the least possible nonzero pair degree: a nontrivial
combination cannot cancel its earliest nonzero pivot. The least degree
among rows with nonzero source value is also the least useful degree:
if all lower-degree echelon rows have zero value, every combination of
them does too.

The executable evidence reconstructs the four integer paths, computes
these matrices, and obtains
\[
\begin{array}{c|r|r|r|r}
(p,q,N)&\dim V_0&\dim\mathcal D&
 \min\deg(\mathcal D\setminus0)&\min\deg(\mathcal D\setminus\ker G)\\
(9,8,48)&12&38&76&76\\
(243,128,48)&12&38&76&76\\
(2187,2048,48)&12&38&76&76\\
(9,8,80)&20&70&124&124
\end{array}
\]
where \(G(C,D)=pC(\beta)+D(\beta)\). An independent high-coefficient
kernel calculation gives zero image after imposing degree at most \(N\).

Adding any old degree-at-most-\(N\) source-zero pair cannot change this
failure: a degree-at-most-\(N\) sum would force its differential part
itself to have degree at most \(N\), hence to be zero. This does not
apply to polynomial multiples of old pairs. Indeed [[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_index|L11595's full-module reduction]] gives
a stronger algebraic repair with a separate unpaid height.

All inputs are the actual infinite positive integer ceiling trajectories.
They have full digits and carry \(1\); none is asserted to be a native
restricted binary Collatz trajectory. This finite computation does not
establish a general degree formula outside the displayed domain.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
