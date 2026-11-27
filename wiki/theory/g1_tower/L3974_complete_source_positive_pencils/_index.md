---
name: theory/g1_tower/L3974_complete_source_positive_pencils
desc: "Positive-root guards for complete original-source Hankel pencils without a cofinal height claim."
tags: []
sources: []
id: L3974
statement: |
  Use the complete binary-defect coefficients f_k, heads h_k, constants
  r,q,C and original source of L3969. Put
  A_k(X)=q^-binom(k,2) r^-E_k (27X+35+C h_k) and
  B_k(X)=q^-binom(k,2)(27X+35+C h_k).
  For every binary tape and N>=1, the symmetric determinants with entries
  A_(1+2(i+j)), A_(3+4(i+j)), or B_(1+i+j), 0<=i,j<N,
  have positive coefficients and only negative real roots.
  Replacing B_k by r^-ceil(k/2) B_k at k=1+i+j preserves these conclusions.
  For the Thue-Morse tape, det(A_(1+2i+j)) has positive coefficients and
  therefore no nonnegative real root; all-real-rootedness is not asserted.
  Every head retains every original deposit. These are root guards only:
  unbounded primitive source precision minus height is not asserted.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3974_complete_source_positive_pencils

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3974_complete_source_positive_pencils/_proof|_proof]]: Positive-root guards for complete original-source Hankel pencils without a cofinal height claim.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3974_complete_source_positive_pencils/_proof|proof gives the complete argument at the stated scope]].
No independent examination or higher verification tier is claimed.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete source coordinate and coefficients]].
These all-order guards remove the positive-root problem for the named
families. Their finite price failures do not establish a universal
height obstruction. The odd-offset floor normalization has only the
retained finite positive-coefficient tests, not this all-order theorem.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/_index|The finite evidence reconstructs exact source polynomials, content, valuations and controls]].
It tests identities and specified examples; it does not prove a cofinal
price estimate or a special-value irrationality theorem.

## Roadmap

The stated result has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-target sketch]] keeps affordable original-source
values and arbitrary-H1 selection open. Neither is a conclusion of this card.
