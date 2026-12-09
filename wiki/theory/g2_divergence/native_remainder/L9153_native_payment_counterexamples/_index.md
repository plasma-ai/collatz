---
name: theory/g2_divergence/native_remainder/L9153_native_payment_counterexamples
title: L9153 Native payment needs more than a source floor or one endpoint
desc: Ordinary pre-descent count and carry counterexamples, a complete smaller-source bank obstruction, and its delayed literal merger.
tags: []
sources: []
id: L9153
statement: |
  For K_t and B_t of L9148, the condition z_s>=r for all 0<=s<=t
  implies neither K_t>=0 nor B_t>=0. For every j>=4, r=8^j-4 and
  t=3j have this floor and K_t=3-j, B_t=4. For every odd j>=19,
  r=5*8^j-4 and t=3j+3 have the floor and
  K_t=2-j, B_t=(3^(4-j)-3)/8<0.
  At r=448,t=22, z_t=1535, K_t=-1 and B_t=4, and no shifted
  original 2<=u<448 reaches1535 at any native time. Nevertheless the
  first source endpoint reached by any such smaller original is
  z_39=693, reached by u=308 in two native steps, before the first
  source drop below 448 at time 40. These are scoped counterexamples
  and a finite delayed-merger example, not a counterexample to L528.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T08:08:24Z
---

# L9153 Native payment needs more than a source floor or one endpoint

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9153_native_payment_counterexamples/_proof|_proof]]: Ordinary pre-descent count and carry counterexamples, a complete smaller-source bank obstruction, and its delayed literal merger.

***

The [_proof.md](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0. The statement and proof are not
independently reviewed or formally verified. No external theorem is used.
The [[research/g2_native_remainder/terminal_shadows/evidence/_index|exact evidence]]
checks the stated finite identities and controls; it does not supply an
infinite height bound or prove L528.

## Roadmap

The stated pre-descent count/carry counterexamples, smaller-source bank obstruction, and delayed literal merger are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a uniform terminal-height or delayed-merger theorem for hypothetical divergent H2 originals remains open.
