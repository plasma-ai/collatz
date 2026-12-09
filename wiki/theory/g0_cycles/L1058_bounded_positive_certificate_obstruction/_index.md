---
name: theory/g0_cycles/L1058_bounded_positive_certificate_obstruction
desc: "For every fixed positive coefficient-mass bound, primitive nonintegral rational cycle words with any prescribed block count defeat all such S-norm certificates."
tags: []
sources: []
id: L1058
statement: |
  For every integer T>=1 and every integer m>=2, there is a primitive
  positive rational 3x+1 odd-step word w with exactly m odd/even blocks,
  Delta=2^A-3^K>0, and reduced orbit denominator greater than one, such that
  for every vector of nonnegative integers (c_0,...,c_(K-1)) with
  1<=sum c_i<=T, the positive number z=sum c_i*x_i satisfies
  H(z)=|z|*|z|_2*|z|_3>1. Here x_i=rho(sigma^i w)/Delta and
  |p|_p=p^(-1). These words nevertheless have an ordinary pair difference
  x_i-x_j with H(x_i-x_j)<1. In particular, no fixed positive coefficient
  mass bound supplies certificates for all primitive positive rational
  words, even after excluding any fixed number of small block counts.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T12:57:39Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L1058_bounded_positive_certificate_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_proof|_proof]]: A compact 2-adic obstruction to bounded positive sums, its realization by contracting blocks, and exact four-term counterexamples.

[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/evidence/_index|evidence/]]: Exact author checks of the 13-bit four-sum obstruction, contracting-block family, 54-letter counterexample, and integer controls.

***

**Proved, author-recorded, tier 0.** The [proof](_proof.md) uses a compact
2-adic set, elementary irrational-rotation density, and explicit block
recurrences. It imports no logarithm estimate or unrefereed source.
The [executable evidence](evidence/_index.md) checks the finite arithmetic
in two explicit four-term examples; it does not replace the general proof.

The statement refutes the proposed positive four-term supplier on words
with at least three blocks. A small exact counterword has block parameters
$(k_i,\ell_i)=(9,2),(18,18),(27,12)$, hence $(K,A,m)=(54,86,3)$.
All $395010$ positive four-sums, with repetition, have norm greater than one.
The proof also gives a four-term counterfamily with unbounded block count;
its three-block member has coprime totals $(K,A)=(8233,13049)$ in the first
positive cell.

**Scope.** Coefficients are nonnegative integers with bounded *total mass*,
not a bounded number of arbitrary S-unit weights. Signed combinations,
constant terms, growing coefficient bounds, and operations defined only on
integer cycles are not excluded. The displayed pair certificate proves
that the constructed orbits are nonintegral. This is not a counterexample
to L526 and does not refute a pair-or-positive-sum covering theorem.

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057 separately refutes the unrestricted weighted-pair supplier]],
using a different word that does have a positive four-term certificate.
The two counterfamilies cannot be combined into a refutation of their union.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|The cycle-certificate sketch records this remaining distinction]].

## Roadmap

The stated bounded-mass positive certificate obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving signed, growing-mass, or combined pair-or-positive-sum suppliers in [[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|the cycle-certificate sketch]] remains open.
