---
name: theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_proof
desc: "All contiguous interval tests pass one fixed coefficient cap, while an exact nonconstant weighting of the same ordered blocks violates its full support bound."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# theory/models_computation/pair_trace/L7767_interval_dual_obstruction/_proof

***

For a fixed finite bank and cap $M$, multiply every block inequality by
$y_u\ge0$ and sum. The admissible potentials must supply

$$
g\le-aA-bB-\sum_P c_Pd_P-(\gamma_++\gamma_-)\ell.
$$

The maximum right side over the compact coefficient set in L7762 is
$MD(y)$. Indeed, $0\le a,b\le M$ give $M(-A)_+,M(-B)_+$.
Every feature permits $c_P\le M$, contributing $M(-d_P)_+$.
For a root feature the lower bound $-Mw_P$ adds $Mw_P(d_P)_+$.
For the plus features, choosing $\gamma_+\in[0,M]$ allows the
combined further payment
$\gamma_+(\sum_{U_+}(d_P)_+-\ell)$; maximizing gives its
positive part in $D$. The minus features work identically.
Unpriced features have no negative coefficient allowance.

The inequalities for all $y\ge0$ are also sufficient in this finite
problem. Let $\mathbf g$ be the vector of individual block gains, so
$g(y)=y\cdot\mathbf g$, and let $K$ be the compact convex image of
the coefficient set in the space of block payments. Feasibility means
$\mathbf g\in K-\mathbb R_{\ge0}^{13}$. This set is closed and convex.
If $\mathbf g$ is outside it, a separating hyperplane has a nonnegative normal
$y$ (otherwise the negative orthant makes its support infinite), and
$g(y)>\max_{v\in K}y\cdot v=MD(y)$.

All thirteen specified source-27 blocks are live.
For the root enclosures in the retained bank use
$w_P=2^{-10}\lfloor2^{10}\log_2(R/\rho_P)\rfloor$ when
$\rho_P<R$, and zero otherwise; zero-weight features are unpriced.
The comparison $2^A\le(R/\rho_P)^{1024}$ computes this weight
exactly.
The exact checker evaluates feature increments by integer polynomial
division and encloses logarithms with rational bounds.
For each of the $13\cdot14/2=91$ intervals it certifies $g\le3D$.
For the weights in the statement it certifies

$$
g>316/100,\qquad D<883/1000,\qquad g-3D>13/25.
$$

The last margin is checked directly, not inferred from the two
coarser displayed bounds. The only endpoint factor omitted by this bank
occurs at time 48 and has coefficient list
$(1,0,0,0,0,1,0,0,1)$. Its incoming and outgoing weights in the
counterexample are equal, both zero. Adding that factor therefore
does not repair this witness.

A layer-cake representation of $y$ by interval indicators does not
supply the missing implication. The support price is sublinear, so
$D(\sum_j y^{(j)})\le\sum_jD(y^{(j)})$. The interval estimates
bound the larger sum, not the price of the combined weighting.
