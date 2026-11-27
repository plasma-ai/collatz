---
name: theory/models_computation/L11173_native_contact_saturation
title: "Full-width contact saturates the original congruence"
desc: "A constructive odd-denominator lift gives every primitive original congruence at full width, including exact equality-price forms."
tags: []
sources: []
id: L11173
statement: |
  Use either native representation of L11171 through m>=2, and suppose
  some x_j is odd with 1<=j<m. Among integral contact pairs (A,P) of
  degree at most m-1 satisfying AE_m-P=0 mod X^m and having odd original
  affine content, the primitive projections of (A(2),P(2)) are exactly
  all primitive integer pairs (u,v) with 2^m dividing u x_0+v.
  For 2^m>x_0 this includes (1,2^m-x_0), whose nonzero value and original
  triangle price are exactly 2^m. This asserts no weighted coefficient
  height bound and no strict arithmetic gain.
status: proved
tier: 0
depends_on: ["L11171"]
created: 2026-10-29T06:00:00Z
updated: 2026-10-29T06:16:00Z
---

# Full-width contact saturates the original congruence

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11173_native_contact_saturation/_proof|_proof]]: An explicit odd-denominator construction preserves every primitive original congruence.

***

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171 supplies the complete native identities and primitive divisibility]].

The [proof](_proof.md) establishes exactly the displayed statement.
The [[theory/models_computation/L11176_native_useful_height/_index|useful height supplier]] remains open; this result
does not exclude a divergent source or a nontrivial cycle.

**Verification.** Author-recorded, tier 0. The shared
[[research/models_computation/native_source_modules/evidence/_index|exact finite evidence]]
checks the retained native interfaces and all four signed/quinary control cycles.
No independent examination or Lean proof is claimed.

## Roadmap

The stated algebraic or selection result is complete. Its application still
requires the original-source height and occurrence obligations in the
[[research/models_computation/native_source_modules/argument|full argument]].
