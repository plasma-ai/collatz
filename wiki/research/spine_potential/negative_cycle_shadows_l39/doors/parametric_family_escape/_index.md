---
name: research/spine_potential/negative_cycle_shadows_l39/doors/parametric_family_escape
desc: |
  Door (walled by the statement's scope): escape the kill through
  parametric class families. The distance-to-shadow family splits the
  odd integers so that no single member hosts arbitrarily deep
  shadows, defeating the pigeonhole member-wise -- which is exactly
  why the claim is scoped to the finite-residue fragment; the family
  direction is resolved at the capstone.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T20:53:26Z
---

# research/spine_potential/negative_cycle_shadows_l39/doors/parametric_family_escape

[[research/spine_potential/negative_cycle_shadows_l39/doors/_index|..]]

***

Walled by the claim's scope qualifier: the escape is real and the
statement is drawn around it.

**The approach.** Evade the pigeonhole by partitioning the odd
integers into a parametric FAMILY of residue classes rather than
finitely many. Explicit witness (elementary; L62's evidence realizes
member_6 of x = -5, the class 59 mod 128): for
a recharge-cycle element x, the distance-to-shadow family
member_k = {odd n : v2(n - x) = k} -- one class mod 2^{k+1} for each
k, partitioning the positive odds since x < 0 -- gives every member
shadows of depth exactly k. No single class hosts arbitrarily deep
shadows: the family excludes deep shadows per-member by SPLITTING,
so both prong (a)'s falsification and prong (b)'s "no residue
refinement excludes them" fail member-wise.

**The wall.** The claim of record inserts FINITE where the escape
bites: the kill is scoped to the finite-residue fragment of L38's
(K). Against the scoped statement the escape does not apply -- this
is a wall by honest scoping, not a theorem-brick refuting the escape.
The theorem's pigeonhole genuinely requires finiteness, and the
statement says so.

**What survives.** The family direction is the capstone's business:
[[theory/spine_potential/L62_t_gauge_capstone/_index|L62]] closes it for
memoryless global rules -- give-back included --
over ANY admitted partition (its expanding-word construction plants a
fresh witness inside every residue class, member_k included, and a
memoryless rule dead on the word is dead at phase 0), and for all
global rules over finite residue partitions of any moduli.
History-reading global rules against per-member-bounded families
remain open on L62's ledger, as do class-adaptive rules against
unbounded families; the history-reading gap is genuine by L38's family-firing
convention (per-member finiteness, uniform-argument discharge, no
uniform bound), not a definitional artifact.
