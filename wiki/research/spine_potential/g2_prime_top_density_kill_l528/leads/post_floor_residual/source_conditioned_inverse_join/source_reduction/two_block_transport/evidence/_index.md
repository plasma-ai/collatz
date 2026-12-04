---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/evidence
desc: "Portable finite cylinders, complete bounded graphs and exact counterexamples for the symbolic construction and its limits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/evidence/main.py
```

The checker uses exact integers and Fraction, the standard library and
`tools.Checker`. Full and quick modes coincide. Expect a few minutes and
at most 2 GiB; the six finite graphs are built sequentially. Its witnesses
are mathematical inputs and its outputs go only to ignored `output/`.

It checks the six periodic reductions, all finite ceiling words through
length eight and every intermediate split, finite nearest-integer identities,
local missing-count and lookahead examples, the guarded rewrite law,
the explicit trigger-avoiding complexity construction, and noncoverage of
the retained words by every improving state in the stated finite graphs.
No graph test asserts unbounded-state noncoverage or a positive integer
counterorbit. The arguments on the owning pages supply their all-order
implications; finite sampling is not treated as a convergence proof.
