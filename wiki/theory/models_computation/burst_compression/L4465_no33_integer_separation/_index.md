---
name: theory/models_computation/burst_compression/L4465_no33_integer_separation
title: "Ordinary integer separation for no-33 P5 words"
desc: "The exact least-source cylinder problem retains the ordinary integer quantifier left unresolved by formal tapes."
tags: []
sources: []
id: L4465
statement: |
  Let M(r) be the minimum positive odd residue (2^L-E)*(3^N)^(-1) modulo
  2^(L+1), over all length-r depth words in {2,3} with no consecutive 3
  entries and their signed P5 deposits E, lengths L=sum(k+1), N=sum k. Then
  M(r) tends to infinity. Equivalently, no positive ordinary integer realizes
  an infinite complete P5 itinerary having no consecutive depth-three bursts.
status: open
depends_on: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T23:16:45Z
---

# Ordinary integer separation for no-33 P5 words

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4465_no33_integer_separation/cylinders|cylinders]]: Finite least-source minima are exact, but their required unboundedness remains unproved.

[[theory/models_computation/burst_compression/L4465_no33_integer_separation/periodic_case|periodic_case]]: One fixed ordinary integer cannot support infinite repetition of an expanding P5 word.

***

**Statement.** Let M(r) be the minimum positive odd residue (2^L-E)*(3^N)^(-1) modulo 2^(L+1), over all length-r depth words in {2,3} with no consecutive 3 entries and their signed P5 deposits E, lengths L=sum(k+1), N=sum k. Then M(r) tends to infinity. Equivalently, no positive ordinary integer realizes an infinite complete P5 itinerary having no consecutive depth-three bursts.

**Standing.** Open. No verification tier is asserted.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

## Roadmap

Prove arithmetic separation for arbitrary run sequences. The
[[theory/models_computation/burst_compression/L4467_no33_accelerated_series/_index|accelerated-series equivalence]]
retains one ordinary source and every successor guard. The
[[theory/models_computation/burst_compression/L4468_paid_ramp_window_certificate/_index|paid ramp-window certificate]]
excludes eventual ramps and a specified sparse aperiodic class. General
aperiodic separation remains open; the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/_index|arithmetic sketch]] records the remaining short-selection and coverage gaps.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
