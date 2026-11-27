---
name: research/g0_cycles/coupled_height_excursions/unit_laboratories/evidence
desc: "Rerun the complete finite multiplier and Gaussian unit-forcing laboratories with exact arithmetic and no skipped cells."
tags: []
sources: []
created: 2026-10-26T16:18:37Z
updated: 2026-10-26T16:18:37Z
---

# research/g0_cycles/coupled_height_excursions/unit_laboratories/evidence

[[research/g0_cycles/coupled_height_excursions/unit_laboratories/_index|..]]

[[research/g0_cycles/coupled_height_excursions/unit_laboratories/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/unit_laboratories/evidence/main.py
```

The entry point uses Python integer arithmetic, the standard library, and
tools.Checker. No external data, floating-point bounds, packages beyond the
repository environment, or output files are required. The default run is
the full check and ordinarily takes less than one minute.

The multiplier domain is every odd q from 5 through 1023, even K from
2 through 300, and even A with q^K<2^A<=(q+1)^K. The program checks each
cell's exact least minimum bound B and tests all smaller positive odd starts,
with the safe pruning explained on the owning page. It checks that there
are 44831 cells, maximum B=221336, precisely thirteen encountered primitive
classes, and no primitive even-even source. There is no minimum cap or
skipped-cell path. Each reported primitive class is replayed independently.

The Gaussian domain is every positive ordered composition of even A in
K<=A<=4K for K in {2,4,6}. The program tests divisibility of the exact
fixed-point numerator by its Gaussian conductor, checks all intermediate
states and exact valuations whenever integral, and checks that no integral
word has primitive period K. The total of 77766 enumerated words is
compared with the binomial count of the full domain; none has an integral
fixed point.

Every failed check exits nonzero, including under python -O. These are
author-recorded finite computations. They do not establish either an
all-period theorem for the comparison maps or the original half-cell
selector, and they do not prove that another laboratory is unavailable.
