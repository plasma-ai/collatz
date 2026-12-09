---
name: theory/g2_divergence/native_remainder/L9149_terminal_compactness_strength
title: L9149 Universal terminal compactness has full Collatz strength
desc: Bounded terminal height for every even ordinary source is equivalent to Collatz; a fifth-power price would also give a quadratic-logarithmic stopping bound.
tags: []
sources: []
id: L9149
statement: |
  Use the terminal shadows w_t for the pair r,r/2 in L9148.
  The assertion that sup_(t>=1) ht(w_t)<infinity for every even integer
  r>=4 is equivalent to every positive integer reaching 1 under the
  shortcut Collatz map T. Moreover, if ht(w_t)<=r^5 for every such r,t,
  then tau(n)=O((log(n+1))^2), where tau is the first shortcut time to 1.
  Explicitly, with L=ceil(log_2(n+1)) and A=L(10log_3(n+1)+4),
  tau(n)<=[log n+A log(10/3)]/[(1/2)log(6/5)] for n>=2.
  Both conclusions about Collatz are conditional equivalences or
  implications, not an unconditional proof of the conjecture.
status: proved
tier: 0
depends_on: [L9148]
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9149 Universal terminal compactness has full Collatz strength

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9149_terminal_compactness_strength/_proof|_proof]]: Bounded terminal height for every even ordinary source is equivalent to Collatz; a fifth-power price would also give a quadratic-logarithmic stopping bound.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated equivalence between universal terminal compactness and Collatz (and the fifth-power stopping-time corollary) is closed at author standing (tier 0; no independent review or Lean formalization). Settling either universal compactness or its restricted H2 supplier for [[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_index|L9148]] remains open.
