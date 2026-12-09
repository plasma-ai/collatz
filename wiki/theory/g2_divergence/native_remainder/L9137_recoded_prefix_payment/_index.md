---
name: theory/g2_divergence/native_remainder/L9137_recoded_prefix_payment
title: L9137 A ternary obstruction to unchanged-prefix recoding payment
desc: The three canonical native recodings have endpoint-difference valuation at most five at every strictly smaller native observation.
tags: []
sources: []
id: L9137
statement: |
  Let S(z)=3z/2 for even z and (z+1)/2 for odd z. Suppose a positive
  ordinary source has an infinite binary native tail with block states
  z_i=36v_i-4, integral v_i, and 128v_{i+1}=243v_i-(8+s_i), s_i in {0,1}.
  At an anchor i with at least one coded predecessor, put W=delta*v_i-4,
  where delta is 17, 26 or 32, and use its corresponding native recoding.
  If S^q(W)<z_i for q>=0, then q<21 and v3(z_i-S^q(W))<=5.
  At q=0 the valuation is at most two. Consequently a source prefix
  ending at z_i with at least six odd steps cannot be reversed unchanged
  from any strictly smaller S^q(W) to obtain an integer original.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:43:00Z
updated: 2026-12-09T08:08:24Z
---

# L9137 A ternary obstruction to unchanged-prefix recoding payment

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9137_recoded_prefix_payment/_proof|_proof]]: A finite native phase calculation and a single predecessor digit bound the ternary difference for all integral sources.

***

The three recodings have words respectively
$(1100111,0111110)$, $(1101011,1011110)$ and
$(1101101,1101110)$. Their input is the same $v_i$; this is not a
descent of that canonical coordinate. The
[[theory/g2_divergence/native_remainder/L9137_recoded_prefix_payment/_proof|proof]]
retains the exact finite phase reduction and its ternary guard.

**Standing.** Author-recorded, tier 0, without independent review or formal
verification. This obstructs the stated unchanged-prefix payment only.
Changing the inverse word, using other encodings, or constructing a separate
paid remainder remains outside the conclusion. It neither refutes L528 nor
excludes the existence of the hypothesized source.

The [[research/g2_native_remainder/evidence/_index|evidence]] regenerates the
36 phase rows and checks them on actual finite guarded sources. The
[[research/g2_native_remainder/failures|failure log]] gives the changed-word
repair and its remaining original-price gap.

## Roadmap

The stated unchanged-prefix payment obstruction for the three canonical recodings is closed at author standing (tier 0; no independent review or Lean formalization). Closing the original-price gap for changed-word repairs in [[research/g2_native_remainder/failures|the native-remainder failure log]] remains open.
