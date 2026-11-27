---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence
title: "Exact signed-tail and phase-product evidence"
desc: "Replayable integer and rational witnesses for logarithmic collision prices, signed tail bounds, completed-source controls and joint product ceilings."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:16:50Z
---

# Exact signed-tail and phase-product evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/main.py|main.py]]: ...

***

This entry point supports L4823-L4827 and the first tests surrounding the open L4828. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/evidence/main.py
```

The default and `--quick` modes both run the full check. Optional `--outdir PATH` writes disposable detailed records; no saved success is consumed. Runtime is a few minutes in the prepared repository environment. The dependencies are python-flint, numpy, the repository Checker and the adjacent retained-bank helpers. The checks are single-threaded and remain active under optimized Python.

The input `assets/lifts.json` contains eight exact ordinary integer seeds and their prescribed word and prefix lengths. Each is a positive lift of a finite parity cylinder. The entry point independently recomputes its original orbit through an actually detected cycle, every forcing equation, its full-pd labels and its collision-free prefix. No appended hypothetical cycle or runtime-state seed is used.

The other inputs are finite formulas or explicit integers in the helpers: all length-nine parity words for three maps; the twelve completed source seeds; the two completion families; positive signed and quinary cycles; the source-27 full successor and its original eligible phase; the fixed 19-state prefix followed by its quadratic tail; and the finite quinary-7 history. The uniform Neumann remainder is rational and bounds the all-degree integral, so numerical quadrature is unnecessary.

Coverage includes the fourth moment by an independent pair-sum count, the Cauchy resolvent bound, sharp monotone envelopes, all-cut periodic certificates, finite spatial-isolation checks, exact nonzero-ray convolution, centered product Gram extensions and their joint Schur gains, the source-27 all-degree interval, and the fixed full-lattice control. Required failures propagate to a nonzero exit.

These checks supplement the written author arguments. They do not prove an infinite statement from a finite sample, certify L4828, or change the standing of L4404-L4405. The quinary-7 history is a finite control without a whole-future H2 or divergence claim.
