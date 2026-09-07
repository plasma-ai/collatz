---
name: research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap
desc: |
  Dormant door: extend the algebra-free anchor from the certified
  k <= 6/6/5 to the algebra route's full k <= 18 horizon. The
  compose ladder walls in the subset construction at budget
  400,000 while minimal |R_j| stays near m^j; known dead ends --
  reversed composition order (strictly worse) and per-class affine
  decomposition (reintroduces the algebra) -- are recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap

[[research/models_computation/transducer_dk_rederivation_l67/doors/_index|..]]

***

**Dormant** (nothing wrong; the wall is a resource fact and
nobody has pushed past it).

**The gap, stated exactly.** The claim anchors the algebra-free
equivalence at k <= 6 (m = 3 rigs) and k <= 5 ((5,+1)); the algebra
route's certificate family runs to k <= 18 (main rig). Between the
two, the algebra-free anchor is direct orbit simulation only --
exhaustive and randomized oracles, not a second construction. An
isomorphism at k <= 18 would make the cross-validation total.

**Where it walls.** The ladder step R_{j+1} = R_j o T_rel walls
inside composition's subset construction (before minimization) at
state budget 400,000: j = 7 for m = 3, j = 6 for (5,+1). The
minimal sizes |R_j| grow like m^j (exact table on the claim page) --
the blow-up is an artifact of determinizing the middle-track
projection, not of the relations themselves.

**Dead ends.**

- **Reversed composition order.** Computing T_rel o R_j instead of
  R_j o T_rel is strictly worse: the wall arrives at j = 5 for
  m = 3. (A side observation recorded at construction time; an
  independent re-verification pass deliberately did not re-reproduce
  it, since reproducing it requires modifying the builder, and
  marked it non-load-bearing. It is repeated here with that status:
  a dead-end datum, not a certified table row.)
- **Per-class affine decomposition.** Splitting R_j by residue class
  and composing affine pieces would collapse the state blow-up --
  and reintroduce exactly the parity-prefix algebra whose absence is
  the claim's content. Not a route: a certificate produced this way
  would not be algebra-free, so the door's goal excludes it by
  definition rather than by difficulty.

**What opening it would take.** A bounded intermediate
representation for the composition -- any way of computing the
composed relation's minimal automaton whose intermediate state count
is polynomial in |R_j|min rather than in the subset construction's
blow-up. Candidates worth exploring: on-the-fly determinization
interleaved with bisimulation reduction (minimize while
determinizing, never materializing the full subset space), or a
wheel-of-residues product order that keeps the middle track short.
Success is measurable: the door is open the day R_7 (m = 3) builds
inside budget with its minimal automaton certified; the door is done
at k = 18 isomorphism on the main rig.
