---
name: openai_2026_prefix_instructions_incompressible_flows
title: "OpenAI (2026): Prefix Instructions and Incompressible Flows"
desc: |
  Theorem 1.1: at fixed positive computable viscosity, every machine and
  finite input effectively determine a smooth mean-zero general force on the
  unit flat three-torus, period one for t >= 1, whose unique classical
  solution from rest carries the particle at (1/8, 1/4, 1/4) into {1/2 < x_1 <
  1} exactly when the machine halts; history records interspersed among work
  letters. No undecidability corollary is stated. No Collatz content.
  Unrefereed; Theorem 1.1 claims checked, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T10:16:20Z
---

# OpenAI (2026): Prefix Instructions and Incompressible Flows

[[_index|..]]

[[openai_2026_prefix_instructions_incompressible_flows/openai_2026_prefix_instructions_incompressible_flows.pdf|openai_2026_prefix_instructions_incompressible_flows.pdf]]: ...

***

OpenAI, *Prefix Instructions and Incompressible Flows*, OpenAI Math Release
preprint, September 27, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026`; the
held PDF, `manuscript.pdf` in the release, is retained as
[openai_2026_prefix_instructions_incompressible_flows.pdf](openai_2026_prefix_instructions_incompressible_flows.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_prefix_instructions_incompressible_flows/` sidecar. The term
was read in the release's root LICENSE file (Apache License 2.0) on 2026-10-06;
the PDF prints no license notice; the PDF and the TeX bundle were copied on
2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Prefix-Instructions-and-Incompressible-Flows-September-27-2026,
  author = {{OpenAI}},
  title = {{Prefix Instructions and Incompressible Flows}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf}{OAI:Prefix-Instructions-and-Incompressible-Flows-September-27-2026}},
  year = {2026}
}
```

## Digest and reading status

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. The statements below were read on
the page images of the held PDF (53 pages); page numbers are the print's;
the converter's reading copy of that day, a rendering of the page images,
was checked against Theorem 1.1 and Lemmas 2.1 to 2.3 on 2026-10-07; the
copy beside the PDF was then reseeded from the TeX source (its record notes
one preamble include the renderer could not load) and is not re-checked, the
PDF being canonical.

**Objects (Section 1, pages 1–2).** A stack is an infinite word whose first
letter is its accessible end. A prefix instruction (s; v, w) ↦ (s′; v′, w′),
with s, s′ in a finite control set and v, w, v′, w′ finite words over a
finite alphabet, sends (s; vL, wR) to (s′; v′L, w′R) for every pair of
unchanged tails L, R. A positional code turns it into a positive diagonal
affine map between two rectangles; source rectangles must be separately
disjoint, and so must target rectangles, while a source may meet a target.
The planar map need not preserve area (appending one history letter
contracts one stack coordinate), and the paper realizes such instructions
either by a compensating normal strain acting on a three-dimensional
neighborhood of the coded rectangle or by a compressible planar motion
inside an invariant plane of an incompressible field (page 1). The fluid
problem (Section 1.1, page 2) is Navier–Stokes on the unit flat torus T^3 at
a fixed positive computable viscosity ν, from rest, with periodic velocity
and periodic mean-zero pressure; an instance is a deterministic machine
with a finite input on an otherwise blank two-sided tape and head at cell
zero, missing transitions may be read as halting; the classical comparison
class on the torus asks for u, u_t, the spatial derivatives of u through
order two, p and ∇p continuous on every finite closed time cylinder; a
finite effective force prescription evaluates the force and any requested
mixed derivative to any positive rational error, supplies the derivative
bounds used on compact sets, describes every instruction branch, and does
not replay a machine execution.

**Theorem 1.1 (page 2, "Interspersed history on moving sheets").** At fixed
positive computable viscosity, every machine and finite input effectively
determine a smooth mean-zero general force on the unit T^3 with all mixed
derivatives bounded and period one for t ≥ 1; its zero-data solution is
globally smooth and unique in the classical periodic comparison class, with
uniformly bounded kinetic energy; its material trajectory from
(1/8, 1/4, 1/4) enters {x : 1/2 < x_1 < 1} at some finite time exactly when
the machine halts; the repeated template depends only on the table, and the
input enters only the loading pulse. For an arbitrary fixed positive real ν
the same formulas and conclusions hold, with numerical evaluation relative
to that coefficient (page 2). "General" means that the force is not
asserted solenoidal: the paper keeps the Helmholtz projection, which changes
the pressure, apart from the companion's direct shear identity (page 3).

**Route and remainder (pages 3–53).** The first application has four steps
(Section 1.3, page 3): gapped radix intervals turn complete prefix
cylinders into separated closed rectangles; a local curl formula implements
an affine volume-preserving motion on a neighborhood; private heights
separate the instruction rectangles while a reciprocal normal strain
corrects their planar area changes; a history invariant identifies the
computation, a loading segment places the fixed particle at its initial
code, and a horizontal interpolation proves the detector equivalence
throughout every instruction period. Section 2 (pages 3–5) records the
residual realization and the comparison classes: Lemma 2.1 (page 4), the
L^2 pairing of a divergence-free field with a curl-free field vanishes
without any pressure norm; Lemma 2.2 (page 4), a prescribed smooth
divergence-free U on [0, ∞) × R^3 with U(0) = 0, U ∈ CH^2 ∩ C^1L^2 and
bounded U, ∇U on finite intervals gives the solution (U, 0) of the equation
with force F_ν[U] = U_t + (U·∇)U − νΔU, unique in each of five separately
stated comparison classes and in the periodic classical class on a flat
torus; Lemma 2.3 (page 5), the physical scaling identity. Sections 3–4 prove
Theorem 1.1, and Sections 5–14 give further realizations with full boxes,
invariant-plane routing, processors organized by where they retain history,
further history placements, boot instructions and fixed observers, two
compact reciprocal realizations, and a spatial clock in place of a temporal
program, each with its own comparison class, label, detector and temporal
conclusion (pages 2–3). The paper states no undecidability corollary: the
word occurs once, in the introduction's reference to Turing's
symbol-printing problem (page 2; confirmed by a text search of the TeX
sidecar). It cites the companion
[[openai_2026_finite_instructions_solenoidal_shear_flows/_index|Finite Instructions and Solenoidal Shear Flows]]
for the complete initialized construction with a solenoidal force and uses
its full-domain recorder in one later specialization (page 3). The exact
event is not a finite-precision statement, and no assertion is made about
arbitrary-data regularity (page 3).

**Read status: claims checked** for Theorem 1.1 (page 2), read clause by
clause on the page image, and for Lemmas 2.1–2.3 (pages 4–5). Read as
exposition: the abstract, Sections 1–1.3 and the proof of Lemma 2.2
(pages 1–5). Not read: pages 6–53, which carry the proof of Theorem 1.1 and
every later theorem; none of those theorems is named here from the print.
No proof is verified. The TeX sidecar was consulted only for two word
searches: Collatz and Conway occur nowhere, and "undecidable" once, as
above.

**Bears on.** Background only, through the family's cited statement
[[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|Corollary 4.2 of the companion]]:
the registers
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]],
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
and its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]]
name the four-manuscript family as one universality row and one
stronger-family fence row, and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|L19's minimal-gap lead]]
notes it as a costume on its branching-geometry axis. Nothing consumes a
statement of this paper directly. The other companions are
[[openai_2026_fixed_particle_test_computation_forced_viscous_flow/_index|A Fixed Particle Test for Computation in a Forced Viscous Flow]]
and
[[openai_2026_incompressible_box_transport_finite_computation/_index|Incompressible Box Transport and Finite Computation]].
