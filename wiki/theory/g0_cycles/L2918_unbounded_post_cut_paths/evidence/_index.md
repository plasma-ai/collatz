---
name: theory/g0_cycles/L2918_unbounded_post_cut_paths/evidence
desc: "Exact constructive post-cut paths, all literal valuations and first-return guards, final-row and popcount identities, and comparison-map controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T22:12:49Z
---

# theory/g0_cycles/L2918_unbounded_post_cut_paths/evidence

[[theory/g0_cycles/L2918_unbounded_post_cut_paths/_index|..]]

[[theory/g0_cycles/L2918_unbounded_post_cut_paths/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2918_unbounded_post_cut_paths/evidence/main.py
```

The driver constructs the theorem's ordinary paths for
M=1,2,5,10,25,50,100 by exact integer Chinese remainders and
rational coarse itineraries. It checks every physical valuation,
height and first-return guard, the cut event and disjointness of
all expanded vertices. The chosen heights are respectively
54,54,54,108,162,270,540. For M=100 the two disjoint paths
have 345 and 347 vertices. No cached witness file is needed: the
recipe and all inputs are retained in the driver.

It also checks the final-D and popcount identities on every legal
odd-terminal W return at H=4,...,15; tests the exceptional gap
formulas, both division-guard defect signs and the shadow-gap
cycle; and reconstructs the four ordinary comparison-map cycles.
All checks remain active under Python -O. Runtime is seconds.
The written proof, not this finite selection, supplies the all-M
quantifier. No independent tier is claimed.
