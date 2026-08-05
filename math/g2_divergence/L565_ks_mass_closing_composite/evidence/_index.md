---
name: g2_divergence/L565_ks_mass_closing_composite/evidence
desc: |
  Machine evidence for L565: the composition's convergence
  arithmetic verified exactly with the financing caps as named
  hypotheses -- threshold comparison, the ST and low-chain routes'
  summability (termwise integer bounds + telescoping closed
  forms), the analytic tail's geometric domination via integer
  certificates, and the below-threshold constant. The high-chain
  weighted interface is not separately instantiated by this driver.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-08-05T02:50:54Z
---

# g2_divergence/L565_ks_mass_closing_composite/evidence

[[g2_divergence/L565_ks_mass_closing_composite/_index|..]]

[[g2_divergence/L565_ks_mass_closing_composite/evidence/main.py|main.py]]: Exact
rational verification of the composite's convergence arithmetic given the
financing caps as named hypotheses: the 0.6637j > 0.6309j + 1 threshold with
its j = 31 crossover, termwise integer bounds and telescoping closed forms
summing the primary (ST) and low-chain ST-free routes below 1/2000 and 1/100, the
down-window cube-bracket tail below 10^-9, the up-window geometric tail below
10^-800 via the integer certificate 2 * 97^21 >= 100^21, and the finite
below-threshold constant. No floats; ~0.3 s.

[[g2_divergence/L565_ks_mass_closing_composite/evidence/verify/_index|verify/]]: Independent verification lane for L565: the pooled fresh-context verification report, whose recorded verdict refutes L565 as stated, kept beside harness/ -- the rerunnable, structurally disjoint countermodel leg that reproduces the under-support finding.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check (~0.3 s). The caps themselves remain named hypotheses here. Their source rows
now stand separately as L536--L539 at tier 0, consumed only at their own
tier; nothing in this arithmetic leg re-certifies their mathematics or the
new high-chain weighted-count hypothesis.
