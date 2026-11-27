---
name: theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness
title: "Effective finiteness of odd power terminals at each fixed odd count"
desc: "For every fixed number of odd letters, only effectively finitely many odd power heads can first reach 1 within that count."
tags: []
sources: []
id: L10367
statement: >-
  For every integer r>=0 there is an effectively computable integer M_r
  such that, for every positive odd integer m>=M_r, the shortcut 3x+1
  orbit of 3^m-1 cannot first reach 1 using at most r odd steps.
  More explicitly, if m>=5 and its first-hit word has exactly r>=2
  odd letters, then, with K=m+r,
  K log 3 < 3*2^(33(r-2))*(log K)^(r-1)+2^33*(1+log(2K)).
  No termination assertion for any remaining m, or bound uniform in r,
  is made.
status: proved
tier: 0
depends_on: ["L10366"]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:57:21Z
---

# Effective finiteness of odd power terminals at each fixed odd count

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_proof|_proof]]: For every fixed number of odd letters, only effectively finitely many odd power heads can first reach 1 within that count.

[[theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/evidence/_index|evidence/]]: Recompute the owning claim's exact witnesses and finite reductions.

***

The [proof](_proof.md) retains the changing positive carry at every
odd step and applies
[[../library/yu_1999_padic_logarithmic_forms_ii/_index|Yu's Theorem 1]]
and [[../library/matveev_2000_linear_forms/_index|Matveev's Corollary 2.3]]
at the same field parameters as
[[theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_index|the three-odd terminal classification]].
That classification supplies the small odd-count cases and the explicit
published-theorem substitution used below.

**Standing.** Author-recorded proof, tier 0. This is an effective
finiteness result at fixed complexity, not a convergence theorem.

## Controls and integrality

Every carry is obtained from the exact valuation of one native integer
orbit, and the archimedean bound is applied to a positive terminal
equation. The +1 sign makes the later carries positive. Neither
the 3x-1 nor the 5x+1 cycles are excluded by this argument.

## Roadmap

Under convergence of the odd-power family, its terminal odd counts
must be unbounded. A fixed-count census therefore cannot complete
the original-source supplier. A useful extension must control the
changing carry or pay incoming words without a fixed odd-count ceiling.
