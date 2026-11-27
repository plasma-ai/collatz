---
name: theory/g0_cycles/L1072_hankel_literal_half_fold/evidence
desc: "Exact evidence for L1072, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1072_hankel_literal_half_fold/evidence

[[theory/g0_cycles/L1072_hankel_literal_half_fold/_index|..]]

[[theory/g0_cycles/L1072_hankel_literal_half_fold/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1072_hankel_literal_half_fold/evidence/main.py`
from the repository root. It checks 40 deterministically selected words in each of the cells (t,a)=(3,5),(4,7),(5,8), their exact determinant resultants and up to five literal target profiles, plus the constant-magnitude calibration.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
