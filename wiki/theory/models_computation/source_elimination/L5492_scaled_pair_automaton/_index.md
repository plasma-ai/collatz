---
name: theory/models_computation/source_elimination/L5492_scaled_pair_automaton
desc: "An exact scaled-pair automaton distinguishes affine cylinder mergers from isolated integer meetings and gives a stopping-phase obstruction only to the former."
tags: []
sources: []
id: L5492
statement: "For the shortcut 3x+1 map, a relation S=3^a P+b between positive integers, with a integral and b in Z[1/3], evolves by the four parity rows in the proof. On companion even steps b follows the same shortcut map on Z[1/3]. Starting with S=3P+2, any equality T^i(S)=T^j(P) that is an affine identity on a nonempty binary cylinder has i=j and one more companion odd letter than source odd letters. For terminating positive integers x,y, an equal-time meeting exists exactly when their first hitting times of 1 have equal parity. Consequently opposite stopping-time parity excludes such a cylinder identity at that integer, but does not exclude unequal-time literal mergers."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T07:15:07Z
---

# theory/models_computation/source_elimination/L5492_scaled_pair_automaton

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5492_scaled_pair_automaton/_proof|_proof]]: Four exact parity transitions, coefficient matching, and the precise scope of the stopping-time parity obstruction.

***

The [proof](_proof.md) is author-recorded. The state (0,0) certifies an
affine identity. A single integer pair may meet at another state, so this
automaton does not give an impossibility theorem for literal mergers.

The [paired-orbit analysis](../../../../research/models_computation/recursive_source_guards/_pair_automaton.md)
uses this distinction in the unresolved original-source cover. Its
[evidence](../../../../research/models_computation/recursive_source_guards/evidence/_index.md)
checks the recurrence, retained words and exact scope counterexamples.

## Roadmap

The stated identities and phase obstruction are proved at author standing.
No assertion of global guard exhaustion follows from them.
