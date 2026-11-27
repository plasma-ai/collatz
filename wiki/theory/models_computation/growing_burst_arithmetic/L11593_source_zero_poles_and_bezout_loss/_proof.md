---
name: theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss/_proof
desc: "Complete author argument for source-zero poles and the bezout degree loss."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11593_source_zero_poles_and_bezout_loss/_proof

Use the notation and finite bank in [[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_index|L11592's full-source divisibility]]. Since \(M>N\), \(P\) is
exactly the degree-at-most-\(N\) part of \(A E_J\). The nonnegative digit
bound gives
\[
 H_\beta(P)\leq \frac{B}{1-\beta}H_\beta(A).
\]
The triangle inequality and \(cB/(1-\beta)=pK\) prove the integer-value
upper bound.

If the source value vanishes, the bank expression gives
\[
 pC_J A(\beta)=c(AE_J-P)(\beta).
\]
Its tail has absolute value at most
\[
 \sum_{i=0}^N |a_i|\beta^i
       \sum_{j\geq M-i} B\beta^j
 \leq \frac{B H_1\beta^M}{1-\beta}.
\]
Division by \(pC_J>0\) proves the source-zero estimate. Finite digits can
only reduce this bound. In particular \(C_J\geq y_0\).

When \(A(0)\ne0\), factor \(A(X)=A(0)\prod_k(1-X/\rho_k)\). If every
\(|\rho_k|\geq R>\beta\), the reverse triangle inequality proves the stated
lower bound. Thus a source-zero row satisfying
\[
 |A(0)|(1-\beta/R)^{\deg A}>(K H_1/y_0)\beta^M
\]
must have a root of modulus strictly less than \(R\). This is a sufficient
root certificate, not a theorem selecting a root-free useful row.

For the Bezout assertion, specialization is linear over polynomial
multipliers evaluated at \(\beta\). It therefore remains zero, so
\(P(\beta)=-p y_0/c<0\). Approximation modulo \(X^M\) is also preserved.
If \(\deg P<M\), then \(P=E_M\), which is nonnegative at \(\beta\), a
contradiction. This proves the degree loss even when both original
denominators are coprime.

The retained fixed ceiling tests at \(y_0=1\), \(N=48\), \(M=85\), and
ratios \(9/8,243/128,2187/2048\) have cheap source-zero rows with
\(A(\beta)\ne0\). They are actual integer paths with carry \(1\) and full
digits \(0,\ldots,q-1\), not restricted binary paths. In the \(243/128\)
test the root certificate at \(R=1\) holds and the degree-48 polynomial
is irreducible over the rationals. The three retained Bezout numerators
have degree \(95\). These finite facts rule out the proposed generic sign
or pole-cancellation inference, while leaving binary-specific selection open.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
