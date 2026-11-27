---
name: theory/g1_tower/L3332_confluent_contact_repair
desc: One reduced confluent quotient removes an entire rational cross-root multiplicity without increasing contact grade; its arithmetic height remains the quantitative input.
tags: []
sources: []
id: L3332
statement: |
  Let G in Q[X], T>=1, and U,V in Z[X]^2 have contact QG-R divisible
  by X^T and grade max(deg Q,deg R+1)<=n. Let D=BX-A, where
  0<A<B and gcd(A,B)=1, put w=A/B, and suppose U(w)!=0 and
  t=ord_D det(U,V)>=1 is finite. There is a unique rational polynomial
  P of degree<t such that V-PU is componentwise divisible by D^t.
  Write P=J/H with H>0, J integral and gcd(H,coefficients of J)=1.
  Then W=(HV-JU)/D^t is integral, has the same contact order,
  has grade<=n-1, and satisfies det(U,W)(w)!=0 and
  norm(W)<=(H norm(V)+norm(J)norm(U))/(B-A)^t for coefficient l1 norms.
  P and its primitive representation are independent of the chosen
  component of U that is nonzero at w. They are computable from the
  first t homogeneous Taylor coefficients of that component and of V
  by the explicit integer recurrence and COMPLETE coefficient gcd in
  the proof. In L10760, after dividing a common D-factor of a selected
  vector, a cofinal bound log2(H+norm(J))=o(kT) on one such initial-pair
  confluent quotient at each chosen stage suffices for the prescribed-clock
  irrationality conclusion; no estimates on intermediate repaired pairs are needed.
  Neither this confluent height bound nor an arbitrary-H1 supplier is asserted.
status: proved
tier: 0
depends_on: [L10759, L10760]
created: 2026-10-29T02:20:00Z
updated: 2026-10-29T02:19:46Z
---

# theory/g1_tower/L3332_confluent_contact_repair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3332_confluent_contact_repair/_proof|_proof]]: Truncated local inversion removes the whole cross-root multiplicity, with one complete integer reduction and unchanged full contact.

[[theory/g1_tower/L3332_confluent_contact_repair/evidence/_index|evidence/]]: Exact initial-jet reconstruction checks multiplicities through twenty, complete confluent content and original-bank margins in both controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is an
exact algebraic repair and a conditional height implication. It does
not prove a new complete-source irrationality or L527.

**Dependency roles.**
[[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 supplies a selected pair with bounded actual-clock multiplicity and the contact division interface]].
[[theory/g1_tower/L10760_one_flip_paid_space/_index|L10760 supplies the complete original-bank forms and their positive three-map margin]].
The general confluent lemma does not require trace symbols.

**How to verify.** Read the proof and run
`uv run --no-sync python -O wiki/theory/g1_tower/L3332_confluent_contact_repair/evidence/main.py`
from the repository root. The [finite evidence](evidence/_index.md)
uses retained contact vectors, reconstructs the confluent quotient
independently of its known answer, and keeps every specialized
coefficient gcd and original prefix in the bank tests.

## Roadmap

The uniformity requirement along an unknown chain of repairs has been
replaced by one invariant of an initial pair. Its complete confluent
content or its directly reduced quotient norm must still be bounded.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/fixed_clock|fixed-clock continuation distinguishes this input from zeroth-order proportionality and from arbitrary-H1 acquisition]].
