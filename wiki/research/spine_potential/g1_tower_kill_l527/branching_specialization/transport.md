---
name: research/spine_potential/g1_tower_kill_l527/branching_specialization/transport
title: "Complete transport and the source interfaces"
desc: "Exact full-word affine transport, paid shifted pullbacks, and growing Thue-Morse branches, with the unprovided hypotheses of existing value theorems."
tags: []
sources: []
created: 2026-10-28T02:49:22Z
updated: 2026-10-28T06:36:10Z
---

# Complete transport and the source interfaces

***

Put $q=2/3$ and parse the complete infinite word as
$\prod_{j\ge0}1^{d_j}0^{g_j}$, with $d_j,g_j\ge1$.
Write $S_J=\sum_{j<J}d_j$, $G_J=\sum_{j<J}g_j$ and

$$f_J(x)=1+\sum_{i=1}^J2^{G_{i-1}}(2^{g_{i-1}}-1)x^{S_i}.$$

The full source is the coefficientwise limit $f$. Define

$$\phi_j(F)=1-x^{d_j}+2^{g_j}x^{d_j}F.$$

A direct induction gives

$$\phi_0\circ\cdots\circ\phi_{J-1}(F)
 =f_J(x)+2^{G_J}x^{S_J}(F-1). \tag{1}$$

For the actual start values $y_j$, $-y_j=\phi_j(-y_{j+1})$ at $q$.
If $w_j=(y_j+1)/2^{d_j}$, then

$$2^{g_j+d_{j+1}}w_{j+1}=3^{d_j}w_j+2^{g_j}-1.$$

These identities use every run, with no automatic grammar. Passing to
the dyadic tail proves $f(q)=-x_0$ for the original $x_0=y_0$, since
the remainder is a growing power of two times an integer. The
[[theory/g1_tower/L3509_critical_height_source_cost/_proof|critical-growth argument]]
uses positivity and the divergent orbit's $o(S)$ accumulated logarithmic
error to give $G_J\le\log_2(3/2)S_J+o(S_J)$. Hence
$\log_2\max_{i\le L}\max(1,f_iq^i)=o(L)$ and $F_L=2^{o(L)}$.
This bound is not a real-convergence theorem.

## Exact cost of shifting

Let $\eta_J$ be the tail source bank and $\eta=f(q)$. For an integer
form $A\eta_J-B$, (1) gives, with $t=S_J+G_J$,

$$2^t(A\eta_J-B)=3^{S_J}A\eta-3^{S_J}Af_J(q)+2^t(A-B). \tag{2}$$

The coefficients on the right are integers and must all be paid.
The leading contact/cost deficit is
$(\log_23-1)S_J-G_J$. Replacing it by $(\log_23-1)S_J$ requires
$G_J=o(S_J)$, true in a strict ramp and not assumed for arbitrary H1.
Affine dependence is not a proof that every tail operation is useless.
For $g_j=1$ and $K=\sum_{j\ge0}2^jx^{S_j}$, one has
$f=(K+1)/2$, so $K(q)=-2x_0-1$. A change of chart must keep this bank
conversion; $K(q)$ is not $-x_0$.

## Growing Thue–Morse branches

Let $\epsilon_n=(-1)^{\tau(n)}$ and
$\Psi(X,Y)=\sum_{n\ge0}\epsilon_nX^{n^2}Y^n$. Reindexing $n=4m+j$
uses $\epsilon_{4m+j}=\epsilon_m\epsilon_j$ and gives

$$\Psi(X,Y)=\sum_{j=0}^3\epsilon_jX^{j^2}Y^j
 \Psi(X^{16},X^{8j}Y^4). \tag{3}$$

Thus the two-level transforms are exactly
$(X^{16},X^{8j}Y^4)$ for $j=0,1,2,3$. Iterating $h$ times gives
$4^h$ branches
$(X^{16^h},X^{2\cdot4^h r}Y^{4^h})$, $0\le r<4^h$, with weights
$\epsilon_rX^{r^2}Y^r$. These formal identities do not assert joint
value independence or a finite-system specialization theorem.
The complete-word cocycle (1), not a presumed grammar, is the corresponding
arbitrary-H1 transport.

The [[research/spine_potential/g1_tower_kill_l527/branching_specialization/quadratic_contact|complete quadratic branch accounting]]
expands all six TM components at growing depth, paying their ordinary
coefficient norms, polynomial denominators and summed point heights.
It leaves specialized nonvanishing and joint conjugate-norm control
open; these do not follow from the transport identity.

## Published interfaces and their exact limits

[[../library/adamczewski_faverjon_2020_multivariate_mahler/_index|Adamczewski–Faverjon]]
provides a comparison, not a premise here. Final-main Definition 3.1
requires a finite vector under one monomial transformation and an
invertible rational coefficient matrix; its value statements also require
their regularity and admissibility assumptions. The separately identified
addendum's Theorem A.1 has its own multiplicative-independence hypotheses
for the stated complex functions. A growing noncommuting family evaluated
dyadically has not been put under these hypotheses.

[[../library/wang_xu_2006_padic_transcendence_measures_mahler/_index|Wang–Xu's
printed theorem on page 464]] requires a supplied scalar equation
$P(z,f(z),f(z^d))=0$, transcendence over $\mathbb C_p(z)$,
nondegeneracy at every iterated point, and both displayed degree
inequalities. Those inputs have not been established for the complete
source. No conclusion of that theorem is imported.

The linear closure exclusions L3233/L3234 and the pairwise formal
independence in L3507 have their stated scope. They neither provide
joint specialized independence nor rule out every growing nonlinear
encoding. In particular a unique least-valued coefficient argument for
a linear scalar equation does not automatically cover convolution terms
of a nonlinear scalar equation.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/scope_and_failures|whole-source scope restrictions]]
and [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|paid image construction]]
remain applicable at their explicit hypotheses. The new obligation is to
construct useful specialized arithmetic from the complete coefficients,
not to erase those restrictions by changing vocabulary.
