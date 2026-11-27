---
name: theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence
desc: "Exact evidence for L1075, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence

[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index|..]]

[[theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1075_forcing_59_short_cycle_control/evidence/main.py`
from the repository root. This is a complete finite proof over 1<=K<=6 and K<=A<6K, justified by the product bound. It also checks every cycle, the six half-word numerators, and their Hankel-fold denominator obstruction.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
