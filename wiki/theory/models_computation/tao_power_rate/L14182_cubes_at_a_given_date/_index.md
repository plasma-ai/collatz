---
name: theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date
desc: |
  For any centered bounded observation of the site after k
  steps, every fixed Gowers norm of order at least two
  decays at a power rate. The order k^(-1/8) is sharp
  in dimensions two and three.
tags: []
sources:
  - "A. Vael, All-order Gowers dissipation, rStation 386, version 1, Theorems 2 and 3 and section 7"
  - "W. T. Gowers, A new proof of Szemeredi's theorem (2001)"
id: L14182
statement: |
  On the 2-adic integers with Haar probability take
  T(2x)=x and T(2x+1)=3x+2. For each integer s>=2 the
  Gowers U^s norm of g composed with T^k is at most
  C_s k^(-1/max(8,2^s)), for every k>=1 and every
  measurable complex g of mean zero with |g|<=1. At s=2,3
  the supremum over g is comparable to k^(-1/8).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L14135]
created: 2026-12-22T21:34:47Z
updated: 2026-12-22T21:34:47Z
---

# theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date/_proof|_proof]]: Use agreement of two paths to bound each frequency
band. Select four vertices and group the cube by three
coordinates to gain a power of the original norm.

***

**A centered observation of modulus at most one loses
correlation on additive cubes at a uniform rate.**

## Statement

On the $2$-adic integers with Haar probability take
$T(2x)=x$ and $T(2x+1)=3x+2$. Let $\mathcal C$ denote complex
conjugation. For integer $s\ge2$ take independent Haar
$x,h_1,\ldots,h_s$ and put
$$
 \|f\|_{U^s}^{2^s}=\mathbb E
 \prod_{\omega\in\{0,1\}^s}\mathcal C^{|\omega|}
                        f(x+\omega\cdot h).
$$
For $k\ge1$ and measurable $g$ with $|g|\le1$, $\int g=0$,
$$
 \|g\circ T^k\|_{U^s}\ll_s k^{-\eta_s},
 \qquad \eta_s=1/\max(8,2^s).
$$
For $s=2,3$ the supremum over $g$ has order $k^{-1/8}$.

## What it says

The observation can change with the date and can use arbitrarily
many binary digits. For fixed nonzero integer rows $a_i$, no two
proportional, take $x$ Haar on $\mathbb Z_2^d$ and
$L_i(x)=a_i\cdot x+b_i$ with $b_i\in\mathbb Z_2$. For $l\ge3$
measurable observations of modulus at most one with arbitrary
means, at integer times $k_i\ge1$,
$$
 \left|\mathbb E\prod_{i=1}^l g_i(T^{k_i}L_i(x))
       -\prod_{i=1}^l\int g_i\right|
       \ll_{a_1,\ldots,a_l}(\min_i k_i)^{-2\eta_{l-1}}.
$$
This includes an arithmetic progression with independent Haar
first term and difference. For real polynomial phases on integer
intervals see `cube_real_twists` in the paper.

## What it does not give

The sharpness assertion permits the observation to read more
digits as $k$ grows. At higher orders there is no matching
lower bound here. A test of eventual membership in the basin of
a point is a different observation.

## Standing

Proved, tier 0. The [proof](_proof.md) uses the pair lemma of the
paper and a cube estimate. [Vael, Theorems 2 and 3](https://rstation.ai/problems/collatz/papers/386)
gives the lower bound at orders two and three and a logarithmic
upper bound at order three.

## How to verify

Read `cube_given_date`, `cube_band_power` and `cube_dyadic_forms`
in `paper/parts/p02_two_starts/uniformity.tex`. Check that changing
$x$ to $3x$ gives a lower bound for the multiplier difference
where the two frequencies do not wrap. Use $x+1$ for the
high end. In the lower bound take the modulus large enough
for the fixed $k$ before summing over frequencies.

## Roadmap

The uniform power bounds and sharp orders two and three are proved.
