---
name: theory/g1_tower/L3915_deep_window_excursion_cutoff/_proof
desc: A literal paid head attains the maximum and a complete inverse closure excludes every smaller maximum.
tags: []
sources: []
created: 2026-10-28T04:10:31Z
updated: 2026-10-28T04:10:31Z
---

# theory/g1_tower/L3915_deep_window_excursion_cutoff/_proof

***

The positive inverse edges are exactly

```text
x -> 2x,
x -> (2x-1)/3 when x=2 mod3.
```

The second edge is positive and odd whenever permitted. Reversing a
literal incoming word follows these edges, and every path of these edges
reverses to a literal forward word.

For E=7586 and H=638467, start with E and repeatedly add every predecessor
at most H. The process terminates because the vertices are positive
integers bounded by H. The retained exact checker computes 415 vertices,
with minimum 2247, and checks that every permitted edge either remains
in this set or exceeds H. Thus every inverse path staying at most H
remains at least 2247, independently of its length or number of odd steps.
This is an exhaustive finite certificate, not a capped-word observation.
At H=60688 the analogous complete set has 39 vertices and the same
minimum.

The literal word

```text
v=1111111111101001111110111001010101101001011011000011
```

has length 52 and 34 odd letters. Direct positive-integer replay from
2047 reaches 7586 and has maximum 638468. The original word 111 maps
2247 to 7586. For shifted Y=n+1 and U=u+1, composing the odd map
Y -> 3Y/2 and even map Y -> (Y+1)/2 gives

```text
U=[2^(52-3)*(3^3*Y+C_111)-C_v]/3^34,
C_111=0,
lambda=2^(52-3)*3^(3-34)=2^49/3^31<1.
```

The checker verifies this identity exactly, all literal guards, and
U=2048<2248=Y. The displayed source paths first meet at 3371: donor
clock 50 and original clock one. Since 3 divides 2247, all ancestors
of 2247 itself are its successive doubles, so the donor is not inherited
from the window's start.

Integer path maxima and the exclusion through 638467 now prove that
638468 is the exact minimum. The eightfold endpoint ceiling is only
60688 and therefore misses every smaller source at this endpoint.

All necessary inputs are the displayed integers and literal words.
The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/persistent_frontier/evidence/_index|shared checker]] recomputes the closure from
the inverse edges and checks the full witness; no saved success output
or private data is a premise.
