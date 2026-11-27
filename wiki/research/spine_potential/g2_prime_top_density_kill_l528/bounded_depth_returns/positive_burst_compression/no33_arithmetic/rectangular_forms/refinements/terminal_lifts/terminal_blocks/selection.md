---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/terminal_blocks/selection
title: "Arithmetic selection and tested repairs"
desc: "Coordinate contents, a corner parity obstruction, an explicit repair, and the exact dual class still needing a height bound."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# Arithmetic selection and tested repairs

***

## Filtration and the choice of support

For any saturated support lattice, the image-ideal calculation in [[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|the terminal parity proof]] gives
$\alpha=\min_k(3u_{n+1-k}+\mu_k)-\mu$ and $\beta=\mu_f-\mu$.
If $d$ is an odd common denominator for $f=m_{n+1}$ and
$g=\gcd(df(\Lambda))$, then $\psi=df/g\pmod2$ is nonzero.
Every odd member satisfies $\delta(r)\le\beta-\alpha$; there is no
associated height assertion.

The equality $\alpha=\beta$ fails on some adaptive supports.
Index a local word by $M-2n+1,\ldots,M+n$. At $n=2$, word $010010$,
columns $\{0,3,4\}$, the primitive kernel vector has $a=3$, tail valuation
12 and excess 9. At $n=5$, word $000010101000000$, columns
$\{0,4,5,6,7,8,9,10\}$, the lattice has $\alpha=6$, $\beta=12$.
Its three reduced rows have excesses $12,6,6$. These do not refute weighted
nonvanishing, whose threshold is 265 in the latter case.

Terminal contiguous supports repair this local equality uniformly at orders
divisible by three. All 512 local words at $n=3$ recheck the resulting
character. Exact Thue--Morse and period-ten examples at $n=24$ have paid odd
vectors with 2000 and 1893 bits, below the 11046-bit budget. None is a
cofinal theorem.

## Coordinate contents retain a residual geometry

Let $g_k=\gcd\{r_k:r\in\Lambda\}$ on nonzero coordinates and write
$\Lambda=\operatorname{diag}(g_k)\Gamma$. This is an exact lattice
identity; $\Gamma=\ker_{\mathbb Z}(A\operatorname{diag}(g_k))$.
Every prime in the contents remains.

An integral rank-$b$ lattice $\Gamma$ has a basis of sup norm at most
$b\det\Gamma$. Choose a largest absolute coordinate minor $\Delta$ of
a basis. It satisfies $\Delta\le\det\Gamma$. Projecting to those
coordinates and taking HNF gives basis entries at most $\Delta$.
Cramer's rule expresses each remaining coordinate with coefficients at
most one, because the chosen minor was largest. Lifting proves the bound.
Some basis member is odd for any nonzero character. Therefore

$$b\max_k g_k\det\Gamma\le R_n$$

is a sufficient odd-class price. It is not a uniform estimate for these
matrices. At $n=18$ its base-two logarithm is about 8871.218 for
Thue--Morse and 8236.988 for period ten, above the budget 6214.226.
At $n=24$ the residual covolume alone has logarithms 19008.079 and
17395.058, above the entire budget 11045.047. The zero word also fails
this sufficient test at $n=24$ although it has explicit paid vectors.
The evidence compares exact squared integer inequalities; displayed logs
are descriptive. The failure concerns this covolume estimate, not the
actual odd minimum.

## A parity obstruction with a fully priced repair

Set all bits to zero except $\epsilon_{M+b-2}=1$. Only the last-row,
first-column entry of the terminal block changes. The Gaussian subspace
with $r_c=0$ survives and has dimension $b-1$, but all its integer vectors
have $r_{c+n}$ even. Indeed on support $c+1,\ldots,2n$ the first $n$
columns give the minimum valuation at offset $h-1$. Deleting its final
pivot $c+n$ raises the minimum assignment cost by at least
$u_{h-2}-u_{h-1}>0$. The coordinate image-ideal formula gives the parity.

Thus numerous independent Gaussian directions do not automatically escape
the selected class. This is a parity statement, not an evaluation-rank
counterexample: even members may have zero weighted excess at higher levels.

[[theory/models_computation/burst_compression/L4487_paid_corner_defect/_index|An explicit Gaussian factor and one residual equation repair the defect]] with full bound $2^{2n}9^{2n^2+2n+1}\le R_n$. The formula is uniform
in order and is checked without using lattice reduction, including $n=96$.
It does not say arbitrary words have cofinal one-defect windows.

The direct growing-packet extension is false on the smallest support:
[[theory/models_computation/burst_compression/L4488_smallest_support_price/_index|the length-24 alternating packet at order 48]] needs 54239
bits where the budget has 44171. One additional coordinate and joint
saturation give a paid 29286-bit odd vector; three additional coordinates
give a 16903-bit odd vector. These are the same packet and original local
rows. Their full denominators and primitive cores are retained. Adaptive
support is therefore a tested live repair, with no proved uniform price.

## The dual price

For the terminal lattice in its Euclidean span, let

$$D_\psi=\{y:2\langle y,r\rangle\in\mathbb Z,
 2\langle y,r\rangle\equiv\psi(r)\pmod2\ (r\in\Lambda)\}.$$

This is one coset of the dual lattice, not the whole dual lattice.
[[theory/models_computation/burst_compression/L4489_parity_coset_transference/_index|Transference bounds its shortest norm against the shortest odd vector]] by $1/2\le\rho_\psi\mu_\psi\le2^{b/2-1}$.
The open sufficient inequality is [[theory/models_computation/burst_compression/L4490_cofinal_dual_parity_price/_index|$\mu_\psi\ge2^{-16n^2}$ cofinally for each fixed word]].

If $K$ is an integral row basis and $G=KK^t$, every twisted dual squared
norm has the form $a^t\operatorname{adj}(G)a/(4\det G)$ for an integer
vector $a$ in the specified parity class. Positivity of its integral
numerator gives only $\mu_\psi\ge1/(2\det\Lambda)$, a cubic-cost bound
here. Discarding the residual geometry after removing coordinate contents
has the same defect. A better numerator estimate or an explicit primal
construction is still needed.

Finite exact certificates test both sides. An odd vector $r$ and
$y\in D_\psi$ give $\|r'\|_\infty\ge1/(2\|y\|_1)$ for every odd
$r'$. At terminal $n=24$ the Thue--Morse upper/lower logarithms are
1999.382486/1997.230030; period ten gives 1892.462686/1890.871667.
The upper bound is within a factor five of the lower bound, checked as
an exact rational inequality. The displayed $y$ is not asserted shortest.
The odd $r$ also supplies $\mu_\psi\ge1/(2\|r\|_2)$; neither finite
bracket proves a cofinal estimate.

The next arithmetic construction keeps the parity class while eliminating
the Gaussian part, retaining all residual equations and their denominators.
The one-defect formula and the packet's added-coordinate repair are footholds.
An alternative may use higher filtered even classes with small excess;
requiring the particular lowest odd class is sufficient, not necessary.
