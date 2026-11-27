---
name: theory/g2_divergence/L12993_paid_affine_return_blocks
title: "Paid exchange blocks from two actual return centers"
desc: "Two fresh, fully priced three-edge schedules share one paid initial original and one causal affine return-center basis."
tags: []
sources: []
id: L12993
statement: |
  For the positive shortcut-three source n=59718906902231428199135911,
  let q0=n+308396621495008988467/133734320049626216811 and
  P_t=3^(s_t)/2^t. Put qA=q0(1-5/2^23),
  qB=q0(1-1/(2^8*3^8)), qC=q0(1-48577/3^16), and
  qD=q0(1-10780465/3^28). Both schedules (q0,qA,qB,qC) and
  (q0,qA,qB,qD), with edges at 71,104,109 and terminal payment at112,
  have four distinct primitive originals and three distinct primitive
  comparison triples. Both leadings squared are <=X^3, both values lie
  in (0,2X], their maximum is >=X/2, and the complete price satisfies
  4Jstar<X and Jstar^16<=X^15 at every edge; each outgoing pays the next
  cut and the final outgoing pays112. Each later edge consumes a
  nonnative divisor >1 of the same incoming numerator, and no new
  nonnative denominator enters. Every outgoing numerator is supported
  by the initial numerator and actual pair differences observed by its
  cut. Moreover q0=q_(56,60), with q_(i,j)=(X_j-X_i)/(P_j-P_i), and
  every outgoing equals q0+lambda(q_(14,18)-q0), with coefficient
  numerator primes in that same observed support and denominator primes
  there or in the fixed initial denominator core11. Both auxiliary
  returns are available before71. No cofinal or H2-forcing conclusion
  is asserted.
status: proved
tier: 0
depends_on: [L12988]
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T04:36:36Z
---

# Paid exchange blocks from two actual return centers

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L12993_paid_affine_return_blocks/_proof|_proof]]: Exact original values, causal source divisors, affine coefficients, primitive prices and terminal checks for L12993.

[[theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/_index|evidence/]]: Two portable exact witnesses, an original-row checker, and complete finite tests of return and affine source producers.

***

**Standing.** Author-recorded, tier 0. The exact construction and complete
cost calculation are in the [proof](_proof.md). No independent examination,
formal verification or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988 supplies the original-value, complete-price and source-cancellation conventions used here]].
The fixed source and initial row also occur in
[[theory/g2_divergence/L12992_paid_source_supported_exchange_paths/_index|L12992's finite source-supported schedules]]; that result is context, not an
additional premise of the exact replay.

## How to verify

Read the [proof](_proof.md) and run, from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/main.py
```

The [[theory/g2_divergence/L12993_paid_affine_return_blocks/evidence/_index|evidence contract]] distinguishes complete witness replay from the additional finite
producer tests. The quick mode still checks every clause of both displayed
schedules; it omits the absence censuses.

## Roadmap

The finite statement is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/affine_return_blocks|affine source-weight construction]] retains the open selection problem: force
arbitrarily long paid schedules from one initial payment using whole H2 and
global leastness. Neither these blocks nor a failed alternative planting
settles that implication.
