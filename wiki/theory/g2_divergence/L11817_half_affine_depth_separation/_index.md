---
name: theory/g2_divergence/L11817_half_affine_depth_separation
title: "Half-affine outputs have unbounded depth at fixed input envelope"
desc: "Two convergent ordinary families keep full input envelopes six and twelve while their strict smaller half-affine outputs have unbounded envelopes, despite arbitrarily long rising prefixes."
tags: []
sources: []
id: L11817
statement: "For positive shortcut T, d(x)=v2(x+1) and D(x)=sup_{t>=0}(3d(T^t(x))-2t), two families exist. For every j>=2 there is n=7 mod 12 with T^t(n)>=n through 3j, T^(3j)(n) a power of two, D(n)=6, and D((n-1)/2)>=9j-18. For every j>=1 there is n=7 mod 12 with T^t(n)>=n through 11j, T^(11j)(n) a power of two, D(n)=12, and D((n-5)/2)>=33j-28. Each displayed half-affine output is a positive integer strictly below its source. Consequently neither output envelope admits a finite-valued bound depending only on the full input envelope, even with any fixed finite horizon of forward non-descent. All constructed sources converge; no permanent divergent minimum is constructed."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:16:59Z
---

# Half-affine outputs have unbounded depth at fixed input envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11817_half_affine_depth_separation/_proof|_proof]]: Two convergent ordinary families keep full input envelopes six and twelve while their strict smaller half-affine outputs have unbounded envelopes, despite arbitrarily long rising prefixes.

[[theory/g2_divergence/L11817_half_affine_depth_separation/evidence/_index|evidence/]]: Local entry point for the exact retained finite witnesses and their scoped checks.

***

**Statement.** For positive shortcut T, d(x)=v2(x+1) and D(x)=sup_{t>=0}(3d(T^t(x))-2t), two families exist. For every j>=2 there is n=7 mod 12 with T^t(n)>=n through 3j, T^(3j)(n) a power of two, D(n)=6, and D((n-1)/2)>=9j-18. For every j>=1 there is n=7 mod 12 with T^t(n)>=n through 11j, T^(11j)(n) a power of two, D(n)=12, and D((n-5)/2)>=33j-28. Each displayed half-affine output is a positive integer strictly below its source. Consequently neither output envelope admits a finite-valued bound depending only on the full input envelope, even with any fixed finite horizon of forward non-descent. All constructed sources converge; no permanent divergent minimum is constructed.

**Standing.** Author-recorded by Plasma AI, tier 0. The [proof](_proof.md)
supplies the stated scope. No independent review or formal verification
is claimed. L528 remains open.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/_index|The affine-return sketch]]
distinguishes complete conditional outputs from the missing unchanged-source
acquisition theorem. This claim does not construct an ordinary divergent source.

## Roadmap

The stated proposition is proved at author standing. The linked research
retains the separate common-future, output-envelope and arbitrary-H2 obligations.


## How to verify

Read the proof and run the [[theory/g2_divergence/L11817_half_affine_depth_separation/evidence/_index|exact finite checks]]
from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L11817_half_affine_depth_separation/evidence/main.py
```
The infinite conclusions use the proof, not extrapolation of these tests.
