---
name: theory/g0_cycles/L2670_positive_filter_coverage
desc: "Complete positive-filter coverage fails on actual paired integer sources, while signed full-determinant repairs remain possible."
tags: []
sources: []
id: L2670
statement: |
  Every positive odd integer 3x+b cycle of primitive period K,
  with b>0 odd and cyclic blocks 11 2^t, t>=2, has a nonnegative
  polynomial filter F of the virtual source U=6*(Y+2)^(-1)W from
  L2668 such that FU is a positive-power-of-two forcing with positive
  literal letters and the associated target is an odd integer cycle
  of strictly smaller original rank. Nonnegative means all coefficients
  in the degree<K representative modulo Y^K-2^A are nonnegative;
  there is no coefficient bound or support-size bound.
status: refuted
tier: 0
depends_on: ["L2668"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# theory/g0_cycles/L2670_positive_filter_coverage

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2670_positive_filter_coverage/_refutation|_refutation]]: Complete positive-filter coverage fails on actual paired integer sources, while signed full-determinant repairs remain possible.

***

**Standing.** Author-recorded counterexample, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_refutation.md](_refutation.md).

The counterexamples use actual positive integer sources at changed forcing. The ordinary b=1 restriction is open. The signed repair lies outside the refuted nonnegative class.

[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|L2672 repairs the period-30 source outside every virtual zero union]];
this does not alter the nonnegative-class counterexample.

**Dependency roles.** [[theory/g0_cycles/L2668_virtual_filter_descent/_index|L2668's zero-set union law makes the positive-cone exclusion exhaustive]].

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated counterexample is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
