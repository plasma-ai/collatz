---
name: research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/evidence
desc: |
  Two-lane census at the pinned range (seeds to 4001, 48 steps; the
  mirror census skips the fixed point seed 1, whose mirror depth is
  infinite): on the plus lane zero deep (d >= 3) zero-cost late
  cells with zero identity/run failures; on the mirror lane
  thousands of zero-cost deep cells, every one at
  3^{O_a} = +1 mod 2^{d_a}; the group certificate (-1 never in <3>
  mod 2^d, 3 <= d <= 12; +1 always); the exceptionless depth-3
  parity mechanism in both directions. Standard library only.
tags: []
sources: []
created: 2026-07-30T11:35:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/evidence

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/_index|..]]

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/evidence/main.py|main.py]]: ...

[[research/g2_divergence/div/supercritical_count_escape_l581/leads/anchored_cost_sign_separation/evidence/twin_separation.py|twin_separation.py]]: ...

***

The two-lane census and its mechanism: main.py runs
twin_separation.py with pinned arguments and requires the verdict
line. The plus lane shows zero zero-cost deep late cells while the
mirror lane shows thousands — every one at the group identity — with
the group-membership certificate and the depth-3 parity table
checked in both directions. Standard library/_index.md only; exit 0 = green.
