---
name: theory/g2_divergence/native_remainder/L9145_alternating_clock_budget
title: L9145 Both alternating binary prefixes pay a useful clock
desc: A periodic integer norm and two complete rational cycles prove the four-fifths zero-clock budget at every finite alternating length.
tags: []
sources: []
id: L9145
statement: |
  Let N>=2, s_i=(e+i) mod 2 for e in {0,1}, and let r be any positive
  ordinary shifted source whose first N native blocks are M_(s_i), with
  M_0=1101110, M_1=1110110 under S(z)=3z/2 for even z and (z+1)/2
  for odd z. Set R=(13r-(172-36e))/128. For the zero positions U_k,V_k
  of r,R, indexed from zero, every k with U_k,V_k<7(N-1) satisfies
  |V_k-(4/5)U_k|<=(log_2 r)/2. Equivalently,
  2^(2|5V_k-4U_k|)<=r^5.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:43:46Z
---

# L9145 Both alternating binary prefixes pay a useful clock

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9145_alternating_clock_budget/_proof|_proof]]: Divisibility of a positive periodic norm forces original height, and complete rational zero-clock bounds make that price sufficient.

***

The [[theory/g2_divergence/native_remainder/L9145_alternating_clock_budget/_proof|proof]]
pays arbitrarily many traversals of the switch cycle. It combines a
positive integer norm with exact rational cycles, then checks the finitely
many short lengths left by the uniform estimate.

**Standing.** Author-recorded, tier 0. The finite cycle and boundary
certificate is reconstructed by the
[[research/g2_native_remainder/height_suppliers/evidence/_index|evidence entry point]].
There is no independent review. This proves the alternating specialization
of the open
[[theory/g2_divergence/native_remainder/L9142_concave_height_budget/_index|concave budget CC]],
not its arbitrary-word form. A fixed positive integer cannot itself
follow this periodic source word forever.

## Roadmap

The stated finite-prefix theorem is closed at author scope. The open
arithmetic extension is to changing periods or arbitrary words while
retaining the original price; a language-only bound is false.
