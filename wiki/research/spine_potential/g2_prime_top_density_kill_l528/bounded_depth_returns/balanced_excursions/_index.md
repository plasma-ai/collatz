---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions
title: Balanced excursions and original-seed height
desc: Primitive periodic certificates exclude explicit unbounded-excursion tapes; exact countermodels
  keep the general-H2 supply and minimum-transfer gaps visible.
tags: []
sources: []
created: '2026-10-26T05:52:49Z'
updated: 2026-10-26T06:17:07Z
---

# Balanced excursions and original-seed height

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/evidence/_index|evidence/]]: Integer and rational checks of complete prefix forms, gcds, mismatch precision, pd anchors, minima and the specified surplus bounds.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/one_bank_limit|one_bank_limit]]: An all-stage upper bound below 16 for fully primitive 110-continuation forms on the four-deep-block tape has a strictly limited scope.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/balanced_excursions/seed_height|seed_height]]: A complete gcd-nine calculation compares original-seed surplus with the real height at a shallow plateau, with bounded additive loss.

***

The target is
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528: no divergent positive integer orbit has a bounded-depth pd subsequence]].
The complete return identity is `2^t z_t=3^O_t z_0+E_t`, with z=x+1.
A certificate is useful only after its full original prefix is included,
its complete content is divided, and its value is nonzero at the same
seed on the indices having high precision relative to height.

**Standing.** The three linked results are author-recorded proofs,
tier 0. The whole L528 target remains open. Finite positive completions
of increasing tape prefixes are different integers, not one infinite
integer orbit. No independent whole-statement review is asserted.

## The whole argument and the remaining interface

Assume one positive integer n has a divergent H2 orbit. H2 means cofinal
pd times with depth at most one finite V, where
`d_t=v_2(T^t(n)+1)` and `3d_(t+s)-2s<=3d_t` at a pd time.

1. Induce on all shallow pd anchors, retaining arbitrary interiors.
   Literal affine composition retains both endpoints and every ordered
   even deposit. This return identity is proved directly.
2. Retain the unique two-adic seed as the same n. With
   `P_t=3^O_t/2^t` and the nonnegative normalized x-coordinate deposit
   S_t, `T^t(n)=P_t(n+S_t)`. Thus actual divergence is equivalent to
   `P_t(1+S_t)->infinity` for this one fixed positive integer.
3. **[GAP 1: aligned primitive supplier.]** Supply integral forms
   `A_j(n+1)+B_j` with exact or guaranteed precision M_j,
   nonzero on the same indices where
   `M_j-log_2(|A_j|+|B_j|)->infinity`. No all-H2 structural theorem
   presently supplies this assertion.
4. The consumer is the ordinary-integer inequality
   `2^M_j<=|A_j(n+1)+B_j|<=(n+1)(|A_j|+|B_j|)`. It contradicts
   unbounded surplus. This is where the fixed positive integer enters.

[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 identifies the unrestricted certificate condition as a seed-exclusion equivalence]].
Restricted to hypothetical positive divergent H2 seeds, any sufficient
supplier is likewise equivalent to L528 by the consumer and vacuity.
That is not a prohibition on proving a structural supplier. A formal
rational-exclusion statement has broader scope; no converse or strict
weakening is inferred. No weaker-keystone classification is claimed.

The tools proposed at the open link are exact affine pullback, primitive
gcd division, periodic continuation and joint order-lattice reduction.
The following results show both actual success and precise limits of
three concrete choices, without replacing the open coverage theorem.

## What the explicit constructions establish

[[theory/g2_divergence/L4900_balanced_excursion_two_period_supply/_index|L4900 supplies primitive same-seed forms for arbitrary positive deep multiplicities]].
Its stages are `(1^D_j 0)^k_j (110)^r_j 0^e_j`, with D_j=j+8,
r_j=D_j+1 and stage multiplier in [4/3,8/3). Shallow-period forms
suffice when k_j<=2 infinitely often; deep-period forms suffice when
k_j>=4 infinitely often; a rotation estimate handles eventual k_j=3.
Every resulting two-adic seed is irrational. The preceding shortcut
time can be quadratic while useful repetition length is only linear:
[the actual prefix-height comparison](seed_height.md) explains the saving.

[The shallow bank alone](one_bank_limit.md) has surplus below 16 on
the four-deep-block tape, even after complete gcd division. The deep
bank nevertheless proves that tape irrational. A bound for one family
of forms cannot be promoted to a supplier-wide obstruction.

[[theory/g2_divergence/L4901_formal_tail_minimum_transfer_failures/_index|L4901 separates shallow pd anchors from both ordinary and weighted future minima]].
The weights `z_t^3(3/2)^max_(u>=0)(3d_(t+u)-2u)` do not repair the
formal transfer. Both countermodels have divergent positive auxiliary
real trajectories and cofinal depth-two pd anchors, while their future
minimum depths tend to infinity. Their irrationality makes the missing
integer-realizability premise explicit.

[[theory/g2_divergence/L4902_three_period_banks_slow_depth_limit/_index|L4902 bounds three specified fully primitive banks on slower-depth excursions]].
Here depths grow like sqrt(j), whereas the full prefix log-height is
at least a positive multiple of j. Complete contents 1,3,9 make every
one of these three surpluses less than 16 and eventually negative.
Other cuts, other periods, multi-stage forms and determinants remain
outside the bound. Rationality of these tapes is not decided.

## Failure log and possible repair

The tail-minimum projection is false on formal H2 tapes; it would need
an integer-specific bridge or separate shallow and minimum endpoint
banks. The weighted projection is false for the same reason after a
second deep excursion terminates its constant-weight segment.

The one-bank extension is false and is repaired by L4900's second
bank. The three-bank slow-depth extension is false at exactly the
specified cuts and forms. A repair must collect precision across an
increasing number of stages, find different primitive cancellation,
or prove that one positive integer cannot enter the slow-depth regime.
A possible first test is to pull an increasing joint row bank through
the whole prefix and check both its primitive height and its evaluation
at the same seed; a short kernel vector that vanishes there is not a
certificate. This remains an open research suggestion.

The other whole-target routes remain separate. Primitive Hankel
nonvanishing does not bound primitive height. Complementary-return
identities do not force actual occurrence. P5 switch control does not
classify all scale-dependent boundary hits or transfer to all H2.
[[theory/g2_divergence/L4100_good_root_boundary_reduction/_index|L4100 reduces full-boundary exclusion to a future bound at each good root's actual scale]].
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101 realizes every fixed past-prefix and compatible finite future in every local boundary class]],
so fixed-window separation cannot supply that estimate; its roots vary
with the prescribed data, and it asserts no full boundary hit.
Inverse search is complete only conditional on a smaller ancestor
existing; it does not establish that existence on the infinite tail.
[[theory/g2_divergence/L4200_first_arrival_side_branch/_index|L4200 identifies the side basin through which a first arrival must pass]],
without asserting that it meets the smaller seeds.
[[theory/g2_divergence/L4201_capped_early_arrival_obstruction/_index|L4201 gives a complete depth-two control with thirteen pd times and no early smaller ancestor]],
so a divergence-specific existence argument cannot be replaced by an
early-arrival rule for every shallow orbit.

## Controls and evidence

Real convergence is used only for a coefficient-height bound with its
endpoint term retained. No equality between real and two-adic limits is
assumed. In the 3x-1 periodic control the appropriate fixed-point form
can vanish, so a nonzero consumer cannot be applied. On the same
base-three-balanced words the 5x+1 multiplier has an extra factor
(5/3)^O_t, invalidating the needed linear prefix-height bound.

The [evidence account](evidence/_index.md) states exact finite ranges,
ordinary-integer prefix lifts, arithmetic, commands and limitations.
Its generated outputs are disposable and are never inputs to a check.
