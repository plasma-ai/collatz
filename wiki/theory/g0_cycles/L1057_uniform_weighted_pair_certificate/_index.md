---
name: theory/g0_cycles/L1057_uniform_weighted_pair_certificate
desc: "Refuted: every primitive positive rational cycle word has a weighted two-point S-integer certificate; an exact word defeats all integer weight exponents."
tags: []
sources: []
id: L1057
statement: |
  For every primitive word w=(e_0,...,e_(K-1)) of positive integers with
  K>=2 and Delta=2^A-3^K>0, where A=sum(e_i), define
  rho(w)=sum_(j<K) 3^(K-1-j) 2^(sum_(i<j)e_i) and
  x_i=rho(sigma^i w)/Delta. There are indices 0<=i,j<K and integers
  a,b and a sign epsilon in {-1,1} such that xi=x_i-epsilon*2^a 3^b x_j is nonzero and
  |xi| |xi|_2 |xi|_3<1, with |p|_p=p^(-1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-24T11:59:31Z
updated: 2026-10-24T11:59:31Z
---

# theory/g0_cycles/L1057_uniform_weighted_pair_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_refutation|_refutation]]: An exact positive rational word with no weighted-pair certificate at any integer exponent, using effective p-adic and real logarithm reductions.

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/_index|evidence/]]: Exact author evidence: the word, all exponent-tail reductions, finite remainders, and integer sign/multiplier controls for L1057.

***

**Refuted, tier 0.** The word in [the retained input](evidence/assets/word.json)
has $(K,A)=(306,485)$, $110$ blocks, coprime totals, and
$\gcd(\rho,\Delta)=1$. For every nonzero weighted difference in the
statement its norm is at least one. An adjacent pair attains one.
This includes every integer exponent and both the sum and difference signs,
with no search-window qualification.
The rational orbit is positive and nonintegral; this does not refute L526.

The [refutation](_refutation.md) combines exact finite checks with
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent's published p-adic bound for the one-prime weight tails]]
and [[../library/matveev_2000_linear_forms/_index|Matveev's published real logarithm bound for the mixed weight tail]].
Their source theorems are consumed as published, not reconstructed here.
The specialization and complete computation are author-recorded; no independent
review or Lean warrant is asserted.

Run [the evidence entry point](evidence/_index.md), which recomputes the
arithmetic from the word. Its integer controls include the negative
$3x+1$ cycles, positive $3x-1$ cycles through 5 and 17, and positive
$5x+1$ cycles through 13 and 17.

## Roadmap

The universal weighted-pair supplier is false.
The same word has a certificate $2x_{170}+x_{167}+x_{189}$, so this
failure does not extend to all positive combinations of three orbit points.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/certificates|The certificate analysis]]
retains the exact repeat-packing inequality, the flat-word gap, and the
separate question of an operation using full integer solutionhood.
