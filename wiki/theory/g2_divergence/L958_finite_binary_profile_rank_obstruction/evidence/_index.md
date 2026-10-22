---
name: theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence
desc: |
  Positive multiplication-by-nine edge counts reconstruct a complete
  depth-two profile cycle with a fixed low residue. Actual integers,
  boundary guards and inserted all-one loops are replayed without a solver.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence

[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|..]]

[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/evidence/main.py
```

The asset `assets/macro_profile_cycle.json` holds integral edge
multiplicities for four multiplication-by-nine paths at memory three,
low-prefix length ten and retained low residue modulo 128. Every
multiplicity is positive. Edge index `R` follows L957's graph
convention, with root `9*2^K-1`; the endpoint is part of each witness.
The asset was discovered by integer linear equations and addition of
a common circulation. Its discovery program and solver are unnecessary
to replay or to the uniform analytic proof.

The checker validates unit boundary balance, constructs one connected
Euler trail per leg, and reconstructs its exact canonical positive
integer and every step of its actual `110` segment. It independently
checks the complete output, including the carry flush, all non-pump
profile matches, the fixed low residue and the positive total length
gain. It checks inserted all-one loops at `r=0,1,2,7,19`, and two
complete profile circuits with their exact offset parameters. Changed
edge counts, a wrong endpoint and a wrong gain are rejected.

All arithmetic is integral; the helper is retained with L957 under
`evidence/util/carry_graph.py`. Dependencies are the standard library
and `tools`. Full and quick modes have the same scope, write no files,
and run in a few seconds. Every failed obligation exits nonzero,
including under `python -O`.

This explicit finite witness illustrates the boundary-sensitive
construction. It is not the proof for arbitrary memory and arbitrary
low residue; that proof is the finite-index and finite-quotient argument
on the claim page. These are author checks, not independent review.
