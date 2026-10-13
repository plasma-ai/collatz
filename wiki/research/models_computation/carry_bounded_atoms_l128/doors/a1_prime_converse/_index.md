---
name: research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse
desc: |
  Open door: settle the A1' converse — prove that the live Nerode
  classes of W^(C) are EXACTLY the binding-endpoint atoms (every
  effective endpoint genuinely separates), or exhibit an atom that
  splits across it. Machine-corroborated at every feasible cell
  (sandwich equalities at 5 of 9), consumed by nothing — a pure
  structure question.
tags: []
sources: []
status: open
created: 2026-07-23T18:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse

[[research/models_computation/carry_bounded_atoms_l128/doors/_index|..]]

***

**Question.** Lemma A1 proves live Nerode classes are UNIONS of
the atoms cut by binding endpoints. Is the converse true — does a
binding endpoint strictly between two reachable values always
witness Nerode-inequivalence, so that classes are EXACTLY the
atoms? Settle it either way: prove that every binding endpoint
between reachables separates (e.g. by constructing, from the
endpoint's witness word, a genuinely separating word), or exhibit
a rig, C, and an atom boundary across which two reachable values
are Nerode-equivalent.

**What is known.** The obstruction to the easy argument: an entire
interval J_w can lie strictly inside the gap between two states,
with both outside and agreeing on w. Corroboration: the A/B
sandwich (depth-8 behavior signatures vs endpoint atoms, requiring
atoms(binding) <= signatures <= atoms(all)) observed EQUALITY
atoms(binding) = signatures at every cell where it ran — all three
rigs at C = 1 (8 = 8, 8 = 8, 7 = 7) and (5, +1) at C = 2 (16 = 16)
and C = 4 (25 = 25); the m = 3 cells at C = 2, 4 exceed the state
cap and were skipped. Every Theorem-D chain certificate is
per-pair witnessed and consumes nothing from this door.

**Why it stays open and does not block.** Nothing consumes A1':
Theorem D's bounds are converse-free, and
[[theory/models_computation/L114_carry_language_nonregular/_index|L114]]
proves non-regularity without it. Its only load would be
interpretive — "regular implies the effective-endpoint table
freezes" needs A1', which is why the growth tables on the claim
page are labeled a signal, not a criterion. With L114 in place the
regularity question is closed anyway; what would still be
valuable is the structure fact itself (an exact atom = class
correspondence would make the live Nerode quotient of W^(C) fully
computable interval geometry).

**Attack surface.** (1) Prove the C = 1 case first: the effective
endpoints arrive one per depth in a rigid linear pattern (same at
m = 3 and m = 5), and each new endpoint's witness word is short —
a hand analysis of which continuations distinguish the two sides
looks tractable. (2) Search for a splitting atom by raising the
sandwich state cap at (3, +1), C = 2: the first cell where the
sandwich was skipped is the first place a strict inequality
atoms(binding) > signatures could appear. (3) The rerun line for
the sandwich data is the claim's evidence in full mode. (4) A
published exact language for the terrain sits on the shelves:
[[../library/anashin_2011_van_der_put_automata/_index|the p-adic dynamics shelf records
Anashin's automata-finiteness criterion, characterizing finite-state
1-Lipschitz maps purely by their van der Put coefficients]] — a
machine-independent handle on exactly the finite-state boundary
this door's atom = class question skirts (A1's own criterion:
finitely many two-sided binding endpoints implies regular); tier-0
literature context, consumed nowhere.
