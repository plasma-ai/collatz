---
name: theory/g0_cycles/L2567_correlated_positive_window_certificates
desc: "Correlated carries give positive literal windows with E below twelve outside the excluded independent rounding box."
tags: []
sources: []
id: L2567
statement: |
  For unit source w=(1^12,2,3,7), the same-count target words v1=111111413212212 and v2=212131121211231 admit strictly positive source-window coefficients, bijective phase labels, coefficient-local literal transport and maximum crossing correction E<12. Their carry vectors are respectively (-20,42,-19,-26,-22,-38,-34,-35,-37,-30,-21,-26,-5,-10,26) and (13,22,19,56,38,23,15,14,38,53,45,22,7,14,11). These certificates lie outside the independent geometric rounding box excluded by L2560. Both targets retain conductor 2428309 and have smaller maximum than the source. The certificates do not supply ordinary-source existence.
status: proved
tier: 0
depends_on: ["L2542", "L2544", "L2560"]
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2567_correlated_positive_window_certificates

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2567_correlated_positive_window_certificates/_proof|_proof]]: Correlated carries give positive literal windows with E below twelve outside the excluded independent rounding box.

***

**Standing.** Author-recorded, tier 0. The [[theory/g0_cycles/L2567_correlated_positive_window_certificates/_proof|complete scoped argument]] and exact executable evidence support this claim; no independent review or promotion is asserted.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_completion/evidence/main.py`. The universal implications have written proofs; the finite witnesses and stated ranges are recomputed from exact inputs.

**Role and remaining gap.** The [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|source-completion sketch]] still needs a source-conditioned nontrivial ordinary target of lower original primitive rank. This claim does not supply that input.

## Roadmap

The stated correlated-carry positive window certificates are closed at author standing (tier 0; no independent review or Lean formalization). Supplying a source-conditioned nontrivial ordinary target of lower original primitive rank in [[research/g0_cycles/higher_support_literal_descent/source_completion/_index|the source-completion sketch]] remains open.
