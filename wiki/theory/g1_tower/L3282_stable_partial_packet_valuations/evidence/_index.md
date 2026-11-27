---
name: theory/g1_tower/L3282_stable_partial_packet_valuations/evidence
desc: |
  Two exact arithmetic implementations verify the finite cyclic base;
  independent determinant pencils test its Fourier-phase conventions.
tags: []
sources: []
created: 2026-10-26T12:20:00Z
updated: 2026-10-26T12:44:18Z
---

# theory/g1_tower/L3282_stable_partial_packet_valuations/evidence

[[theory/g1_tower/L3282_stable_partial_packet_valuations/_index|..]]

[[theory/g1_tower/L3282_stable_partial_packet_valuations/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3282_stable_partial_packet_valuations/evidence/main.py
```

The required finite base consists of eight cyclic products of length 16,
specified entirely by multiplier, packet phase and selected-node count.
The script computes each twice: rational polynomial arithmetic in
python-flint, and an independent three-coordinate multiplication using
Python fractions. It checks every coefficient valuation, the stated
offset table, and finite instances of the stability bound. All exact
inputs are in the script; there is no private or cached input.

Fresh rational Hankel pencils provide a separate convention test at
lengths one through three, both multipliers, both packet types and all
three shifts modulo three, whenever the calculated canonical packet lies
strictly below the proved next-subset bound. Full mode additionally tests
the exceptional multiplier-three phase at length five. The remaining
infinite conclusion uses the proved error bound and subset separation,
not these direct finite comparisons. Quick mode omits the length-two,
length-three and length-five direct comparisons but retains the entire
finite base. Runtime is normally under one minute; dependencies are the
repository environment, python-flint and the standard library.

The checks use the repository Checker and remain active under `python -O`.
They establish no primitive height bound, coefficient-lattice full-rank
theorem, or integer realizer.
