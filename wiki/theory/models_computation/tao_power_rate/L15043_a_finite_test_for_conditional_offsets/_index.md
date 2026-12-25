---
name: theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets
desc: |
  A finite test at roots of unity decides the equal
  entropy case for arbitrary allowed words with a common
  count at each label.
tags: []
sources: []
id: L15043
statement: |
  Use independent labels D with common finite law. Given
  all labels choose independently and uniformly among N_D
  distinct words of length t having r_D ones, with r_D>0
  of positive probability. Let R_D=3^r_D/N_D. For the offset
  on Z_3 in L15032, E ln R_D<0 gives a conditional L^2
  density f almost surely and, for a>0, E ||f||_2^(2a)
  is finite iff E R_D^a<1. Otherwise the conditional law
  is almost surely singular, except if R_D=1 always and
  the finite polynomial test below gives a bounded density.
  [map: Syracuse offset]
status: proved
tier: 0
depends_on: [L14301, L15032]
created: 2026-12-24T21:17:15Z
updated: 2026-12-24T21:17:15Z
---

# theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15043_a_finite_test_for_conditional_offsets/_proof|_proof]]: Rescale the within-label differences in the path estimate.
At equality, repeated labels force a divisibility test.

***

**The law at equality depends on which positions are allowed.**

## Statement

Use independent labels with the same law of finite support.
Each label $D$ specifies a set $\mathcal A_D$ of $N_D$ distinct
binary words of length $t$, each with $r_D$ ones. Given the
labels choose words independently and uniformly within these
sets. Assume $\Pr(r_D>0)>0$. With $s_j$ the positions of
ones in the concatenation, consider the conditional law of

$$
                      X=\sum_j 3^{j-1}2^{-s_j}\in\mathbb Z_3.
$$

Its densities are relative to Haar probability. Put
$R_D=3^{r_D}/N_D$. If $\mathbb E\ln R_D<0$, the law has a
square integrable density almost surely. For every $\alpha>0$
the moment $\mathbb E\|f\|_2^{2\alpha}$ is then finite exactly
when $\mathbb E R_D^\alpha<1$. If the logarithmic mean is
nonnegative the law is singular almost surely except possibly
when $N_D=3^{r_D}$ for every label.

In this last case set $C(w)=\sum_{i=1}^{r_D}3^{i-1}2^{t-u_i}$
for local one positions $u_i$. Form
$A_D(z)=\sum_{w\in\mathcal A_D}z^{C(w)}$. Take $H\ge0$
with $2\cdot3^H>\max C(w)$. Mark all nonpositive integers.
In increasing order through $H+t$ mark $h>0$ if some label
with $r_D>0$ has $h-r_D$ marked and $A_D$ nonzero at a
primitive root of order $3^h$. If there is no mark above
$H$, almost surely the conditional density is constant on
each ball of depth $H$. Otherwise the conditional law is
almost surely singular.

## Standing

**Dependency roles.** L15032 gives the path argument at
exact counts and the entropy tests for the full word sets.
The proof modifies that argument for arbitrary subsets.
L14301 supplies the collision bound on the original words
in the stationary part. The test at equality uses no
assumption on the unrestricted Collatz trajectories.

## How to verify

Read `ph_mask_test`, `ph_chosen_sets` and `ph_paired_pressure`
in `paper/parts/p04_backward_tree/prescribed_histories.tex`.
The label revealed at a date can specify more than the count.
Use the entire label for the Fourier factor and the count
alone for the change of scale.

## Roadmap

No proof obligations remain for this test.
