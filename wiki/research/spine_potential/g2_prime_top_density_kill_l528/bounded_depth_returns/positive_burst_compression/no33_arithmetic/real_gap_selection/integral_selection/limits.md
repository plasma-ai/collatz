---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/limits
title: "Exact failures and the repairs they leave open"
desc: "Affine lifts, fixed circuit modules and generic Toeplitz bounds have distinct obstructions; direct integral selection remains open."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Exact failures and the repairs they leave open

***

The [current sketch](_index.md) uses the following failures only at their
stated scope. Every proposed repair was tested before being retained.

## A short quotient need not have a short integral lift

For $K\ge1$, let

$$M=\mathbb Z(2K,1,0)+\mathbb Z(K,0,1)\subset\mathbb Z^3$$

and project to the last coordinate. This lattice is saturated, with
primitive normal $(1,-2K,-K)$, and its image is all $\mathbb Z$. The
kernel is $\mathbb Z(2K,1,0)$, so the squared covolume of the orthogonal
quotient is

$$\frac{1+5K^2}{1+4K^2}\le\frac54.$$

Every integral lift of the image value one nevertheless has first
coordinate $K+2Kj$ and norm at least $K$. Thus even a unit image and
bounded quotient volume do not supply a cheap affine lift. The example
does not have the binary-ramp coefficient matrix. Repair requires
structure of that matrix, not another generic projection estimate.

## A reduction output is not a minimum

Primitive consecutive circuits can have small coefficients but a costly
polynomial index. Unrestricted rational weak-Popov reduction and integral
clearing give the following specified outputs at $n=12$:

| Word | Maximum degree | Coefficient bit length | Original surplus, below the next integer |
| --- | ---: | ---: | ---: |
| Center defect | 324 | 10343 | -9571 |
| Absolute Thue--Morse | 395 | 980 | -424 |

Restricting leading-term quotients to $\mathbb Z_{(3)}$ repairs the
coefficient growth in these tests:

| Word | Maximum degree | Coefficient bit length | Certified original margin | Remaining pivot collisions |
| --- | ---: | ---: | ---: | ---: |
| Center defect | 326 | 176 | greater than 600 | 2 |
| Absolute Thue--Morse | 395 | 94 | greater than 475 | 0 |

The two center collisions have no admissible degree-decreasing quotient
in that reduction order. This does not prove that all local reductions
fail. The optional reconstruction in the evidence owner specifies both
orders and charges the final denominators.

Both reductions stay in the same polynomial module. At order $24$,
[[theory/models_computation/burst_compression/L9952_staircase_degree_floor_paid_integer_span/_index|the staircase degree-sum invariant is 63448]],
so this module cannot satisfy the coefficient-degree certificate at that
order. This is an invariant of the module, not of the chosen elimination.
Actual evaluated cancellation and cofinal orders remain outside its scope.

Saturation at $Y=0$ does not repair the tested raw staircase families:
for $n=4,8,12$, center and Thue--Morse, their constant rows already have
full rational rank. The free-minor lowest coefficients are respectively
$-1,-1,-1$ for the center and $1,-32,1$ for Thue--Morse. There is no
$Y$ factor to remove. Other polynomial factors or new rows are needed.

The degree obstruction is repaired finitely by leaving that polynomial
module: L9952's original integer families at the same order $24$ are paid.
No membership in the evaluated staircase sublattice is asserted.

## Enlarging the circuit module does not yet control height

Adjoin the full Cramer families from the shifted origin block and from
columns $n,\ldots,2n-1$. After each leading cancellation, divide the
actual common integer polynomial gcd exactly. These divisions can enlarge
the module, so the staircase invariant alone does not refute this repair.
The specified height brake is $4096$ coefficient bits:

| Word and reduction at $n=8$ | Cancellations | Nonconstant divisions | Largest coefficient bits at brake | Best retained full-family margin |
| --- | ---: | ---: | ---: | ---: |
| Center, local at three | 572 | 8 | 4464 | greater than 489 |
| Center, unrestricted | 5213 | 5 | 4244 | greater than 489 |
| Absolute Thue--Morse, local at three | 644 | 1 | 5094 | greater than 390 |

All retained families have direct equation, rank and price checks.
Primitive division is valid, but this specified reduction reaches its
height brake before giving a uniform height theorem. No impossibility
claim for a different enlarged-module construction follows.

## Certificate failure and existence failure are different

A blind family at $n=7$, center defect, degree cutoff $80$, has full
rank at $8/9$ and margin greater than $360$, but its exact low index
valuation at two is $3$. A blind family at $n=8$, center defect, cutoff
$88$, has full rank and margin greater than $518$, but its exact leading
index valuation at three is $3$. The first defeats automatic low-valuation
certification for that family; the second defeats automatic leading
certification. Their other certificate can succeed. These examples do
not refute existence of a different small certified family.

Selecting the boundary property from the entire integral coefficient
body yields full constant or leading families at $n=4,6,7,8$, all
retained and fully priced. The stronger actual-image obstruction is
[[theory/models_computation/burst_compression/L9951_origin_index_eight_repair/_index|the index-eight example]]: no constant-independent
family modulo two exists at degree $56$ there. A leading-independent
family modulo three is paid already at degree $56$; degree $57$ repairs
the origin image. This does not imply a universal one-degree repair.

The rational degree profile $(7,8,9,9,14)$ and mod-two profile
$(5,9,9,9,14)$ for $00110011001$ refute full modular rank stability.
The actual origin image is nevertheless unit already at degree $14$:
the retained constant determinant is one. Full modular lifting is thus
unnecessary. [[theory/models_computation/burst_compression/L9950_filtered_boundary_and_origin_index/_index|The filtered formulas]] identify
exactly the smaller missing obstruction and leave representative height
as a separate obligation.

## Direct integral selection needs the actual arithmetic

[[theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_index|The positive log-concave Toeplitz family]] has
$\lambda_3=K^3(K-1)+1$ and entry height $K^3$ in fixed dimension.
It defeats a generic factor-times-entry-height estimate. It does not obey
$A_{i,k}=8^{\Phi(i-k)}9^{e_i-\Phi(i-k)}$ or the binary increment
law. The direct supplier L9954 remains unrefuted; its order-24 first test
is paid. The next input is a structural bound on these actual integral
directions, rather than a larger census or an inference from a covolume
product to its largest factor.
