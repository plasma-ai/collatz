---
name: theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence
desc: |
  Signed integer flows reconstruct a 36-leg positive profile cycle
  with fixed longest runs. Complete-circuit pumps, actual guards,
  canonical boundaries and exact joint-data matches are replayed.
tags: []
sources: []
created: 2026-10-21T13:25:22Z
updated: 2026-10-21T13:25:22Z
---

# theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence

[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/_index|..]]

[[theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L960_joint_profile_run_rank_obstruction/evidence/main.py
```

The retained input `assets/uniform_profile_cycle.json` contains only
signed integer edge counts, endpoints, offsets and the exact parameters
`K=1`, `S=8`, `s=5`. There are 36 legs, all ending at carry vertex
17, with offsets zero on the first 35 and one on the last. Its
provenance is an integer-linear construction; its discovery solver
is not needed or trusted by the checker.

The checker first verifies the signed profile equalities and positive
net gain. It then constructs the run-setting walk with `r=153`,
subtracts that walk and a short terminal path from each flow,
decomposes the remaining nonnegative circulation into simple cycles,
and inserts those cycles one per complete Euler circuit. One common
number of circuits is used on every leg. The resulting paths are
checked for exact counts and adjacency before interpreting them as
canonical positive integers.

Pump parameters `0,1,3` give 108 literal positive three-step segments.
The checks include every actual parity and guard, the complete final
carry, both longest runs on both words, the common residue, the exact
input and output profiles, the consecutive lengths of the unpumped
legs, and the final equality with one pump on the first leg. Damaged
flow counts, an invalid endpoint and a missing gain are rejected.

Dependencies are the standard library, `tools`, and the retained
finite carry helper in L957. The driver uses exact integers and
rationals, needs no solver, writes no files and has identical full
and quick scopes. It runs in about ten seconds. Failures exit nonzero
even under `python -O`. The uniform `K,s` theorem is analytic; the
finite witness controls its realization and must not be extrapolated
into its all-memory proof or an actual infinite Collatz orbit.
