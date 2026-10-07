---
name: research/models_computation/first_dip_automata_l496/doors/refute_the_certification
desc: |
  Walled attack door: where a refutation of L496 would have to land --
  the sweep (one wrong threshold), the automaton layer (wrong
  minimization), the bridge (non-canonical acceptance), or the
  identity layer (g vs the survivor tables); what the evidence
  already guards and what a fresh verifier should re-derive.
tags: []
sources: []
status: walled
created: 2026-07-23T17:55:59Z
updated: 2026-10-07T21:09:51Z
---

# research/models_computation/first_dip_automata_l496/doors/refute_the_certification

[[research/models_computation/first_dip_automata_l496/doors/_index|..]]

***

**Attack surface.** Four layers could hide an error. (1) The
sweep: a single wrong ray threshold or piece bound corrupts one
class at one level; the two C9 routes share the sweep, the level
builder and the minimizer, so their isomorphism cross-checks the
fold algebra, not the whole pipeline (the card's review, F7), and a
live single-class error at the top levels is caught only by the
size table (F1).
(2) Minimization: a minimizer that merges inequivalent states
changes languages while keeping sizes plausible; the two C9 routes
share one minimizer, so such a defect is outside what C9 can
catch. (3) The encoding bridge:
acceptance of a padded or empty word, or of n = 1, would break the
arithmetic transfer; canonicity rejections are checked explicitly.
(4) The identity layer: C13 ties the g vector to the never-dipped
survivor tables N3/N5 (L497/L498's N_m), so drift-layer corruption
must falsify a table match (the N3/N5 values are evidence literals,
recomputed and confirmed by the review, F2; of the three mutation
legs the review counts one real sensitivity check, F6).

**What a fresh verifier should do.** Re-derive the per-class
affine data from the map definition (not from the sweep), rebuild
minimal automata with a different minimizer (Brzozowski or
Hopcroft against the evidence's Moore), decide emptiness and
disjointness with own products, re-simulate every recorded
witness, and recompute the staircase from integer powers. All of
that is a few hundred lines against a fixed statement; the family
is small enough that full independence is cheap. Spot risks worth
attention: the C10c disjointness product checks cover spot pairs
only, (i, K) for i in {1, ..., 10, K - 1} (the full claim rests on
the set-algebra argument in the _proof.md), and the recorded
shortest witnesses are data with non-unique tie-breaks (check bit
lengths, not integers). Status: walled. The refutation-charge review
of 2026-09-18 behind the card's tier 1 ran eleven attacks across these
layers, among them a rebuild of all 48 minimal automata by a
structurally different route with Hopcroft minimization, and its
verdict was refutation-failed; no refutation attempt has succeeded
against any layer.
