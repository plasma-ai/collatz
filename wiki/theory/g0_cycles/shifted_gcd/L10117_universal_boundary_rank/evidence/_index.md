---
name: theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/evidence
title: "Evidence"
desc: "Direct integer replay of increasing first returns and their bridge."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/evidence/main.py`
from the repository root. Runtime is under two seconds. Both modes replay
the three exact retained coast lengths 159,160,161, their original source
suppliers, all physical rows, affine identities, positivity, reduced
denominator five, first-H visits and rank differences. Two and three
repetitions of the expanding return are also replayed. The bridge and
return words are accepted mathematical witnesses, not cached search output.
The proof handles arbitrary coast length. Held-consumer absence is checked
against the shared L2766 base data and L10118's initial consumer list;
this extra absence check is not needed for the counterexample to the
unconditional inequality. No infinite ordinary path or closed cycle is
inferred from the finite witnesses.
