---
name: theory/models_computation/L9656_two_block_quotient_bound
desc: "A complete two-block source satisfies an unconditional quotient-height bound."
tags: []
sources: []
id: L9656
statement: |
  For k,l,m,n>=1 let w=(1^(k-1),m+1,1^(l-1),n+1), K=k+l,
  A=K+m+n, and D=2^A-3^K>0. Its two maximal-block quotients obey
  Dq_1=3^l(2^m-1)+2^(m+l)(2^n-1) and
  Dq_2=3^k(2^n-1)+2^(n+k)(2^m-1).
  Writing delta=D/2^A, one has min(q_1,q_2)*delta<2^(1-K/3).
  If delta>=2^(1-K/3), the smaller q gives an even-sum literal
  residual 1-q in (0,1), of mass at most six, height at most three
  and support at most three. Independently, every primitive thin
  two-block word with K<=17 has an odd support-two norm certificate.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:33:53Z
updated: 2026-10-28T13:33:53Z
---

# theory/models_computation/L9656_two_block_quotient_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9656_two_block_quotient_bound/_proof|_proof]]: Exact argument, source conventions, coefficient costs and limits.

***

The [proof](_proof.md) gives the hypotheses, complete argument and limitations.

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean construction is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/_index|exact author evidence]] checks the stated finite
reductions, retained sources and costs; it does not verify L526. Run from the
repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/evidence/main.py
```

For the noncomputational parts, read the complete proof; finite replay does
not replace its unbounded argument.

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/_index|combined sparse-supplier sketch]] retains the unresolved
ordinary-cycle case and the precise role of this result.
