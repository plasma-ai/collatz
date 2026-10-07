---
name: research/models_computation/dk_machine_rederivation_l129/doors/algebra_free_anchoring
desc: |
  Open door: anchor the D_k re-derivation without the parity-prefix
  algebra beyond small k. The algebra-free transducer route
  (composition/projection from the one-step bit transducer, L67)
  certifies isomorphism with these automata only at k <= 6 for the
  m = 3 rigs and k <= 5 for (5, +1) — a documented composition wall;
  every larger k is anchored by the algebra plus exhaustive and
  adversarial semantics only.
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:09:51Z
---

# research/models_computation/dk_machine_rederivation_l129/doors/algebra_free_anchoring

[[research/models_computation/dk_machine_rederivation_l129/doors/_index|..]]

***

**The gap.** Two genuinely independent routes to the D_k automata
exist: this claim's parity-prefix algebra (two internal derivations,
two constructions) and the algebra-free route of
[[theory/models_computation/L67_transducer_dk_rederivation/_index|L67]],
which composes the one-step bit-level transducer with itself and
projects, never touching the algebra. The routes are machine-checked
isomorphic exactly where the algebra-free route reaches: k <= 6 for
the m = 3 rigs and k <= 5 for (5, +1) — CERTIFIED at those levels
and no further (the subset-construction blowup documented at L67
stops the composition; the growth of the relation layer is a
measured ratio approaching x3 per level at m = 3, climbing from
x4.27 to x4.70 at m = 5). At k beyond the
wall, the automata of this claim rest on the algebra plus the
exhaustive characterization identities, the dual-construction
equivalence (checked to k = 14 at (3, +1) and k = 12 for the
cousins, so absent at k = 15..18), and the adversarial samples
(k = 17, 18 at (3, +1)) — strong, but all inside the algebra
worldview.

**What would open it.** Any of: a composition strategy that pushes
the algebra-free route past the wall (smarter intermediate
minimization, relation-layer factoring, or a bounded-width
certificate for the composed subset automaton); a third route (e.g.
a logic-based definition of enc(D_k) checked by a decision
procedure) reaching k in the 10-18 band; or a proof that the
one-step transducer composition must blow up, which would wall this
door honestly at the transducer layer and leave the algebra as the
only scalable anchor.

**Interface note.** The wall levels (6/6/5) are certification
boundaries of the algebra-free route, not doubts about these
automata: at every certified level the isomorphism holds exactly.
The door is about independence of anchoring, not about correctness
evidence, which the main artifacts carry.
