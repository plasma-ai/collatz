---
name: theory/g0_cycles/L1074_formal_affine_period_constraint/evidence
desc: "Exact evidence for L1074, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1074_formal_affine_period_constraint/evidence

[[theory/g0_cycles/L1074_formal_affine_period_constraint/_index|..]]

[[theory/g0_cycles/L1074_formal_affine_period_constraint/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1074_formal_affine_period_constraint/evidence/main.py`
from the repository root. It checks the complete nonhalf coefficient loop and literal cycle, the signed-step counterexample, and both conductor gcds.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
