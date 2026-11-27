---
name: theory/g1_tower/L3600_vanishing_rank_energy/evidence
desc: Exact finite checks of weighted subtraction and rank insertion; no numerical certification of infinite exponent tails.
tags: []
sources: []
created: 2026-10-26T19:37:28Z
updated: 2026-10-26T19:37:28Z
---

# theory/g1_tower/L3600_vanishing_rank_energy/evidence

[[theory/g1_tower/L3600_vanishing_rank_energy/_index|..]]

[[theory/g1_tower/L3600_vanishing_rank_energy/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3600_vanishing_rank_energy/evidence/main.py
```

The deterministic driver uses rational arithmetic for geometric weights
q=1/2, 9/10, and 1, thresholds s=0, 2, and 8, and 500 pairs per parameter
choice with integers below 2^180. It checks subtraction, decrement, and
rank insertion. The q=1 cases check the all-run boundary of the local
inequalities; the finiteness claim explicitly excludes that boundary.
It also checks the explicit tiled example in the research argument, whose
high-price gain is spread over runs of length ten. Runtime is a few seconds.

These are finite counterexample searches for the local inequalities.
The written proof, through L3580, supplies low-price finiteness. The driver
neither computes nor certifies a low-price supremum, and proves no H1 claim.
