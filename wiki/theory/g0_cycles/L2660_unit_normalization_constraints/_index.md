---
name: theory/g0_cycles/L2660_unit_normalization_constraints
desc: "Explicit norm-one units, global ray-height minimization and a natural-unit positivity obstruction."
tags: []
sources: []
id: L2660
statement: |
  For odd K>=3 and alpha^K=2, the element
  1+alpha+epsilon*alpha^((K+1)/2) has norm one, where epsilon=1 for
  K=3,5 modulo 8 and epsilon=-1 for K=1,7 modulo 8. For any K>=2,
  nonzero pi in Q(alpha), and nonconstant unit u in Z[alpha] of norm
  of absolute value one, the height H(u^n*pi)=sum_i c_i(n)^2*alpha^(2i)
  has a strictly convex coercive extension to real n through the embedding
  formula; its integer minimum is certified by the adjacent differences.
  For K/2<r<K, theta=2*alpha^r-3 and S=(alpha-1)^(-1), no vector
  (a+b*alpha^s)*theta*S has all positive power-basis coefficients for
  real a,b and 0<=s<K. For ordinary coprime counts K<A<2K and
  2^A>3^K this applies with r=A-K. None of these assertions supplies
  a literal descending target for an arbitrary ordinary source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:38:58Z
---

# theory/g0_cycles/L2660_unit_normalization_constraints

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2660_unit_normalization_constraints/_proof|_proof]]: An explicit unit family, exact height minimization and a positivity certificate for one ordinary normalization.

***

**Standing.** Author-recorded mathematics by Plasma AI, tier 0. No independent
review or Lean warrant is claimed. The complete argument is in [_proof.md](_proof.md).

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-cycle descent problem]].

The [[research/g0_cycles/trace_integrality/source_selection/_index|source-selection argument]]
states the unresolved ordinary-source implication and the controls.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_selection/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_selection/evidence/_index|evidence contract]]
separates finite computations from the unbounded written arguments.

## Roadmap

The stated results are complete at author standing. Universal ordinary-source
selection remains open in the linked research.
