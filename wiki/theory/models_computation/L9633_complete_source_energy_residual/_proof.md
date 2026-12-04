---
name: theory/models_computation/L9633_complete_source_energy_residual/_proof
desc: "Exact derivation and scope of the claim."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9633_complete_source_energy_residual/_proof

***

Write the scaled block recurrence as

\[
z_{s+1}=\mu_s z_s+\nu_s,\qquad
\nu_s=\beta_s h_{s+1},\qquad
d_s=z_{s+1}-z_s.
\]

Then \(z_s=p_s-d_s/(1-\mu_s)\). Complete closure gives
\(\sum_s d_s=0\) and, by telescoping squares,
\(\sum_s z_s d_s=-\frac12\sum_s d_s^2\). Substitution yields

\[
\sum_s \frac{1+\mu_s}{1-\mu_s}d_s^2=2\sum_s p_s d_s. \tag{1}
\]

If all differences vanish, every \(z_s\) has one value and every fixed point
\(p_s\) equals it. Conversely, if all fixed points are the same \(p\), the
composition of the contractions fixes \(p\) and has a unique fixed point.
The cyclic source is therefore constant. This proves the exact zero condition.

Suppose the fixed points are not all equal, and choose a real \(t\) in the
strict intersection of the intervals \((p_s-\alpha_s,p_s+\alpha_s)\).
There is at least one nonzero difference. If every nonzero difference had
absolute value at least two, then

\[
\sum_s\alpha_s d_s^2
\ge 2\sum_s\alpha_s|d_s|
>2\sum_s(p_s-t)d_s
=2\sum_s p_s d_s,
\]

contradicting (1). The strict inequality holds on the nonempty set of nonzero
differences. Each zero contributes exactly zero throughout.

For an index with \(0<|d_s|<2\), the vector in the statement evaluates to
\(d_s\). Its two cut indices are distinct; its mass, support and height are
therefore exactly as stated. Oddness of both weights makes their signed sum
even. Evaluating against the original numerators gives

\[
N=h_{s+1}\rho_{c_{s+1}}-h_s\rho_{c_s}=Dd_s,
\qquad 0<|N|<2D.
\]

No denominator reduction enters this argument. On an ordinary source the two
weighted terms are odd integers, so their difference is even; the strict band
is impossible.

Equivalently, the potential \(V_s(x)=(h_sx-t)^2\) obeys

\[
V_{s+1}(x_{c_{s+1}})-V_s(x_{c_s})
=2(p_s-t)d_s-\alpha_s d_s^2.
\]

It decreases whenever \(d_s\) is a nonzero even integer and is unchanged
when that difference is zero. For two blocks one also has
\(p_0-p_1=(\alpha_0+\alpha_1)d_0/2\); the strict interval condition in
that case is exactly \(|d_0|<2\), while unequal fixed points mean
\(d_0\ne0\). This makes clear why the consumer alone is not a universal
nonzero-residual supplier.
