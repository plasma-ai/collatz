---
name: theory/g0_cycles/L2116_macro_context_rigidity
desc: "L2116: a distinct equal-count replacement on at most 49/50 of a long ordinary macro cycle cannot preserve ordinary closure; primitive cycles have no repeated block of weight at least 1/50."
tags: []
sources: []
id: L2116
statement: |
  Use either A(Y)=(3^12 Y+607537)/2^17, B(Y)=(3^10 Y+70025)/2^16,
  or A_W(W)=(3^12 W+111031013)/2^17, B_W(W)=3^10 W/2^16.
  Give A physical weight 12 and B physical weight 10. Suppose a mixed
  word of total physical weight v>=20000 has a positive ordinary integer
  fixed point. Conditional on the published-source-qualified L328 bound,
  replacing a contiguous window R by a distinct word R' with the same
  numbers of A and B cannot leave an ordinary integer fixed point when
  the window weight is at most 49v/50. Windows may be cyclically placed.
  Consequently, if the original word is primitive, no two distinct cyclic
  positions begin the same proper block of physical weight at least v/50.
  The same consequence applies to ordinary cyclic Q solutions after
  expansion into A_W,B_W and reduction to the primitive macro word,
  when its physical weight is at least 20000.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T15:56:48Z
updated: 2026-10-26T15:56:48Z
---

# theory/g0_cycles/L2116_macro_context_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2116_macro_context_rigidity/_proof|_proof]]: Disjoint ordinary domains make word maps distinct; a local numerator bound and the full conductor force replacement rigidity.

[[theory/g0_cycles/L2116_macro_context_rigidity/evidence/_index|evidence/]]: Exact exponential constants, local numerator identities, finite domain injectivity, and a changed-forcing replacement control.

***

The [proof](_proof.md) removes a common context from two ordinary closure
equations. The remaining numerator difference must be a nonzero multiple
of the full conductor, while its size is too small. The comparison permits
separated equal blocks; they need not be consecutive powers.

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the lower bound for the full positive conductor]].
Its underlying Rhin proposition is consumed as published, at claims-checked,
proof-unverified source standing. The conclusion retains that qualification.

[[theory/g0_cycles/L2112_seed_macro_minimum_count/_index|L2112 places every possible ordinary mixed macro cycle above the count threshold used here]];
the W extension of that argument is written in L2114. This is an
application of the stated theorem, not an additional premise of its
v>=20000 formulation.

The [large-excursion repair](../../../research/g0_cycles/coupled_height_excursions/excursion_reductions.md)
uses the result on a control with no long powers but long separated
contexts. No theorem forces such a context in every ordinary source.

**Standing.** Author-recorded conditional proof, tier 0. This result does
not construct a half-cell target or exclude every macro cycle.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2116_macro_context_rigidity/evidence/main.py`.
The evidence tests exact constants, the local replacement identity,
word-map injectivity on a declared finite domain, and a changed-forcing
control. The universal argument is in the proof.

## Roadmap

The replacement and repeated-context conclusions are complete under the
stated premise. Supplying a large repeated context from arbitrary ordinary
closure remains open; rational height information alone is insufficient.
