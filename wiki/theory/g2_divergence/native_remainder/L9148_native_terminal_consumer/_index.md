---
name: theory/g2_divergence/native_remainder/L9148_native_terminal_consumer
title: L9148 Compact terminal shadows transport the complete H2 future
desc: A fixed half-original, legal terminal shadows, and bounded exact count and carry give divergence and full-future pd transport without binary extraction.
tags: []
sources: []
id: L9148
statement: |
  Let r>=4 be even, z_t=S^t(r), and Y_s=S^s(r/2), where S(z)=3z/2
  for even z and (z+1)/2 for odd z. Let O_t,V_s be their one counts
  and put K_t=O_t-V_(t-1), B_t=3^K_t Y_(t-1)-z_t,
  w_t=3^(-K_t)(B_t-1/5), t>=1. Suppose ht(w_t)<=C for all t>=1,
  where C>=1 and ht is reduced numerator-denominator height.
  Put H=ceil(max(log_3((18/5)C^2),log_3(15(3C+1)))),
  M=3^H C+1/5, J=ceil(log_(3/2)(3^H M)), P=2H(J+1).
  Then |K_t|<=H, |B_t|<=M, and for every t>=1,
  D_Y(t-1)<=D_z(t)+5P, where D_z(t)=sup_(h>=0)(3v2(z_(t+h))-2h).
  If z tends to infinity and has cofinal pd times D_z=3v2(z) of
  bounded depth, then Y has both properties. Its original r/2-1 is
  one fixed positive integer smaller than r-1. Eventual boundedness
  of ht(w_t) also suffices, after enlarging C for a finite prefix.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9148 Compact terminal shadows transport the complete H2 future

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_proof|_proof]]: A fixed half-original, legal terminal shadows, and bounded exact count and carry give divergence and full-future pd transport without binary extraction.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated conditional native-terminal divergence and pd-transport consumer is closed at author standing (tier 0; no independent review or Lean formalization). Proving eventual terminal compactness on a hypothetical least H2 original source remains open.
