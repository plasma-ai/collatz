---
name: theory/g2_divergence/L4281_continuous_positive_integer_commutant/_proof
title: Continuous commutation gives a uniform finite window
desc: |
  Compactness makes the zeroth output bit depend on a uniform finite
  prefix; shift commutation propagates the same rule to every position.
tags: []
sources: []
created: 2026-10-26T08:49:52Z
updated: 2026-12-09T08:21:53Z
---

# Continuous commutation gives a uniform finite window

This is the author-recorded proof of
[[theory/g2_divergence/L4281_continuous_positive_integer_commutant/_index|L4281's continuous-commutant classification]].

Let \(\Sigma=\{0,1\}^{\mathbb N}\) have the product topology, and let
\(\sigma\) be its left shift. The parity construction in
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_proof|L4280's parity-conjugacy argument]]
gives inverse homeomorphisms \(Q:\mathbb Z_2\to\Sigma\) and \(\Phi\):
each specified prefix of length m corresponds to exactly one residue class
modulo \(2^m\). (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) In particular \(QT=\sigma Q\) and
\(T\Phi=\Phi\sigma\).

Suppose H satisfies the hypotheses. Put \(F=QH\Phi\). This map is
continuous on all of \(\Sigma\), and \(F\sigma=\sigma F\).
For every \(x\in\Sigma\), continuity of its zeroth output bit gives a
prefix cylinder containing x on which that bit is constant. The cylinders
cover the compact space \(\Sigma\), so finitely many suffice. Let k be
the maximum of 1 and their prefix lengths.

If x and y have the same first k bits, choose a cylinder of this finite
cover containing x. It also contains y, so \(F(x)_0=F(y)_0\). There is
therefore a well-defined rule \(f:\{0,1\}^k\to\{0,1\}\) with
\(F(x)_0=f(x_0,\ldots,x_{k-1})\). Commutation gives, for every t,

\[
F(x)_t=(\sigma^t F(x))_0=F(\sigma^t x)_0
      =f(x_t,\ldots,x_{t+k-1}).
\]

Thus \(F=f_\infty\) and \(H=\Phi f_\infty Q\). The hypothesis
\(H(B)\subseteq\mathbb Z_{>0}\) is precisely the preservation premise
of
[[theory/g2_divergence/L4280_finite_block_positive_integer_rigidity/_index|L4280, which identifies the rule as a projection]].
It follows that \(H=T^j\) for some \(0\le j<k\).

Conversely T is continuous on the even and odd clopen subsets of
\(\mathbb Z_2\), hence continuous on their union. Every forward iterate
commutes with T and preserves positive integers. This proves the converse.

The arithmetic premise is inherited from L4280 at tier 0; the compactness
reduction is also author-recorded. No positivity on a single specified orbit
has been substituted for positivity on B.
