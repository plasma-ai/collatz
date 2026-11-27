---
name: theory/models_computation/pair_trace/L7552_normalized_source_trace/_proof
desc: "Proof of L7552: The normalized inverse-square trace has an exact positive-carry loss and a boundary equal to the sum of divergent-source completion weights."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7552_normalized_source_trace/_proof

***

## Source domination and exact transport

Set \(x_M(y)=T^M(y)\), \(A_M(y)=c_M(y)\). Positive affine carry gives
\(A_M(y)y\leq x_M(y)\). Since each positive integer source has exactly
one endpoint at each time,

\[
H_M=\sum_{y\geq1}\left(\frac{A_M(y)}{x_M(y)}\right)^2
 \leq\zeta(2),\qquad
\sum_{y>Y}\left(\frac{A_M(y)}{x_M(y)}\right)^2\leq\frac1Y. \tag{1}
\]

The ratio of a source's mass at the next time to its present mass is

\[
r(u)=\left(\frac{c(u)u}{T(u)}\right)^2
 =\begin{cases}1,&u\text{ even},\\
 (3u/(3u+1))^2,&u\text{ odd}.
 \end{cases}
\]

Push \(r(u)\mu_M(u)\) forward under the actual map. The two possible
positive predecessors of \(x\) are \(2x\) and, only if \(x=2\pmod3\),
\((2x-1)/3\). Thus

\[
\mu_{M+1}(x)=\mu_M(2x)+\mathbf1_{x=2\ (3)}
 \left(\frac{2x-1}{2x}\right)^2\mu_M((2x-1)/3). \tag{2}
\]

Absolute summability in (1) justifies summing (2). It gives

\[
H_M-H_{M+1}=\sum_{u\text{ odd}}\mu_M(u)
 \frac{6u+1}{(3u+1)^2}. \tag{3}
\]

Every odd input loses a strictly positive fraction, but the fraction
tends to zero with \(u\).

## Exact boundary by original source

The normalized completion \(L_M(y)=x_M(y)/A_M(y)\) increases from
\(y\), since even steps leave it unchanged and odd steps add a positive
term. Every positive orbit is either bounded and eventually periodic,
or tends to infinity. To see the latter dichotomy, an unbounded orbit
visiting a fixed finite set infinitely often would repeat a state and
then be eventually periodic, a contradiction.

On a positive cycle the affine return equation is \(x=Ax+B\), with
\(B>0\): a positive all-even cycle is impossible. Thus \(A<1\).
An eventually periodic source has clock tending to zero and
\(L_M(y)\to\infty\). On a divergent source,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the logarithmic reciprocal carry]],
so \(L_M(y)\to L(y)<\infty\). This use of L6000 has its recorded
author standing.

Apply dominated convergence in (1), with majorant \(1/y^2\):

\[
\lim_{M\to\infty}H_M
 =\sum_{y:\ T^M(y)\to\infty}\frac1{L(y)^2}. \tag{4}
\]

There is no residual mass supported only by sources moving to infinity.
A positive right side contains at least one fixed positive integer source.
It is zero exactly when no positive orbit diverges.

For a fixed finite endpoint set \(F\), a divergent source eventually
leaves \(F\). A bounded source's clock tends to zero, so its contribution
to \(\mu_M(F)\) tends to zero too. The same summable source domination
therefore proves \(\mu_M(F)\to0\) without assuming no divergence.

If the measures are uniformly tight, choose \(X\) so that their mass
above \(X\) is uniformly small and then use vanishing on
\(\{1,\ldots,X\}\) to conclude \(H_M\to0\). Conversely, if
\(H_M\to0\), all sufficiently late measures have small total mass;
the finite collection of earlier measures has a common small tail.
This proves the stated tightness equivalence.

## Why strict loss is not the missing inequality

For a hypothetical divergent source the product of its losses is
\(\prod_{j\geq0}r(x_j)=[y/L(y)]^2>0\). Strict loss alone therefore
cannot be substituted for absorption. In the control map \(U(y)=2y+1\)
with coefficient 2, the same normalization gives
\(U^M(y)=2^M(y+1)-1\) and
\(\lim H_M=\sum_{y\geq1}(y+1)^{-2}=\zeta(2)-1>0\).
For the ray \(D(y)=2y\), \(H_M=\zeta(2)\). Both have acyclic
positive integer orbits; the affine control also has strictly positive
carry at every step.

For \(3x-1\), the odd factor is \((3u/(3u-1))^2>1\). The cycle
\(5,7,10\) has clock \(9/8\) per turn and mass growth \(81/64\).
Thus (1) and substochasticity do not transfer with that sign. A
five-multiplier analogue of the algebra of (2) exists, but finite
completion for every divergent five-multiplier orbit is not supplied by
L6000; no five-multiplier equivalence is claimed here.

Finally (2) defines a positive substochastic operator \(K\) on
\(\ell^1\), so \(\|K^M\|\leq1\). Unit mass at \(2^M\) takes
\(M\) even steps, loses no mass, and gives equality. This moving initial
source is not a counterexample to strong decay from the single fixed
initial measure \(\mu_0(y)=1/y^2\). That decay, equivalently tightness,
is the open assertion in (4).

This proof is author-recorded. Finite-source trace checks verify (2)--(3)
with an explicit uniform omitted-source tail; they do not establish the
open limiting side of the equivalence.
