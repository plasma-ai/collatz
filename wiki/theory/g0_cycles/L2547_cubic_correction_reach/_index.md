---
name: theory/g0_cycles/L2547_cubic_correction_reach
desc: "Two unrestricted lower-degree corrections to a conductor-compatible cubic source value represent every numerator at the source denominator."
tags: []
sources: []
id: L2547
statement: |
  Let q be positive and odd, let n0,n1 be odd integers with gcd(n0,q)=1
  and n0!=n1, and suppose 2^a*n1=m*n0+b*q with a>=1, m>1 odd,
  and b in {-1,1}. Put x0=n0/q and x1=n1/q. For any integer P
  divisible by q and any integer u, there exist integers alpha,beta
  such that P/q^3+alpha*x0^2+beta*(x1-x0)=u/q.
  In particular, when P is a cubic phase-product difference numerator,
  allowing both lower-degree correction coefficients without bounds
  imposes no further restriction on the output numerator. The statement
  concerns arithmetic reach only and asserts no periodic return.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:31:59Z
---

# theory/g0_cycles/L2547_cubic_correction_reach

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2547_cubic_correction_reach/_proof|_proof]]: The unit source edge makes the quadratic numerator coprime to the phase gap, so a simultaneous integer correction reaches every numerator.

***

**Standing.** Author-recorded proof, tier 0; see [_proof.md](_proof.md).
The input is an actual unit-forcing source edge. A source word or formal
cubic degree alone is not substituted for this edge.

**Verification.** From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/evidence/main.py --only cubic-seeds`.
This checks simultaneous corrections on the explicit native and rational
sources and evaluates a genuine cubic expression whose target closes.
The universal arithmetic statement has the short written proof.

## Roadmap

The reach statement is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/arithmetic_seeds|literal cubic example and full bounded graphs]]
show both actual successes and the remaining closure gap. Restricting
coefficients by genuine transport conditions would be additional mathematics;
unrestricted degree does not provide those conditions.
