---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence
desc: "Exact complete-word witnesses, finite exhaustive refutation, uniform-algebra checks and bounded-defect validation."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
The optional `--scratch` chooses a directory for temporary compilation;
the default is this evidence directory's ignored output folder. A C compiler
with __int128 support is required for the finite cylinder cross-check.

The default invocation reconstructs, with exact integers and fractions:

- Both uniform families: all H=3..1024 for the three-letter family;
  H=3..200 and H=201,257,509,1024 for the four-letter family. The written
  resultants and modular exclusions, not these samples, prove uniformity.
- Twenty natural multiplier-three/five identities, 4002 fixed-clock
  unsigned words and 2001 full-context identities.
- Three complete mixed-context repairs from the exact input words and
  flags in `assets/complete_sources.json`. The principal example is checked
  by both the integer reconstruction and the retained rational paired
  builder, with all inverse phases and original ranks compared.
- All 4936 admissible same-height, same-total word/flag candidates in the
  finite L2369 refutation, including all eight ordinary candidates at the
  specified forcing and the separate ordinary sum fold.
- The full primitive rational harmonic countercontrol, twenty complete
  small cylinder/brute-force agreements, 2829 integer relaxed-bound events,
  the exact growth counterexample, the complete held one-exceptional H49
  certificate, and all six actual-height resets.
- Seven native positive, negative and multiplier-five cycle controls, the
  local transition, and 192 changed-multiplier reference identities, by the
  retained exchange-family helper.

Required helpers are resolved from this directory and its retained parent
evidence, never from a working directory or private file. Failed checks raise
even under `python -O`, subprocess failures are checked, and an unsuccessful
computation cannot return a passing summary. No success cache is read.

The large bounded-defect H49/H37/H31 observations have explicit inputs and
their complete algorithm retained in [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/valuation_limits|the finite-decision analysis]], but are not rerun by this entry point. The ordinary source reconstruction
uses the original complete word; an actual-height property is checked, never
inferred from rational positivity or a coarse gcd. No forcing-one countercycle,
independent review, complete denominator census or Lean verification is claimed.

`assets/README.md` and `util/README.md` describe the files in those
folders.
