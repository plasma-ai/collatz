---
name: theory/g0_cycles/L2928_least_excess_paired_admission/evidence
desc: "Exact prime orders, the coprime nineteen-normalizer guard, and the native rank control."
tags: []
sources: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2928_least_excess_paired_admission/evidence

[[theory/g0_cycles/L2928_least_excess_paired_admission/_index|..]]

[[theory/g0_cycles/L2928_least_excess_paired_admission/evidence/main.py|main.py]]: ...

***

`main.py` checks every row of the seven-parameter factor/order table,
reconstructs the k=4 guard through every phase, and checks the native
multiplier-five rank control. It uses exact integers and fractions and
normally takes seconds. The universal rank and half-height arguments
are the proof's algebra; no source enumeration or half-cell existence
is certified by this replay.

Run from the repository root:
`uv run --no-sync python -O wiki/theory/g0_cycles/L2928_least_excess_paired_admission/evidence/main.py`.
