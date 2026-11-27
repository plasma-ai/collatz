---
name: theory/spine_potential/paid_excursion/L12968_primitive_offset_ancestry
title: "L12968: Primitive return ancestry has one continuing chain"
desc: "Primitive return ancestry has one continuing chain."
tags: []
sources: []
id: L12968
statement: |
  Consider the graph on positive integers with an edge y->Y for each
  k=v_2(y)>=4, writing y=2^k a with a odd and
  Y=(3^k a+1)/2. For a fixed endpoint Y put s=v_3(2Y-1).
  Its predecessors are exactly 2^ell(2Y-1)/3^ell for 4<=ell<=s.
  Only ell=s is coprime to 3; every other predecessor has no predecessor
  in this graph. The entire backward tree has at most
  1+log(Y)/[log(3/2)-(log 2)/4] vertices. Restriction to admissible
  forced-offset returns can only delete edges.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T07:04:49Z
---

# L12968: Primitive return ancestry has one continuing chain

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12968_primitive_offset_ancestry/_proof|_proof]]: Primitive return ancestry has one continuing chain.

***

The [complete author argument](_proof.md) is recorded at tier 0. There is no independent review or formal verification.

## Verification

[[research/spine_potential/paid_excursion/offset_admission/evidence/_index|The exact original-source evidence]] reconstructs the finite witnesses and controls. It does not establish an open asymptotic bound or confer an independent tier.

## Roadmap

The stated result has a complete author argument. [[research/spine_potential/paid_excursion/offset_admission/_index|The complete offset-admission sketch]] identifies the remaining original-source estimate and its scope.
