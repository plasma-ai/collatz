---
name: theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level
desc: |
  The level and integer intercept of two reflected shortcut
  trajectories mix at a sharp linear time, uniformly over
  the allowed starting intercepts.
tags: []
sources: []
id: L14123
statement: |
  For shortcut T(2n)=n, T(2n+1)=3n+2 start the reflected
  pair at (k,A_0), k positive. From (d,A) use a fresh fair bit b,
  e=(A-b) mod 2, d'=d+e-b and A'=(3^e A+e+3^(d') b)/2.
  Kill at level zero. Let theta=log_2 3 and gamma=1-theta/2.
  Assume the finite-place rational Subspace Theorem.
  Fix lambda>=0. As k tends to infinity with h/k tending to
  C>max(theta,lambda/gamma), uniformly for positive integers
  A_0<=3^k 2^(lambda k), the whole state law at h is within
  o(1) in total variation of the discrete Gaussian mixture
  of the real and ternary rows below. For 0<C below this
  threshold the worst distance tends to one. At equality
  with h rounded to the nearest integer to Ck it stays
  bounded away from zero. At the intersection of both
  boundaries its lower limit is at least 7/8.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13756, L13786, L13793, L13794, L14102, L14121]
created: 2026-12-19T16:22:20Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14123_mixing_at_a_fixed_reflected_level/_proof|_proof]]: Keep sparse binary observations while comparing the ternary
digits, then couple the terminal states.

***

**Two restrictions determine the mixing time.** There must
be enough fresh bits to cover the possible intercepts.
Also the contribution of the starting intercept to the
scaled real coordinate must have time to decay. With a
fixed proportional margin these restrictions suffice.

## The experiment

For the shortcut map $\mathcal T(2n)=n$,
$\mathcal T(2n+1)=3n+2$, consider states $(d,A)$ with
positive integer coordinates. At each step choose a fresh
fair bit $b$ and set
$$
 e=(A-b)\bmod 2,\qquad d'=d+e-b,\qquad
 A'=(3^e A+e+3^{d'}b)/2.
$$
Kill at level zero, keeping a separate cemetery state.
Write $P$ for this transition. The two parity streams
come from $X=A-3^d Y$ and $Y$ on uniform binary periods,
with $e$ on $X$ and $b$ on $Y$. The updated relation is
$\mathcal T X=A'-3^{d'}\mathcal T Y$.

Let $\theta=\log_2 3$, $\gamma=1-\theta/2$.
For independent gaps with masses $2^{-g}$, $g=1,2,\ldots$,
let $H_i$ be their partial sums. Use the same series
$$
                 \sum_{i\ge1}3^{i-1}2^{-H_i}
$$
to define the left-continuous real density $f$ of [[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
and the ternary weights $R_u$ of [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]].
Thus $R_u(A)$ is $3^u$ times the probability of residue
$A\bmod 3^u$, using just the first $u$ terms in that
residue. The model uses the two marginal laws.

## The comparison

Start at $(k,A_0)$ and put $u=\lfloor\sqrt k\rfloor$.
On each level $k/2\le d\le 2k$, let $\nu_d$ be the
probability on the positive integers obtained by normalizing
$$
                    3^{-d} R_u(A) f(A/3^d).
$$
For $h>0$ set $q_h(d)=(\pi h)^{-1/2}\exp(-(d-k)^2/h)$.
Let $M_{k,h}$ have these weights normalized on the same
levels, with conditional law $\nu_d$ there.

Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
Fix $\lambda\ge0$, take integer $h$ with $h/k\to C>0$,
and write
$$
  D_{k,h}=\sup_{1\le A_0\le3^k2^{\lambda k}}
     d_{\rm TV}\big(P^h((k,A_0),\cdot),M_{k,h}\big),
  \qquad C_*=\max(\theta,\lambda/\gamma).
$$
Total variation is the supremum over events. As $k\to\infty$,
$$
 D_{k,h}\longrightarrow
 \begin{cases}
  0 & C>C_*,\\
  1 & C<C_*.
 \end{cases}                                                     \tag{1}
$$
At $h$ a nearest integer to $C_* k$, the lower limit is
at least $1/2$, and at least $7/8$ if $\lambda=\gamma\theta$.
There is no assertion of a full transition profile.

Above the threshold, (1) controls every joint test on
the level, $A/3^d$ and the digits of $A$, including
a real interval chosen as a function of those digits.
Both laws use the **same integer** for all these observations.
For example, $A\bmod 3^d$ already determines the fractional
part of $A/3^d$. The comparison gives absolute errors.
It gives no uniform conditional estimate at a prescribed
point or on events of vanishing probability. It does not
retain the whole initial binary stream.

## Roadmap

The comparison gives absolute errors. Conditioning on rare
events would require further control.

## Proof guide

Section 1 gives the balance of the rows. Section 2 uses
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]] to count moves and gives the lower bounds.
Sections 3 to 5 extend the character estimates of
[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|L13793]] to allow binary observations. The spacing
estimate permits different earlier characters even when
only later characters are retained. Section 6 uses the
projection argument of [[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]. Section 7 uses
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744]] and the common-input comparisons of
[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]] §1. Only the pair comparisons from
the latter proof are needed. The smoothing and cube
hypotheses of its component theorem are not assumed.
