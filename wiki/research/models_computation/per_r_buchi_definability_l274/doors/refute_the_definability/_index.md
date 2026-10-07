---
name: research/models_computation/per_r_buchi_definability_l274/doors/refute_the_definability
desc: |
  WALLED: the refutation program against L274, mined from the
  audit record. Two real incidents are preserved as attack
  designs: the register-equality omission (false positive (16, 1)
  at r = 2, c = -1 — the conjunct is load-bearing) and the
  positivity-convention bug (c (X - c rho) > 0 kills every minus
  chain). Both are carried as mutation legs in the evidence; the
  encoding-vs-simulation sweep and the convention pins wall the
  door.
tags: []
sources: []
status: walled
created: 2026-07-23T17:54:11Z
updated: 2026-10-07T21:11:19Z
---

# research/models_computation/per_r_buchi_definability_l274/doors/refute_the_definability

[[research/models_computation/per_r_buchi_definability_l274/doors/_index|..]]

***

**Status: walled — by the proof's unit-clearing argument and the
mutation-falsifiable evidence; the two historical near-misses are
preserved as attack designs.**

The refutation program against
[[theory/models_computation/L274_per_r_buchi_definability/_index|L274]]
has two documented near-misses, both statement-fidelity attacks
rather than proof-step attacks, and both carried as mutation legs
in `evidence/main.py`:

- **The register-equality omission.** The displayed formula once
  lacked the conjunct rho = sum_i 3^(r-1-i) x_i tying the free
  rho to the witnesses. Without it the formula is extensionally
  wrong: (X, rho) = (16, 1) at r = 2, c = -1 satisfies chain,
  tower, and positivity via the witness x_1 = 8, while Real_2^-
  at X = 16 is exactly {(16, 11)}. The defect was display-level —
  the shipped automata always implemented the correct language
  (the congruence tracker reads the actual rho track) — but any
  consumer working from the formula alone would have consumed a
  wrong language. Attack design preserved: check every displayed
  defining formula extensionally against an independent
  simulation, not against the artifact that allegedly implements
  it. The evidence asserts the false positive appears when the
  conjunct is dropped and that the full formula matches
  simulation on the whole sweep.
- **The positivity-convention bug.** A first-run encoding used
  c (X - c rho) > 0 in place of the committed X - c rho > 0. The
  symmetrized form kills every minus chain — it misclassifies
  exactly the 217 realized minus-sign rows of the 12390-pair
  sweep (agreement drops to 12173) — an error catastrophic on the
  minus sign and invisible to plus-sign-only testing. Attack design
  preserved: convention pins (sign conventions, properness
  clauses, anchor choices) must be tested by mutation, not
  assumed; the evidence asserts the wrong convention misclassifies
  exactly the 217 realized minus-sign rows (since
  c (X - c rho) = -(X + rho) < 0 at c = -1, it rejects every minus
  chain) while the committed one matches simulation.

Also probed and closed: a third reading phi(2^r, X, rho) of the uniform
sentence, designed to escape both kill routes of
[[research/models_computation/per_r_buchi_definability_l274/doors/the_uniform_sentence/_index|the_uniform_sentence]]
— it falls under that door's subexponential-encoding scope note: the track
word of 2^r has length r + 1, still o(3^r), so the ~3^r form of Gap A prices
this reading like the binary one. Like that door, this closure is a judgment
modulo the unminted Gap A, not a theorem.

**The wall.** Lemma REG's two directions are short and
self-contained (telescoping identity + unit-clearing + backward
positivity, _proof.md secs. 1-2); the encoding-vs-simulation sweep
(12390 pairs, 0 mismatches) plus the two mutation legs make the
remaining attack surface the domain convention itself, which is
pinned in the statement (v = 1 mid-chain allowed; positivity
form). A refutation would need either a word on which the encoding
and backward simulation disagree (none on the sweep, and Lemma
REG excludes one at every r) or a demonstration that the committed
domain convention differs from the one the statement pins.
