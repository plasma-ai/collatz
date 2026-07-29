---
name: g0_cycles/L184_cycle_subsum_nondegeneracy/evidence
desc: |
  Machine evidence for L184: pattern engine to k = 12 on both twins
  (zero solution-level degeneracy patterns, sign on or off; candidate
  law exact), the 5.5M-instance solvability sweep with its
  divisibility channels, complete witness-family enumeration of the
  candidate boxes (45 + 20 families), the 8 + 27 box solutions
  verified nondegenerate and orbit-closed, realized-cycle controls,
  and a falsifiability battery. Exact integers only.
tags: []
sources: []
created: 2026-07-23T17:08:47Z
updated: 2026-07-28T10:09:56Z
---

# g0_cycles/L184_cycle_subsum_nondegeneracy/evidence

[[g0_cycles/L184_cycle_subsum_nondegeneracy/_index|..]]

[[g0_cycles/L184_cycle_subsum_nondegeneracy/evidence/main.py|main.py]]:
Deterministic verifier (exit 0 = green, ~2 s full): the subset-pattern
engine to k = 12 on both twins (zero solution-level vanishing patterns,
sign leg on or off; the boundary candidate law exact), the 5.5M-instance
three-channel solvability sweep, complete witness-family enumeration in
the candidate boxes (45 + 20 families), the 8 + 27 full-equation box
solutions verified nondegenerate and orbit-closed, realized-cycle
controls, and a falsifiability battery.

***

Run `python main.py` (--quick shrinks the sweep and candidate boxes;
the default run is the full check, a few seconds). Exact integer
arithmetic only; exit 0 means every check passed.
