---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence
title: "Supplier-boundary evidence"
desc: "Exact transitions, algebraic intersections, literal minimum-history witnesses and a polynomial formal tape with a positive finite lift."
tags: []
sources: []
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# Supplier-boundary evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/main.py

The same checks stay active under python -O. Runtime is normally
under a minute. The default reconstructs all inputs and writes
optional reports only under ignored output/. Cached reports are
never evidence.

- first_tests.py checks normalized identities, one-counter controls,
  the unit-13 third-depth defect, 6840 literal affine steps across
  three maps, thirteen reset increments and pointwise long-clock
  examples. Its separate spaced formal tape has 62 depth-three
  anchors over 245065 bits; it is not an integer orbit.
- rational_cover.py computes exact exceptional intersections and
  killing words for B=0, B=A-1, B=A^2, B=-1/(A+2), including both
  controls. The 215 sampled start states per map supplement the proof.
- minimum_half.py checks 2500 first-gap mergers, 2097 next-depth
  inequalities and seven minimum-history examples through N=101.
  The extra even-ancestor powers 0..24 are a finite guard test.
- algebraic_cover.py computes the generic graph of six curves and
  checks ordinary lifts, zero-cycle weights and the vertical boundary.
- polynomial_tape.py checks 103831 finite literal parity steps, 32
  formal anchors, integer multiplier bounds, forced source bits and
  a positive lift divisible by three. That lift is not an infinite realizer.
- assets/closed_machines.json retains positive block closures,
  replayed without rerunning a bounded search. Closure caps return
  no conclusion on overflow.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] and
[[theory/g2_divergence/L4537_selectable_monotone_reset_equivalence/_index|L4537]],
[[theory/g2_divergence/L4538_bounded_mean_transport_coasting/_index|L4538]],
[[theory/g2_divergence/L4539_finite_algebraic_transport_rigidity/_index|L4539]],
[[theory/g2_divergence/L4540_depth_deletion_minimum_prefix/_index|L4540]] and
[[theory/g2_divergence/L4541_formal_polynomial_h2_tape/_index|L4541]]
state the proof obligations and the finite tests' limits.
