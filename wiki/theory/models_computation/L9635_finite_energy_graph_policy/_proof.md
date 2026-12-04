---
name: theory/models_computation/L9635_finite_energy_graph_policy/_proof
desc: "Exact derivation and scope of the claim."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9635_finite_energy_graph_policy/_proof

***

A represented closed walk supplies contiguous blocks and their successive
vertex weights. The weights telescope in the product of scaled multipliers,
so the total affine multiplier is below one and the word has a positive
conductor. Its affine constants are positive, hence its cyclic source is
positive. The common-point hypothesis is a strict intersection of the finitely
many open intervals on the walk. Nonconstant fixed points give exactly the
remaining hypothesis of [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633]]. Its selected edge has mass at
most \(2H\), height at most \(H\), and support two.

For the coverage bound, let a closed walk have \(m\) edges and total
\(K\) odd steps. Then \(K\le mk_*\), and

\[
\frac{3^K}{2^A}=\prod_{j=1}^m\lambda_j
=\prod_{j=1}^m\mu_j\le\mu_*^m.
\]

Taking logarithms gives the asserted inequality. Its right side grows linearly
with \(K\), while the thin-word surplus lies strictly between zero and one.
Thus no fixed finite graph with these strict contraction hypotheses covers
thin words of unbounded length.

## Explicit expanding-block policy

Let \(E=(1,2)\) and \(C=(2)\), with affine parameters
\((9/8,5/8)\) and \((3/4,1/4)\). Use edges
\(11\mathrel{\mathop{\longrightarrow}^{E}}9\),
\(9\mathrel{\mathop{\longrightarrow}^{E}}7\),
\(7\mathrel{\mathop{\longrightarrow}^{C}}9\), and
\(9\mathrel{\mathop{\longrightarrow}^{C}}11\), the vertex labels being
their weights. Their pairs \((p,\alpha)\) are

\[
(495/7,169/7),\quad(35,15),\quad(63,55),\quad(33,23).
\]

The joint interval is \((326/7,50)\), containing \(48\). Each nonempty
closed walk uses at least two distinct edges, and the four fixed points are
distinct. Thus every closed walk has a strict residual. Adjacent weights sum
to at most 20, so its mass is at most 20 and its height at most 11.
Arbitrary concatenations of the loops \(EC\) and \(EECC\) are examples.

This graph has \(\mu_*=27/28\) and \(k_*=2\). In particular
\((2^{65}/3^{41})^2<(28/27)^{41}\) excludes the thin \((41,65)\)
instance from its language, independently of any residue test. The finite
graph is an example of a constrained supplier, not universal coverage.
