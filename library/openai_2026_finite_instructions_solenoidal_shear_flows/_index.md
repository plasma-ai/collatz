---
name: openai_2026_finite_instructions_solenoidal_shear_flows
title: "OpenAI (2026): Finite Instructions and Solenoidal Shear Flows"
desc: |
  Theorem 1.1: at fixed positive computable viscosity on the unit flat
  three-torus, an algorithm turns a one-tape machine M and input w into an
  effective smooth solenoidal mean-zero force, periodic after time one, whose
  unique classical solution from rest carries the particle at (1/8, 3/8, 1/2)
  into {1/2 < x < 1} exactly when M halts on w; Corollary 4.2: that event is
  undecidable over the compiler's outputs. No Collatz content. Unrefereed;
  claims checked, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:37:02Z
---

# OpenAI (2026): Finite Instructions and Solenoidal Shear Flows

[[_index|..]]

[[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|corollary_4_2]]: No algorithm decides, for every force prescription produced by the
Theorem 1.1 compiler, whether the particle at (1/8, 3/8, 1/2) ever enters
the strip {1/2 < x < 1}: the compiler is total and the event is the
halting of the compiled machine. A stronger-family fence, not a statement
about any fixed dynamical system. Claims checked; proof not verified.

[[openai_2026_finite_instructions_solenoidal_shear_flows/openai_2026_finite_instructions_solenoidal_shear_flows.pdf|openai_2026_finite_instructions_solenoidal_shear_flows.pdf]]: ...

***

OpenAI, *Finite Instructions and Solenoidal Shear Flows*, OpenAI Math Release
preprint, September 27, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026`;
the held PDF, `manuscript.pdf` in the release, is retained as
[openai_2026_finite_instructions_solenoidal_shear_flows.pdf](openai_2026_finite_instructions_solenoidal_shear_flows.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_finite_instructions_solenoidal_shear_flows/` sidecar. The term
was read in the release's root LICENSE file (Apache License 2.0) on 2026-10-06;
the PDF prints no license notice; the PDF and the TeX bundle were copied on
2026-10-06 from the release at that revision.

```bibtex
@misc{OAI:Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026,
  author = {{OpenAI}},
  title = {{Finite Instructions and Solenoidal Shear Flows}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf}{OAI:Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026}},
  year = {2026}
}
```

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. Statement-grade throughout; the
paper mentions neither Collatz nor Conway's generalized maps (checked by a
text search of the canonical).

**Read status: claims checked.** The whole canonical (346 lines) was read;
Theorem 1.1 (page 2; lines 27–35), Lemma 2.1 (page 3; lines 46–55),
Lemma 3.1 (page 5; line 104), Theorem 3.2 (page 6; lines 123–147),
Corollary 3.3 (page 9; line 217), Lemma 4.1 (page 10; line 248) and
Corollary 4.2 (page 12; line 296) were read clause by clause. Their proofs
were read as exposition and not verified. The paper numbers its results by
section; the converter's reading copy numbers them consecutively (Theorem 1,
Lemma 2, Lemma 3, Theorem 4, Corollary 5, Lemma 6, Corollary 7). The labels
and statements were read on the page images of the held PDF on 2026-10-07;
locations give the print's page and the reading copy's line.

## Contents

**Setting (Section 1, page 2; canonical lines 21–25).** Navier–Stokes on the
flat torus T_L^3 = (R/LZ)^3 from zero initial velocity, with periodic mean-zero
pressure and a classical competitor class (u, u_t, spatial derivatives of u
through order two, p and ∇p continuous on every finite closed time
cylinder). An effective prescription evaluates each requested mixed
derivative to prescribed rational error with effective bounds on compact
sets, and specifies every instruction branch without first running and
replaying the distinguished computation.

**Theorem 1.1 (page 2; line 27).** Fix a positive computable viscosity ν on the
unit torus T^3. There is an algorithm taking a deterministic one-tape machine M
with head moves in {−1, 0, 1} and a finite input word w to an effective
smooth force f_{M,w} with: (i) the force is divergence free with zero
spatial mean, and the equation has the global smooth solution
(u, p) = (U, 0), unique in the classical class on every finite time
interval; (ii) all mixed derivatives of U and f_{M,w} are globally bounded,
the kinetic energy is uniformly bounded, both fields have period one for
t ≥ 1 and vanish on a neighborhood of every integer time, and the
period-one mechanism after initialization depends on M alone; (iii) with the
fixed label a_* = (1/8, 3/8, 1/2) and the fixed open strip
O = {(x, y, z) : 1/2 < x < 1}, the trajectory enters O at a finite time if
and only if M halts on w, an initially halted machine included. For an
arbitrary fixed real ν > 0 the same formulas and conclusions hold, with
evaluation relative to that parameter (line 35).

**Components.** Lemma 2.1 (page 3; line 46): a finite partial one-head
transition table, with controls S_q, A_r, R_r, F_q, L_q and complete symbols
carrying a work letter, a history symbol in {E, P} together with the instruction
records [r], and a return mark, such that every destination control has a
fixed incoming displacement and the destination control together with the
written symbol determine the preceding control and the read symbol, on the
whole allowed domain; initialized with the history frontier P at a cell
r_0 ≥ 2, its n-th checkpoint is the original configuration after n
instructions with the frontier at r_0 + n, the next checkpoint follows after
exactly 2(r_0 + n − h′) + 4 transitions when that original instruction moves
the head to h′, and a halting checkpoint is reached exactly when the original
machine halts. The record symbol [r] plays the role of Bennett's
instruction record (page 3; line 44). Lemma 3.1 (page 5; line 104): the four
shears Y(−λ), X(1/λ − 1), Y(1), X(λ − 1) compose to diag(λ, 1/λ), and when
|r|, |s|, |λ r|, |s/λ| ≤ h every intermediate point stays in [−2h, 2h]^2.
Theorem 3.2 (page 6; line 123): for closed rational rectangles P_i, Q_i in a
planar chart of T_L^3 with affine maps F_i(X) = q_i + diag(λ_i, 1/λ_i)(X − p_i),
F_i(P_i) = Q_i and λ_i rational positive, the sources pairwise positively
separated, the targets pairwise positively separated (a source may meet a
target), all half-widths at most a rational h, all centers in a rational
rectangle K with K + [−2h, 2h]^2 compactly inside the chart, and a rational
coding height z_0, there is an effective smooth velocity V, one-periodic in
time and zero near every integer time, with div V = 0, zero mean and
(V·∇)V = 0, whose period map is (X, z) ↦ (F_i(X), z) on a positive
neighborhood of each P_i × {z_0}; the four scaling stages stay within
horizontal distance 2h of p_i; and for each fixed positive computable ν the
force f = ∂_t V − νΔV is smooth, mean zero and solenoidal, with (V, 0) the
solution from rest, unique in the stated periodic classical class
(page 6; lines 135–147). Corollary 3.3 (page 9; line 217) turns the 2h
excursion into observation bounds. Lemma 4.1 (page 10; line 248): the
recorder's source and target rectangle families are separately pairwise
positively separated, with gap at least κ/B^2 in some coordinate for every
pair and side lengths positive, rational and at most κ, where
κ = 1/(32N), B = 2m + 1, N is the number of recorder controls and m the size
of the complete alphabet. The
assembly (Section 4, pages 9–12; lines 254–294) takes h = κ/2, z_0 = 1/2,
K = [1/8, 13/16] × [3/8, 7/16], a one-time loader for the rational input
code, and the all-time bound x ≤ 9/32 < 1/2 on every branch with nonterminal
ends. **Corollary 4.2 (page 12; line 296):** no algorithm decides the event
of Theorem 1.1 for every finite force prescription produced by its compiler;
see the
[[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|result page]].
Section 5 (pages 13–14; lines 300–328) records a conjugate recorder that
keeps the return mark at checkpoints and two alternative shear schedules. The
paper's stated limits (page 2; line 19): exact real coordinates, no
finite-precision robustness, existence only for the constructed family of
forces.

- [[openai_2026_finite_instructions_solenoidal_shear_flows/corollary_4_2|Corollary 4.2: the fixed particle event is undecidable over the compiler's outputs]].

## Bears on

**Bears on.** Background only; no verdict changes. Corollary 4.2 is the
statement the registers cite as the family's undecidability result:
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]]
takes it as a computability-grade universality row (smooth forced fluid
dynamics on a fixed flat torus) that fills none of the register's print
absences;
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
and its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]]
file it as a stronger-family fence row, undecidability of a programmable
family that does not descend to the single 3n + 1 map; and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|L19's minimal-gap lead]]
notes it as a costume on its branching-geometry axis. Prospective: the
Bennett-style record of Lemma 2.1 is a reversible-machine citation that
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/immortality_tradition_citations/_index|the immortality-tradition lead]]
may take up beside Kari–Ollinger; it does not yet, and
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|L19's class-transposition cycle-finiteness fence]]
names that recorder as a method source its route no longer uses, consuming
nothing. The companions are
[[openai_2026_fixed_particle_test_computation_forced_viscous_flow/_index|A Fixed Particle Test for Computation in a Forced Viscous Flow]],
[[openai_2026_prefix_instructions_incompressible_flows/_index|Prefix Instructions and Incompressible Flows]]
and
[[openai_2026_incompressible_box_transport_finite_computation/_index|Incompressible Box Transport and Finite Computation]];
the shelf's held problem-side fence is
[[kurtz_simon_2007_generalized_collatz_undecidability/_index|Kurtz–Simon (2007)]].
