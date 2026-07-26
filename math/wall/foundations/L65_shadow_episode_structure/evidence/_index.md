---
name: wall/foundations/L65_shadow_episode_structure/evidence
desc: |
  Machine evidence for L65: the overshoot certificate 2^60 > 6^23,
  the recomputed word apparatus at the germs -1 and -5 (and 5x+1's
  -1), the exact episode protocol over depth sweeps, the 27-orbit
  ascent pinned as the depth-5 episode, the depth budget and its
  chain along test orbits, the depth bridge on all small pairs, and
  the 5x+1 map-genericity control.
tags: []
sources: []
created: 2026-07-23T20:29:18Z
updated: 2026-07-23T20:29:18Z
---

# wall/foundations/L65_shadow_episode_structure/evidence

[[wall/foundations/L65_shadow_episode_structure/_index|..]]

[[wall/foundations/L65_shadow_episode_structure/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~0.2 s full /
~0.1 s --quick): the overshoot certificate 2^60 > 6^23 and its
1/20 reading, the word apparatus recomputed at the germs -1, -5 (and
5x+1's -1) with realizability on exact Fraction orbits, the episode
theorem's full protocol at the two smallest entries of every exact
depth in the sweep, the 27-orbit ascent 31 -> 47 -> 71 -> 107 -> 161
pinned as the depth-5 episode, the depth budget and episode-sum chain
along five test orbits, the depth bridge v_2(n - m) >= common-prefix
evens on all small pairs, and the 5x+1 map-genericity control.

***

`main.py` (exact integer/Fraction arithmetic on the shared tools
harness, deterministic, exit 0 = green; `--quick` ~0.1 s, full
~0.2 s) checks, in order: the overshoot certificate 2^60 > 6^23 with
literals spelled out and its exact reading 23/60 = 1/3 + 1/20 (so the
forced overshoot exceeds 1/20); the word apparatus at the three germs
used (fixed points -1 and -5 under C, -1 under 5x+1, recomputed from
the words, odd denominators, negativity, realizability on exact
Fraction orbits); the episode theorem's full protocol -- following,
exact affine values, depth ledger, per-period halving counts, exit
growth -- at the two smallest positive entries of every exact depth in
the sweep (d <= 40 full, d <= 24 quick); the 27-orbit ascent
31 -> 47 -> 71 -> 107 -> 161 pinned as exactly the depth-5 episode at
-1 with break at ledger 1; the depth budget's chain
2^{e(k)} <= 4^{a(k)} n_0 and the episode sum
sum(d_i - 2e_i) <= e(k) at every prefix of the orbits of 27, 703,
871, 26623, 15099 (quick: 27, 703) under greedy disjoint episode
enumeration; the depth bridge v_2(n - m) >= (evens of the common
itinerary prefix) on all pairs below 400 (quick: 120); and the 5x+1
control -- the identical episode protocol on 5n+1's word 100.
