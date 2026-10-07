---
name: research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality
desc: |
  Door-facing lead for post-tape universality, minted as L600: every
  finite odd-start parity word, with the window data it determines,
  is realized on a positive integer orbit strictly after tape
  exhaustion with access payment exactly 0 — no finite-window
  positional conditioning
  forces a new inverse-cylinder bit. Statement, proofs and evidence
  live on the row; the obstruction class stays here as the door
  consumes it.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T02:42:00Z
updated: 2026-10-07T20:43:57Z
---

# research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: open (the door-facing lead; the mathematics is minted).**
Minted as [[theory/g1_tower/L600_post_tape_universality/_index|L600]];
statement, proofs and evidence live on the row. Corrected on
2026-10-07: the obstruction class below is restated as the row's
COROLLARY states it (a satisfiable condition on positional window
data), and the witnessed non-constancy is the clearance's.

## The obstruction class (as the door consumes it)

L600's COROLLARY (as repaired on the row — an independent verification
pass refuted the pd-flag/clearance constancy clause of THEOREM 2(3),
and the card carries the clearance fence with the exact witness
family): no theorem of the form

    [any satisfiable condition on a finite window's positional
     anchor-stream data — the parity word, or what it determines:
     depths and gaps of in-window runs, bank comparisons, regime/exit
     types, stretch lengths, 3-adic writes]
        ⟹  I_J ≥ 1

is true: the antecedent is a function of the window's parity letters,
satisfied by some word, which THEOREM 2 realizes with `I_J = 0` (it
realizes every parity word, not arbitrary conjunctions of derived
values). **pd flags and clearance thresholds are NOT in the free
conditioning class**: they read the unbounded future, the clearance at
a window anchor is not eventually constant in the completion
representative (the row's clearance fence, witnessed), and
conditioning on them is outside the COROLLARY's reach — a
tail-reading input of class (i) below, never a finite-window freebie.
Any proof of the surviving target must consume at least one input that
is **not** positional on a finite window:

- (i) the infinite tail itself — divergence, H1's eventually-always
  quantifier on the infinite pd suffix, or any future-reading window
  functional (pd flags and clearances are of this kind);
- (ii) the seed's own bitlength — i.e. a statement non-uniform in the
  orbit, which is exactly the per-orbit ineffective variant
  [[research/spine_potential/g1_tower_kill_l527/leads/ineffectivity_quantifier_note/_index|ineffectivity_quantifier_note]]
  admits;
- (iii) archimedean data comparing the orbit to its own seed (`x_N`
  against `n`), which the cross-horn entry-6 fence pre-kills through
  L326.

It proves nothing about any divergent orbit, and nothing about H1 or
L527 — an obstruction theorem that deletes a class of proofs; it is
explicitly NOT an L527 kill.

## Evidence

Moved to the row with the mint:
[[theory/g1_tower/L600_post_tape_universality/evidence/_index|L600's evidence]]
composes the four checks and exits 0.
