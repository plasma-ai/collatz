---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/evidence
title: Selective relation and arithmetic-control evidence
desc: |
  Exact several-row divisions, shared binary overlap identities,
  the whole descent price, large-literal full-module controls,
  and the failed triangular binary repair. No uniform supplier.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T15:54:05Z
---

# Selective relation and arithmetic-control evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/evidence/main.py
```

The default and `--quick` use the same fixed inputs and finish in a
few seconds. Arithmetic uses integers, rational numbers and one
python-flint thread. The local runtime dependency is the shared
`tools.Checker` and `tools.evidence_parser` harness. No other evidence,
private file, saved output or external source is imported. All guards
remain active under `python -O`.

The checks cover:

- The three-row binary controls with p in {5,7,9}, d in {6,8,12}
  and root multiplicity in {1,2,3}. The script reconstructs the
  rows, true integer weights, contact, degree, relation, leading
  minor, each exact division and its weight price, and terminal
  evaluated independence. These are supplied lists with an already
  available bounded model, not full-span counterexamples.
- The common contact/evaluation overlap identities on all 256
  eight-bit words, at contact nine and cap five. The shared bit
  is tested in all three arrays.
- An exact rational upper bound for the entire repeated price at
  n=9,...,80. Integer ceilings replace logarithms in the check;
  the asymptotic conclusion needs the displayed proof.
- Both full-module conductor choices p=r+5 and p=M/2 for
  M in {512,1024,2048,4096}. The actual CRT chooses the comparison
  in [2^(2M),2^(2M+1)); every preceding state and shortcut block
  is reconstructed. The script checks the contact determinant,
  properness, cap, coefficient height, comparison, conductor
  coprimality, all-row price inequality and shift-dimension inputs.
  It checks the negative first coefficient rather than describing
  these models as binary. The balanced bases' independent leading
  vectors and the low-degree prefix identity are also checked.
- The fixed-lower-shear repair on all 256 eight-bit prefixes and
  the constant-zero, constant-one and alternating 256-bit prefixes,
  at x=128, D=729. Exact formal inversion checks all the forced
  upper coefficients and their lower bounds.

The full-module conclusion follows from the universal divisibility
and Cramer argument in [the control](../arithmetic_control.md), not
from enumerating a cube. The general quadratic degree bound and the
triangular repair's universal lower bound are proved in
[the lift test](../binary_matrix_lift.md); finite samples do not
replace those arguments. No binary matrix satisfying the proposed
full construction is exhibited. No uniform relation supplier, new
literal exclusion, or independent verification tier is claimed.
