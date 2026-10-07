---
name: research/models_computation/trajectory_forcing_kill_l41/doors/single_rate_reduction
desc: |
  Walled door: the attempt to prove the arctic/tropical kills via a
  SINGLE global rate ("a max of finitely many linear-periodic
  sequences is again eventually linear-periodic") is false for
  reducible matrices -- the dim-3 witness on _proof.md has rate 1 on
  even n and 0 on odd n. Walled by Lemma N on _proof.md, whose
  per-residue form absorbs the reducible regime; a hostile
  re-derivation of Lemma N's exchange and stabilization steps,
  described here with no record retained, found no residual
  single-rate assumption.
tags: []
sources: []
status: walled
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T20:53:02Z
---

# research/models_computation/trajectory_forcing_kill_l41/doors/single_rate_reduction

[[research/models_computation/trajectory_forcing_kill_l41/doors/_index|..]]

***

**The attempt.** The natural route to the (C4)/(C5) kills is a
single-rate normal form: argue that a maximum of finitely many
linear-periodic sequences is again eventually linear-periodic (the
maximal rate dominates, then the maximal offset), so every arctic
trajectory is eventually t(n) = lambda * n + c(n mod p) with one
global rate lambda, and a one-line rate argument finishes.

**The refutation.** The reduction is false when the maximal-rate
summand is -oo on some residues: lower-rate summands show through
on those residues and the maximum acquires residue-dependent rates.
The concrete witness (dimension 3, kept on _proof.md as the sharpness
example) is A = `[[-oo, 2, -oo], [0, -oo, -oo], [-oo, -oo, 0]]` with
u = v = (0, -oo, 0): t(n) = n on even n, 0 on odd n -- two genuinely
different rates, one trajectory. Any argument that presumes a single
rate for reducible matrices dies on this dimension-3 witness.

**The wall.** Lemma N on
[[theory/models_computation/L41_trajectory_forcing_kill/_proof|_proof]] is
the repair: the normal form is per-residue from the start, with
rates drawn from the cycle means of the matrix, the reducible case
handled through the SCC condensation, sub-threshold values carried
as exact pattern data, and tied maximal rates handled by the
Gamma-stabilization of the achievable residue tuples. The witness
instantiates Lemma N's form exactly (p = 2, rates 1 and 0), so the
door's failure mode is absorbed, not excluded. A hostile
re-derivation of the two weakest steps -- the allocation exchange
and the tie-case stabilization -- hunting for a hidden single-rate
assumption or an unbounded-pattern leak is described as finding
every maximum ranging over a finite, explicitly enumerated pattern
set; no report or record of it is retained in this repository, so
it adds nothing to the warrant, which is the proof on _proof.md
(author-recorded, tier 0). The evidence's
Lemma-N leg detects the per-residue form empirically on the
reducible regime and pins the witness's rates exactly. Reopening
this door means exhibiting a finite arctic one-letter trajectory
outside Lemma N's form -- the form is proved, so the wall is a
lemma proved on _proof.md.
