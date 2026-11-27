---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence
title: "Evidence for source corrections"
desc: "Fixed exact witnesses, coherent relation counts and an enclosed useful-scale quadrature sign are recomputed without cached outputs."
tags: []
sources: []
created: 2026-10-28T02:51:41Z
updated: 2026-10-28T02:59:03Z
---

# Evidence for source corrections

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/main.py|main.py]]: ...

***

The entry point supports the finite clauses of
[[theory/g2_divergence/L4844_ternary_full_pd_completions/_index|L4844, the restricted ternary completions]],
[[theory/g2_divergence/L4845_original_joining_and_window_controls/_index|L4845, the original-source sign and window controls]],
[[theory/g2_divergence/L4846_coherent_lift_relation_counts/_index|L4846, coherent relation identities]], and
[[theory/g2_divergence/L4847_signed_coherent_lift_comparison/_index|L4847, the wrong-sign comparison]].

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/evidence/main.py
```

The default and `--quick` both run the full finite evidence. Expected
runtime is a few seconds to a minute. Dependencies are Python, NumPy and
the repository tools. An optional `--outdir` writes disposable details;
no saved success output is read. Every failed obligation exits nonzero,
including under Python optimization.

`assets/witnesses.json` retains the source integers, cuts, completion
exponents and rational thresholds chosen by the finite constructions.
`util/finite.py` recomputes actual complete orbits and all-future pd via
their proved periodic tails, exact fourth moments and full-bank bounds.
`util/joint.py` computes integer Laurent moments with both phases.
`util/coherent.py` counts ordered tuple relations with multiplicities
and checks actual lifts, quinary and signed-cycle controls, powers of two,
the completion family and forcing-failing controls.
`util/lift_sign.py` recomputes the source9 true-denominator sign with
rational root enclosures, complex-strip quadrature error and a binary64
rounding allowance. The mathematical bridge is L4847's proof. No
uncertified phase sampling is retained as sign evidence.

These are author checks of stated finite instances and arithmetic
certificates. They do not verify the infinite permanent payment, turn
moment lower bounds into a converse, or confer independent standing.
