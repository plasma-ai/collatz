---
name: theory/g2_divergence/L4680_original_center_transport/evidence
title: Original-center transport evidence
desc: Re-runnable exact checks for primitive center transport, whole-word signs, finite banks and predecessor floors.
tags: []
sources: []
created: 2026-10-27T23:40:00Z
updated: 2026-12-04T04:00:12Z
---

# Original-center transport evidence

[[theory/g2_divergence/L4680_original_center_transport/_index|..]]

[[theory/g2_divergence/L4680_original_center_transport/evidence/main.py|main.py]]: ...

***

This evidence supports L4680--L4685 and the finite tests in
[[research/g2_original_source_carry/original_centers|the original-center account]],
[[research/g2_original_source_carry/ancestor_floor|the ancestor-floor account]],
and [[research/g2_original_source_carry/bank_averaging|the finite-bank account]].
It is author-recorded evidence, not an independent examination.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4680_original_center_transport/evidence/main.py
```

The full default command uses integer and rational obligations that remain
active under optimization. It writes logs and regenerated JSON only under
the ignored `output/` directory. It needs no network or private input and
normally takes under five minutes. No quick mode is offered.

## Inputs and checked domains

The retained L4678 `assets/circuits.json` and `assets/margins.json`
hold the literal original pairs. The L4678 `util/preload.py` constructor
rebuilds the six parameter rows and the two 12806-bit originals into
this owner's output before any dependent check runs. The actual core
recurrence and completion helpers are the retained L4673/L4678 evidence
helpers; no cached success output is an input.

- `transport.py` replays primitive pullbacks, real signs, both affine
  coordinates, adjacent-center residuals and native signed/quinary controls.
- `repairs.py` checks conductor-aware reconstruction, the local-height
  counterexample, all parity-word moments through length ten, finite
  progression bounds, the five complete small banks, and preload excess.
- `one_block.py` compares the lifted decision rule with literal enumeration
  for every $3\le n\le149$, $1\le x\le99$, then checks all even exponents
  at every retained clock of five fixtures.
- `precision.py` checks the fixed-original precision scale, late actual
  input words, and the bounded-odd-run height estimate.
- `original_height.py` performs 4086 bounded-denominator comparisons at
  their specified sign cuts and contact precisions, including 937 in the
  global-optimum regime and 2871 monotone-main-term checks, and separately
  replays three long whole-word negative centers.
- `joint_height.py` compares the joint minimization with 252 independent
  primitive-center enumerations and tests three late words of the same
  original with full binary and real sign guards.
- `ancestor_paths.py` checks a deterministic beam search at four clocks,
  with twelve odd blocks, even exponents at most 24 and width 500.
  Its no-witness result is only for this pruned finite search.

Finite exits and finite forward floors do not certify a divergent H2
minimum. Late input-word probes are not assertions of output bursts.
All-round implications are proved on the claim pages, with their exact
remaining scope stated there.

`util/README.md` describes the files in `util/`.
