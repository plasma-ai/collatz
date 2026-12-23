---
name: theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs
desc: |
  Among positive odd sites prime to three, the return graph
  with both endpoints 67-smooth has 394 edges for 3x+1
  and 352 for 3x-1. Its only cycles are the four known
  across both signs. The test uses no minimum-site input.
tags: []
sources: []
id: L14484
statement: |
  For sign s in {1,-1} put an edge from y to the odd part
  of 3y+s when both endpoints are positive odd integers
  prime to three with all prime divisors at most 67. For
  s=1 there are 394 edges, largest source 1205545875499,
  and the sole cycle is (1). For s=-1 there are 352 edges,
  largest source 1527430445875, with cycles (1), (5,7)
  and (17,25,37,55,41,61,91) only. Every other positive
  cycle for either sign contains an odd site with a prime
  divisor at least 71. [map: signed odd returns]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T04:45:56Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/_proof|_proof]]: Bound all possible Pell indices by a cyclotomic argument.
Screen one denominator per radicand and check both signs
on every surviving power.

[[theory/g0_cycles/unit_support/L14484_smooth_odd_return_graphs/evidence/_index|evidence/]]: Enumerate smooth endpoints for both signs. Compare
the denominator screen with a direct test through 23.

***

**The two odd return graphs on sites prime to three with prime
factors at most $67$ contain exactly four cycles between them.**

## Statement

For $\sigma=\pm1$ let $S_\sigma(y)$ be the odd part of
$3y+\sigma$. Keep the edge $y\to S_\sigma(y)$ if both endpoints
are positive odd integers prime to three and all their prime
factors are at most $67$. Include one.

| $\sigma$ | Edges | Largest source | All cycles |
| --- | ---: | ---: | --- |
| $+1$ | 394 | 1205545875499 | $(1)$ |
| $-1$ | 352 | 1527430445875 | $(1)$, $(5,7)$, $(17,25,37,55,41,61,91)$ |

Every other positive cycle of either return map has an odd
site with a prime factor at least $71$.

## What it says

The count covers all source sizes. A single enumeration of
squarefree radicands works for both signs. For each radicand,
a prime bound $P\ge5$ on the Pell coefficient forces the Pell
index to be at most $(P+1)/2$. Here this leaves $34$ powers.

## What it does not give

No bound is imposed on the prime factors of a general trajectory.
Even the graph with both endpoints smooth need not contain the
full forward orbit of its largest source. The classification
does not exclude cycles that use larger primes.

## What was on file and what is new

L7856 bounds the count of smooth neighbors in an arbitrary
support. L7884 gives reductions of signed Pell rows and
L14036 counts odd primes of a positive cycle by first appearances.
The [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|mixed Pell analysis]]
studies balance among reduced rows. Here the actual edges
and their incidences are computed for one fixed support. The
cycle test uses neither a lower bound on the least site nor
the provisional radical estimates in L13703.

**The search behind "new".** On 2026-12-23 the comparison
covered the ledger, theory cards, research pages on Pell
balance, pending submissions and library filenames for Pell
indices, signed deflation, smooth neighbors, prime support,
Størmer and $67$-smooth cycles. No literature search was made.

## Standing

Proved at tier 0 with a finite enumeration. The working notes
on prime support supplied the positive graph, the negative graph
through prime $61$ and the midpoint idea. An earlier mathematical
reader checked the reduction subject to the index bound and the
enumeration. The reader's model and independence are unconfirmed.
A separate working argument supplied the cyclotomic bound.
The card author derived the proof here, wrote a common
enumeration for both signs and extended the negative test
through $67$. The full run gave both displayed counts and
maxima. The author compared the screen with direct enumeration
through $23$. No review of this version is claimed.

**Dependency roles.** The proof gives the Pell and continued
fraction arguments directly. No earlier claim is needed.

## How to verify

Check the exceptional first index at a prime dividing the
radicand, the reflection at the middle digit and the divisibility
of the screened denominator. The [proof](_proof.md) gives the
reduction and the [finite checks](evidence/_index.md) enumerate
the radicands, powers and cycles.

## Roadmap

An extension to a larger prime bound must cover the additional
radicands as well as the longer list of powers.
