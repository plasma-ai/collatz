---
name: theory/g0_cycles/literal_compensation/L10614_block_commutator_admission
desc: "An exact weighted block commutator characterizes native admission after literal block swaps, retaining every determinant prime power."
tags: []
sources: []
id: L10614
statement: |
  Let m>=3 be odd and b0 be odd. Let a positive ordinary native cycle
  have word e, offset b0, determinant D=2^A-m^K and
  d=abs(D)/gcd(abs(D),abs(b0)).
  For consecutive blocks U,V of counts(r,a),(s,b), put c_U=C(U),
  c_V=C(V), X_U=2^a,Y_U=m^r,X_V=2^b,Y_V=m^s. Exchanging U,V changes
  the total carry by 2^S*m^t times
  kappa=(X_V-Y_V)c_U-(X_U-Y_U)c_V, where S is the prefix total and
  t the number of suffix letters. The target is ordinarily admitted at
  the same native offset iff d divides kappa. Several disjoint swaps
  have the sum of their weighted changes. All target rows and closure
  then follow from the literal positive word; original rank is an
  additional guard, not a consequence of the commutator condition.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10614_block_commutator_admission

[[theory/g0_cycles/literal_compensation/_index|..]]

[[theory/g0_cycles/literal_compensation/L10614_block_commutator_admission/_proof|_proof]]: An exact weighted block commutator characterizes native admission after literal block swaps, retaining every determinant prime power.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not received independent whole-statement review. No ordinary-unit
existence theorem or solution of L526 is claimed.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/_index|literal-compensation sketch]] explains this result's
place in the descent attempt and the remaining ordinary-source gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/_index|evidence contract]] states the exact finite
domains, retained witnesses and limitations. Run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/evidence/main.py`
from the repository root. The checks remain active under optimization;
finite checks do not prove the universal clauses of an algebraic statement.

## Roadmap

The stated result has no open clause.
The source-forced lower-rank ordinary return in the linked sketch remains open.
