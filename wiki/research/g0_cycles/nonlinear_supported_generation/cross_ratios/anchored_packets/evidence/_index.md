---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence
desc: "Exact signed quartet panels, anchored rows and returns, native controls and five half-block maximum certificates."
tags: []
sources: []
created: 2026-10-28T15:32:45Z
updated: 2026-10-28T15:32:45Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/evidence/main.py

The entry point reconstructs every input from exact starts and words
embedded in `util/quartets.py`, `util/anchors.py` and `util/tiles.py`.
It needs the repository Python environment, no private data or cached
results. It uses exact integers and rational fractions and normally
finishes within two minutes. Default and `--quick` check the same domain.
It writes only disposable JSON under ignored `output/`.

Coverage includes the four quartet census panels, fifteen shared-anchor
native cycles, two complete generations of the specified signed closure,
the ordinary anchored row 107->161 and its character dual and source
return, all named controls, changed-conductor charges, actual half-seed
return paths, the stated bounded word searches, the native minimum-rank
counterexample and five exact affine maximum certificates. Explicit
failure guards and the shared Checker remain active under `python -O`.
The finite panels have their exact domains in
[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/diagnostics|the diagnostic account]].

The general arguments in L9109 and L9110 are not inferred from finite
samples. No check establishes a cover or payment theorem for an arbitrary
ordinary positive cyclic source, an unbounded closure census, or L526.
