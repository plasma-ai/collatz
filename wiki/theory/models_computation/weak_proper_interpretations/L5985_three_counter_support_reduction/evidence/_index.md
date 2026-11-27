---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence
desc: "Exact finite interfaces and retained mathematical inputs; asymptotic proofs remain author-recorded."
tags: []
sources: []
created: 2026-10-27T11:55:11Z
updated: 2026-10-27T12:00:59Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/main.py|main.py]]: ...

[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/produce.py|produce.py]]: ...

***

## Reproduction and scope

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/main.py`.
The same command with `python -O` runs every obligation with optimization;
no theorem check uses a bare assert. Python and the repository's shared
Checker are required. Default execution is the full stated finite check,
run sequentially. Allow several minutes on a slow machine.

The checker enumerates all 38416 labelled supports, computes their
readout dependency closures, explores all Boolean images and reset words,
and recomputes every reduction down to the retained 385-profile list.
Two algorithms check rank-two collapse. All intermediate census data are
fresh temporary outputs; no cached census verdict is read.

Weighted interfaces use integer or Fraction arithmetic: 40 scalar clipped
walk cases through word length eight, 30 named-cycle cases through length
eight, 24 forced-block reductions with two assignments each through length
seven, and 142 final-chain support cases through length eight. These finite
checks do not certify asymptotic rates. Zero-weight geometry checks all
181 residual diamonds and retains three-level witnesses for all 204
rank-five profiles.

The five exact models in `assets/failed_models.json` have fitted comparison
counts 49, 67, 72, 77 and 82. Every model is false: all 25 retained actual
odd-edge failures and their four-row tuples are recomputed. All edges of
the three prescribed finite control segments are replayed. The first
model's three min arguments are uniquely active at 509, 3 and 7; its
symbolic power-of-two failure is replayed without printing a huge numeral.
The affine 3x-1 and 5x+1 checks are finite paths only. The two older fits
read the exact support examples retained with L5983.

`assets/necessary_formula.json` retains the exact 87 comparisons, 385
profiles, thresholds 7/12 and 4/9, and base configuration. Its optional
`produce.py` reconstructs the unbounded-real necessary problem with Z3.
A run returned UNKNOWN at a 30-second limit; there is no retained
infeasibility certificate. The deterministic checker uses no solver and
does not test or promise a particular discovery status.

The entry point creates a fresh temporary directory under ignored
`evidence/output/`, or the explicit `--outdir`, for every run. Helpers are
sequenced so a downstream check reads newly recomputed data. Every failed
obligation propagates a nonzero exit. Success does not award independent
verification or prove the infinite argument.
