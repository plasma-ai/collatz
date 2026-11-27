---
name: theory/models_computation/moving_scale_hubs/L8713_complete_pair_potential/_proof
title: Complete pair identity and tail bounds
desc: Absolute convergence and disjoint original source ranges give the scale identity without a termination premise.
created: 2026-10-28T00:18:24Z
updated: 2026-10-28T00:18:24Z
---

# Complete pair identity and tail bounds

Use the definitions on the [claim card](_index.md). For each finite integer
cutoff \(B\), an integer source below \(B\) either exits or repeats below
\(B\) in at most \(B-1\) transitions. A repeated state traps the orbit
below \(B\), so nonexistence of a first exit has a finite certificate.

The original cohort in \(K_{A,j}\) stays \(1\le n<A\) for every \(j\).
At most \(A-1\) sources survive at any height. Thus
\[
 0\le K_{A,j}\le(A-1)^2,\qquad
 E_A\le Q_A\le\frac{(A-1)^2}{1-t}=\frac{12}{7}(A-1)^2.
\]
This proves absolute convergence without asserting eventual absorption.
At height \(2^{j+1}A\), the two disjoint source ranges give
\[
 K_{2A,j}=\sum_f(L_j(f)+N_j(f))^2=K_{A,j+1}+D_{A,j}.
\]
Multiplication by \(t^j\) and summation yield
\[
 Q_{2A}=t^{-1}(Q_A-E_A)+B_A.
\]
Every later merger contributes its full cross term, including pairs involving
sources that crossed the new band directly. Actually absorbed sources
disappear at subsequent heights.

If \(s_J\) original sources remain at height \(2^J A\), every later surviving
source belongs to that set. Merging all of them and retaining them forever
gives at most \(s_J^2\) pairs per later level. Therefore
\[
 0\le Q_A-\sum_{j=0}^Jt^jK_{A,j}
 \le\frac{t^{J+1}s_J^2}{1-t}.
\]
Similarly, if \(l,n\) old and newborn sources remain at the last evaluated
birth level \(J\), their later contribution is at most \(2ln+n^2\) per level.
This gives the stated birth tail. Every survivor is an original integer.

## A linear-error finite truncation

For a birth sum through \(j=0,\ldots,J-1\), the unconditional tail is at most
\[
 \frac{12}{7}t^J(3A^2-2A).
\]
Choose the least integer \(J_{\rm lin}\) with
\(\mu^{J_{\rm lin}}\ge(36/7)A\). The remainder is at most \(A\), and
\[
 2^{J_{\rm lin}}A<2(36/7)^{\log_\mu2}A^{1+\log_\mu2}.
\]
An eventual bound \(B_A\le\mu E_A+KA\) is therefore equivalent, up to
adding one to \(K\), to that bound for this finite truncation. This pays
the remote tail; it does not prove the uniform arithmetic comparison.
