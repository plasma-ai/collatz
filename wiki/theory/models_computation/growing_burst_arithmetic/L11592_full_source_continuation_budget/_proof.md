---
name: theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_proof
desc: "Complete author argument for the full source budget of a rational continuation."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11592_full_source_continuation_budget/_proof

The unchanged original bank is
\[
 p y_0+cE_J(\beta)=\frac{q^J y_J}{p^{J-1}}.
\]
Modulo \(q^M\) in \(\mathbb Z[1/p]\), multiply this by \(A(\beta)\) and
replace \(A E_J\) by \(P\). Multiplication by \(p^d\) clears both displayed
evaluations. Since \(p\) and \(q\) are coprime, the resulting integer \(Z\)
is divisible by \(q^M\). Its asserted sign follows directly from the two
evaluation signs and \(y_0,c>0\). Nonzero coefficient vectors alone give no
sign or nonvanishing conclusion.

For the periodic suffix, iteration over one period gives
\(D=q^h(y_{u+h}-y_u)>0\). Put \(v_j=y_{u+j+h}-y_{u+j}\).
Equal digits give \(qv_{j+1}=pv_j\) for \(0\leq j<J-u-h\).
Successive coprimality shows \(q^{J-u-h}\mid v_0\), hence
\(q^{J-u}\mid D\), including an incomplete last period. The digit bound gives
\[
 D\leq(p^h-q^h)(y_u+K),\qquad
 y_u+K\leq(p/q)^u(y_0+K).
\]
Combining these bounds and multiplying by \(q^u\) proves the full source
budget. The prefix length has not been omitted.

For the displayed delayed word put
\(Q=(1-X)(1+X^2)\), \(H=1-X+2X^2-X^3\), \(A=Q\),
\(P=X^L H\), and \(d=L+3\). Both \(Q(\beta)\) and \(H(\beta)\) are positive;
indeed \(H=Q+X^2\). With \(c=p-q\),
\[
 Z/c=p^{L+1}(p^2+q^2)y_0
       +q^L(p^3-p^2q+2pq^2-q^3).
\]
The factor \(c\) is coprime to \(q\), so the same full \(q^J\) divides
\(Z/c\). The first \(L\) zero digits also imply \(q^L\mid y_0\).
Consequently
\[
 y_0\geq\max\left(q^L,
 \left\lceil\frac{q^J-q^L(p^3-p^2q+2pq^2-q^3)}
 {p^{L+1}(p^2+q^2)}\right\rceil\right).
\]
This is a necessary source floor, not a minimum-survivor assertion.

The delayed word is the counterfamily of [[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_index|L8219's delayed binary family]]. The argument here is a
direct source calculation and does not consume that family's skew theorem.
It excludes realizing these ever longer transients on one fixed positive
source. It does not force an arbitrary high-skew word to have such a
continuation. Positivity and \(p>q\) are essential to the periodic budget:
the actual \(3x-1\) and \(5x+1\) cycles have zero period defect at their own
signed carries and multipliers.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
