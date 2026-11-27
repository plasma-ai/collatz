---
name: theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_proof
desc: "Complete author argument for differential escape from the source annihilator."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11594_differential_source_escape/_proof

Differentiate \(A_iE-P_i\equiv0\pmod {X^M}\), multiply the first
identity by \(A_2\), the second by \(A_1\), and subtract. The \(E'\)
terms cancel. This proves \(CE-D\equiv0\pmod {X^{M-1}}\).

Differentiating \(W\) and using
\(P_i(\beta)=-(p y_0/c)A_i(\beta)\) gives
\[
 p y_0C(\beta)+cD(\beta)=-cW'(\beta).
\]
The approximation identities imply \(X^M\mid W\), and the two source
zeros imply \(W(\beta)=0\). Since \(\beta\ne0\), the integer polynomial
\(W/X^M\) has rational root \(q/p\). The primitive linear polynomial
\(pX-q\) divides it in \(\mathbb Z[X]\) by Gauss's lemma. Differentiating
\(X^M(pX-q)R\) at \(\beta\) gives \(p\beta^M R(\beta)\), proving the
formula and its nonvanishing criterion. Before cancellation,
\(\deg C,\deg D\leq2N-1\).

For the general syzygy put \(Q=\sum_i\mu_iP_i\).
The relation \(\sum_i\mu_iA_i=0\) implies \(X^M\mid Q\), and specialization
gives \(Q(\beta)=0\). Thus \(Q=X^M(pX-q)R\) integrally. Summing the
differentiated approximation identities removes the \(E'\) term.
Differentiate
\[
 \sum_i\mu_i(p y_0A_i+cP_i)=cQ.
\]
At \(\beta\) all terms containing \(\mu_i'\) vanish. The resulting
specialization is \(cQ'(\beta)=cp\beta^M R(\beta)\), as claimed.
If \(N+s\leq M\), the degree bound on \(Q\) forces \(Q=0\).
Rational multipliers must first have all their denominators cleared.

The two-pair construction can fail when \(W=0\) or has a multiple root
at \(\beta\). Neither nonvanishing nor affordable height is automatic.
For an integer output pair of degree \(d\) and precision \(m\) on an
integer path, its full value and bill are
\[
 Z=p^d(p y_0 C(\beta)+cD(\beta)),\qquad
 B=p^d(p y_0H_\beta(C)+|c|H_\beta(D)).
\]
The divisibility in [[theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_index|L11592's full-source divisibility]] then gives \(q^m\mid Z\), and
\(|Z|\leq B\). This use of that finite bank is a consequence, not an
input to the differential identity. When \(\deg D\geq m\), a truncated
digit estimate cannot replace the whole numerator bill. Common factors
and primitive normalization must retain their actual precision and
specialization changes.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
