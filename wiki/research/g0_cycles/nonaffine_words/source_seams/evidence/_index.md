---
name: research/g0_cycles/nonaffine_words/source_seams/evidence
desc: "Exact input reconstruction, class ranges, prefix graphs, seam defects and native rounded-mean controls."
tags: []
sources: []
created: 2026-10-27T20:47:01Z
updated: 2026-10-27T20:47:01Z
---

# research/g0_cycles/nonaffine_words/source_seams/evidence

[[research/g0_cycles/nonaffine_words/source_seams/_index|..]]

[[research/g0_cycles/nonaffine_words/source_seams/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_seams/evidence/main.py`.
Both default and `--quick` run every check, normally under three minutes.
The arithmetic is exact integers and fractions; one decimal field is display
only. Dependencies are the standard library, repository Checker/parser, and
`quotient_images/evidence/util/context_states.py`. All failed checks propagate
nonzero with optimization. Disposable products go only to `output/`.

`assets/class_words.json` contains the two exact primitive rational words of
counts (41,65) and (306,485). Every determinant, carry, reduced denominator,
range endpoint and ordinary seed bound is recomputed; all 29099 and 20539500
other count pairs are checked. The saved words witness existence, not minimal
maximum. `assets/same_class_descent.json` is a mathematical witness from a
two-half search; its source, target, maxima and all affine states are rebuilt
and checked. Its discovery count is descriptive, not a premise.

The prefix probes reconstruct both finite graphs and all declared controls.
The seam/folding probe checks each literal native cycle and inverse, the failed
ordinary reset, the complete (3,5) carry set, carry-width extrema in the listed
finite domains, and nearest-odd seeds with a 2K edge cap. No finite graph or
native forcing example supplies a uniform ordinary target. All standing is
author-recorded; no independent or formal warrant is asserted.
