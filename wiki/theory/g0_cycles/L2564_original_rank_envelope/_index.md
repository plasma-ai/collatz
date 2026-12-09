---
name: theory/g0_cycles/L2564_original_rank_envelope
desc: "An exact finite bound contains every target of lower original primitive rank without assuming a bound on transients."
tags: []
sources: []
id: L2564
statement: |
  Let a positive odd-rational source for odd m>=3 and nonzero odd forcing b have original primitive rank (K,M), with K>=2. Let H_r be the maximum positive return root of an r-letter positive exponent word. Every positive literal cycle of lower lexicographic rank has all phases at most B=max(M,max_(1<=r<K) H_r). Following actual edges from finitely many positive seeds of denominator dividing a fixed odd q inside 0<x<=B gives a finite test with exact primitive-period and original-rank acceptance. This covers every lower-rank cycle as a set of phases, but does not cover all possible transients from the selected seeds or imply that an accepted cycle is reachable.
status: proved
tier: 0
depends_on: ["L2558"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2564_original_rank_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2564_original_rank_envelope/_proof|_proof]]: An exact finite bound contains every target of lower original primitive rank without assuming a bound on transients.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2564_original_rank_envelope/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated original-rank envelope is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
