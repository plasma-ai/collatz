---
name: theory/g1_tower/L12231_unchanged_conductor_norm_jump
desc: "One literal row can preserve the complete value conductor while forcing more than twenty-four bits of original-image norm loss."
id: L12231
statement: |
  For the actual ternary shortcut source x0=62, let C=63,
  F be its complete even-letter series and G=(1+F)/(1-z).
  For N=63,64 take all integral S=sum_(j=0..6) Q_j(z)Y^j with
  deg Q_j<=6+j and S(z,G(z))=O(z^N). Let I_N be the odd saturation
  of their full original images J(X)=sum_(j=0..6)3^(6+j)Q_j(2/3)(1-X)^j.
  Both I_63(C) and I_64(C) equal 2^87 Z. Their ranks are seven and six.
  I_63 has an explicit nonnegative polynomial of norm and value 2^87.
  Every nonzero J in I_64 has norm_63(J)>2^111, and there is a
  nonroot J in I_64 with norm_63(J)<2^114. In particular every
  exact-value section J(C)=2^87 in I_64 requires an actual-root
  correction from that I_63 boundary of norm greater than 2^111-2^87.
  These are finite complete-image bounds, not an exact minimum or an H1 counterexample.
status: proved
tier: 0
depends_on: [L12229, L12230]
created: 2026-10-29T16:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L12231_unchanged_conductor_norm_jump

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12231_unchanged_conductor_norm_jump/_proof|_proof]]: Complete author argument, retained finite certificates and exact limitations.

***

The [proof](_proof.md) states the full argument and its limits.
**Standing.** Author-recorded, tier 0. No independent or formal warrant.

**Dependency roles.**
[[theory/g1_tower/L12229_complete_residual_image/_index|L12229 supplies the complete residual projection]], and
[[theory/g1_tower/L12230_exact_root_carry_price/_index|L12230 supplies the old exact-value section]].

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/evidence/_index|exact finite replay of the declared controls]].
It reconstructs complete images and integral lifts. It does not establish
the cofinal H1 input in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|original-source proof sketch]].

## Roadmap

The stated unchanged-conductor norm-loss example is closed at author standing (tier 0; no independent review or Lean formalization). Establishing the cofinal H1 input in [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/adaptive_contacts/residual_price/_index|the original-source residual-price sketch]] remains open.
