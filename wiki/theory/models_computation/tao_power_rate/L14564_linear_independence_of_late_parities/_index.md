---
name: theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities
desc: |
  For a fixed finite family of distinct affine maps with
  slopes powers of three and intercepts in Z[1/3], all
  sufficiently late parity functions and one are linearly
  independent, even across distinct dates.
tags: []
sources: []
id: L14564
statement: |
  On Z[1/3] take T(x)=x/2 for even numerator and
  T(x)=(3x+1)/2 for odd numerator in lowest terms.
  Let e_j(x) be the parity of T^j x in {0,1}. Fix a
  finite list of pairwise distinct maps alpha_i(x)=3^a_i x+I_i
  with a_i in Z and I_i in Z[1/3]. There exists J such that
  the constant 1 and all functions n->e_j(alpha_i(n)) for the
  listed maps and all j>=J are linearly independent over R(n) on
  the positive integers, even allowing exceptions of density
  zero. Each relation uses a finite fixed set of indices and
  dates with fixed rational function coefficients.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14563]
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:56:29Z
---

# theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities/_proof|_proof]]: A prefix exposing a singleton reduces any relation on one
date to two remaining maps. Their relative affine map has
an iterate reversing the observed parity. Taking the
difference at the last date separates the dates.

***

On $\mathbb Z[1/3]$ use the shortcut map $T(x)=x/2$ for
even numerator, $T(x)=(3x+1)/2$ for odd numerator in
lowest terms. Let $e_j(x)$ be the parity of $T^j x$.
Fix finitely many distinct maps $\alpha_i(x)=3^{a_i}x+I_i$
with integer exponents and $I_i\in\mathbb Z[1/3]$.

For some $J$ depending on the family, the constant one and
all the functions $n\mapsto e_j(\alpha_i(n))$, $j\ge J$, are
linearly independent over $\mathbb R(n)$ on positive integers,
even with exceptions of density zero.

The statement concerns linear relations. It does not imply
statistical independence. A common prefix can make two paths agree forever.
At early dates there can be linear identities, for example
$e_0(n)+e_0(n+1)=1$. Only the fair part of [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]] is used.

## Standing

Proved at tier 0 by the argument on binary residues. The [proof](_proof.md) gives the derivation.
No verification record for a higher tier is filed.

**Dependency roles.**
Only the fair part of [[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]] is needed. Apply its singleton
assertion to each sublist of maps with nonzero coefficients.

## How to verify

On a prefix with two groups, square the relative affine
map. Check the valuation after each squaring and then use
the last parity to separate the dates. For polynomial
coefficients restrict to each class of the common period.

## Roadmap

The assertion concerns linear dependence as functions of the
input. No further step is required for the stated conclusion.
