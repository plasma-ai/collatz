---
name: g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence
desc: Deterministic stdlib checker for the unconditional corner m-floor lead -- verifies ingredient (R2) on seeded orbit segments and both product identities exactly in rationals, recomputes the cell constants and the (R0) floor chain, runs the scan at Y = 2^84 - 1 by closed form and exact DP in required agreement, and prints the m = 92 saturation table.
tags: []
sources: []
created: 2026-07-31T03:39:09Z
updated: 2026-07-31T03:39:09Z
---

# g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence

[[g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/_index|..]]

[[g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/evidence/main.py|main.py]]: ...

***

Evidence for the unconditional corner m-floor lead. main.py is the
deterministic, stdlib-only checker: it verifies the block recursion (R2)
on seeded orbit segments and both product identities exactly in rationals,
recomputes the cell constants and the (R0) floor chain, runs the exclusion
scan at Y = 2^84 - 1 by two allocation computations required to agree, and
prints the saturation table; exit 0 with RESULT PASS iff every check holds.
