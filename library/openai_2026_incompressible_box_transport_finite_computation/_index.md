---
name: openai_2026_incompressible_box_transport_finite_computation
title: "OpenAI (2026): Incompressible Box Transport and Finite Computation"
desc: |
  Theorem 3.4: positive diagonal determinant-one affine maps between two
  families of pairwise disjoint rational boxes in R^3 are the time-one map
  of a compactly supported solenoidal field; Theorem 4.1: every machine and
  input get a compactly supported Navier-Stokes force on R^3, periodic after
  time one, whose zero-data solution carries the particle at (4, 0, 0) into
  (-1, 2)^3 exactly when the machine halts. Unrefereed; claims checked;
  Theorems 3.4 and 4.1 formally verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-11-25T05:13:14Z
---

# OpenAI (2026): Incompressible Box Transport and Finite Computation

[[_index|..]]

[[openai_2026_incompressible_box_transport_finite_computation/openai_2026_incompressible_box_transport_finite_computation.pdf|openai_2026_incompressible_box_transport_finite_computation.pdf]]: ...

***

OpenAI, *Incompressible Box Transport and Finite Computation*, OpenAI Math
Release preprint, September 27, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026`;
the held PDF, `manuscript.pdf` in the release, is retained as
[openai_2026_incompressible_box_transport_finite_computation.pdf](openai_2026_incompressible_box_transport_finite_computation.pdf),
and the release's TeX bundle is not held. The
term was read in the release's root LICENSE file (Apache License 2.0) on
2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle were
copied from the release at that revision.

```bibtex
@misc{OAI:Incompressible-Box-Transport-and-Finite-Computation-September-27-2026,
  author = {{OpenAI}},
  title = {{Incompressible Box Transport and Finite Computation}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/manuscript.pdf}{OAI:Incompressible-Box-Transport-and-Finite-Computation-September-27-2026}},
  year = {2026}
}
```

The release's current edition is dated October 6, 2026, in the folder
`preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026`;
its README says that it supplies effective torus-projection and common-clock
decay estimates, including the projected-force and pressure bounds, and
links the September 27 edition as the previous version, and the release's
history lists the revision among its fixes of October 7, 2026. A comparison
of the two editions' TeX sources in the release, made on 2026-11-25, finds
changes only in the title-page date, in Proposition 2.4 (projection on a
flat torus, page 6 of the new edition), which now states explicit constants
bounding the projected force and its gradient part in C^r, and the pressure
shift in C^(r+1), by the H^(r+2) norm of the force at each time, with a
Fourier tail bound and an effective-evaluation clause, and in the proof of
Corollary 15.2 (the two profiles of the input-offset processor), which now
states a decay rate (1 + t)^(−1−h) common to all spatial orders. The
sections that hold Lemmas 2.1–2.3 and Theorems 3.4 and 4.1 are unchanged,
so the statements this card records read the same in both editions; in the
new edition, of 78 pages, Theorem 3.4 is on page 10 and Theorem 4.1 on
page 12. The new edition's PDF is not held, and the page numbers and read
status below are the September 27 edition's.

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. Statement-grade throughout, with
Theorems 3.4 and 4.1 formally verified as recorded below; the paper mentions
neither Collatz nor Conway's generalized maps (checked by a text search of the
canonical), and it states no undecidability corollary.

**Read status: claims checked** for Lemmas 2.1–2.3 (Section 2, pages 4–5; lines
60–99), Theorem 3.4 (page 10; line 183) and Theorem 4.1 (page 11; line 198),
read clause by clause in the converter's reading copy, with the abstract,
Section 1 and the proofs of Theorems 3.4 and 4.1 read as exposition and not
verified. Not read: Sections 5–15 beyond their headings (pages 13–75; lines
244–1489). The paper numbers its results by section, and the reading copy prints
the same labels. The labels and statements were read on the page images of the
held PDF; locations give the print's page and the reading copy's line. The
paper's proofs are not checked here; Theorems 3.4 and 4.1 are formally verified
instead, as recorded below.

## Contents

**Setting (Sections 1.2 and 2, pages 3–6; canonical lines 35–121).**
Navier–Stokes on R^3 or the flat unit torus at a fixed ν > 0 from rest
(page 3; line 35), with the whole-space pressure assumptions stated per
theorem. An effective field is a finite program evaluating every requested
mixed derivative at computably supplied arguments to any prescribed rational
error, with the bounds used in the proof; evaluating the field never first
computes the selected machine run (page 3; line 41). Lemma 2.1 (page 4;
line 60): an L^2 divergence-free field and an L^2 curl-free field have zero
pairing, with no assumption that the pressure is in L^2. Lemma 2.2 (page 4;
line 64): for a prescribed smooth divergence-free U on [0, ∞) × R^3 with
U(0) = 0, U ∈ CH^2 ∩ C^1L^2 and bounded U, ∇U on each finite interval, the
residual f = U_t + (U·∇)U − νΔU has the solution (U, 0), unique in each of
five separately stated comparison classes (from smooth classical with a CH^1
pressure representative to smooth classical with no integrability or
normalization condition on the pressure) and in the periodic classical class
on a flat torus; the pressure gradient is unique and the reference material
flow is a smooth diffeomorphism at every finite time. Lemma 2.3 (page 5;
line 99) is the physical scaling identity.

**Theorem 3.4 (Section 3.3, page 10; line 183).** Let
Q_i = a_i + ∏_j [−h_ij, h_ij] and Q′_i = b_i + ∏_j [−k_ij, k_ij], j = 1, 2, 3,
be rational solid boxes with positive half-widths, each family pairwise
disjoint, and let s_ij = k_ij / h_ij with ∏_j s_ij = 1. Then an effective
compactly supported smooth solenoidal field, zero outside the time interval
[1/4, 3/4], has time-one map a_i + y ↦ b_i + diag(s_i1, s_i2, s_i3) y on a
neighborhood of each Q_i. The proof expands all source centers by a common
factor Λ, changes the shapes at the separated centers, parks the boxes one at
a time along rational polygonal paths that detour around cubes about every
stationary center, delivers them to the scaled targets, and contracts;
Lemma 3.1 (page 7; line 133) supplies the velocity on neighborhoods of the
moving boxes (page 10; lines 185–191).

**Theorem 4.1 (Section 4, page 11; line 198).** For every machine and finite
input there are effective coefficients f_0, f_1 such that f = f_0 + ν f_1 on
R^3 has an explicit zero-data solution (U, 0); force and velocity have one
compact spatial support and bounded mixed derivatives of every order and
are one-periodic after t = 1; at the fixed label x_* = (4, 0, 0) the
material position X(t; x_*) lies in (−1, 2)^3 for some t ≥ 0 if and only if
the machine halts; for a fixed machine the repeated field is independent of
the input. The comparison class is u ∈ CH^2 ∩ C^1L^2 with u, ∇u bounded on
finite intervals and pressure modulo constants in CH^1; the formula is
valid for every fixed real ν > 0, with effective evaluation when ν is
computable. The recorder keeps three top-first stacks L, R, J (the tape left
of the head; the current cell with a finite right block and a boundary
marker; the records, newest first); every rule preserves the total prefix
length, so its affine map in base B = 2|Σ| + 1 has determinant exactly one,
each rule occurrence gets a distinct record symbol, and one work step costs
2m + 2 rules when the current cell and its finite right block hold m
symbols; Theorem 3.4 is applied to the resulting full boxes, and a
no-premature-visit bound keeps every nonhalt branch in {x_1 > 2} throughout
the period (pages 11–12; lines 200–241).

**Remainder (Sections 5–15, pages 13–75; lines 244–1489; read by heading
only).** History records and complete symbolic domains, history conventions
and branch subdivision, affine motion on neighborhoods of boxes,
initialization and observers (a one-time loader, direct placement, a repeated
loading branch), compact support and logarithmic clocks giving separate
decaying forces, persistent marks and guarded history routes, wider guards
and alternative comparison classes, routing dictated by the observer,
evacuation and obstacle detours, torus charts and phasewise localization, and
clock profiles including an input-offset processor imported from a companion.
The introduction credits Moore's generalized shifts, Bennett's history
recording, and the Euler and Navier–Stokes universality constructions of
Cardona, Miranda, Peralta-Salas and Presas and of Dyhr, González-Prieto,
Miranda and Peralta-Salas, and places the present work as the forced,
fixed-metric, zero-initial-velocity variant (page 2; lines 21–31); it does
not assert a regularity theorem for arbitrary fluid data (page 2; line 29)
and asserts no uniform precision tolerance (page 3; line 41).

**Formal verification.** Theorems 3.4 and 4.1 are formally verified. This
corpus's verification built `OAI.BoxTransport.Routing.balanced_box_routing`
and `OAI.BalancedTransport.balanced_three_stack_realization` from the
release's Lean development at revision adc7f1241 with toolchain
`leanprover/lean4:v4.34.1` on 2026-10-08 and checked their axioms, which are
exactly `propext`, `Classical.choice` and `Quot.sound`; the release's
comparator challenge `lean/ComparatorChallenges/BalancedBoxRouting.lean` pins
the first declaration, `lean/ComparatorChallenges/BalancedThreeStack.lean` and
`lean/ComparatorChallenges/ForcedNavierStokesComputation.lean` each pin the
second, and every fingerprint was found identical to its challenge. The three
challenge files and the release's toolchain pin read the same at the
release's current revision, read 2026-11-25. The toolchain v4.34.1 lies
outside the range that the advisory of 2026-08-02 on a Lean 4 kernel
soundness defect (https://openwall.com/lists/oss-security/2026/08/02/1)
states as affected: all Lean 4 versions up to and including v4.31.0, with
nightlies through 2026-07-27, fixed in nightly-2026-07-29. An audit
of each Lean statement clause by clause against the paper found that the first
states Theorem 3.4 exactly, the field smooth, compactly supported,
divergence-free, zero outside `[1/4, 3/4]` and effective for the given
rational boxes, with a unique global flow whose time-one map is the prescribed
affine map near each source box; and the second states Theorem 4.1 in full, in
a form uniform in the machine and input, the velocity's uniqueness holding
among smooth zero-data solutions as the paper states it. The release's Lean
documentation for this paper lists three further challenges,
`OAI.Solenoidal.sheet_theorem`, `OAI.AlternatingNS.alternating` and
`OAI.VelocityDetection.main_result`, which formalize papers this library does
not hold; they are credited to no card.

## Bears on

**Bears on.** Background only, through the family's cited statement
[[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|Corollary 4.2 of the companion]]:
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]],
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
and its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]]
name the four-manuscript family as one universality row and one
stronger-family fence row, and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|L19's minimal-gap lead]]
notes it as a costume on its branching-geometry axis; this paper's
three-coordinate symbolic coding is that costume's three-dimensional case.
Nothing consumes a statement of this paper directly. The other companions
are
[[openai_2026_fixed_particle_test_computation_forced_viscous_flow/_index|A Fixed Particle Test for Computation in a Forced Viscous Flow]]
and
[[openai_2026_prefix_instructions_incompressible_flows/_index|Prefix Instructions and Incompressible Flows]].
