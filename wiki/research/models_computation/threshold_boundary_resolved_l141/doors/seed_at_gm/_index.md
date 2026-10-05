---
name: research/models_computation/threshold_boundary_resolved_l141/doors/seed_at_gm
desc: |
  Open frontier door: any future MS boundary work should be seeded
  directly at property (GM) — boundaries not eventually per-residue
  polynomial for any fixed modulus — rather than at any threshold,
  keying, or presentation refinement. Everything on the
  fixed-modulus side of (GM) is dead by the collapse criterion; the
  two candidate routes into (GM) territory (orbit-local
  tie-forcing; the automata-side coverage structure of L69) are
  recorded with what each would have to deliver.
tags: []
sources: []
status: open
created: 2026-07-23T19:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/threshold_boundary_resolved_l141/doors/seed_at_gm

[[research/models_computation/threshold_boundary_resolved_l141/doors/_index|..]]

***

**Open.** This is the frontier door of the MS program.
L141's collapse criterion kills every threshold form that is
eventually per-residue polynomial for some fixed modulus, whatever
its presentation; the necessity statement puts every surviving MS
boundary in (GM) territory. The operational consequence: any
future MS child should be seeded directly at (GM). Starting from a
shape, a keying, or a threshold organization and asking "is this
eventually per-residue polynomial?" re-derives this page; the
productive question is what machinery runs where NO fixed modulus
stabilizes the keying.

Two candidate routes, with what each must deliver:

1. **Orbit-local tie-forcing.** A descent obstruction along single
   orbits that never aggregates values into per-class polynomials.
   The per-fixed-modulus machinery of
   [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
   fails under (GM) at every step (degree kill, flood, CRT walk,
   cycle equalization — each needs one polynomial per class mod
   some P); an orbit-local replacement would need tie or descent
   conclusions from the realized orbit structure alone,
   key-agnostic. No such tool exists in this corpus.
2. **The automata-side route.** The Terras-coding relation is not
   synchronized-regular
   ([[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]):
   the same growing-modulus structure seen from the word side —
   live prefixes carry unbounded extension state, which is exactly
   what (GM) says about the keying. One structure, two formalisms.
   A transfer theorem making that identification precise (e.g.
   deriving from non-synchronized-regularity that some family of
   (GM) boundaries is impossible, or conversely constructing a
   (GM) candidate from the coding automata) would decide territory
   this page can only fence.

A decision of (c-inf) by either route is new technology, not a
gap-filling calculation. Whoever opens this door should consume
L141's collapse criterion as the outer boundary: any candidate
that fails (GM) on inspection is dead on arrival.
