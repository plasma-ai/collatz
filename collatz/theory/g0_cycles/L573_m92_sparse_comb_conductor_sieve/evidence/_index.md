---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence
desc: |
  Machine evidence for L573: primality/primitivity certificates at
  p = 17218217, all 337650 exception-class certificates, the class
  table's expected-digest exit gate, the 25 base floors from a 400-bit
  directed-series sandwich, the r >= 145 tail guard, the exact family
  counts, the saturation and twin-cell controls, the assignment coverage
  arithmetic reconciled against L370, and the predecessor witness
  (h,t,r) = (2,2,16) checked nonexceptional, non-enclosed, and
  nonintegral mod the conductor prime.
tags: []
sources: []
created: 2026-07-29T13:37:02Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/_index|..]]

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/_index|verify/]]: Independent verification instruments for L573: main.py contains the
adversarial harness, frozen-pin author rerun, and planted controls;
statement_surface_attack.py tests statement strength. report.md records
the joint four-claim assessment against its frozen revision. These
instruments assess that revision; corner_rescope/ holds the separate
independent assessment of the repaired subject.

***

Run `python3 main.py` (optionally `--out-dir <dir>` to write the
tables elsewhere); exit 0 = green. Committed outputs carry zero
evidentiary weight — the run is the evidence.

`assets/frozen_subject_2026-07-30/` retains the claim folder as it stood
on 2026-07-30, at its paths of that day under `math/` (the pages with a
`.txt` suffix, so that they are not read as live wiki pages), taken from the
history on 2026-10-03 while it held those bytes; the regenerated 33.8 MB
`evidence/output/classes.tsv` is omitted, since `verify/main.py`'s
author-rerun leg, which runs the frozen program from this copy,
regenerates and digests it.
