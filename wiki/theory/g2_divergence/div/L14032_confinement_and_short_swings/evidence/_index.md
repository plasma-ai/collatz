---
name: theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence
desc: |
  Enclose four strip rates by rational path counts at depths 59
  and 60 and outward bounds for two logarithms on each phase cell.
tags: []
sources: []
created: 2026-12-17T05:37:49Z
updated: 2026-12-17T05:41:52Z
---

# theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence

[[theory/g2_divergence/div/L14032_confinement_and_short_swings/_index|..]]

[[theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/div/L14032_confinement_and_short_swings/evidence/main.py --quick
~~~

The full run checks eight inequalities in under a second on the
test machine. For each of $C=39/4,10,41,42$ it checks the enclosure
in billionths and the comparison with $2/3$ or $5/6$. Quick mode
takes the first row. Both use exact rational cuts and integer
rounding of the logarithms in
[[theory/g2_divergence/div/L14032_confinement_and_short_swings/_proof|the integral estimate (6)]]. The proof gives the
passage to the limiting rate and the count of positive starts.
