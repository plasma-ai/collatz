---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/evidence
title: Exact tests of power separation instruments
desc: Replays four complete fixed integer futures, computes reduced endpoint heights and binary factors, and retains the three-minus and base-five controls.
tags: []
sources: []
created: 2026-10-26T07:05:33Z
updated: 2026-10-26T07:05:33Z
---

# Exact tests of power separation instruments

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/evidence/main.py
```

The default covers both true powers and both retained non-power integers,
with every accepted departure, the exit convention, the affine equality and
carry interval at every prefix. It computes the complete reduced heights,
term counts, full binary weights and length-8 and length-12 factor counts.
All decisions use integers and fractions; floating logarithms only print
approximate comparisons. Sparse and periodic binary controls test the factor
counter. The affine controls retain the zero terminal form of 3x-1 and the
positive transformed lattice of 5x+1.

The exact non-power inputs are the existing strong_fake.json and weak_fake.json
under the sibling terminal_bank/evidence/assets directory. They are read by
path, without duplicating or modifying them. Their uniform all-rational
certificates are outside this check: the terminal_bank evidence owns those.
The present computation verifies neither literature proofs nor an
all-parameter future bound. It typically takes less than a minute and needs
less than 160 MiB. A nonzero exit reports a failed obligation.
