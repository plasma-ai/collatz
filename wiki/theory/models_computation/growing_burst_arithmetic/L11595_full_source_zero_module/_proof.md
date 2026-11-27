---
name: theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_proof
desc: "Complete author argument for the complete source-zero polynomial module."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_proof

Write \(P=A E_M+X^M B\). The entire endpoint bank is equivalent to
\[
 p y_0+cE_M(\beta)=p\beta^M y_M.
\]
The source condition therefore becomes
\(p y_M A(\beta)+cB(\beta)=0\). Subtract \((A/c)U\) from \((A,P)\).
Its remaining second coordinate is
\[
 X^M\bigl(B+(p y_M/c)A\bigr),
\]
and the expression in parentheses vanishes at \(\beta\). It is divisible
by \(pX-q\) in \(\mathbb Q[X]\). This proves spanning. Both displayed
basis vectors satisfy the two defining conditions; their nonzero
determinant proves independence.

For completeness, rational polynomial row reduction works by subtracting a
polynomial multiple of one row from another whenever their leading
positions agree. Order terms first by degree and then by column position.
Each operation strictly lowers the affected leading term, so the process
terminates with distinct positions. Unimodular row operations preserve
the determinant up to a nonzero constant.

The two distinct leading positions prevent cancellation of the leading
determinant term. Thus its degree is the sum of the pivot degrees:
\(\delta_0+\delta_1=M+1\). Polynomial division by these rows, using the
same term order, gives a remainder whose component in position \(j\)
has degree below \(\delta_j\). Subtracting a member of the module changes
neither the source evaluation nor any congruence modulo \(X^m\) for
\(m\leq M\).

For a rational remainder \((A,P)\), let \(D\) be the least common
denominator of all coefficients of both components. Let \(g\) be the
gcd of all coefficients of \((DA,DP)\). The resulting primitive integer
pair is exactly \((D/g)(A,P)\), which proves the stated scaling. This
scalar charge must be paid in an integer-value bound. A further common
polynomial factor \(F\) changes the specialization by \(1/F(\beta)\)
and loses \(\operatorname{ord}_0 F\) units of precision; a useful pair
cannot have \(F(\beta)=0\).

The construction retains the actual endpoint \(y_M\) of the original
\(y_0\). It never replaces the original by a freely chosen later state.
For the binary affine chart \(y_0=(c x_0+c_0)/\Delta\), an integer pair
of degree \(d\) has the full ordinary pullback
\[
 \Delta Z=p^{d+1}cA(\beta)x_0+
          p^{d+1}c_0A(\beta)+\Delta c p^dP(\beta).
\]
Both coefficients are integers. Any earlier affine bank leading to \(x_0\)
must then be substituted in full.

The module can reduce the degree of the useful pair from [[theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_index|L11594's differential escape]],
but its coefficients can be very large. Balanced pivots at finitely many
inputs prove neither cofinal balance nor a primitive height bound.
For native homogeneous Gamma price, common scalar clearing cancels;
it is the resulting direction and its native weights that still need
an upper estimate. The scalar normalization charge here must not be
misstated as a surcharge on that homogeneous ratio.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
