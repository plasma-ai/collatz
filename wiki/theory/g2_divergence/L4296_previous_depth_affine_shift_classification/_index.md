---
name: theory/g2_divergence/L4296_previous_depth_affine_shift_classification
title: "Previous-depth affine recodings for depths two, three and four"
desc: "The complete one-previous-depth, common-slope, matching-clock class gives only ordinary orbit shifts."
tags: []
sources: []
id: L4296
statement: |
  For r,d in {2,3,4}, set p_d=3^d, q_d=2^(d+1),
  e_d=2^(d-2)-3^(d-2), and C_d={3^d+2^k 3^(d-k)-2^(d+1):0<=k<=d}.
  The real solutions (a,b_2,b_3,b_4) of
  q_d b_d-p_d b_r+e_d a in C_d for every r,d are exactly the six
  constant-potential maps (a,b)=(32,-5),(36,-5),(48,-7),(54,-7),
  (72,-10),(81,-10), and (a,b_2,b_3,b_4)=(256/9,-5,-47/9,-50/9).
  On positive literal histories of blocks 1^d0 in this depth alphabet,
  after two input blocks, y_j=a(x_j+5)/36+b_(d_(j-1)) is the original
  orbit shifted by -3,0,-2,1,-1,2,-6 shortcut steps respectively.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:57:14Z
---

# Previous-depth affine recodings for depths two, three and four

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4296_previous_depth_affine_shift_classification/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

The complete one-previous-depth, common-slope, matching-clock class gives only ordinary orbit shifts.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
