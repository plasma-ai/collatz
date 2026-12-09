---
name: theory/g2_divergence/native_remainder/L9147_binary_shadow_freeze
title: L9147 Bounded binary shadows force eventual freezing
desc: Positive binary carry and bounded numerator height forbid cofinally changing suffix shadows of one positive ordinary source.
tags: []
sources: []
id: L9147
statement: |
  There is no positive ordinary integer r>=2 with an infinite S-orbit in
  blocks M_0=1101110 and M_1=1110110 for which suffix-period shadows,
  as defined in L9144, can be selected at every prefix length N>=2 with
  uniformly bounded joint height. Here S(z)=3z/2 on even z and (z+1)/2
  on odd z, and ht(P/Q)=max(|P|,Q) for reduced P/Q with Q>0.
  This is a conditional exclusion; the original-height supplier L9143
  is not proved.
status: proved
tier: 0
depends_on: [L9138, L9144]
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9147 Bounded binary shadows force eventual freezing

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9147_binary_shadow_freeze/_proof|_proof]]: Positive binary carry and bounded numerator height forbid cofinally changing suffix shadows of one positive ordinary source.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated suffix-shadow freezing theorem under bounded numerator height is closed at author standing (tier 0; no independent review or Lean formalization). Supplying an infinite terminal-height bound for ordinary sources (see [[theory/g2_divergence/native_remainder/L9151_fifth_power_terminal_price/_index|L9151]]) remains open.
