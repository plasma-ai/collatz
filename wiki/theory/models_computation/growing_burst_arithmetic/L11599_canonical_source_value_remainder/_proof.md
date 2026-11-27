---
name: theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder/_proof
desc: "Complete author argument for the canonical full-precision source-value direction."
tags: []
sources: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder/_proof

Use the complete source-zero module supplied by
[[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_index|L11595, including its exact endpoint bank]].
A basis with distinct leading positions has the predictable leading-term
property: in any nonzero polynomial combination of the basis rows, the
largest leading monomial cannot cancel. A normal monomial vector whose
component degrees are below the corresponding pivot degrees therefore
cannot be a nonzero member of the module. Division gives a unique remainder,
and uniqueness makes \(\operatorname{NF}\) rational-linear.

The pair \((0,X^M)\) has contact \(M\) and source value \(c\beta^M\ne0\).
Its remainder \(R_M\) is consequently nonzero. For any full-contact pair
\(V\), subtract
\[
 \frac{G(V)}{c\beta^M}(0,X^M).
\]
The difference has contact \(M\) and zero source value, so L11595 places
it in the complete module. Taking normal forms proves the formula.
Two nonzero rational multiples have the same primitive integral coordinate
vector up to sign after *all* coefficient denominators and common integer
content are cleared.

Changing only the escape input before this fixed normal form cannot improve
the final direction. Changing the precision, the normal form, or the
representative by a source-zero pair is outside that restriction. In
particular, this formula is not an optimum certificate and does not identify
the native Gamma functional with the source evaluation. Those quantities
must still be checked separately in the original native window.
