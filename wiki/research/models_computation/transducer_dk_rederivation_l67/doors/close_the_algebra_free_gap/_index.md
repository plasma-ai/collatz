---
name: research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap
desc: |
  Dormant door: extend the algebra-free anchor from the certified
  k <= 6/6/5 to the algebra route's horizons k <= 18/12/12. The
  compose ladder walls in the subset construction at budget
  400,000 while minimal |R_j| grows roughly m-fold per level; known
  dead ends -- reversed composition order (strictly worse) and
  per-class affine decomposition (reintroduces the algebra) -- are
  recorded here.
tags: []
sources: []
status: dormant
created: 2026-07-23T16:40:00Z
updated: 2026-10-07T20:53:02Z
---

# research/models_computation/transducer_dk_rederivation_l67/doors/close_the_algebra_free_gap

[[research/models_computation/transducer_dk_rederivation_l67/doors/_index|..]]

***

**Dormant** (nothing wrong; the wall is a resource fact and
nobody has pushed past it).

**The gap, stated exactly.** The claim anchors the algebra-free
equivalence at k <= 6 (m = 3 rigs) and k <= 5 ((5,+1)); the algebra
route's certificate family runs to k <= 18 on the main rig (3,+1)
and k <= 12 on (3,-1) and (5,+1), per
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129]].
Between the two, the algebra-free anchor is direct orbit simulation
only -- exhaustive and randomized oracles, not a second
construction. An isomorphism at those horizons would make the
cross-validation total.

**Where it walls.** The ladder step R_{j+1} = R_j o T_rel walls
inside composition's subset construction (before minimization) at
state budget 400,000: j = 7 for m = 3, j = 6 for (5,+1). The
minimal sizes |R_j| grow roughly m-fold per level (ratios near 3 for
m = 3, climbing from 4.27 to 4.70 for m = 5 at j <= 5; exact table
on the claim page), far below the budget -- the blow-up is an
artifact of determinizing the middle-track projection, not of the
relations themselves.

**Dead ends.**

- **Reversed composition order.** Computing T_rel o R_j instead of
  R_j o T_rel is strictly worse: the wall arrives at j = 5 for
  m = 3. (A side observation recorded at construction time; the
  independent review described on the claim page, which left no
  record, deliberately did not reproduce it, since reproducing it
  requires modifying the builder, and marked it non-load-bearing.
  It is repeated here with that status: a dead-end datum, not a
  certified table row.)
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
at k = 18 isomorphism on the main rig and k = 12 on the cousins.
