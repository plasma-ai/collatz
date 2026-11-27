---
name: theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/evidence
desc: "Exact polynomial, norm, real-interval and inverse-lift checks for the ordered field countermodel."
tags: []
sources: []
created: 2026-10-26T20:10:38Z
updated: 2026-10-26T20:22:06Z
---

# theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/evidence

[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/_index|..]]

[[theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2120_ordered_prime_half_cell_countermodel/evidence/main.py
```

The default run is full, with no reduced mode. [main.py](main.py) uses
Python integers, Fractions, polynomial division modulo 83 and
fraction-free determinants. It computes the irreducibility certificate,
prime and conductor norms, the exact six-cycle, each prescribed
valuation, rational positive enclosures and subunit nonzero differences.
It also computes all six nonintegral target norms, and the unique
3-adic lifts with the stated inverse orders through level nine.

All inputs are embedded in the script and [proof](../_proof.md).
The check takes less than a second on a typical machine, writes nothing
and remains active under optimized Python. It does not compute an
integral basis: noninteger field norms exclude targets from the full
ring of integers directly. The universal inverse-order statement and
the interpretation of the algebraic model are proved in the text.
This is author evidence only.
