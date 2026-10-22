---
name: theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/evidence
desc: |
  Exact nonnegative combinations of actual depth-two step profiles at
  memory three and four, with a shared rational checker.
tags: []
sources: []
created: 2026-10-21T09:02:27Z
updated: 2026-10-21T09:02:27Z
---

# theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/evidence

[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/_index|..]]

[[theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It forwards to the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/evidence/_index|shared SAT evidence driver]].
The assets give nine and 25 positive step multipliers. The checker
reconstructs their literal binary words, every transition and terminal
count, and the actual shortcut successors. It checks each start against
the depth-two guard and proves the coefficient identity equals minus
the zero-loop cost. A changed multiplier is rejected.

This is exact certificate replay, not a retained solver verdict. The
written proof supplies the consequences for smaller windows and for
coercivity on powers of two. No claim about larger windows or divergent
positive orbits is tested or proved by these finite witnesses.
