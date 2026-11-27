---
name: theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair
title: "An unpaid original terminal with a unique positive Pillai pair"
desc: "The rank-1820 original is still unpaid when its rank-512 power companion first reaches 1, but the resulting positive terminal equation has only one positive exponent pair."
tags: []
sources: []
id: L10368
statement: >-
  For the shortcut 3x+1 map let the original canonical rank be R=1820.
  Its head 1819 reaches 3^11-1 at clock 14. The lower value 3^9-1,
  on the canonical donor of rank Q=512, first reaches 1 by
  EOEOEEEEEEOEEOEOEOEEEOOOEOEEOEEE, a word of length 32 with 11
  odd letters. At the corresponding original head clock 46 the
  upper value is 47942. None of the original head values through
  clock 46 lies on any forward orbit of a canonical donor head
  q-1 with even q, 3 not dividing q, and 2<=q<1820.
  The terminal constant is 2^32-3^20=808182895, and the equation
  2^n-3^K=808182895 has exactly one positive integer pair (n,K),
  namely (32,20). The first merger with any such smaller canonical
  donor occurs at original clock 57, value 5690; donor rank 1052
  reaches that value at clock 15. Thus an unpaid original terminal
  does not universally supply a second positive Pillai pair.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# An unpaid original terminal with a unique positive Pillai pair

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair/_proof|_proof]]: The rank-1820 original is still unpaid when its rank-512 power companion first reaches 1, but the resulting positive terminal equation has only one positive exponent pair.

[[theory/models_computation/source_elimination/L10368_unpaid_terminal_unique_pillai_pair/evidence/_index|evidence/]]: Recompute the owning claim's exact witnesses and finite reductions.

***

The [proof](_proof.md) combines a complete finite smaller-donor orbit
union with
[[../library/bennett_2001_pillai_exponential_equations/_index|Bennett's
Proposition 2.1 for positive constants at bases 2 and 3]].
The explicit positive constant is neither exceptional value 5 nor 13.

This refutes a universal second-solution supplier for terminal
arithmetic. It is not a counterexample to convergence: a later,
fully priced merger is exhibited. It is a concrete forced test for
the [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_arithmetic|unbounded changing-carry construction]].

**Standing.** Author-recorded proof, tier 0. The finite exclusion is
over every smaller canonical donor, not a sampled palette or a
bounded donor-clock prefix.

## Controls and integrality

All paths use the one positive original 1819 and complete integer donor
ranks. Every smaller donor is followed to its first 1, then its entire
cycle {1,2} is included. The cutoff never implies success: failure to
reach 1 aborts the computation. The control maps' cycles are retained
by the shared evidence, not pruned by a claimed universal merger rule.

## Roadmap

Any original-priced supplier must handle this terminal without a
second positive solution to the same Pillai equation. The rank-1052
merger gives a calibration for an incoming-word constructor; it is
larger than the active rank 512 but still smaller than the original.
