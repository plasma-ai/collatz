---
name: theory/g0_cycles/L2115_literal_cut_core_obstruction
desc: "L2115: an ordinary literal cut retains the whole conductor in its 2/3-free cross-difference core, even after reverse concatenation reductions."
tags: []
sources: []
id: L2115
statement: |
  Let a mixed cyclic word in A(Y)=(531441Y+607537)/131072 and
  B(Y)=(59049Y+70025)/65536 close on positive ordinary integers.
  Its totals are u=17m+16n, v=12m+10n and D=2^u-3^v>0.
  Split one complete traversal into nonempty words P,Q, with maps
  (pY+c)/q and (sY+b)/r, and suppose kappa=c(r-s)-b(q-p) is nonzero.
  Then kappa=D*(Y_j-Y_0), and D divides its positive 2/3-free core J.
  Any sequence of inverse moves of (U,V)->(U,UV),(U,VU),(UV,V),(VU,V)
  preserves J. Let v0 be the combined physical count of a resulting
  pair. Conditional on L328 with its published-source qualification,
  if v0>=60 then 3^(2v0)>720^2*J^2*v0^30 is false.
  Under the same v0>=60 assumption, if z=v0+min(v(U),v(V))<=v, then
  2^(47z+48v0)>[720^2*J^2*z^30]^30 is false as well.
  The conclusion applies also to a literal split of any positive number
  of complete traversals, with that traversal's totals. It does not cover
  power extraction or other operations that change the core.
status: proved
tier: 0
depends_on: [L328]
created: 2026-10-26T14:55:50Z
updated: 2026-10-26T14:55:50Z
---

# theory/g0_cycles/L2115_literal_cut_core_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2115_literal_cut_core_obstruction/_proof|_proof]]: Literal boundary equations retain D in the core; monotone logarithm bounds defeat both criteria throughout core-preserving reductions.

[[theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence/_index|evidence/]]: Exact cut identities, complete finite reverse-concatenation trees, and a power-extraction scope control for L2115.

***

The [proof](_proof.md) obstructs two numerical sufficient criteria at
ordinary literal cuts and after removing shared block context by the
four indicated inverse moves. It does not refute the criteria as
consumers on supplied seed pairs, or exclude every reduction that changes
the cross-difference core.

**Dependency role.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 gives the conductor lower bound in the numerical comparison]].
Its Rhin input is consumed as published, at claims-checked,
proof-unverified source standing. The cut identity and core invariance
do not need that input.

The [context and reduction analysis](../../../research/g0_cycles/coupled_height_excursions/context_spacing.md)
explains why shorter seeds alone do not meet the missing supplier:
their reduction must also remove a controlled part of this core.

**Standing.** Author-recorded, tier 0, with the stated conditional
numerical part. No independent review or whole-cycle exclusion is asserted.

**Evidence.** Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2115_literal_cut_core_obstruction/evidence/main.py
```

The controls explicitly change the forcing when they clear an ordinary
denominator. They are not unit-forcing integer counterexamples.

## Roadmap

The stated obstruction is complete. A core-changing reduction with proved
ordinary-source coverage remains an open input to the selector route.
