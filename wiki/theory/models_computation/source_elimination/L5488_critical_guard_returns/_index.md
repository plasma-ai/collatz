---
name: theory/models_computation/source_elimination/L5488_critical_guard_returns
desc: "Mixed relative returns and a return through translation states preserve one critical compiler companion and its original rank threshold."
tags: []
sources: []
id: L5488
statement: "For the shortcut 3x+1 map, define the paired words W0/U0, P/P', Q/Q', A/A', C/C' and V/V' in the Word pairs table, and B=QP, B'=Q'P'. For any j>=0 and finite word sigma over {A,B}, every positive n divisible by three whose literal prefix is W0 C^j P sigma V has the same positive companion m=(3n+11)/4. Its literal word is U0 (C')^j P' sigma' V', it meets the source, its length is two less and its odd count one less than the source's. With rho(x)=(2/3)^v3(x_odd+1)(x_odd+1), rho(m)=(n+5)/2<rho(n)=n+1. Every j,sigma gives infinitely many such originals. P carries X=256Z+895 to X=128Z+219, A and B return the latter relation, and C returns the former through the translation states X=Z+8 and X=Z+6; all use the same two positive integer orbits."
status: proved
tier: 0
depends_on: [L5487]
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5488_critical_guard_returns

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5488_critical_guard_returns/_proof|_proof]]: The original compiler head, exact integer-state transitions and a translation return prove the recursive word families.

***

The [proof](_proof.md) is author-recorded at tier 0. This supplies
infinite recursive guard families on the complement of a one-EOE seed.
Neither the family nor its unchanged smaller companion covers all
outward guards.

## Word pairs

Each row lists forward words of the source and companion respectively.
Concatenation is literal and sigma' substitutes the companion word for
each letter of sigma. B is defined by QP.

| Name | Source word | Companion word |
| --- | --- | --- |
| W0 / U0 | (OOE)^7 OOEOE | O^16 |
| P | OOEOOEOOEOOEOOEOOEOOOEOOOEOOEOOE | OOOOOOOEOOOOEOEOEEOEOEOOOOOEOEEEO |
| Q | OOOOEOOEOOEOOOOOEOOOEOOE | OOEOOOEOOOOOOOOEOOOOOEE |
| A | OOOE | OOEO |
| C | OOEOOEOEOOOOEOOEOOOOOEEOOOEOEOOEOOEOOEOOEOOEOOEOE | OOOOOOOEOOOOEOEEEOEOEOEOEEEOEOEEEOEOOOOOOOOOOOOOO |
| V | (OOE)^3 O | OOEOOOEOO E^8 |

**Dependency role.**
[[theory/models_computation/source_elimination/L5487_fixed_excess_return/_index|L5487 supplies the literal A return and V terminal at the relative 128Z+219]].
The other rows are checked in the proof by their actual paired odd gaps.
[[research/models_computation/recursive_source_guards/evidence/_index|The retained evidence]]
replays twenty-four mixed-return witnesses, fifteen C-return witnesses
and the exact transition identities. It also retains a same-original
return raising v2(11Z+19) from 3 to 82. A valuation that decreases on A
alone is therefore not a global ranking function for A and B.

## Roadmap

The stated guard families are closed at author standing. The
[[research/models_computation/recursive_source_guards/_guard_closure|conditional protected-walk argument]]
could consume an infinite walk with this same companion, but only after
all outgoing fractional and signed guards are handled.
[[theory/models_computation/source_elimination/L5489_unconditional_shadow_closure/_index|L5489 refutes unconditional dominance by this one companion]];
it leaves that missing closure obligation explicit.
