---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence
desc: |
  Reconstructs thirteen fixed exponent words, primitive full-rank
  coefficients, polynomial rank loss, exact dyadic normalization and
  the common-factor repair with full norms. Signed integral and positive
  rational controls distinguish global divisibility from size.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T12:18:37Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence/main.py|main.py]]: ...

***

The author checker [main.py](main.py) reconstructs all required inputs
from thirteen literal exponent words. It uses integer and rational
arithmetic, polynomial Euclidean division, rational row reduction,
signed maximal minors and determinants of the entire multiplication
matrix. It selects no irreducible field factor.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/all_cut_cancellation/evidence/main.py
```

The deterministic full run takes a few seconds, writes no files and
requires the repository's Python environment. Every mandatory check
uses an explicit failure path that remains active under optimization.
There is no reduced quick mode.

It checks all ordered unit rows, the polynomial lift before quotient
reduction, primitive full-rank coefficients independently through
maximal minors, the exact integral common-minor factor, the universal
dyadic norm content, legal stripping of powers of 2, polynomial-gcd
rank, every degree-one zero component and the repaired complete norm.
A scaled control exercises the positive extra-scale branch.

The repeated trivial words, two negative integral cycles and positive
rational controls keep their separate domains. The twelve-letter
rank-loss witness is primitive and lies strictly in the positive
cycle corridor, but is not integral. Its repair is tested with the
whole rank-twelve norm.

The general cost and majorant results are proved on the
[mathematical page](../_index.md). The fixed checks neither establish
an unbounded size saving nor exclude any new integral cycle class.
They confer no independent verification tier.
