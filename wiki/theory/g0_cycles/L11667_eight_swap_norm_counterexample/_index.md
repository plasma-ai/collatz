---
name: theory/g0_cycles/L11667_eight_swap_norm_counterexample
desc: "An exact eight-swap defect has norm greater than both 3^K and its cycle determinant."
tags: []
sources: []
id: L11667
statement: |
  For K=101,A=161, swap 12 to 21 in the canonical lower mechanical word at zero-based positions 0,7,22,36,54,88,96,98. With tau^101=2 its defect element R has norm magnitude 2923830267616246410217096959821154119472930518145, exceeding both 3^101 and D=1376870712465771843297986276135702221205542519949. Thus a uniform bound |Norm(R)|<=c^K with c<3 for every eight-swap word at every K is false.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T17:34:28Z
---

# theory/g0_cycles/L11667_eight_swap_norm_counterexample

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11667_eight_swap_norm_counterexample/_proof|_proof]]: Exact argument and limitations of L11667.

***

**Statement.** For K=101,A=161, swap 12 to 21 in the canonical lower mechanical word at zero-based positions 0,7,22,36,54,88,96,98. With tau^101=2 its defect element R has norm magnitude 2923830267616246410217096959821154119472930518145, exceeding both 3^101 and D=1376870712465771843297986276135702221205542519949. Thus a uniform bound |Norm(R)|<=c^K with c<3 for every eight-swap word at every K is false.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is claimed.

The [[theory/g0_cycles/L11667_eight_swap_norm_counterexample/_proof|argument]] gives the exact hypotheses and scope.

**Evidence.** Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py`. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/_index|replay contract]] distinguishes finite witness checks from the written general argument.

## Roadmap

The stated result is proved at tier 0. The [[research/g0_cycles/nonaffine_words/signed_carry_transducer/_index|ordinary-source sketch]] retains its separate coverage gap.
