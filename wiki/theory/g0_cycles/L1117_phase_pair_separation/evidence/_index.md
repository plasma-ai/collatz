---
name: theory/g0_cycles/L1117_phase_pair_separation/evidence
desc: "Checks exact phase-pair certificates on seven full-denominator words, six literal control cycles and the retained 106 small-cell words; verifies the two pair-only exceptions and their fixed-modulus auxiliaries."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1117_phase_pair_separation/evidence

[[theory/g0_cycles/L1117_phase_pair_separation/_index|..]]

[[theory/g0_cycles/L1117_phase_pair_separation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1117_phase_pair_separation/evidence/main.py`
from the repository root. It invokes the `pairs` section of the
phase-sensitive driver. Checks exact phase-pair certificates on seven full-denominator words, six literal control cycles and the retained 106 small-cell words; verifies the two pair-only exceptions and their fixed-modulus auxiliaries.

Arithmetic is exact. Runtime is normally seconds, below 1 GiB. The full
domain is the default and `--quick` makes no reduction. The guards remain
active under Python optimization and failures exit nonzero. Universal
assertions rest on the displayed proof; these finite checks are not an
independent review. No private input or cached output is read.
