---
name: theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence
desc: "Exact evidence for L1073, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence

[[theory/g0_cycles/L1073_hankel_conductor_prime_image/_index|..]]

[[theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1073_hankel_conductor_prime_image/evidence/main.py`
from the repository root. It covers every D-integral word and every target profile in the three cells (3,5), (4,7), (5,8), with 15,206 prime/profile cases. It checks the necessary congruence and the converse only at determinant valuation one.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
