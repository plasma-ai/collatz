---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations
title: "Signed relations among realized returns"
desc: "Exact ordered-return certificates, primitive cancellation, a small-rank supplier and the remaining fixed-seed supply gap."
tags: []
sources: []
created: 2026-10-26T07:15:24Z
updated: 2026-10-26T07:20:23Z
---

# Signed relations among realized returns

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/evidence/_index|evidence/]]: One deterministic exact entry point checks ordered histories, full primitive content, window lattices and control maps; all generated output is disposable.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/finite_tests|finite_tests]]: Rerunnable finite witnesses for signed returns, deep letters, full prefixes, integral completions and odd-saturated images; no fixed-seed asymptotic inference.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|supply]]: Fixed-row nonforcing, free-target integral completion, and the exact limitation of unrestricted odd-saturated images.

***

The target is [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]:
exclude a divergent positive integer orbit with cofinally shallow pd times.
The proposed supplier combines several realized returns with signed integer
weights, pulls the resulting form back to the original seed, and seeks
unbounded dyadic precision minus primitive logarithmic height. L528 is open.
All results recorded here are author standing, tier 0; none is an independently
examined solution or a strictly weaker keystone classification.

## Coordinates and the whole argument

For the shortcut map use z=x+1. A block of depth d, consisting of d odd
steps and one even step, satisfies

```text
2^(d+1) z' = 3^d z+2^d.
```

A word w has odd count O, length L and deposit E(w), with
`2^L z'=3^O z+E(w)` and
`E(uv)=3^(O_v)E(u)+2^(L_u)E(v)`.
An equal-parameter alphabet fixes P=3^O and Q=2^L but retains each
individual deposit. The two-letter calibration alphabet is
`0=23, 1=32`, with `(P,Q,e_0,e_1)=(243,128,172,136)`.

1. **Realized rows [GAP 1].** On one fixed positive divergent H2 orbit,
   obtain aligned windows with useful signed column relations at cofinal
   scales. Separate realizability of each word does not meet this condition.
   Arbitrary shallow-pd returns may have unbounded depths and gaps and need
   not admit this two-letter grouping.
2. **Certificate algebra, proved.**
   [[theory/g2_divergence/L4150_signed_return_certificates/_index|L4150]]
   turns a constant weighted deposit column into an exact integer linear
   form at the original seed. It includes every prefix, overlap and scalar
   content loss. Three distinct types already have signed relations, but
   one overlapping arrangement gives the zero polynomial identically.
3. **Useful primitive direction [GAP 2].** The forms must be nonzero at the
   actual seed and have unbounded precision minus primitive log height
   after complete pullback. A nonzero polynomial can still vanish at that
   seed. [[theory/g2_divergence/L4151_three_return_primitive_gain/_index|L4151]]
   proves useful gain for the conditional arrangement a^m b^m c^m, including
   deep return letters; it does not force that arrangement.
4. **A partial supplier, proved.**
   [[theory/g2_divergence/L4153_small_rank_return_repetition/_index|L4153]]
   supplies affordable repeated windows when the binary window rank r
   obeys `2^r<=2m`. The remaining rank range is open. Full rational rank
   alone does not even imply a monic integral completion, as
   [[theory/g2_divergence/L4154_full_rank_monic_window_completion/_index|L4154's index-two counterexample]]
   shows. Allowing a nonunit target coefficient repairs that counterexample,
   but a general weighted-height bound is missing.
5. **Integer contradiction, proved.**
   [[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014]]
   consumes any such nonzero original-seed forms: if
   `2^M | a z_0+b != 0`, then `M-log_2(|a|+|b|)<=log_2 z_0`.
   This is precisely where a single ordinary positive integer is used.

The [supply analysis](supply.md) states the failed implications, repairs and
remaining input. The [finite tests](finite_tests.md) include full original
prefixes and the two control maps. Their positive realizing seeds can change
with the tested precision; they are not evidence of cofinal occurrence on
one integer orbit.

## Relation to the existing return argument

[[theory/g2_divergence/L1020_complementary_return_certificates/_index|L1020's complementary-return construction]]
is the two-type comparison. Signed multitype cancellation enlarges that
construction but inherits its occurrence obligation.
[[theory/g2_divergence/L1021_raw_primitive_surplus_separation/_index|L1021's distinction between raw and primitive height]]
is essential: the explicit odd divisor in L4151 defeats a proposed raw-rate
obstruction. The periodic certificate used in L4153 is compatible with
[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019's full-prefix accounting]].
The unrestricted image calculation is an application of
[[theory/g2_divergence/L1015_order_image_odd_saturation/_index|L1015's existing odd-saturation theorem]],
not a new saturation theorem; the earlier
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/joint_images|joint-image analysis]]
already separates image rank from useful primitive height.

## Scope of the source tools

The [[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|Evertse--Schlickewei--Schmidt theorem]]
bounds nondegenerate solutions for a fixed number of variables and a fixed
finite-rank multiplicative group. It neither bounds where realized return
patterns first occur nor supplies the desired growing-row completion.
The [[../library/corvaja_zannier_2005_height_sunit_points/corollary_1|Corvaja--Zannier height result]]
has fixed-group and exceptional-set hypotheses; it supplies neither an
effective occurrence onset nor the needed one-orbit weighted-height estimate.
Neither source is used here as an unproved bridge across GAP 1 or GAP 2.

## Next link

The tested next mechanism is an alternative between affordable repetition
and a free-target integral lift with a small earlier weighted norm. Its
first tests include random and structured binary tapes, a rational-span
failure, and periodic matrices with growing least target multiplier.
The open task is a uniform theorem using the two legal base-three deposits
or actual shallow-return geometry. General rank, determinant and odd
saturation alone are insufficient inputs.
