---
name: theory/g0_cycles/L2639_coupled_window_interval
desc: "A proper source window has one common integer inverse-word parameter, an exact all-phase height interval, and a size-based pruning rule that preserves larger-maximum period descents."
tags: []
sources: []
id: L2639
statement: |
  Let x be a primitive positive literal integer mx+b cycle, m>=3
  odd and b>0 odd, with word e of length K and maximum M. Choose
  2<=t<K consecutive source states X_0,...,X_(t-1), retain their
  first t-1 exponents P, and put S=sum(P), S_i=sum_(j<i)P_j,
  C=m*X_(t-1)+b and c_i=2^(S+1-S_i)m^i. Every literal integer
  target with prefix P has Y_i=X_i-c_i*q for one integer q.
  All its states lie in [1,M] iff max_i ceil((X_i-M)/c_i)<=q<=
  min_i floor((X_i-1)/c_i). If 2*m^(t-1)>M-1 this interval is {0},
  which cannot close a proper primitive source window. A closing
  exponent k satisfies 2^k=(C-2*m^t*q)/(X_0-2^(S+1)*q) and
  m^t<2^(S+k)<=m^t+b*r, where r=rho_(P,k)(m) is independent of k.
  The size pruning excludes only targets with maximum at most M;
  a nonfixed literal target of period at most t lowers original
  lexicographic rank even if its maximum exceeds M.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T11:24:14Z
---

# theory/g0_cycles/L2639_coupled_window_interval

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2639_coupled_window_interval/_proof|_proof]]: A proper source window has one common integer inverse-word parameter, an exact all-phase height interval, and a size-based pruning rule that preserves larger-maximum period descents. Proof and scope.

***

A proper source window has one common integer inverse-word parameter, an exact all-phase height interval, and a size-based pruning rule that preserves larger-maximum period descents.

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The general ordinary-source descent remains open.



**Verification.** Read [_proof.md](_proof.md). The
[[research/g0_cycles/trace_integrality/source_descent/evidence/_index|shared exact evidence]] states its finite
domains, controls and limitations. From the repository root, run
`uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_descent/evidence/main.py`.
The written argument carries the uniform statement; finite counts do not.

## Roadmap

The stated proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_descent/_index|source-conditioned construction sketch]] records the
remaining existence problem and the tested failures of broader implications.
