---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence
desc: "Exact finite evidence and analytic-bridge inputs for the source-price and bounded-scale theorems."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/_index|..]]

[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/main.py|main.py]]: ...

***

Run from the repository root:


```sh
uv run --no-sync python -O wiki/research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/main.py
```

Default and `--quick` have the same full declared coverage.
All certificate comparisons use integers or Fractions. The required
parameters are explicit in the retained code; no cached output, optimizer,
private file or network source is read. The dependencies are the standard
library, the repository evidence harness, and NumPy imported by the
existing original-source window evaluator. Expected runtime is under two
minutes on a contemporary workstation; the entry point reports its
measured runtime.

The source-sector check reconstructs precisely the ordinary sources
$1,\ldots,32768$, their first cycle entrances, odd counts and coefficient
maxima. It checks 3539 price windows at child horizons $11,\ldots,202$
with $j\le32$, complete positive-source windows through horizon 10,
eight contraction bases, and the analytic band extension to $j=64$.
The generator is bounded to the declared finite horizon and fails if
the asserted cycle-entry certificate is not reproduced.

The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_proof|analytic reduction]]
uses these finite obligations to cover every horizon. This bridge is
author-recorded, not independently reviewed. The computation alone is
not an all-horizon proof.

Other legs check the integer rate-window construction, the exact
three-hinge identity, source-price domination at horizons
$11,13,22,55,120,240,400$ with $j\le20$, all-odd original sources, the
$3x-1$ cycle and finite five-map controls. The original windows
$I_{16}=(16,32]$ at horizons 22 and 55 are replayed through the retained
source-discrepancy evaluator, preserving every selected cut and terminal
conductor. No unrelated complete word census is run.

The formal coprime atom and frozen-head family are generated from their
short exact parameters. They are explicitly not asserted to possess a
realizable original-source parity history. They refute only the
relaxations stated in the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures|failure analysis]].

All failure guards remain active under `python -O`.
Disposable detailed results go only to ignored `output/`.
Passing checks confer no independent tier and do not prove S6 beyond
the claimed sector or settle L529.

`util/README.md` describes the files in `util/`.
