---
name: g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence
desc: |
  Machine evidence for L573: primality and primitivity certificates
  at p = 17218217, all 337650 exception-class certificates with
  substitution checks, the 25 base floors from a directed-series
  400-bit sandwich for T, the r >= 145 tail guard at its exact
  threshold, the exact family counts, the saturation control at
  (K,A) = (5,8), the twin-cell controls, and the docket coverage
  arithmetic reconciled against L370's corner count.
  The predecessor witness (h,t,r)=(2,2,16) is checked as
  nonexceptional, is shown by exact arithmetic to escape the
  exceptional-only interval enclosure, and remains nonintegral
  because its carry residue is nonzero modulo the conductor prime.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-07-29T13:37:02Z
---

# g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|..]]

[[g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/main.py|main.py]]:
entry point; exit 0 = green. Runtime ~30 s; writes its recorded
tables (classes.tsv, base_floors.tsv, probe.txt) to output/. The
32MB classes.tsv is regenerate-on-demand and not committed:
output/classes.tsv.summary freezes its sha256, row count, and
header in its place.

***

Run `python3 main.py` (optionally `--out-dir <dir>` to write the
tables elsewhere); exit 0 = green. Committed outputs carry zero
evidentiary weight — the run is the evidence.
