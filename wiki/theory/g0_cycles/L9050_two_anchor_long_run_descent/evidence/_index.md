---
name: theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence
desc: "Replay both core coefficients, composed full divisors, repetitions, primitive ranks and native controls."
tags: []
sources: []
created: 2026-10-28T08:26:05Z
updated: 2026-10-28T08:26:05Z
---

# theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence

[[theory/g0_cycles/L9050_two_anchor_long_run_descent/_index|..]]

[[theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence/main.py|main.py]]: ...

***

`main.py` uses exact Python integers and fractions and the shared Checker.
It checks the two universal core certificates, every one- and two-block
concatenation from r,n in {14,15,20,31}, and a coprime-run witness.
Positive-conductor examples are checked through all rotations and double
and triple presentations, with original primitive ranks and the exact
gcd factor. Native signed and multiplier-five controls are reconstructed.
The symbolic composition in the proof, rather than this finite grid,
establishes the unbounded statement. The program runs in a few seconds,
including under `python -O`, and writes no files.
