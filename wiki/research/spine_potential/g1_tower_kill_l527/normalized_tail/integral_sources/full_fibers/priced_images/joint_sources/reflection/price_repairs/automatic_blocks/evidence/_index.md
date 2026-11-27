---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence
desc: |
  Exact integer, polynomial and finite-field reconstructions test all retained automatic-block prices.
tags: []
sources: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:33:26Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/evidence/main.py
```

The default is the full finite check, expected to take about a minute
and less than 2 GiB. Dependencies are the repository environment,
python-flint and SymPy. No private files or cached output are read.

The driver reconstructs the literal block identities, the two-state
toll recurrence, its factor counterexamples, eight local-series
upper bounds at size eight and sixteen, five at size four, 56 offset
nondivisibilities, the four-shift rank,
the direct and affine original-bank prices, five centered grids,
and five full-source Padé forms. The checked input domains and exact
expected values are explicit in `main.py`; `util/` contains their
integer, rational and finite-field implementations. Every failed
obligation exits nonzero, including under `python -O`.

Column denominator clearing and integer determinant interpolation
reconstruct the complete polynomial before full content division.
An exact finite source numerator over a power of three supplies the
dyadic evaluation; the first omitted term certifies the tail order.
The centered construction checks an extra interpolation point and
both directions of the formal recurrence. The Padé implementation
checks every annihilated coefficient and retains the explicit
positive pair at degree 32 as a witness.

Local series use the prime 4324321, whose primality and each root's
exact order are checked. Only uncapped orders are accepted. Their
nonzero leading coefficients give UPPER bounds on true polynomial
content multiplicities; zero order is a nondivisibility certificate.
Positive modular order alone is not a divisibility proof. L3326's
infinite divisor and L3327's valuation formula require their written
arguments. No finite check proves a cofinal price or actual-H1 transfer.
