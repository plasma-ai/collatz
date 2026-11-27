---
name: research/models_computation/coupled_window_refutation/evidence
title: "Exact coupled-window evidence"
desc: "Integer refutation certificates, rational and cycle controls, residue fixtures, and complete one- and two-reset family replays."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Exact coupled-window evidence

[[research/models_computation/coupled_window_refutation/_index|..]]

[[research/models_computation/coupled_window_refutation/evidence/main.py|main.py]]: ...

***

From the repository root, run the full check:

~~~sh
uv run --no-sync python wiki/research/models_computation/coupled_window_refutation/evidence/main.py
~~~

Expected runtime is about three minutes, with memory below 2 GiB.
The --quick mode runs both complete integer refutations and every
fixed control, omitting only the inverse-family enumerations. It takes
a few seconds. All arithmetic uses Python integers or Fraction, with
the shared tools.Checker and evidence_parser as the only repository
dependencies. Inputs and helpers resolve relative to the program;
the driver writes no output files.

## Inputs and coverage

The retained assets/integer_witnesses.json contains the explicit
starts \(16408062403\) and \(10383226991\), complete valuation words
through each endpoint window's exit, and expected numerical profiles.
The candidate integers are explicit supplied inputs; the retained
words and all profiles are generated from their actual integer orbits.
No discovery-search transcript is needed. The finite refutation is
filed in
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142]].

The full-prefix replay in util/refutations.py checks each valuation by
repeated division of the actual \(3n+1\), every positive odd state, all
three horizon exits, all maxima, positive defect, core avoidance, the
failed G3 inequality, and the surviving endpoint-rank drop.
The separate local-window calculation in util/probe.py uses lowest-bit
valuations. A corrupted certificate must be rejected, including under
optimized Python. All guards remain active with the -O flag.
Neither agreement of the implementations nor their separate construction
is an independent verification tier.

The fixed controls also recompute the period-41 rational cycle, its
phase-7 rank minimum, its least integer lift and actual horizons, and
all four alternate-map cycles in the
[[research/models_computation/coupled_window_refutation/controls|control account]].
The residue fixtures test the conditions of
[[theory/models_computation/L5141_coupled_window_residue_criterion/_index|L5141]]
on a rejected rational configuration, a passing integer control, and
both realized counterexamples. The general equivalence rests on its
written proof.

The default additionally reconstructs every target in
[[research/models_computation/coupled_window_refutation/families|the fixed set \(Y\)]]
and enumerates both families using
[[theory/models_computation/L5140_finite_inverse_window_grafts/_index|L5140's finite cutoffs]].
It checks the exact coverage counts, all eligible G3 inequalities,
and the maximal gain ratio's witness. These are complete tests only
of the declared fixed-tail families. The cutoff theorem rests on its
written argument, not a finite panel.

No cached output, floating-point horizon, external theorem, or
universal orbit-termination assumption is used.
