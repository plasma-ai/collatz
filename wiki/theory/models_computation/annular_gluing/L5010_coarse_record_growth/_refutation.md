---
name: theory/models_computation/annular_gluing/L5010_coarse_record_growth/_refutation
title: "An exact positive-integer counterexample"
desc: "The endpoint gain is 539 in a 270-step window, exceeding both the proposed coarse rate and the exact worst-state margin."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# An exact positive-integer counterexample

***

For \(m=52832768957887423\) and \(c=8\), exact iteration gives

| Quantity | Value |
| --- | --- |
| Shifted window length \(T\) | 270 |
| Valuation sum \(A_T\) | 450 |
| Shifted valuation budget | 450 |
| Endpoint \(n_T\) | 12082146563 |
| Initial \(\lambda_8(m)\) | 595 |
| Endpoint \(\lambda_8(n_T)\) | 504 |
| Scaled initial defect \(10X_8(m)\) | 35 |
| Endpoint anchored maximum \(\mu_T\) | 1134 |

Thus \(\mu_T-\mu_0=539\) and

\[
7\cdot539=3773>2700=10T.
\]

Even the slightly weaker candidate
\(\mu_T-\mu_0\le10\delta_0T\), where
\(\delta_0=19/10-\log_2(10/3)\), fails: the exact comparison
\(10^{25}>3^{25}2^{43}\) implies \(\delta_0<9/50\), and
\(5\cdot539>9\cdot270\).

The true endpoint rank nevertheless decreases:

\[
12082146563^{10}2^{504}
<52832768957887423^{10}2^{595}.
\]

The ranks have 839 and 1151 bits respectively. The evidence regenerates
the actual path, the finite maxima, their comparison, and the affine
carry identity. The witness refutes only the stated coarse supplier.
