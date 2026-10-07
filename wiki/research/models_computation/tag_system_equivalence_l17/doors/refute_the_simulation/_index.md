---
name: research/models_computation/tag_system_equivalence_l17/doors/refute_the_simulation
desc: |
  Walled door: the refutation program against the exact simulation
  claim -- word-by-word inventory falsification with phase-overlap
  consistency, independent-stepper diffing over a large word
  corpus, composition falsification against exact T-orbits, a
  vacuity attack on the charter bridge, and pressure on the three
  weakest joints. All attacks run to ground; the bricks are the
  _proof.md inductions and the re-realized machine legs with mutation
  controls.
tags: []
sources: []
status: walled
created: 2026-07-23T16:30:00Z
updated: 2026-10-07T21:13:52Z
---

# research/models_computation/tag_system_equivalence_l17/doors/refute_the_simulation

[[research/models_computation/tag_system_equivalence_l17/doors/_index|..]]

***

**Walled.** Every attack below was run to ground. Where the
brick is a theorem it is one of the inductions on
[[theory/models_computation/L17_tag_system_equivalence/_proof|_proof]]; the
rest is recorded here as honest judgment so a future attacker starts
where the last one stopped. The machine legs are re-realized in the
claim's `evidence/main.py` with mutation controls.

**Attack 1 (falsify the inventory).** The statement commits to the
exact word at every step of every segment, including the overlap of
the two phase descriptions at shared step indices -- the strongest
falsification surface the claim exposes. Rebuild the claimed
inventory independently, assert overlap consistency separately, and
diff every step of the actual run against it; then hunt endpoint and
step-count drift far beyond the word-by-word zone. Run to ground:
zero deviations word-by-word and zero endpoint drift on ranges well
past where any phase-boundary off-by-one would first bite. Brick:
the a/b/c-phase inductions of _proof.md clauses (i)/(ii); the evidence
re-realizes both legs and the phase-overlap assertion.

**Attack 2 (break a stepper).** The claim is only as good as the
step semantics; two implementations biased the same way would hide a
convention error (delete-then-append versus append-then-delete,
head read before or after deletion). Diff two independently written
steppers -- string slicing versus deque mutation -- across an
exhaustive short-word corpus, not just encodings, so disagreement
off the reachable language would also surface. Run to ground: the
steppers agree everywhere; the conventions block of the claim pins
the one place the orderings could differ (words of length < 2,
declared halted). The mirrored-production mutation control (P(a) =
cb), one of four mutated systems the harness must and does catch,
shows it detects a production-orientation error of this kind; no
mutation control perturbs the step order itself.

**Attack 3 (composition and halt location).** Clause (iii) is where
a simulation claim usually leaks: a halt strictly inside a segment,
a pure-a word visited off the checkpoint list, or a miscounted
segment sum would all break the equivalence while leaving (i)/(ii)
intact on small cases. Replay full runs against exact T-orbits --
halting word, checkpoint sequence observed (never assumed) with
multiplicity and order, exact total step count -- including long
spiky orbits chosen adversarially. Run to ground: the halt-location
analysis of _proof.md (iii) is exhaustive (length inventory inside
segments, T maps positives to positives), and the machine leg
confirms it on every tested orbit.

**Attack 4 (vacuity of the bridge).** On any range where every orbit
reaches 1, the bare iff of clause (iv) is vacuously true -- checking
it directly would test nothing. The honest target is the
interleaving decomposition: the C-orbit must equal the T-orbit with
3v+1 inserted after each odd v, every inserted value even and never
1. Run to ground: the decomposition is proved by the two-case
induction of _proof.md (iv) and machine-checked as a decomposition, not
as an iff; 1 = 3v+1 having no positive solution is the whole content
of the never-1 clause.

**Attack 5 (the weakest joints).** Three joints carry the argument:
the pivot step of (ii), where the head is read before the two
distinct symbols "ab" are deleted and the phase-driving c is exposed
rather than produced; the exhaustiveness of the halt location in
(iii); and the n = 1 / m = 1 edge cases where the encoding is
already halted or a segment ends at a^1. Run to ground: each joint
is written out explicitly in _proof.md (the pivot step as its own
displayed step, exhaustiveness as its own paragraph, the edges in
the base cases), and each is exercised concretely by the evidence
(word-by-word at the pivot indices, no-premature-halt and
no-intermediate-pure-a flags, n = 1 and n = 2 in every composition
range).
