---
name: theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence
desc: Positive integer weights and certified tangent bounds for the three shifts.
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence

[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/_index|..]]

[[theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L15045_fourier_decay_of_legal_logarithms/evidence/main.py`.
Both modes check the complete table in a few seconds with python-flint.

The files `assets/weights_1.txt`, `assets/weights_6.txt` and
`assets/weights_3.txt` give one positive
integer per cell, starting with cell zero. They come from iteration
of the grid upper bound on the constant vector, dividing by the
mean at each iteration, scaling by a billion and rounding. Only
the integers enter the proof. The check uses 40 decimal digits
of ball arithmetic, with the cut points and the choice of signs
determined by integers. All upper comparisons must be strict.
It checks 262144 pieces, the prefactors, the reciprocal exponents
and the length-two case. The reduction from digit words, induction
and energy identity are proved on the proof page.
