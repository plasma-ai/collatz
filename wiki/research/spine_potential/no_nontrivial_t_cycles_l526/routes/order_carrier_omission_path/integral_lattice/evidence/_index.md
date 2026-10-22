---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/evidence
title: "Exact controls for the integral lattice attempt"
desc: |
  Exact signed-relation reduction, cycle-lattice denominator and
  positivity checks, a five-row odd-subsolution witness, and a
  streaming 80971-row control retaining the original gcd.
tags: []
sources: []
created: 2026-10-20T20:00:00Z
updated: 2026-10-20T20:07:32Z
---

# Exact controls for the integral lattice attempt

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/evidence/main.py
```

The deterministic full check uses standard-library integers and fractions
and the shared `tools.Checker` harness. It takes a few seconds; there is
no reduced mode. Every failure exits nonzero under optimized Python.

The signed-relation box covers \(1\le K\le12\), \(K<A\le2K\),
positive conductor, \(-A\le u\le A\), \(-K\le v\le K\), both
signs, and \(0<|Av+Ku|\le AK\). It checks the original modulus,
nonvanishing, the unchanged determinant and both strict size bounds
using integer powers. The threshold induction is checked at its exact
integer base. These checks do not extract a relation or verify the
external source premises of the conditional cycle conclusion.

Small word checks cover every positive composition with
\(2\le K\le6\), \(K<A\le2K\) and \(\Delta>0\): 1145 words,
without identifying rotations. They reconstruct the cyclic matrix, its
determinant, positive inverse columns, original rational rows, denominator
and binary firing criterion. Every binary support is tested. The retained
five-row control tests the strict energy decrease with a nonzero residual
and rejects its interpretation as an exact unit-carry cycle.

The larger input in [assets/controls.json](assets/controls.json) consists
of construction parameters, not cached output. The checker regenerates
the entire word and all its rounded states, verifies the positive cell,
exact opening, odd prime-to-three rows, all residual inequalities,
strict closing residual, circuit counts and original gcd. Two running
maxima certify that each new state lies in an interval disjoint from
all earlier states. The full large state list is unnecessary.

The unbounded cutoff assertion rests on the proof in
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/odd_subsolutions|the
construction page]], not on this one large control. No cycle census,
universal nonintegrality theorem for that family, or independent
verification tier is claimed.
