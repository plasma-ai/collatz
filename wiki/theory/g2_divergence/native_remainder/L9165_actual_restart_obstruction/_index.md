---
name: theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction
title: L9165 A paid ordinary restart can fail every window length
desc: One exact coupled source has a nine-unit count drawdown before its height can be paid; the first odd endpoint exposes the larger local repair price.
tags: []
sources: []
id: L9165
statement: |
  Let r be the least ordinary integer >=2 with the binary source code
  1010101010011001110100100010010001111110001001100111111011010,
  where 0 means native block 1101110 and 1 means 1110110 for
  S(z)=3z/2 on even z and S(z)=(z+1)/2 on odd z. Put
  R=(13r-136)/128 and Y(t)=S^t(R). For source symbol s_i set
  c_i=172-36s_i, z_i=S^(7i)(r), K_i=5i-O_Y(0,7i), and
  B_i=3^K_i*Y(7i)-(13z_i-c_i)/128, where O_Y counts even states.
  Then 2<=R<r, and the source
  remains >=r for every clock of its 427-letter guard. At output anchor
  a=378, no positive length N qualifies under L9154 for any of
  (b,c)=(2,2),(8,8),(8,43). The synchronized count difference is
  nonnegative at every tested block through clock 420, but falls from
  K_54=20 to K_60=11. At anchor 378 the actual carry is
  9040159962668812, its reduced shadow is -1157140475221607800/13,
  its output depth is 19 and its guarded binary exit is 26.
  The first odd endpoint is N=19, with product 3^19/2^19 and minimum
  integer height exponent C=1322. With b=8, c=114 is the least
  nonnegative integer c making that endpoint qualify; c=113 fails.
  The all-length exclusions are for the three stated parameter pairs,
  not for arbitrary original-dependent b,c or an infinite H2 source.
status: proved
tier: 0
depends_on:
  - L9154
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:36:24Z
---

# L9165 A paid ordinary restart can fail every window length

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction/_proof|_proof]]: Exact reconstruction of one finite source guard gives a permanent count failure after an analytically certified height deadline.

***

The [[theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction/_proof|proof]]
combines a finite exact witness with a height inequality that covers every
shorter length and a count failure that persists at every longer length.

**Standing.** Author-recorded, tier 0. The complete finite reconstruction is
executable; there is no independent examination or formal verification.
This disproves a local shortcut, not the infinite renewal target.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/reduced_shadow_renewal/evidence/_index|exact evidence]]:

    uv run --no-sync python wiki/research/g2_native_remainder/reduced_shadow_renewal/evidence/main.py

**Research role and roadmap.** The
[[research/g2_native_remainder/reduced_shadow_renewal/coupling|joint renewal account]]
retains the original-dependent allowance as an open input.
