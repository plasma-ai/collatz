---
name: research/models_computation/first_dip_automata_l496/doors/refute_the_certification
desc: |
  Attack door: where a refutation of L496 would have to land --
  the sweep (one wrong threshold), the automaton layer (wrong
  minimization), the bridge (non-canonical acceptance), or the
  identity layer (g vs the survivor tables); what the evidence
  already guards and what a fresh verifier should re-derive.
tags: []
sources: []
status: walled
created: 2026-07-23T17:55:59Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/first_dip_automata_l496/doors/refute_the_certification

[[research/models_computation/first_dip_automata_l496/doors/_index|..]]

***

**Attack surface.** Four layers could hide an error. (1) The
sweep: a single wrong ray threshold or piece bound corrupts one
class at one level; the evidence's mutation leg shows the
two-route isomorphism catches a nulled fresh class, and the
independent event route never shares fold data with route 1.
(2) Minimization: a minimizer that merges inequivalent states
changes languages while keeping sizes plausible -- an actual
defect of this shape was caught during authoring by the two-route
cross-check on (5,+1) at level 5, which is the strongest
single reason to rely on C9's design. (3) The encoding bridge:
acceptance of a padded or empty word, or of n = 1, would break the
arithmetic transfer; canonicity rejections are checked explicitly.
(4) The identity layer: C13 ties the g vector to the independently
published survivor tables, so drift-layer corruption must falsify
a table match; the mutation leg confirms one perturbed entry
breaks it.

**What a fresh verifier should do.** Re-derive the per-class
affine data from the map definition (not from the sweep), rebuild
minimal automata with a different minimizer (Brzozowski or
Hopcroft against this page's Moore), decide emptiness and
disjointness with own products, re-simulate every recorded
witness, and recompute the staircase from integer powers. All of
that is a few hundred lines against a fixed statement; the family
is small enough that full independence is cheap. Spot risks worth
attention: the C10c disjointness product checks cover spot pairs
only (the full claim rests on the set-algebra argument in the
_proof.md), and the recorded shortest witnesses are data with
non-unique tie-breaks (check bit lengths, not integers). Status:
open attack surface documented; no refutation attempt has
succeeded against any layer.
