---
name: theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/evidence
title: "Evidence"
desc: "Exact word polynomials, resultants, selected roots and formal-factor controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T13:49:34Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10121_common_coast_word_resultant/evidence/main.py`
from the repository root. Both modes run all checks, in a few seconds.
The script uses exact integers, rational arithmetic and SymPy polynomials;
it writes no files. The 1501-letter norm uses the proved closed formula.

Coverage includes four independent small two-run resultants, the large
failed size bound and its successful gcd repair, the modular-root loss
at 43, the primitive zero-resultant word and its reduction, the seven-row
run-gap failure, and the positive changed-constant cycle. All exact inputs
are literal constants in the entry point. The universal algebra has the
written proof; these are finite author checks, not an independent audit.
