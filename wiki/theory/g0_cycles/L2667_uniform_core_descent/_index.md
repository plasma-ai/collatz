---
name: theory/g0_cycles/L2667_uniform_core_descent
desc: "Uniform runs of three, four or five ones with at least four following twos admit a full-mode integer descent."
tags: []
sources: []
id: L2667
statement: |
  Let b>0 be odd and let e be the primitive word of a positive odd
  integer 3x+b cycle. Put K=len(e), A=sum(e). Fix r in {3,4,5} and suppose e is cyclically
  concatenated from 1^r 2^t with t>=4. Replace the initial 1^r 2^4 in
  every block respectively by Q_3=1311311, Q_4=11131311 or
  Q_5=111214111, leaving the remaining twos fixed. The resulting
  literal cycle is a positive odd integer cycle with primitive period
  at most the original period and strictly smaller maximum. In the full
  algebra Y^K=2^A, its forcing and cofactor equal Gamma times those of
  the source, where Gamma=F_Q/F_P, F_R=(4-Y)*rho_R(Y)-(2^sum(R)-Y^len(R))
  and P=1^r 2^4. This remains valid for singular source forcing.
status: proved
tier: 0
depends_on: ["L2666"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2667_uniform_core_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2667_uniform_core_descent/_proof|_proof]]: Uniform runs of three, four or five ones with at least four following twos admit a full-mode integer descent.

***

**Standing.** Author-recorded proof, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

The source shape is a hypothesis. A least nontrivial ordinary cycle cannot have this shape; arbitrary ordinary shape coverage remains open.

**Conventions.** For a word R of length l, rho_R(Y) is the polynomial
sum_i Y^(l-1-i)*2^S_i, where S_i is its prefix sum. For source states
x_i, forcing and cofactor mean W_i=2^S_i and C_i=W_i*x_i.
The cyclic operator is (YH)_i=H_(i+1), with H_K=2^A*H_0.

**Dependency roles.** [[theory/g0_cycles/L2666_centered_segment_admission/_index|L2666 transfers all target prime powers through the scalar boundary law]].

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
