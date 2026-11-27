---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/literal_block_targets
title: "Two additional ordinary-source block exclusions"
desc: "The 9/8 and 2187/2048 literal word classes have separate source prices and explicit generalized Z-set implications."
tags: []
sources: []
created: 2026-10-28T20:30:00Z
updated: 2026-10-28T20:30:00Z
---

# Two additional ordinary-source block exclusions

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|..]]

***

The following targets remain open and are necessary for L528:

- $\mathrm{GE}_{9/8}$: no positive ordinary shortcut orbit has an infinite
  parity tape in $\{110,101\}^{\mathbb N}$.
- $\mathrm{GE}_{2187/2048}$: no positive ordinary shortcut orbit has an infinite
  parity tape in $\{11110111000,11110110100\}^{\mathbb N}$.

Neither is replaced by the exact-power family or by the original
[[theory/g2_divergence/L4792_ordinary_binary_macro_exclusion/_index|GE_bin]]
with multiplier 243/128. The arguments here are author derivations. They do
not import an unexamined source theorem or settle either exclusion.

## Literal dictionaries and guards

Let $e=0$ for the first word in each displayed pair and $e=1$ for the second.
Direct composition of the shortcut map gives

$$
8u'=9u+5+2e,\qquad 2048u'=2187u+2363+128e.
$$

The respective ordinary-source normalizations are

$$
y=(u+5)/2,\quad 8y'=9y+e;
\qquad y=(u+17)/128,\quad 2048y'=2187y+e.
$$

The first division is exact because macro anchors are odd. For the second,
$2363=139\cdot17$, and the actual affine equation modulo 128 gives
$128\mid u+17$. The following actual macro supplies the same division at
its next endpoint. Infinite literal paths supply every such guard.
Conversely, an infinite positive normalized path grows without bound, so
$u=2y-5$ or $u=128y-17$ is positive after a finite prefix. The affine
identities then recover the exact prescribed parities: final integrality
forces every earlier dyadic division, since subsequent odd multipliers
cannot clear an earlier power-of-two denominator. The first wrong parity
would produce precisely such a denominator.

Each macro anchor grows, and every intermediate position has a positive
fixed affine comparison with that anchor, so the full path diverges.
Including joins, odd runs have length at most three and four respectively.
Thus every depth $d_n=v_2(u_n+1)$ is bounded by three or four. For any
starting index $N$, maximize $3d_{N+j}-2j$ over $j\ge0$; the maximum
exists since the expression tends to minus infinity. Its maximizing time
is pd under the corpus convention. This yields cofinal bounded-depth pd times,
so

$$
\mathrm{L528}\Longrightarrow\mathrm{GE}_{9/8}\quad\hbox{and}\quad
\mathrm{L528}\Longrightarrow\mathrm{GE}_{2187/2048}.
$$

The finite replay reconstructs all 256 eight-macro words for each alphabet,
keeping a ninth actual macro as guard. It checks every parity, every exact
normalization and every depth in the first eight macros. These 512 changing
finite originals are not one infinite orbit.

## Separate coefficient prices

For one fixed ordinary source the balanced two-row consumer at $m=2h$ is
$b^m\le(ay_0+1)a^{m/2}C$. The following are sufficient **open supplier
requirements**, not available coefficient bounds:

| target | proposed bound | ratio of paid upper price to $b^m$ |
| --- | --- | --- |
| $\mathrm{GE}_{9/8}$ | $C\le2^m$ | $(9y_0+1)(3/4)^m$ |
| $\mathrm{GE}_{2187/2048}$ | $C\le32^m$ | $(2187y_0+1)(2187/4096)^{m/2}$ |

The ratios tend to zero if those bounds hold at unbounded balanced orders
on the same original path. The general sufficient exponential base is
below $b/\sqrt a$. The original $8^m$ supplier at 243/128 supplies neither
new bound automatically. The one-row prime-certified alternative applies
with $p=3$ and $c=1$ or $1/139$ respectively, retaining the same $y_0$.
Its finite first tests are recorded in [prime rows](prime_rows.md); its
height estimate remains open. Each universal contradictory supplier is
logically equivalent to its own exclusion by the consumer and vacuity,
with no independent strict-keystone ruling.

## Published problem family and precise directions

For clarity define

$$
Z_{p/q}(0,1/q)=\{\xi>0:0\le\{\xi(p/q)^n\}<1/q\ \text{for all }n\ge0\}.
$$

This is an instance of the generalized sets defined by
[[../library/flatto_lagarias_pollington_1995_fractional_parts/_index|Flatto, Lagarias and Pollington]],
*On the range of fractional parts $\{\xi(p/q)^n\}$*, Acta Arithmetica
70(2) (1995), 125–147, p. 126, display (1.4), DOI
10.4064/aa-70-2-125-147. Only the definition is used.

For $1<p/q<2$, write $n_k=\lfloor\xi(p/q)^k\rfloor$ and let $\rho_k$
be the fractional part. Then

$$
qn_{k+1}-pn_k=p\rho_k-q\rho_{k+1}\in\mathbb Z\cap(-1,2)=\{0,1\}.
$$

The ordinary $n_k$ eventually grow arbitrarily large. Discard a finite
prefix and apply the literal dictionaries. Therefore the author-derived
implications are

$$
\begin{aligned}
Z_{9/8}(0,1/8)\ne\varnothing&\Longrightarrow
\text{an infinite positive }\{110,101\}\text{ orbit},\\
Z_{2187/2048}(0,1/2048)\ne\varnothing&\Longrightarrow
\text{an infinite positive }\{11110111000,11110110100\}\text{ orbit}.
\end{aligned}
$$

By contraposition each literal exclusion implies emptiness of its stated
set. No converse is established. Whether these exact instances have separate
published recognition as open problems is not certified here; the publication
identifies the problem family, not the new arithmetic arrows.

The ambient implication is Collatz convergence $\Rightarrow$ L528
$\Rightarrow$ each of these literal exclusions and GE_bin. The published
ambient problem is in
[[../library/lagarias_1985_generalizations/_index|Lagarias's survey]],
American Mathematical Monthly 92(1) (1985), 3–23, pp. 4–5,
DOI 10.2307/2322189. The macro arrows are proved here, not attributed to that survey.

For an implication in either direction with the **classical** Mahler 3/2
Z-number problem: none known here. Its definition is in
[[../library/mahler_1968_powers_three_halves/_index|Mahler's 1968 paper]],
Journal of the Australian Mathematical Society 8 (1968), 313–321,
definition (1), DOI 10.1017/S1446788700005371. Different multipliers,
intervals and literal cosets cannot be identified by resemblance.
