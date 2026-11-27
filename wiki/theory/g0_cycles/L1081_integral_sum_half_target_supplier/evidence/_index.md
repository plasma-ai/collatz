---
name: theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence
desc: "Exact evidence for L1081, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence

[[theory/g0_cycles/L1081_integral_sum_half_target_supplier/_index|..]]

[[theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1081_integral_sum_half_target_supplier/evidence/main.py`
from the repository root. It verifies every rational source rotation, primitivity, all normalized sum and difference values, the complete forcing loop, every one of the 35 possible half targets, and the forcing-499 integer control.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
