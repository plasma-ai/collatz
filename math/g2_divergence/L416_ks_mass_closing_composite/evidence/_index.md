---
name: g2_divergence/L416_ks_mass_closing_composite/evidence
desc: |
  Machine evidence for L416: the composition's convergence
  arithmetic verified exactly with the financing caps as named
  hypotheses -- threshold comparison, both charge routes'
  summability (termwise integer bounds + telescoping closed
  forms), the analytic tail's geometric domination via integer
  certificates, and the below-threshold constant. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-07-24T11:54:19Z
---

# g2_divergence/L416_ks_mass_closing_composite/evidence

[[g2_divergence/L416_ks_mass_closing_composite/_index|..]]

[[g2_divergence/L416_ks_mass_closing_composite/evidence/main.py|main.py]]: Exact
rational verification of the composite's convergence arithmetic given the
financing caps as named hypotheses: the 0.6637j > 0.6309j + 1 threshold with
its j = 31 crossover, termwise integer bounds and telescoping closed forms
summing the primary (ST) and ST-free routes below 1/2000 and 1/100, the
down-window cube-bracket tail below 10^-9, the up-window geometric tail below
10^-800 via the integer certificate 2 * 97^21 >= 100^21, and the finite
below-threshold constant. No floats; ~0.3 s.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check (~0.3 s). The caps themselves are named
hypotheses here -- their rows are not refiled in this corpus, and
nothing in this leg certifies them.
