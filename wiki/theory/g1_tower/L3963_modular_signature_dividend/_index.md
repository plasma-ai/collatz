---
name: theory/g1_tower/L3963_modular_signature_dividend
desc: "Repeated full residue signatures need not survive as maximum primitive content."
tags: []
sources: []
id: L3963
statement: |
  For a gap-one tape with positive strictly increasing depths, put
  S_k=sum_(j=1..k)d_j and a_k=2^k(2/3)^S_k. Choose m>=2, N>=1 and boundaries
  s_1<...<s_m, s_1>=m+1, at which (S_s,...,S_(s-m)) is constant
  modulo N. In the complete degree-m kernel with m-1 interval-sum
  contacts, evaluated by U=B(1), V=-[BF]_(<=s_1-1)(1), the largest
  prime-to-six content of a primitive coefficient direction is
  always divisible by 3^N-2^N.
status: refuted
tier: 0
depends_on: [L3960]
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:51:32Z
---

# theory/g1_tower/L3963_modular_signature_dividend

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3963_modular_signature_dividend/_refutation|_refutation]]: Repeated full residue signatures need not survive as maximum primitive content.

***

**Standing.** Refuted at author-recorded tier 0 by the explicit
[counterexample](_refutation.md). The failure holds in the full two-free
kernel, so selecting another primitive direction in that kernel cannot
restore the missing factors.

**Dependency role.**
[[theory/g1_tower/L3960_directional_primitive_content/_index|L3960 computes the maximum over all directions]],
not just the content of one tested cofactor vector.

**How to verify.** Run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|exact complete-kernel reconstruction]];
the quick mode already checks this counterexample and its full gcds.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/selection|Modular recurrence still gives a determinant divisor]].
A repair must control the mixed-minor denominator and interval span
together with paid height. The counterexample has positive finite
paid gains; the refutation is of a free dividend, not of L527.
