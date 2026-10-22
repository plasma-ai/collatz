---
name: theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence
desc: |
  Exact parity-cylinder, avoidance-count, generating-function and carry
  telescope controls for L785. Finite checks do not decide membership in
  the infinite survivor set or prove divergence exclusion.
tags: []
sources: []
created: 2026-10-20T19:53:00Z
updated: 2026-10-20T20:03:35Z
---

# theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence

[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/_index|..]]

[[theory/g2_divergence/L785_bounded_depth_survivor_bounds/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The default and `--quick` runs have the same coverage: all residues for
prefix lengths through 12, avoidance ceilings 1 through 5, carry
identities for odd values below `2^14`, and exact finite telescopes.
The proof, rather than these finite controls, warrants the infinite sums
and limiting statements. The driver writes no files and uses explicit
checks preserved under Python optimization.
