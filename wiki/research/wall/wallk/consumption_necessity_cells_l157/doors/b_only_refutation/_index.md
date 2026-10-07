---
name: research/wall/wallk/consumption_necessity_cells_l157/doors/b_only_refutation
desc: |
  Open kill door: exhibit a sign-blind (B-only) refutation of c = +1
  positive integrality inside a minus-witness cell -- this would
  contradict clause (II) (the proof page's Theorem 1). Expected
  failure mode of any candidate: a smuggled oriented-atom read,
  either fiber-pinning ("x is a value of an M_{3,+1} orbit") or a
  mu-invariant predicate that reads c sign(x); audit the candidate's
  atoms against the mirror lemma's classification first.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:38:28Z
---

# research/wall/wallk/consumption_necessity_cells_l157/doors/b_only_refutation

[[research/wall/wallk/consumption_necessity_cells_l157/doors/_index|..]]

***

**Status: open** (the claim's kill door; nothing has passed through
it).

**The approach.** Refute the claim at its strongest point: produce a
refutation of "positive integral solutions of the cycle equation at
c = +1" inside one of the minus-witness cells (1, 1), (2, 3),
(7, 11), built entirely from sign-blind atoms -- word data, |x|,
integrality, divisibility facts about (D, rho(V)). One such
certificate in one witness cell kills clause (II) (the proof page's
Theorem 1) and with it the page's necessity reading.

**Why the door stays open and what would fool a candidate.** By the
fiber B-isomorphism, any genuinely B-only refutation evaluated on
the minus fiber would refute the cousin's actual cycle -- so a
candidate that appears to work is expected to contain a hidden
oriented-atom read. The two known smuggling shapes, worth auditing
first in any submission: (a) fiber-pinning -- a predicate like "x is
a value of an M_{3,+1}-orbit" reads sign(x) jointly with the fiber
label through the dynamics; (b) the mu-invariance trap -- a
mu-invariant predicate such as "every integral solution satisfies
c x < 0" (true in witness cells, and genuinely exclusionary) reads
the oriented atom c sign(x); mu-invariance is not sign-blindness,
and the proof page's boundary example exists precisely to keep this
route honestly labeled. A candidate survives triage only if every
predicate it uses is B-classified under the mirror lemma's atom
inventory.

**What passing through would establish.** Not just a repair: a B-only
refutation in a witness cell would falsify the fiber B-isomorphism
or the atom classification itself, and either failure would
restructure the wall program's consumption semantics at every
surface that cites the forced-read shape.
