---
name: theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence
desc: >-
  Direct rotated-sum reconstruction, complete smooth-weight pair counts,
  exact tail constants and signed affine controls for the capacity bound.
tags: []
sources: []
created: 2026-10-24T23:04:00Z
updated: 2026-10-24T23:08:21Z
---

# theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence

[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/_index|..]]

[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence/main.py
```

The default and `--quick` run the complete declared check, normally in
less than two seconds and well below 2 GiB. The shared `Checker` makes
failed obligations fatal, including under `python -O`. No files are
written. All arithmetic is integer or exact rational.

The only data input is the canonical valuation list at
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.
It is resolved relative to the script. The five swaps, quartet witness,
cell parameters and control seeds are explicit in `main.py`; the
domain is validated before use. Every rotated numerator is recomputed
from its defining sum and checked against the literal recurrence.

The finite count covers every smooth modulus at most $2^{32}$ and
every positive smooth weight contributing below that modulus. It
retains duplicate labelled points and uses binary search to count
unordered pairs, with repetition. Exactly 288 moduli have nonempty
pair pools. The exact maximum is $2N_M/M=19541/49152$, at
$M=1179648$. The [proof](../_proof.md) supplies the reduction from
all remaining moduli to two exact tail inequalities checked here.

The entry point also checks the two cell bounds, the strict bound
$x_{\min}>2048$, a certified reciprocal enclosure, the surviving
quartet norm, and 1848 weighted quartets on eight actual integer
controls. It does not replay the imported all-weight P/U-absence
argument, prove its source logarithm estimates, or establish a
universal certificate supplier. The analytic infinite statements rely
on the written proof, not on extending a finite census by inference.
