---
name: theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence
desc: "Exact evidence for L1076, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence

[[theory/g0_cycles/L1076_odd_last_height_change_obstruction/_index|..]]

[[theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1076_odd_last_height_change_obstruction/evidence/main.py`
from the repository root. It checks heights -4 through 5, lengths 2 through 6, every e with letters 1 through 4, and f formed by transferring an odd amount in {-3,-1,1,3} between the first and last exponents while retaining positivity. The final exponent is recovered from the prescribed total in the decoder.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
