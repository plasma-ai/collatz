---
name: theory/g0_cycles/L2550_spaced_conductor_terminal/evidence
desc: "Exact minimax samples, conductor-host enumeration, prime-square lifts and bounded CRT controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T21:30:30Z
---

# theory/g0_cycles/L2550_spaced_conductor_terminal/evidence

[[theory/g0_cycles/L2550_spaced_conductor_terminal/_index|..]]

[[theory/g0_cycles/L2550_spaced_conductor_terminal/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L2550_spaced_conductor_terminal/evidence/main.py

The default reexecutes all checks, including 11,846 minimax compositions,
the complete conductor-divisor host census at primitive periods <=29,
ordinary starts below 387, 58 prime-square lifts, and the explicitly bounded
CRT probe with all-height ordinary controls. Arithmetic uses integers,
Fraction and SymPy. Runtime is under a minute. Inputs are the words, primes
and bounds stated in the proof and code; no saved success output is consumed
without rerunning its producer. Disposable output is written under output/.
The checks are author evidence, not independent verification. No arbitrary
polynomial degree or uniform ordinary selector is checked.
