---
name: theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence
desc: "Exact evidence for L1079, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence

[[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/_index|..]]

[[theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1079_explicit_dyadic_quotient_folds/evidence/main.py`
from the repository root. It checks all source and target rotations, actual primitive periods, every row of both carry tables, both inverse boundaries, the modulo-two and modulo-eight lift conditions, and the complete formal sum-coordinate coefficient loops.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
