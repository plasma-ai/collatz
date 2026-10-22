---
name: theory/g2_divergence/L874_divergent_orbit_positional_sparsity/evidence
desc: |
  Exact finite controls for carry-defect covers, leading binary
  cylinders, and the rational identity behind the odd-point phase
  recurrence. These checks do not certify the infinite distribution
  theorem, which rests on its written proof.
tags: []
sources: []
created: 2026-10-21T00:13:12Z
updated: 2026-10-21T00:13:12Z
---

# theory/g2_divergence/L874_divergent_orbit_positional_sparsity/evidence

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|..]]

[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root.
Default and `--quick` have identical coverage. The driver uses integer
arithmetic and exact fractions, runs in a few seconds, and writes no
files. It checks all odd integers below `2^16` for the independently
computed carry columns and all binary leading words of length at most
16 for the two language-cover bounds. Leading-cylinder endpoints are
checked on all those odd integers, at prefix lengths at most eight.
Finite products are checked on four positive orbits for 40 odd steps.
The fixed odd point one is a control showing why divergence cannot be
omitted. No floating-point frequency experiment is a proof obligation.
