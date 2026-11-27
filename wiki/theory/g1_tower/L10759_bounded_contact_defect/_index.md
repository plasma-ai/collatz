---
name: theory/g1_tower/L10759_bounded_contact_defect
desc: A large contact space has a bounded common residual degree; actual-clock factors admit exact divisions with an explicit unpaid height term.
tags: []
sources: []
id: L10759
statement: |
  Let G in Q[X] have degree less than T, n<T, and let j Q-linearly
  independent pairs v_i=(Q_i,R_i) have grade max(deg Q_i,deg R_i+1)<=n
  and Q_iG-R_i divisible by X^T. If their Q[X]-span has rank two and
  gcd_(i<l)det(v_i,v_l)=X^T F up to a nonzero rational unit, then
  deg F<=2n+1-T-j. For the one-flip family of L10758, taking
  b=r+C+1, n=(T+1)/2+b<T and j=2b+2-C guarantees rank two and
  deg F<=C for every nonnegative integer C. At a rational w=A/B with 0<A<B,
  gcd(A,B)=1, at most ord_(BX-A)F exact root divisions produce a
  specialized independent pair of integral contact pairs. If
  W=(H V-J U)/(BX-A) with H,J integral, H(w)!=0 and the numerator
  vanishing componentwise at w, then W is integral with unchanged
  contact, grade at most n+max(deg H,deg J)-1, and coefficient norm
  at most (norm(H)norm(V)+norm(J)norm(U))/(B-A). No uniform bound
  on the required relation coefficients is asserted.
status: proved
tier: 0
lean: Collatz.L10759.claim
depends_on: [L10758]
created: 2026-10-29T00:20:00Z
updated: 2026-11-23T20:33:20Z
---

# theory/g1_tower/L10759_bounded_contact_defect

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10759_bounded_contact_defect/_proof|_proof]]: Shifted polynomial row reduction bounds the common cross factor and exact division isolates the missing coefficient price.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
retains the common residual factor and the complete division cost.
The number of required algebraic repairs is bounded; their useful
arithmetic size is not proved. The declaration named in the `lean:` field,
`Collatz.L10759.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, and the tier stays as recorded.

**Dependency roles.** [[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 supplies the one-flip minimal-grade bound used to force polynomial rank two]].
The general module lemma and division formula do not require that family.

**How to verify.** Read the module proof and run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py`
from the repository root. Retained finite inputs include actual-clock
root defects and both scalar and polynomial repairs.

## Roadmap

The degree bound and exact repair are closed at author scope. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|continuation requires cofinal root exclusion or a paid relation bound]],
not just degree or saturation.
