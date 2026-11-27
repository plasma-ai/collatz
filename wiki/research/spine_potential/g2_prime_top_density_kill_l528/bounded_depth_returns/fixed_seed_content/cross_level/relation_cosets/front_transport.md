---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/front_transport
title: Successive deletion and the exact original-source weight
desc: |
  Telescoping deletion indices, primitive prefix transport, ordered branch directions and exact failures of local minor charges.
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T22:11:59Z
---

# Successive deletion and the exact original-source weight

**Standing.** Author-recorded identities and counterexamples. The
height selection on one divergent positive H2 source remains open.

## What successive deletion actually pays

Take a chronological comb $\tau_0<\cdots<\tau_{m-1}$ whose adjacent
two-adic contacts strictly increase. For $0\le j\le m-3$, let
$B_j=(\tau_j,\ldots,\tau_{m-1})$, always normalized at the same
$N=\tau_{m-1}$. Let $d_j$ be its positive genuine multiplier and
$g_j$ its value-difference gcd. The latest-coefficient argument makes
each $d_j$ odd and nonzero. For $j<m-3$,
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|the singleton coordinate formula]]
gives

$$
q_j=\frac{g_{j+1}d_{j+1}}{g_jd_j},\qquad
I_j=\frac{d_{j+1}}{d_j}=\frac{q_j}{\gcd(q_j,r_j)}.
\tag{1}
$$

Both $g_j\mid g_{j+1}$ and $d_j\mid d_{j+1}$. A genuine class
with multiplier $u d_j$ can omit its first cut exactly when
$q_j\mid ur_j$, equivalently $I_j\mid u$. Sufficiency uses the
whole singleton-coordinate ideal of the formal kernel, not a rational
nullspace. In particular

$$
\prod_{j<a}q_j=\frac{g_ad_a}{g_0d_0},\qquad
\prod_{j<a}I_j=\frac{d_a}{d_0}.
\tag{2}
$$

The terminal minor is uncontrolled; these are identities, not a finite
budget bound.

Re-rooting at $t=\tau_j$ changes no actual value or balanced coefficient.
If $\widetilde d_j$ is the generator using relative prefixes, then

$$
d_j=3^{O_{\tau_j}}\widetilde d_j,\qquad
\frac{I_j}{3^{O_{\tau_{j+1}}-O_{\tau_j}}}
=\frac{\widetilde d_{j+1}}{\widetilde d_j}.
\tag{3}
$$

Indeed every first-coordinate relative prefix coefficient gains the
common factor $3^{O_t}$. The coefficient lattice, its formal kernel,
$g,q$ and the singleton residue class modulo $q$ are unchanged.
The [calibration family](calibration.md) has $I=9^m$, but the
intervening prefix multiplier is also $9^m$; its normalized ratio is one.
Its full all-prime content remains relevant and is not discarded.

An actual source-28 chain illustrates residual changes after removing
this automatic factor:

| Remaining cuts begin at | $d_j$ | $g_j$ | $\widetilde d_j$ |
| --- | --- | --- | --- |
| 7 in $(7,11,14,36,42,59)$ | 729 | 2 | 1 |
| 11 | 6561 | 4 | 1 |
| 14 | 14703201 | 16 | 249 |
| 36 | 314985471580701351 | 96 | 123919 |

## The exact functional after moving the front

At the same coefficient vector $c$, let $(U,V)$ be its full relative
image at a fixed shift. Original-prefix composition gives exactly

$$
\operatorname{image}_{0}(c)=(A_tU,E_tU+2^tV).
$$

Divide $(U,V)$ by its complete local content to get a primitive
$(u,v)$, and put $L=uz_t+v$. For $L\ne0$,
[[theory/g2_divergence/L4311_primitive_prefix_pullback/_index|L4311]]
then gives the original-source ratio

$$
\mathcal Q_0(u,v)=
\frac{3^{\min(O_t,v_3(L))}2^{v_2(L)}}
 {P_t|u|+|R_tu+v|}.
\tag{4}
$$

The three-primary term is evaluation-dependent. No prime other than
two or three is gained solely by this pullback, but the local image
may already have arbitrary other content. A zero $L$ pulls back to
the vanishing source form and is excluded. The source-704 example in
L4311 amplifies the local ratio by 448, so replacing (4) by the
unweighted local height loses a real effect.

## Ordered directions do not order the affine minors

The branch direction has slope
$\beta_s=C_s-1/(2P_s)$. Direct branch substitution proves

$$
\beta_{s+1}-\beta_s=
\begin{cases}1/(6P_s),&\mathrm{bit}_s=1,\\
1/(2P_s),&\mathrm{bit}_s=0.
\end{cases}
\tag{5}
$$

Once a zero has occurred, $\beta_s\ge0$. Its direction ratio is then
$\Lambda_s=(z_0+\beta_s)/(1+\beta_s)$ and strictly decreases.
Equivalently, for a nonempty interval of length $\ell$, multiplier
$3^r$ and deposit $e$,

$$
\det\begin{pmatrix}2A_s&2A_t\\2E_s-2^s&2E_t-2^t\end{pmatrix}
=2A_s2^s(2e+3^r-2^\ell)>0.
\tag{6}
$$

Iterating (5) proves positivity for any binary word, without a growth
rate. But the three-column affine minors $(1,z_t,P_t)$ used in (1)
have both signs even at increasing, globally shallow-pd values:

| Source | Cuts | Values | Affine determinant |
| --- | --- | --- | --- |
| 28 | $(5,6,9)$ | $(72,108,122)$ | $-81/128$ |
| 28 | $(5,11,15)$ | $(72,92,156)$ | $8343/8192$ |

All listed depths are at most three. Thus the direct sign implication
needed for a positive-minor charge is false. Selecting a convex
subsequence would require new occurrence and span control.

Nor does a remaining triple necessarily have a small normalized
generator. The globally-pd comb $(5,45,63)$ on source 28 has

$$
\frac{\widetilde d}{2^{63-5}}
=\frac{79039792883235371887}{288230376151711744}>274.
$$

This refutes $\widetilde d\le3^V2^{\rm span}$ for these triples
at $V=3$. It proves nothing universal about four-cut generators.

For control branches $pz/2$ and $(z+\sigma)/2$, the slope is
$C-\sigma/((p-1)P)$ and its increment is
$\sigma(p-2)/((p-1)Pp^{\rm bit})$. The determinant counterpart of
(6) is

$$
(p-1)A_s2^s\{(p-1)e+\sigma(p^r-2^\ell)\},
$$

with sign $\sigma$ for these controls. Positive ordering also holds
for $5x+1$, whose shift is $z=3x+1\equiv1\pmod3$. The different
prefix growth and integer lattice must remain in any attempted supplier.

## The remaining link

[[theory/g2_divergence/L4312_normalized_deletion_local_charge/_index|L4312's convergent family]]
keeps the normalized ratio in (3) equal to 249 while even the reciprocal
cost of its entire fixed prefix tends to zero. Hence removing the
automatic multiplier does not make a uniform local charge valid.
Fixed-source divergence, a source-dependent initial allowance or a
nonlocal quantity lies outside this counterfamily, but no such bound
has been supplied here.

The [two-failure construction](balanced_forks/_index.md) retains the
same genuine coefficient vector and both original weights. Joint
images and source-factor deflation on the source-28 comb and the
cofactor-95 bank supply scoped controls. Actual balanced pd forks have
an explicit first internal correction, and bounded raw-row mixtures
can improve their complete ratios. The construction and its actual
occurrence are explicit; a useful-height selection estimate remains
open. Free two-row saturation includes every primitive direction and
does not replace that missing estimate.

[Finite evidence](evidence/_index.md) checks 34 re-rooted banks,
29 deletions, 470 complete image transports and 9024 nonzero primitive
pullbacks, as well as 2700 actual and 1530 arbitrary-word ordered
direction tests. The written identities, rather than the finite census,
state what is proved.
