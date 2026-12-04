---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence
desc: "Portable exact reconstruction of sparse failures, folded images, paid minima, source transport and controls."
tags: []
sources: []
created: 2026-10-27T23:20:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/main.py
```

The full run uses exact integers and rational arithmetic, one FLINT
thread, and takes approximately six minutes. It reconstructs all
contact systems before reading the results they just produced.
`--quick` checks only the source decomposition, guarded rational-zero
counterexample, three small scalar images and the smallest paid P2
system; it explicitly omits the larger conclusions.

The default domain contains 2,565 sparse Cramer columns, 1,190
two-point type-II forms, 168 mixed type-I forms, five one-dimensional
automatic systems, 30 single-orbit calibration forms, ten complete
two-direction systems, 48 scalar image identities, 36 scalar paid
minima and ten whole-norm dilation comparisons. It also checks exact
phase descent on both coordinate vectors, a common-cutoff descended
optimum, all roots, nine signed-cycle block controls and the
seed-seven zero. The mathematical statements and their limitations
are in [the sketch](../_index.md) and [failed families](../failed_families.md).

`assets/` retains all 56 selected primitive pairs with their full
rational coefficient lifts, least clearings, exact costs, valuations
and local/original roots. Each compressed JSON form is an input
witness, not a success log. `main.py` reconstructs it from the source
formulas and checks every retained field. Large diagnostic tables are
regenerated under ignored `output/`; no cached PASS is consumed.
The negative families' complete parameter sets are literal inputs
in `util/repairs.py`, `mixed_pade.py` and `automatic_pade.py`.

For the finite norm minimum, clear the rational metric rows and
Gauss-reduce the embedded integer lattice with exact Gram updates.
If the current candidate has norm $R$, an improving vector's second
coordinate $j$ satisfies
$j^2\det(\mathrm{Gram})\le R^2\|v_1\|_2^2$.
Enumerate this finite range. For fixed $j$, the first-coordinate
objective is a convex sum of absolute affine functions. Its real
minimum is a weighted-median interval. Allowed residues repeat
modulo six, so checking each endpoint and its neighboring residues
finds a line minimum. The implementation checks seven neighbors
on each side and records its second-coordinate bound.

Whole-norm comparisons reconstruct the exact rational lift metrics,
choose the documented source bases, and evaluate the ratio on every
input kernel ray, as justified by L3229. The displayed binary bounds
use integer comparisons; rounded logarithms are diagnostic only.
Every failure check survives Python's `-O` flag.

These are author checks of finite instances and exact witnesses.
They confer no independent tier and do not prove cofinal contraction
or an arbitrary-H1 coefficient estimate.

`assets/README.md` describes the files in `assets/`.
