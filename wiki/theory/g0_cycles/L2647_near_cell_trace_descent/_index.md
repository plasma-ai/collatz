---
name: theory/g0_cycles/L2647_near_cell_trace_descent
desc: "Cyclotomic signed word images strictly lower the maximum under a quantitative count bound, including ties and noncoprime totals."
tags: []
sources: []
id: L2647
statement: |
  Let K>1, A>0, d=gcd(K,A), D=2^A-3^K>0, and use a unit
  monomial basis T from L2646. Let P be multiplication by T,
  Q=2^(-t)*P^r with 1<=r<K, integer t and u=dr-tK>0.
  Suppose f and g are positive dyadic power vectors decoding to
  positive exponent words of counts (K,A), and f=(I-Q+Q^2)g.
  If 0<(A-K*log_2(3))*(K-1)<d, the maximum of the unit-forcing
  rational cycle for g is strictly less than that for f. This remains
  true at any common positive forcing. Combined with L2646's unit
  denominator hypothesis, a primitive ordinary source gives a literal
  integer target of lower original rank; when A<2K it is nontrivial.
  Separately, any admitted trace with nonnegative amplitudes supported
  on at least two distinct shifts lowers the maximum of a primitive
  positive source, without the count bound.
status: proved
tier: 0
depends_on: [L2646]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# theory/g0_cycles/L2647_near_cell_trace_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2647_near_cell_trace_descent/_proof|_proof]]: Cyclotomic signed word images strictly lower the maximum under a quantitative count bound, including ties and noncoprime totals. Proof and scope.

***

The result supplies a rank conclusion after sparse word admission and full integrality. Positivity, near-critical counts and even a large rational minimum do not themselves supply such an image.

**Dependency roles.** [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|L2646 supplies the full coefficient basis, cofactor interpretation and integral signed trace]].

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L526 and ordinary-source target existence
remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_transport/evidence/_index|shared exact evidence]] records its complete
domains, retained inputs and controls. Finite observations do not replace
the written universal argument.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_transport/_index|ordinary-source transport sketch]] separates its use
from the missing target-existence implication.
