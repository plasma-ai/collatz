---
name: theory/g2_divergence/native_remainder/L9152_binary_shadow_denominator
title: L9152 Suffix agreement gives the exact ternary shadow denominator
desc: The last nonmatching binary symbol fixes the ternary valuation and separates denominator relief from the still-open joint-height price.
tags: []
sources: []
id: L9152
statement: |
  For an N-block binary source prefix in the notation of L9144, let
  m_L be the length of its longest suffix with period L, 1<=L<=N.
  Put K=5(N-1)-O, where O counts actual remainder-output ones through
  7(N-1). If m_L<N, then v3(z_N-z_(N-L))=5(m_L-L)+2 and
  v3(den(w_(N,L)))=max(K+3-5m_L,0). If m_L=N the latter exponent
  is zero. The prime-to-three denominator of w equals the reduced
  denominator of the suffix periodic source divided by its gcd with 13.
  For L=1 this denominator is exactly 115. These formulas alone do not
  bound the reduced numerator or prove the joint-height supplier SH.
status: proved
tier: 0
depends_on: [L9144]
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9152 Suffix agreement gives the exact ternary shadow denominator

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9152_binary_shadow_denominator/_proof|_proof]]: The last nonmatching binary symbol fixes the ternary valuation and separates denominator relief from the still-open joint-height price.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated ternary-valuation identity separating denominator relief from joint height is closed at author standing (tier 0; no independent review or Lean formalization). Bounding the joint numerator-and-denominator terminal height in [[theory/g2_divergence/native_remainder/L9151_fifth_power_terminal_price/_index|L9151]] remains open.
