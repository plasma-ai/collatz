---
name: theory/g0_cycles/L1116_repeated_prefix_overflow/evidence
desc: "Constructs five symbolic proper-factor certificates, checks every rotation pair of the seven (46,29) words, and verifies that the overlap criterion excludes none of six literal controls."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1116_repeated_prefix_overflow/evidence

[[theory/g0_cycles/L1116_repeated_prefix_overflow/_index|..]]

[[theory/g0_cycles/L1116_repeated_prefix_overflow/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1116_repeated_prefix_overflow/evidence/main.py`
from the repository root. It invokes the `overlaps` section of the
phase-sensitive driver. Constructs five symbolic proper-factor certificates, checks every rotation pair of the seven (46,29) words, and verifies that the overlap criterion excludes none of six literal controls.

Arithmetic is exact. Runtime is normally seconds, below 1 GiB. The full
domain is the default and `--quick` makes no reduction. The guards remain
active under Python optimization and failures exit nonzero. Universal
assertions rest on the displayed proof; these finite checks are not an
independent review. No private input or cached output is read.
