---
name: theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization/_proof
desc: "Complete author argument for native units and endpoint normalization."
tags: []
sources: []
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:01Z
---

# theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization/_proof

Let \(0\leq i\leq N\). Direct substitution into the shortcut update gives
\[
 2Y_{j+1}=mY_j+d_j,\qquad
 (m-1)d_j=c(mg_j-g_{j+1}).
\]
Thus each row in \(K\) satisfies
\[
 \sum_i a_i g_{b+t+1-i}=m\sum_i a_i g_{b+t-i}
 \quad(0\leq t<L).
\]
The endpoint functional is exactly \(m^L\Gamma\). Its norm on the weighted
unit ball is \(m^L/p_{\rm act}\), by homogeneity and symmetry.

The substitution \(z_i=a_i g_{b-i}\) gives
\[
 \Gamma=\sum_i z_i,\quad B_Y=\sum_i|z_i|n_{b-i},\quad
 \sum_i c\epsilon_{b+t-i}m^{E_{b+t-i}-E_{b-i}}z_i=0,
 \qquad E_j=j-S_j.
\]
The original integer rows correspond to the diagonal lattice
\(\bigoplus_i g_{b-i}\mathbb Z\) in this rational kernel. Every rational
vector scales into that lattice. The normalized linear program has rational
data and a rational optimum: introduce the positive and negative parts of
each coordinate and use a minimizing face, which exists because all weights
are positive. Clearing its entire denominator and then its integer content
does not change the homogeneous ratio. This is also the finite equality
provided by [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_index|L8202's equality of rational and integer directional optima]].

In the constant-unit replay the functional at both ends is \(\sum_i a_i\);
its norm is \(1/p_{\rm twin}\). This proves the stated comparison, including
the factor \(m^L\). Replay means
\(2\widetilde Y_{j+1}=m\widetilde Y_j+c\epsilon_j\); it need not be integral
and its digits need not be endogenous. Positivity and a nonzero functional
are explicit hypotheses on this comparison.

Finally, compare the two weighted sums on each feasible vector, then take
their minima. This proves the weight inequality without any arithmetic or
asymptotic assumption.

For the native positive \(3x+1\) update, \(C_j=(2/3)^jY_j\) is increasing.
Replacing \(Y_j\) in a finite window by \(C_b(3/2)^j\) therefore changes the
price between the minimum and maximum of \(C_b/C_j\) on that window. A finite
limit \(C_\infty\), if separately established, gives a source-dependent
constant; convergence of the factor to one requires every window index to
tend to infinity. No bounded absolute error for the ordinary states follows.

All these are finite or explicitly conditional assertions. The endpoint
normalization and weight comparison apply to the actual signed and quinary
controls too; they do not supply a uniform native price estimate.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|shared evidence]] retains the exact inputs, complete affine banks and scoped controls. It neither certifies an infinite exclusion nor raises the author standing.
