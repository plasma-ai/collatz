---
name: theory/g0_cycles/L1078_common_one_padding_obstruction/evidence
desc: "Exact evidence for L1078, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1078_common_one_padding_obstruction/evidence

[[theory/g0_cycles/L1078_common_one_padding_obstruction/_index|..]]

[[theory/g0_cycles/L1078_common_one_padding_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1078_common_one_padding_obstruction/evidence/main.py`
from the repository root. It checks every n from 2 through 40 and H from 1 through 4 against the complete single-two word family, and checks the integer-path counterexample. The adjacent-numerator proof covers all n and H.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
