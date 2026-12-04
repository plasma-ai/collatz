---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence
title: "Exact binary-source evidence"
desc: "Replay normal forms, digit pumps, two window certificates, affine consistency equations and source-repair witnesses."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-12-04T04:00:12Z
---

# Exact binary-source evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py|main.py]]: ...

***

Run:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/evidence/main.py

The checker uses only exact integers and rational arithmetic. It reads the
two named JSON certificates explicitly and fails if either is missing or
has the wrong width, depth, row count, orbit or aggregate inequality.
It also exhausts the finite Boolean rule tables for lookahead 0 through 3,
checks all retained literal parity witnesses, and exercises native 3x-1
and 5x+1 controls. These finite checks do not establish an infinite
ordinary source or prove GE_bin. The all-depth proofs are the linked
claim pages.

It also replays both extension lifts at every cylinder through fourteen
levels against L4895's retained `evidence/assets/ge_bin.json`, then checks
the nine-block original and both mandatory next-source prices. The extra
block maps are recomputed from their literal words. At the positive
zero-line fixture it checks both the nonzero endpoint difference and the
still-zero evaluated short relation, keeping their roles distinct.

`assets/README.md` and `util/README.md` describe the files in those
folders.
