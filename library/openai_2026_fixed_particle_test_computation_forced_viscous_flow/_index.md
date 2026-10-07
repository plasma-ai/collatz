---
name: openai_2026_fixed_particle_test_computation_forced_viscous_flow
title: "OpenAI (2026): A Fixed Particle Test for Computation in a Forced Viscous Flow"
desc: |
  Theorem 1: an algorithm turns a single-tape machine M and input w into an
  effective smooth mean-zero force for Navier-Stokes on the unit flat three-torus
  at fixed positive computable viscosity, from rest, whose unique
  classical solution carries the particle at (1/8, 3/8, 0) into {1/2 < x < 1}
  exactly when M halts on w; Corollary 1: that event is undecidable over the
  compiler's outputs. No Collatz content. Unrefereed; claims checked, proofs
  not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T05:52:15Z
---

# OpenAI (2026): A Fixed Particle Test for Computation in a Forced Viscous Flow

[[_index|..]]

[[openai_2026_fixed_particle_test_computation_forced_viscous_flow/openai_2026_fixed_particle_test_computation_forced_viscous_flow.pdf|openai_2026_fixed_particle_test_computation_forced_viscous_flow.pdf]]: ...

***

OpenAI, *A Fixed Particle Test for Computation in a Forced Viscous Flow*, OpenAI
Math Release preprint, September 27, 2026. Released under the Apache License 2.0
at <https://github.com/openai/math> (revision adc7f1241), folder
`preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026`;
the held PDF, `manuscript.pdf` in the release, is retained as
[openai_2026_fixed_particle_test_computation_forced_viscous_flow.pdf](openai_2026_fixed_particle_test_computation_forced_viscous_flow.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_fixed_particle_test_computation_forced_viscous_flow/` sidecar.
The term was read in the release's root LICENSE file (Apache License 2.0) on
2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle were
copied on 2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026,
  author = {{OpenAI}},
  title = {{A Fixed Particle Test for Computation in a Forced Viscous Flow}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/manuscript.pdf}{OAI:A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026}},
  year = {2026}
}
```

## Digest and reading status

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. Statement-grade throughout: the
statements were read, the proofs were not verified here, and the paper
mentions neither Collatz nor Conway's generalized maps (checked by a text
search of the canonical).

**Setting (Section 2, pages 2–3).** Incompressible Navier–Stokes on the
unit flat torus T^3 = (R/Z)^3 at a fixed positive computable viscosity ν,
with periodic mean-zero pressure and zero initial velocity. The particle
event for a label a_* and an open set O is that the material trajectory of
a_* lies in O at some finite time (page 2). An effective force prescription
is a finite program evaluating the force and any requested mixed derivative
to any rational error at computably supplied arguments, with derivative
bounds on compact sets; it prescribes every instruction branch and never
computes and replays the distinguished run (page 2). A classical competitor
has continuous velocity, spatial derivatives through order two, time
derivative, pressure and pressure gradient on every closed cylinder
[0, T] × T^3 (pages 2–3).

**Theorem 1 (page 3).** There is an algorithm taking a deterministic
single-tape machine M and a finite word w to an effective smooth mean-zero
force f_{M,w} such that (1) the equation has a global smooth solution
u_{M,w}, unique among classical solutions on every finite time interval;
(2) for every time order h ≥ 0 and spatial multi-index μ, the spatial
supremum norms of the mixed derivatives ∂_t^h ∂_X^μ of u_{M,w}(t) and of
f_{M,w}(t) are bounded and square-integrable functions of t on (0, ∞);
(3) the particle starting at a_* = (1/8, 3/8, 0) enters
O = {(x, y, z) : 1/2 < x < 1} at a finite time if and only if M halts on w.
The force may also be chosen divergence free with the same velocity and
event; the constants may depend on M, w, ν and the derivative orders; after
a loading interval the velocity mechanism depends on M but not on w
(page 3). **Corollary 1 (page 10):** no algorithm decides the fixed
particle event for every force description produced by this construction;
the proof composes a hypothetical decider with the compiler of Theorem 1
and invokes Turing's symbol-printing theorem (page 10).

**Mechanism (Sections 3–5, pages 4–10).** The tape halves are coded by
Moore's generalized-shift expansion in base B = 2m + 1 with odd digits
(page 4); each instruction branch, a state with the letter under the head
and the letter to its left, owns a closed source rectangle R_j and an
affine planar map F_j with linear part diag(λ_j, 1/λ_j), λ_j ∈ {1/B, B, 1},
and the images of different branches may overlap (pages 4–5). Overlaps are
resolved by history, not by assuming the machine reversible: the third
coordinate stores z_n = Σ_{i<n} j_i Λ^{−i−1}, Λ = J + 1, the continuous
counterpart of Bennett's instruction record (display (2), page 3), and a
periodic gate reads the newest digit to select the planar motion (pages 3
and 6). Stage n lasts 2 S_n with S_n = 2^{n^2} (page 6), which pays for the
factor Λ^{nk} that differentiating the gates k times costs and yields the
square-integrable norms (Section 5.1, page 7). The force is the residual
f = ∂_t U + (U·∇)U − ν ΔU (display (8), page 7); uniqueness is Leray's
difference-energy comparison (Section 5.2, page 8); Lemma 1 (page 8) is an
effective periodic Helmholtz–Leray projection that gives the solenoidal
variant with the same velocity and event; Lemma 2 (page 9) supplies
effective evaluation of the smooth profiles without deciding equality of
reals; Lemma 3 (Appendix A.1, page 11) is the comparison theorem on T^3,
R^3 and R^2 × T with explicit Sobolev and pressure classes. The paper's
stated limits (page 2): exact material trajectories, no uniform
perturbation tolerance for long runs, no simulation-time bound, and no
regularity theorem for general data.

**Read status: claims checked.** The whole paper was read in the
converter's reading copy; Theorem 1 (page 3), Corollary 1 (page 10),
Lemma 1 (page 8), Lemma 2 (page 9) and Lemma 3 (page 11) were read clause
by clause on the page images of the held PDF, with the Section 2 setting
(pages 2–3). The proofs (Sections 3–5 and Appendix A, pages 4–12) were read
as exposition and not verified. Locations are the print's page numbers.

**Bears on.** Background on the undecidability registers only; no verdict
changes. The register
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]]
takes the four-manuscript family as a computability-grade universality row
in smooth forced fluid dynamics, filling none of its print absences, the
missing complexity-class bridge included. The compass
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
and its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]]
file it as a stronger-family fence row: undecidability of a programmable
family does not descend to the single 3n + 1 map. On
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|L19's minimal-gap lead]]
it is a two- and three-dimensional interval-and-fluid costume on the
branching-geometry axis, which that card's fence already prices as no
reduction. Prospective: the Bennett-style history record is a
reversible-machine citation that
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/immortality_tradition_citations/_index|the immortality-tradition lead]]
may take up beside Kari–Ollinger; it does not yet. The family's cited
statement is
[[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|Corollary 4.2 of the companion]];
the companions are
[[openai_2026_finite_instructions_solenoidal_shear_flows/_index|Finite Instructions and Solenoidal Shear Flows]],
[[openai_2026_prefix_instructions_incompressible_flows/_index|Prefix Instructions and Incompressible Flows]]
and
[[openai_2026_incompressible_box_transport_finite_computation/_index|Incompressible Box Transport and Finite Computation]];
the shelf's held problem-side fence is
[[kurtz_simon_2007_generalized_collatz_undecidability/_index|Kurtz–Simon (2007)]].
