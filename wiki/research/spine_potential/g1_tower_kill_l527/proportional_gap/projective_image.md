---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image
desc: Exact odd saturation removes odd image-index costs; the required independent-pair margin is equivalent to irrationality of the compatible bank.
tags: []
sources: []
created: 2026-10-27T21:50:00Z
updated: 2026-10-27T21:50:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/projective_image

***

## Integral lifts and replacement of the residue guard

Let $I_h$ be the actual integral source image with common precision
$K_h$, $J_h=\det I_h$, and $j_h=v_2(J_h)$. Its odd saturation is

$$I_h^{(2)}=(I_h\otimes\mathbb Z_2)\cap\mathbb Z^2
=I_h+2^{j_h}\mathbb Z^2,\quad \det I_h^{(2)}=2^{j_h}.$$

Every $u\in I_h^{(2)}$ has the actual integral lift
$(J_h/2^{j_h})u\in I_h$. Its full coefficient content gains exactly
that odd factor, so its primitive polynomial and complete norm agree
with those of $u$. Its dyadic precision is still $K_h$ before
primitive division.
[[theory/g1_tower/L3681_proportional_gap_odd_saturation/_index|L3681 proves this cancellation and its source-integrality justification]].

The original fixed ternary bad lattice has odd index and the same
odd saturation. Its counting argument therefore disappears. Use two
independent polynomials at the same precision instead: at most one
can vanish at a proposed fixed integer $M$. Both complete coefficient
norms must be paid. Exact Gauss reduction certifies the first and
second Euclidean minima, and independence survives primitive division.

## Exact finite pairs

The evidence first constructs the seven-column source image, then its
odd saturation. Bank digits enter only the independent evaluation
replay. The stored pairs span the complete saturated lattice; their
integral odd lifts, determinant, full content and reduction inequalities
are checked exactly.

| $h$ | Canonical $K_h$ | $j_h$ | $\log_2\lambda_2(I_h)$ | $\log_2\lambda_2(I_h^{(2)})$ | Integral pair margin | Saturated pair margin |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 1083 | 1084 | 784.6048 | 545.3804 | 297 | 537 |
| 10 | 2378 | 2379 | 1633.4581 | 1190.1971 | 744 | 1187 |

The displayed logarithms are approximate. Each margin is the smaller
of the pair's exact lower values minus the bit length of its complete
primitive coefficient one-norm. At $h=6$, the $3x-1$ control has
the same saturated margin $537$; the $5x+1$ chart has $540$, against
$182$ in the integral image. These finite facts give no cofinal estimate.

## Exact remaining gap

[[theory/g1_tower/L3678_proportional_gap_index_certificate/_index|L3678 supplies bounded dyadic excess]]:
$K_h\le j_h\le K_h+23$. Thus, for
$L_K(\rho)=\{(u,v)\in\mathbb Z^2:u\rho+v\equiv0\pmod{2^K}\}$,

$$2^{23}L_{K_h}(\rho)\subset I_h^{(2)}\subset L_{K_h}(\rho).$$

[[theory/g1_tower/L3683_proportional_gap_second_minimum/_index|L3683 identifies the ordinary condition exactly]]:

$$K_h-\log_2\lambda_2(I_h^{(2)})
=\log_2\lambda_1(I_h^{(2)})+O(1).$$

An unbounded cofinal pair margin is equivalent to irrationality of
this compatible dyadic bank. If the bank is irrational, bounded
integer vectors cannot survive arbitrarily high precision. If it is
rational, a fixed annihilator times $2^{23}$ remains in every image.
This is a stronger sufficient goal than excluding positive integers;
no strictness relative to the tape target has been established.

The index-only shortcut is false: for a fixed integer $M$,
$2\langle(1,-M),(0,2^{K-1})\rangle$ has precision $K$, common
content two, index $2^{K+1}$ and a bounded first minimum. Its second
minimum is comparable to $2^K$. This countermodel does not refute
the actual source's irrationality.

**Open next link:** exploit the moving source recurrence to force
ordinary escape, or construct a dyadic irrationality argument for
the actual bank. The direct transfer of the odd-place weighted
isometry fails: $q$ is not a dyadic unit; already $x-1$ and
$qx-1$ have different Gauss valuations. A quadratic weight absorbs
the transform but loses multiplicativity, so the root-product proof
does not transfer. These exact failures leave stronger source estimates
open. The original INDEX* plus Q-SHAPE route and the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/real_slope|real-slope existence criterion]]
remain alternatives with distinct gaps.

All assertions have author standing. The same positive integer must
realize every prefix; changing realizers or replacing the bank by a
real theta value supplies no contradiction. Both cyclic controls have
rational banks and fail the cofinal pair condition. The fixed growing
tape, other $X_c$ words and L527 remain unresolved.
