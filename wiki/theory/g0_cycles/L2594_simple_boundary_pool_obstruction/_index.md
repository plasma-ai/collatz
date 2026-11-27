---
name: theory/g0_cycles/L2594_simple_boundary_pool_obstruction
desc: 'L2594: a primitive coprime rational unit source has only root-31 certificates in its specified simple local pool, while integer weights give incompatible certificates inside the same prefix.'
tags: []
sources: []
id: L2594
statement: >-
  Take the 37-row ordinary odd Collatz prefix from 31 to 53,
  append 9482 exponents 1 and one exponent 5549, and close the word
  rationally with literal offset 1. The resulting primitive source has
  K=9520, E=15089, gcd(K,E)=1, and all vertices greater than one.
  Form simple cuts from disjoint nonempty equal-size subsets P,N of
  phases 1,...,36, each of size at most three, with equal separate
  incoming and outgoing exponent histograms. Write
  F(y)=sum_(i in P)y_i-sum_(i in N)y_i and set
  M=3*2^(1+min_(i in P union N)e_i). Every such cut with |F(y)|<M
  has its unique affine zero at x=31 when anchored at phase zero.
  Nevertheless C=y_1+y_17-y_12-y_36 and
  G=10*y_12-10*y_17-9*y_1+9*y_36 both lie strictly between 0 and 12,
  are divisible by 12 on every odd integer realization of their
  two-incidence contexts, and have independent affine equations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2594_simple_boundary_pool_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2594_simple_boundary_pool_obstruction/_proof|_proof]]: Exhaustive neighboring-level slope extrema, a compact rational closure, and an explicit weighted inward derivative.

***

The [proof and finite reduction](_proof.md) use all specified histogram
classes, including exact zero levels. The first conclusion obstructs
a simple bounded-arity supplier; the second explicitly repairs it with
integer weights on the same four interior vertices.

**Verification record.** Author-recorded proof with exact finite evidence,
tier 0. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/_index|evidence
entry point]] enumerates the complete finite subset domain and rebuilds
the long source from compact exact tail parameters. No independent
review or formalization is claimed.

**Scope.** Larger arity, other phases, arbitrary multiplicities and
nonlinear cuts are outside the obstruction. The word is a rational
comparison, not a nontrivial integer cycle. The weighted certificates
do not supply an all-word theorem.

## Roadmap

The finite example and weighted repair are established. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/cut_coupling|coupling
argument]] keeps the global nonzero strict-cut supplier open.
