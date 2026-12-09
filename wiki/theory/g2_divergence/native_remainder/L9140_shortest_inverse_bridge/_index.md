---
name: theory/g2_divergence/native_remainder/L9140_shortest_inverse_bridge
title: L9140 The shortest inverse bridge cannot pay late recoded endpoints
desc: Three canonical history symbols force termination of a specific inverse selector within fourteen odd inverses, preventing original-price savings after eleven blocks.
tags: []
sources: []
id: L9140
statement: |
  Let S(z)=3z/2 for even z and (z+1)/2 for odd z. Let z_i=36v_i-4
  be ordinary source anchors of the native words 1101110 and 1110110,
  with integral v_i for 0<=i<=N and labels s_i in {0,1} satisfying
  128v_{i+1}=243v_i-(8+s_i), for 0<=i<N. Assume z_i>=2.
  Put W_i=17v_i-4. Starting at W_N, repeatedly use z<-2z/3 when
  3 divides z, otherwise z<-2z-1 when z=2 mod 3, and stop at z=1 mod 3.
  If N>=3, this selector terminates within 17 inverse letters and
  14 inverse ones, with its entire word determined by the last three
  source symbols. If N>=11, every value it visits is greater than z_0.
  The conclusion concerns only this selector, not arbitrary inverse words.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:43:00Z
updated: 2026-12-09T08:08:24Z
---

# L9140 The shortest inverse bridge cannot pay late recoded endpoints

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9140_shortest_inverse_bridge/_proof|_proof]]: Strict ternary valuations certify eight complete inverse paths, and a homogeneous growth bound rules out late payment by this selector.

***

The endpoint guard is part of the hypothesis; a finite binary prefix alone
does not always make its last canonical coordinate integral. The
[[theory/g2_divergence/native_remainder/L9140_shortest_inverse_bridge/_proof|proof]]
gives the eight inverse words and a rational coefficient certificate valid
for every integral earlier coordinate.

**Standing.** Author-recorded, tier 0, without independent review or formal
verification. The [[research/g2_native_remainder/failures|changed-word repair]]
allows all zero-bridge lengths and gives an actual paid merger on one
finite source. This theorem does not rule out that repair or any cofinal
selector under divergence.

## Roadmap

The stated fourteen-step termination bound for the fixed inverse selector is closed at author standing (tier 0; no independent review or Lean formalization). Extending the changed-word repair in [[research/g2_native_remainder/failures|the native-remainder failure log]] to a cofinal selector under divergence remains open.
