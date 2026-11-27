---
name: theory/spine_potential/L1561_original_source_record_cuts
desc: "An exact minimum over original integer sources gives a finite-cut criterion equivalent to no divergence, with proper finite-cohort ranks."
tags: []
sources: []
id: L1561
statement: |
  For shortcut Collatz T on positive integers, let J(n)=2^d q^9 where
  n+1=2^d q with q odd. Let S(n) be the first actual orbit value above n,
  or 0 if a value repeats before such an exit. Let R(z) be the minimum
  J(y) over sources y having z as a strict running record, including the
  initial source as a record. Then S and R are computable, S(n)<=(3n+1)/2,
  and R(z)=min(J(z), min_{n<z,S(n)=z} R(n)), with an empty inner minimum
  omitted. R tends to infinity if and only if no positive orbit diverges.
  For integers B>=1 and N>=0 containing P_B={y:J(y)<=B}, the finite boundary
  {n<=N:R(n)<=B and S(n)>N} is empty if and only if every orbit from P_B
  stays at most N. Such a cut constructs a globally proper positive
  integer function W_B(n)=n+N+f(n mod M), M a power of two greater than N,
  with a finite table f and W_B(0)=0, strictly decreasing along every
  record edge of P_B. Existence of such cuts for all B, and existence of
  a total program producing such valid finite-cohort certificates for
  all B, are each equivalent to no divergence. For B=32 and 65536 the
  exact largest records are respectively 4616 and 43046720; the full
  cohorts have respectively 5 and 18 sources, with 29 and 168 distinct
  record vertices. The corresponding table construction has maximum
  remaining edge count respectively 15 and 17.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T17:07:11Z
---

# theory/spine_potential/L1561_original_source_record_cuts

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1561_original_source_record_cuts/_proof|_proof]]: Finite interval exits, original-source minima and closed record graphs prove the cut equivalence and explicit proper ranks.

***

For shortcut Collatz, the proper height is $J(n)=2^d q^9$ where
$n+1=2^d q$ and $q$ is odd. A source's initial value counts as a record.
The [proof](_proof.md) derives the exact recurrence, the finite boundary
certificate and its source-coherent consequences without a reciprocal estimate.

This supplies a computable operator for the no-divergence question. It does
not prove that its source-rank sublevels are bounded. In particular, a
terminating constant-label path need not make a strict rank drop.

The choice of $J$ agrees with
[[theory/spine_potential/L1556_proper_height_join_consumer/_index|the proper-height common-future criterion]],
but the present proof rederives the needed properness directly. Unlike
[[theory/models_computation/pair_trace/L7814_computable_clock_schedules/_index|the harmonic-clock schedule equivalence]],
this minimum/cut criterion has no L6000 premise or prescribed growth schedule.
These are comparisons, not dependencies.

## Verification

Author-recorded, tier 0; no independent review or formalization. The
[[research/spine_potential/source_record_rank/evidence/_index|exact evidence]]
checks the finite recurrence, complete source cohorts and residue-table
certificates from retained literal trajectories. Finite data support only
the stated finite instances. The universal equivalence uses the written proof.

## Roadmap

The criterion and finite certificates are proved at author standing.
[[research/spine_potential/source_record_rank/_index|The remaining construction]]
is an empty cut for every source cohort; it is equivalent to no divergence.
No strict weakness against the conjecture or keystone status is asserted.
