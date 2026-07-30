---
name: g1_tower/L612_low_low_hop_census/evidence
desc: |
  Exact falsifier sweep for the low-low census: exponent-matrix rank,
  bridge and normalized identities, nondegeneracy including W=2,
  ratio recovery, ESS constants, window combinatorics, and mutation
  controls.
tags: []
sources: []
created: 2026-07-30T07:20:00Z
updated: 2026-07-30T07:30:18Z
---

# g1_tower/L612_low_low_hop_census/evidence

[[g1_tower/L612_low_low_hop_census/_index|..]]

[[g1_tower/L612_low_low_hop_census/evidence/main.py|main.py]]: ...

[[g1_tower/L612_low_low_hop_census/evidence/results.json|results.json]]: ...

***

The driver is deterministic, standard-library-only, and exact.  Full
mode computes the exponent matrix for \(W=1,\ldots,4\), harvests real
anchor chains from the stated finite seed battery, scans every proper
subsum on thousands of \(W=1,2\) chains, and exercises wrong-rank,
twin-carry, word-mutation, false-window, and late-exception controls.
`--output` changes the destination; the default is beside the driver.

The run checks the finite algebraic and combinatorial seams.  It neither
proves the imported ESS theorem nor infers anything from the finite
orbits about divergent ones.
