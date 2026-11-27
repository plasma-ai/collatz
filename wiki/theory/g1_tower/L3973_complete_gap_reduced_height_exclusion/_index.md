---
name: theory/g1_tower/L3973_complete_gap_reduced_height_exclusion
desc: "A complete-gap two-adic logarithmic exclusion with reduced bank and toll height explicitly paid."
tags: []
sources: []
id: L3973
statement: |
  Suppose A,B,m,m_prime,c are positive integers, m,m_prime,c odd, and
  2^B m_prime=3^A m+c. Put h=gcd(m,c)=gcd(m,m_prime),
  L=log max(m/h,c/h,2), and
  P=max(log(A/L+1/log 3)+log log 2+2/5,10), with natural logarithms.
  If c/m=3^j for an integer j, then B<=2. Otherwise
  B<=(48 log 3/(log 2)^4)L P^2.
  Consequently no sequence of these transitions has B->infinity and L P^2=o(B).
  For an entire shortcut-T gap of length g and o odd letters following depth d
  and leading to depth d_prime, these parameters are A=d+o, B=g+d_prime,
  c=b+2^g-3^o, where b is the entire gap's ordinary affine numerator.
  The first gap letter is even, and 0<c<=3^o(2^g-1) is odd.
  No all-H1 small-height selection theorem is asserted.
status: proved
tier: 0
depends_on: [L591]
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3973_complete_gap_reduced_height_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_proof|_proof]]: A complete-gap two-adic logarithmic exclusion with reduced bank and toll height explicitly paid.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_proof|proof gives the complete argument at the stated scope]].
No independent examination or higher verification tier is claimed.

[[theory/g1_tower/L591_linear_forms_import_row/_index|The published theorem consumed through L591(C.1) is the external premise]].
The reduced height includes the complete positive toll. A gap of size
O(d) alone does not make that height small. The result is a sufficient
thin-height exclusion, not a claim that H1 supplies its hypothesis.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/_index|The finite evidence reconstructs exact source polynomials, content, valuations and controls]].
It tests identities and specified examples; it does not prove a cofinal
price estimate or a special-value irrationality theorem.

## Roadmap

The stated result has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-target sketch]] keeps affordable original-source
values and arbitrary-H1 selection open. Neither is a conclusion of this card.
