---
name: theory/g0_cycles/L898_common_grid_shift_not_enough
desc: |
  At (30,18), every common dyadic grid shift has coarse actual-zero
  overlap above one, both for the full mixture and for the central
  fiber. Two and three explicit word pairs certify the bounds; tier 0.
tags: []
sources: []
id: L898
statement: |
  Let A=30, K=18, a=15, D=2^30-3^18=686321335, U=2^30,
  N=binom(30,18)=86493225, and T(w)=2S(w)-3(2^{|w|}-3^{|w|_1}),
  where S(w)=sum_{i:w_i=1}2^i3^{sum_{h>i}w_h}.
  Let f_j be the law of 3^{18-j}T(u) modulo D and g_j the law of
  -2^15 T(v) modulo D for independent uniform half-words of weights
  j and 18-j. Embed their representatives in {0,...,U-1}.
  For an integer t and a width n dividing U, let P_{n,t} be the
  cyclic partition obtained by translating the width-n dyadic cells
  by t, and put Q_n(t)=D sum_j p_j sum_{I in P_{n,t}}
  f_j(I)g_j(I)/n, where p_j=binom(15,j)binom(15,18-j)/N.
  Then Q_4(t)>=19609181/9884940>1 for every integer t.
  For Q_{c,n}(t)=D sum_{I in P_{n,t}} f_9(I)g_9(I)/n one also
  has Q_{c,16}(t)>=19609181/11451440>1 for every integer t.
  The cell lies on 4/7<K/A<log_3(2), D>=2^{A-1}.
  Translating both laws or their common grid leaves the actual
  equality event unchanged. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L898.claim
depends_on: [L889]
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L898_common_grid_shift_not_enough

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L898_common_grid_shift_not_enough/_proof|_proof]]: Four explicit half-word pairs cover every relevant common grid
phase. Their positive contributions alone exceed the proposed
unit bound, with all hypergeometric weights retained.

[[theory/g0_cycles/L898_common_grid_shift_not_enough/evidence/_index|evidence/]]: Literal half-word witnesses cover every common width-four or
width-sixteen grid phase at (30,18), certifying the lower bounds
without enumerating all coarse pairs.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The complete finite
proof in [_proof.md](_proof.md) uses two explicit word pairs for the
full mixture and three for the central fiber. The exact witnesses and
phase coverage are checked by `evidence/main.py`. The declaration
named in the `lean:` field, `Collatz.L898.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). The Lean statement and proof reuse [[theory/g0_cycles/L889_central_balanced_carry_envelope/_index|L889]]'s word vocabulary (`Word`,
`wt`, `S`, `half`) and its counting lemmas, so `depends_on` lists L889. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and no independent review is claimed, so the card stays
author-recorded (tier 0).

**Role.** This refutes choosing a single common grid origin as a
universal repair of the nonincreasing coarse-overlap supplier in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/_index|actual-phase
sketch]]. The root value on the padded grid is `D/U<1`; the
displayed finer values exceed one for every common shift.

The target is always actual equality. This is not a translation of one
law relative to the other, and it does not repeat an obstruction to
bounds uniform over target residues. It also does not rule out a
polynomial bound, an eventual bound, different grids in different
branches, or the located packet inequality with its exception charge.

**Verification.** Run `uv run --no-sync python` followed by this
folder's `evidence/main.py` path. Default and `--quick` agree.
The program verifies the four retained pairs, all four or sixteen
possible grid phases, and the exact lower bounds. It need not
enumerate all half-words: additional pairs can only increase `Q`.

## Roadmap

The claim is complete at author standing. Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/nonlinear_overlap|post-mortem]]
keeps branch-specific separation as an open alternative, with no
quantitative supplier inferred from these finite witnesses.
