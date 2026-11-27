---
name: theory/models_computation/relational_induction/L8231_guarded_run_merger
title: "An unbounded odd-run merger with a guarded smaller donor"
desc: "Two unequal native clocks merge n and 2n+1; an extra ternary divisibility guard supplies an explicit positive donor below n."
tags: []
sources: []
id: L8231
statement: >-
  For the shortcut 3x+1 map, let n=2^d q-1 with integers d>=2 and positive odd q satisfying 3^d q=3 mod 4. Then the native words O^d EO from n and O^(d+1) EE from 2n+1 meet at (3^(d+1)q-1)/4. If integers s>=0,r>=1 satisfy 3^r | 2^s(2n+1)+1 and 2^(r+s+1)<3^r, then h=2^r[2^s(2n+1)+1]/3^r-1 is a positive integer below n, and its native word O^r E^s O^(d+1) EE reaches the same point.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# An unbounded odd-run merger with a guarded smaller donor

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8231_guarded_run_merger/_proof|_proof]]: Proof of L8231, with exact native guards and its stated scope.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
verification or formalization is claimed.

**Scope.** Every exponent is unbounded, but the divisibility and native binary guard are essential. For n=1 mod 3 the displayed donor construction has no admissible r; that is not a counterexample to convergence.

**Consumer.** [[research/models_computation/relational_induction/_index|The relational induction sketch]]
uses this result at its stated scope and leaves complete positive coverage open.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/relational_induction/evidence/main.py
```

[[research/models_computation/relational_induction/evidence/_index|The shared exact evidence]]
states its finite domains and distinguishes calibration from the universal
arguments. L8235 additionally uses its exhaustive finite source check as part
of the proof.

## Roadmap

The stated result is complete at author standing. Its broader consumer still
needs a source-priced trace condition across arbitrary later meetings.
