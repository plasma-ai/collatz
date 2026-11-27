---
name: theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/evidence
desc: "Exact evidence for L1080, with its declared finite domain and limits."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/evidence

[[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|..]]

[[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/evidence/main.py`
from the repository root. It checks Bezout and positive dyadic constructions for all reduced source numerators 1<=n<=q+1 with q<=80 prime to 6, all target denominators dividing q and three indicated target numerators; it checks the pure-power criterion on every residue of every modulus D<40 prime to 6.

The entry point uses the retained shared implementation at
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/util/checks.py`.
It needs no scratch files, cached output, or network inputs. Arithmetic is
integer or rational; exact polynomial resultants use SymPy. Obligations use
`tools.Checker` and remain active under optimized Python. The universal
statements are justified by the written proof, not by a finite sample.
Runtime is under a minute on an ordinary workstation.
