---
name: theory/g0_cycles/L2686_endpoint_interval_middle_completion
desc: "An ordinary forcing-5063 source has an endpoint-compatible full-numerator seed inside the exact middle range but with no legal middle word."
tags: []
sources: []
id: L2686
statement: |
  For every ordinary positive primitive forcing-f source with even-even
  totals, f positive and coprime to six, choose legal target prefix
  q_0,...,q_m and suffix q_n,...,q_(t-1), q_t=q_0, with n>=m+2.
  If an integer seed R_0 differs from both source endpoints, satisfies all
  prefix dyadic and suffix inverse ternary conditions and strict known-phase
  strip bounds, and f divides D*R_0, then it has a legal middle completion
  whenever the required missing numerator lies between the exact minimum
  and maximum over legal middle words with these endpoints.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# theory/g0_cycles/L2686_endpoint_interval_middle_completion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2686_endpoint_interval_middle_completion/_refutation|_refutation]]: An ordinary forcing-5063 source has an endpoint-compatible full-numerator seed inside the exact middle range but with no legal middle word.

***

The [refutation](_refutation.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** The refuted proposition permits changed forcing. The target B implication insists on forcing one and is not refuted.

Run the shared exact witness checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage. The mathematical proof, rather than the finite checks, carries any universal conclusion.

## Roadmap

The interval completion rule is false. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/endpoint_selection|Exact middle extraction]] repairs the finite decision step; a theorem producing an accepted endpoint from one ordinary unit source remains open.
