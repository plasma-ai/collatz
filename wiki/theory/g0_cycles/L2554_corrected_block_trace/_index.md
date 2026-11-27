---
name: theory/g0_cycles/L2554_corrected_block_trace
desc: "Decoded corrected traces give smaller-period literal returns with an exact multiplicity-dependent conductor bound."
tags: []
sources: []
id: L2554
statement: |
  Let m>=3 be odd and b a nonzero odd integer. Let a primitive positive
  rational literal mx+b odd cycle have word w consisting of d>=2
  consecutive blocks of common counts (k,a), common reduced denominator
  q, block boundary values X_s and block numerators C_s. Set P=m^k,
  R=2^a, and choose a proper positive divisor r of d, with n=d/r.
  For 0<=i<r define Y_i=(1/n)sum_(t=0)^(n-1) X_(i+tr) and
  B_i=(1/n)sum_(t=0)^(n-1) C_(i+tr). For arbitrary integers e_i,
  indexed cyclically modulo r, put Z_i=Y_i+b*e_i and
  C'_i=B_i+R*e_(i+1)-P*e_i. If each C'_i is the numerator of a
  positive exponent word v_i of counts (k,a), the concatenation v
  has a positive native literal cycle with block boundaries Z_i,
  every fine edge and the seam, and reduced denominator q_t dividing
  gcd(n*q,abs(R^r-P^r)). If gcd(n,R^r-P^r)=1, then q_t divides q.
  In particular an ordinary source under that coprimality condition
  yields an ordinary target of primitive odd period at most rk<dk.
  For m=3,b=1 and a/k<2 this target is nontrivial. No existence of
  the integers e_i or decoded words is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:13:25Z
updated: 2026-10-28T01:13:25Z
---

# theory/g0_cycles/L2554_corrected_block_trace

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2554_corrected_block_trace/_proof|_proof]]: Averaging exact block rows and adding correlated integer corrections preserves the closed affine system.

***

**Standing.** Author-recorded conditional proof, tier 0, in
[_proof.md](_proof.md). Decodability is a hypothesis, not a consequence
of the trace equations. The multiplicity condition cannot be omitted.

**Verification.** From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_traces/evidence/main.py`.
It replays raw, scalar and correlated corrections, fractional and nonunit
multiplicity failures, full literal targets and primitive-rank guards.
These finite checks do not prove universal decoding.

## Roadmap

The conditional theorem is complete at author standing. The
[[research/g0_cycles/higher_support_literal_descent/source_traces/_index|source-trace construction]]
supplies explicit rational repairs and states the open ordinary decoding
input. A gcd of the total counts alone does not supply balanced blocks.
