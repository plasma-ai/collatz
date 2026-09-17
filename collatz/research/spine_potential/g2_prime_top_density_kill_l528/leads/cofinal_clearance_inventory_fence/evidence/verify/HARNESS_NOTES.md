---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/evidence/verify/HARNESS_NOTES
title: Independent leg (the batch report's Subject 3)
desc: |
  How to run the structurally disjoint verification leg
  (verify_inventory_fence.py) and what it does differently from the frozen
  driver — exhaustive two-macro enumeration, global anchor ranking by
  the positional score S = 3d - 2p, terminal-dominance certification
  before any finite maximum, parameterized mutation witnesses, exact
  linear minimization — plus the named red-capable inputs that
  convict each mutation.
tags: []
sources: []
created: 2026-07-30T13:34:09Z
updated: 2026-09-05T00:54:50Z
---

# Independent leg (the batch report's Subject 3)

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/cofinal_clearance_inventory_fence/evidence/verify/verify_inventory_fence.py
```

This is an exact-integer, structurally disjoint reproduction.  The frozen
driver grows a few long schedules forward and asks its own future-clearance
routine for maxima.  This leg instead:

- enumerates every two-macro parameter pair in bounded boxes;
- ranks anchors globally by the positional score `S = 3d - 2p`;
- certifies why a finite terminal selected anchor dominates every omitted
  continuation before using any finite maximum;
- proves the sparse/run/mass mutations by parameterized witnesses; and
- chooses alternating slope witnesses by bounded *linear* minimization with
  exact power comparisons, rather than the author's doubling search.

Red-capable inputs are named in the printed output.  In particular,
`P(K,G)=(1,2)` and `Z(K,G)=(1,2)` convict upward-rounding mutations, the
first 20 blocks `K_n=n+1` convict a `1/10` selected-density floor,
`P(K,G)=(64,1)` convicts a skipped-clearance cap of 100, and the constructed
target sequence `+1,-2,+3,-4,...` convicts one-sided slope monotonicity.


File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check:
`verify_lot3.py` as `verify_inventory_fence.py`. This is path maintenance only,
recorded in Git; no check, datum or verdict was edited.

Preserved labels. `verify_inventory_fence.py` keeps the verifier's batch label
('Lot 3') in its module docstring and its final PASS line; under the
preserved-labels rule of `wiki/math_authoring.md`, labels inside frozen legs are
kept and noted here rather than rewritten.
