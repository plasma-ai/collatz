---
name: openai_2026_finite_instructions_solenoidal_shear_flows/corollary_7
title: "Corollary 7: undecidability of the fixed particle event"
desc: |
  No algorithm decides, for every force prescription produced by the
  Theorem 1 compiler, whether the particle at (1/8, 3/8, 1/2) ever enters
  the strip {1/2 < x < 1}: the compiler is total and the event is the
  halting of the compiled machine. A stronger-family fence, not a statement
  about any fixed dynamical system. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-06T00:00:00Z
---

# Corollary 7: undecidability of the fixed particle event

[[openai_2026_finite_instructions_solenoidal_shear_flows/_index|Source digest]]

***

## Conventions and statement

Fix a positive computable viscosity ν and the incompressible Navier–Stokes
equations on the unit flat torus T^3 = (R/Z)^3 with zero initial velocity
and periodic mean-zero pressure. Theorem 1 of the source gives an algorithm,
the compiler, that takes a deterministic one-tape machine M with head moves
in {−1, 0, 1} and a finite input word w to an effective smooth solenoidal
mean-zero force f_{M,w}; the equation then has a unique classical solution
(U, 0) from rest, and the material trajectory of the fixed label
a_* = (1/8, 3/8, 1/2) enters the fixed open strip
O = {(x, y, z) : 1/2 < x < 1} at some finite time if and only if M halts
on w.

Corollary 7 states that no algorithm decides, for every finite force
prescription in the compiler's range, whether this particle event occurs.

The quantification is over the compiler's outputs, each given as a finite
force prescription (a program evaluating the force and its mixed
derivatives to any rational error). The corollary says nothing about a
fixed force, a fixed machine, or the decidability of any other reachability
question: it is the halting problem presented through the compiler's
outputs.

## Proof and role

**Read status: claims checked; proof not verified.** Corollary 7 and its
proof were read in the converter's canonical, Section 4, lines 296–298,
with Theorem 1 at lines 27–35; the page images of the held PDF were not
consulted. The proof is a reduction: a decider for the event, composed with
the terminating compiler, would decide halting for arbitrary finite machine
descriptions and inputs, and so Turing's symbol-printing problem (modify a
machine to halt on printing the designated symbol and to run forever
otherwise). The event equivalence it relies on is Theorem 1 (3), whose proof
(Sections 2–4 of the source) is not verified here. The source is an
unrefereed release preprint; the digest records the release's own warning.

In the corpus the corollary is a stronger-family fence of the Conway kind:
hardness of a programmable family of dynamical systems, each system built
from the machine it simulates. It transfers nothing to the single 3n + 1
map, which is one fixed system, and it names no residue-class map. Its
consumers are the registers named on the digest:
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]],
where it is a universality-frontier row, and
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
with its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]],
where it is a fence row. The companion
[[openai_2026_fixed_particle_test_computation_forced_viscous_flow/_index|fixed-particle test]]
states the same kind of corollary (its Corollary 1) for a force that is not
asserted solenoidal but has square-integrable derivative norms; this page is
the canonical one for the family's undecidability statement.
