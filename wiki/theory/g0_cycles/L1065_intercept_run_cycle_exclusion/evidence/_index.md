---
name: theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence
desc: "Complete 4,347,724-pair finite proof remainder, literal interval reconstruction, exact tail constants, and integer controls for L1065."
tags: []
sources: []
created: 2026-10-24T20:30:00Z
updated: 2026-10-24T20:36:42Z
---

# theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence

[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/_index|..]]

[[theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1065_intercept_run_cycle_exclusion/evidence/main.py`
from the repository root. Full mode only; all inputs are generated
exactly and no data assets or optional dependencies are needed.

The entry point checks every pair $1\le p<q\le A-K$ in the 305
coprime first-positive cells $2\le K<500$, evaluating
$1-r^p+r^q$ modulo the entire conductor. All 4,347,724 values are
nonzero. The integer tail comparisons link this finite computation to
the infinite proof on the owning page. L328's qualified published
estimate itself is not reproved by this program.

It independently reconstructs all small interval words for $K<40$,
tests admissibility on both sides of $q\le A-K$, compares direct
word polynomials with their three-term form, and checks the modular
word-numerator identity in smaller cells. Sign and multiplier controls
remain integral; an exact determinant verifies that the $5x+1$ norm
is too large for exclusion. Obligations remain active under optimized
Python. These are author checks, not an independent verification tier.
