---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence
desc: "Exact guard and price identities, source-complete first-descent certificates, adaptive cylinders and control-map checks."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:59:57Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/evidence/main.py`.
The entry point documents exact ranges, dependencies, runtime and
nonzero failure conditions. All necessary words and sources are
retained in the helper code; output and compiled executables use
a temporary directory.

`assets/source_targets.c` examines each positive source through
its first value descent. It records every earlier visit to the
specified targets with its length and odd count, aborting on
overflow or an unfinished first descent. The Python consumers
replay every reported head using exact arithmetic and check its
whole guard. They verify the complete source range and compare
clocks exactly. The induction in [clearing examples](../clearing_examples.md)
explains why this finite-source computation excludes arbitrary
word lengths at its particular endpoints.

The computation does not replace an unresolved first descent
with a conjectural convergence oracle. It does not prove a
universal source cover. The largest checked source bound is
`52221532`; there is no search over all original positive integers.
