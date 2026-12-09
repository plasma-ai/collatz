---
name: theory/models_computation/source_elimination/L5514_terminal_window_guards
desc: "Two exact original guards admit new terminal mergers before canonical rank payment."
tags: []
sources: []
id: L5514
statement: "Use the original N,A,n,R progression and shortcut map of L5513. On j=0 mod2^222, with d=-3,t=226, and on j=8 mod2^532, with d=-13,t=536, the native identity T^t(3^A-10)=T^t(3^(A+d)-1)=T^(t+1)(2*3^(A+d-1)-1) holds. The companion has rank2^(A+d)<R and the original clocks are N+36+t and t+1. On the respective stronger guards j=0 mod2^226 and j=8 mod2^534, the source has no canonical rank decrease through the meeting, and no strictly earlier terminal meeting with any positive smaller-rank companion whose terminal clocks sum to at most N/35. Each original keeps its atom4/R^2; the literal transport boundary is delta_n-delta_b with weighted cost below256*(N+37+2t)*4^-N. These are infinite paying subfamilies under smaller-rank induction, not global coverage."
status: proved
tier: 0
depends_on: [L5511, L5513]
created: 2026-10-28T00:05:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5514_terminal_window_guards

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5514_terminal_window_guards/_proof|_proof]]: Native word certificates, exact original guard lifts, rank normalization and signed transport.

[[theory/models_computation/source_elimination/L5514_terminal_window_guards/evidence/_index|evidence/]]: Exact native words, original modular guards, short-window constants and four complete control cycles.

***

The [proof](_proof.md) states the exact word guards, their strengthened
odd checkpoints and the original-source transport. The two full native
words for each identity are retained in [executable evidence](evidence/_index.md).
Standing is author-recorded only. The
[[research/models_computation/recursive_source_guards/_coverage_compiler|coverage sketch]]
still requires a rule for complementary guards of one fixed original.

## Roadmap

The stated terminal-window original guards and mergers are closed at author standing (tier 0; no independent review or Lean formalization). Constructing a rule covering complementary guards of one fixed original in [[research/models_computation/recursive_source_guards/_coverage_compiler|the coverage sketch]] remains open.
