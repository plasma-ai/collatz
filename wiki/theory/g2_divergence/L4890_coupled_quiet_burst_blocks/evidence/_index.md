---
name: theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence
title: "Accepted block and complete-history evidence"
desc: "Exact integer and rational checks with finite scopes and optimization-safe failure predicates."
tags: []
sources: []
created: 2026-10-28T10:30:16Z
updated: 2026-10-28T11:52:23Z
---

# Accepted block and complete-history evidence

[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/_index|..]]

[[theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4890_coupled_quiet_burst_blocks/evidence/main.py

Expected runtime is under a minute. The entry point uses tools.Checker;
helpers raise explicit errors that are not removed by -O.
No output files are written. Ordinary-history resource bounds fail closed.

The inputs in assets/accepted_blocks.json are the literal accepted words;
assets/ordinary_control.json gives the fixed ordinary source and complete
cut depths, and assets/return_residual.json gives the actual equal-valuation
return counterexample. The checker reconstructs all carries, tests the
892-step original floor, completes both ordinary histories to the 1,2 cycle,
checks the two known guards at clocks 0..892, and recomputes primitive
residuals, exact matrix counts and native controls. The random search
need not be replayed. Every predicate remains active under python -O.
No infinite extension or ordinary divergence is inferred.

The additional asset assets/extension_30.json retains the length-thirty
word, its exact positive half-source lift and the separate963-bit ordinary
source. The helper util/extension.py replays the word, checks every
preparation length0..37 on the two old fixed sources, reconstructs the
new959-step prefix and verifies its ordinary carries and floor. It then
follows both new complete histories and recomputes all25 infinite cut
depths from the terminal cycle. Literal values are compared only after
recomputation. This adds no guard-absence assertion for the new source.

This is author evidence and awards no independent tier.
