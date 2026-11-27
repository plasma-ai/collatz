---
name: theory/g0_cycles/L2549_balanced_word_minimax
desc: "Upper mechanical exponent words minimize the maximum positive rational phase at fixed counts."
tags: []
sources: []
id: L2549
statement: |
  Let m>=3 be odd, K>=1 and A>=K be integers, with D=2^A-m^K>0.
  Among positive-integer exponent words of length K and sum A for
  x -> (m*x+1)/2^a, the maximum phase of the positive rational cycle
  is minimized exactly by rotations of b_j=ceil((j+1)A/K)-ceil(j*A/K).
  This concerns displayed counts; the minimizing word may be a repetition.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:30:30Z
---

# theory/g0_cycles/L2549_balanced_word_minimax

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2549_balanced_word_minimax/_proof|_proof]]: A minimum cyclic discrepancy cut compares every numerator term to the upper mechanical word.

***

For positive unit forcing, cyclic prefix discrepancy gives an exact minimizer
without enumerating the word cell. This does not preserve ordinary integrality:
the 5x+1 cycle through 17 has maximum 43, while its balanced minimizer has
maximum 97/3 and conductor 3.

**Standing.** Author-recorded proof, tier 0; no independent review is claimed.
Read [_proof.md](_proof.md). From the repository root run `uv run --no-sync python -O wiki/theory/g0_cycles/L2550_spaced_conductor_terminal/evidence/main.py`.
The finite checks test the general proof on 11,846 compositions; they do not
replace its universal argument.

The result supplies the same-counts exclusion in
[[theory/g0_cycles/L2550_spaced_conductor_terminal/_index|the spaced conductor terminal]].

## Roadmap

The minimax statement is complete at author standing. Ordinary-source
selection still requires a target with the full integrality condition.
