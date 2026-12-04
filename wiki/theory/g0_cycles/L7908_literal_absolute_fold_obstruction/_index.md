---
name: theory/g0_cycles/L7908_literal_absolute_fold_obstruction
desc: "Absolute folding changes the antiperiodic conductor to D but cannot itself be a literal unit target below total 2t."
tags: []
sources: []
id: L7908
statement: |
  Let a positive rational literal 3x+1 cycle have primitive odd period
  2t with t odd, exponent total 2a, D=2^a-3^t>0 and a<2t. Suppose every coupled
  U coordinate is an ordinary integer. Then W_i=abs(U_i) is positive
  and t-periodic, and its forcing f_i=2^alpha_i*W_(i+1)-3W_i obeys
  D*W_0=sum_i c_i*f_i, where c_i=3^(t-1-i)*2^(sum_(j<i)alpha_j).
  If eta_i=sign(U_i), s_i=sign(h_i) and H_i=abs(h_i),
  then f_i=-eta_i*s_i*(2^H_i-1) at a noncrossing and
  f_i=(2^H_i-1)-6W_i at a crossing. Neither W nor any common dyadic
  rescaling that is ordinary can obey the literal unit recurrence
  2^alpha_i*R_(i+1)=3R_i+low(R_i), where low(R)=2^nu_2(R).
status: proved
tier: 0
depends_on: [L2100, L7907]
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:53:49Z
---

# theory/g0_cycles/L7908_literal_absolute_fold_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7908_literal_absolute_fold_obstruction/_proof|_proof]]: Absolute folding changes the antiperiodic conductor to D but cannot itself be a literal unit target below total 2t.

***

The [proof](_proof.md) gives an actual nonlinear conductor change and
an obstruction to its uncorrected literal forcing. It allows rational
source values when the U mode is ordinary, so ordinary S is not a
hidden premise of the obstruction.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies antiperiodicity and the signed recurrence]];
[[theory/g0_cycles/L7907_crossing_shift_reconstruction/_index|L7907 supplies the crossing identity and ordinary low-block parity]].

**Standing.** Author-recorded proof, tier 0. The result excludes only the
uncorrected absolute fold and its common dyadic rescalings. It does not
exclude source-dependent corrections or prove the supplier.

**How to verify.** Read the proof and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|fold and correction evidence]].

## Roadmap

The stated obstruction is proved. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/absolute_fold|fold repair account]] solves common translations and
phase-dependent corrections on the retained controls. The general
existence of a full-D correction remains open.
