---
name: theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence
desc: "Exact paired-block reconstruction, every physical prefix coefficient and the complete positive one- and three-block finite base."
tags: []
sources: []
created: 2026-10-28T22:40:00Z
updated: 2026-10-28T22:36:17Z
---

# theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|..]]

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L11055_bounded_spread_block_exclusion/evidence/main.py`.
The default run is the full finite check. It uses exact integers and fractions,
takes under a minute and 256 MiB, and writes no files.

The input is the literal anticycle retained at
`wiki/theory/g0_cycles/L2729_one_exception_s_conductor/evidence/assets/anticycle.json`.
The checker reconstructs every U edge, both physical strands, the two S-block
maps and their least physical prefix coefficients. It checks all positive
words at block counts one and three, and the exact constant inequalities
used by the prose proof. The infinite two-sided context argument is a
mathematical proof, not a finite source census.

The L2921 minimum bounds and L2920 finite continued-fraction premise are
explicit dependencies. This driver does not rerun or independently verify
them. Passing these finite checks does not establish an unrestricted
ordinary-source supplier or remove the factor-five spread restriction.
