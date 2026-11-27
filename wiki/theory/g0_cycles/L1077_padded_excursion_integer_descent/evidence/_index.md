---
name: theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence
desc: "Exact evidence for L1077, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence

[[theory/g0_cycles/L1077_padded_excursion_integer_descent/_index|..]]

[[theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1077_padded_excursion_integer_descent/evidence/main.py`
from the repository root. It checks 64 height-three local identities, the actual integer paths, 64 height-one calibration identities, 45 concatenated templates, four global rational fixtures, and even and odd repeated presentations. The universal and primitive-period conclusions use the written argument.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
