---
name: theory/g0_cycles/L2967_record_ladder_gap_free_order
desc: "Closed-source record identities, their logarithmic domain, and the reversed label order at gap-free total pairs."
tags: []
sources: []
id: L2967
statement: >-
  For a primitive positive rational odd cycle mu*x_i+c=2^e_i*x_(i+1), with odd mu>=3, c>0, minimum m and the prefix notation of Conventions, the backward-series and finite record identities in the proof hold. For mu=3 every positive record t obeys D_t*m=c*S_t-2^(B_t+1)*kappa_t and 0<=kappa_t<c*N_t/6; an interior ordinary unit record has kappa_t>=1 and N_t>6. If no integers 0<l<K,b satisfy 0<b log 2-l log mu<A log 2-K log mu, the minimum rotation is ballot, its records are exactly the positive multiples of K, and for every proper block i<j<i+K the sign of x_j-x_i is opposite the sign of P(j)-P(i). In particular every proper first-crossing edge decreases its label. The corrected logarithmic criterion and coupled rung congruences stated in the proof hold at their displayed domains.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2967_record_ladder_gap_free_order

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2967_record_ladder_gap_free_order/_proof|_proof]]: Closed-source record identities, their logarithmic domain, and the reversed label order at gap-free total pairs.

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

**Conventions and scope.** The [complete proof](_proof.md) defines every
matrix and residue convention. All components, indices, forcing factors
and native multipliers are retained. Positivity and integrality are
separate hypotheses. Finite controls do not imply an all-cycle selector.

## How to verify

Read the complete proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py
```

## Roadmap

The stated identities and bounds are complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/_index|uniform ordinary-source certificate and height supplier]]
remains open; these results do not settle it.
