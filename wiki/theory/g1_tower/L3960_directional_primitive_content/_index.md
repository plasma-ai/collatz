---
name: theory/g1_tower/L3960_directional_primitive_content
desc: "Exact maximum primitive content from the mixed-minor ideal."
tags: []
sources: []
id: L3960
statement: |
  Over R=Z[1/6], let C have r rows, r+2 columns and rank r, let E have
  two rows, and suppose D=[C;E] is nonsingular. Let delta be the ideal
  of maximal minors of C, Gamma the ideal of all (r+1)-minors formed
  from all C rows and either one E row, and D0 the determinant ideal.
  Using positive generators prime to six, the image E(ker_R C) has
  invariant factors s1=Gamma/delta and s2=D0/Gamma. The maximum
  prime-to-six content of E(b) over primitive coefficient directions
  b in ker_R C is exactly s2. A complete original 3x+1 affine prefix
  preserves these prime-to-six factors, without preserving full gcd,
  actual dyadic valuation, or height.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:51:32Z
---

# theory/g1_tower/L3960_directional_primitive_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3960_directional_primitive_content/_proof|_proof]]: Exact maximum primitive content from the mixed-minor ideal.

***

**Standing.** Author-recorded, tier 0. This answers the content question
for a rank-two saturated kernel; it supplies no height estimate.
The [proof](_proof.md) gives the invariant factors and an attaining direction.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/evidence/_index|exact HNF, Smith and mixed-minor reconstructions]].
The finite checks also divide each entire original image gcd and evaluate
at the original word. They do not prove a cofinal gain.

## Roadmap

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/_index|Useful height and arbitrary-H1 selection remain open]].
The determinant numerator may have factors removed by $\Gamma$;
the free modular-dividend statement
[[theory/g1_tower/L3963_modular_signature_dividend/_index|L3963 is refuted by a full-kernel counterexample]].
