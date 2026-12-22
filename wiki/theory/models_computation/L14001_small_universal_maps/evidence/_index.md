---
name: theory/models_computation/L14001_small_universal_maps/evidence
title: Residue allocations and scalar trajectories
desc: |
  Check twelve tables, including the power entries at 10 and 12.
  Trace short paths and verify the compact program's addresses.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-17T20:40:35Z
---

# Residue allocations and scalar trajectories

[[theory/models_computation/L14001_small_universal_maps/_index|..]]

[[theory/models_computation/L14001_small_universal_maps/evidence/main.py|main.py]]: ...

***

From the repository root run the following command. Both modes do the
same work. The power-entry examples use large integers.

```sh
uv run --no-sync python wiki/theory/models_computation/L14001_small_universal_maps/evidence/main.py
```

[The checker](main.py) uses integers and rational numbers. For
[[theory/models_computation/L14001_small_universal_maps/derivation/reset10/_index|the reset at 10]], the [word and table checks](util/reset10.py)
exercise both switches and all 37,631 rotations up to the repair.
The count identities are checked on separate sample scales. The
small scalar table has strides 4 and 12 and helper shift 7. It
visits every residue and checks both helper counts, exact halt
and output valuation. The power entries use representatives
congruent to the powers at the precisions used by the proof.
The global placement of a universal program is proved in prose.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/reset12/_index|the reset at 12]], the [base-four and scalar checks](util/reset12.py)
use separate small examples. The word uses the original floor
operations. The scalar checks use strides 10 and 8 with scale 2.
They trace the two roles of the A helper, both markers, the output
valuation and the halt. Consecutive normalizations are checked by
exact division by the corresponding power of 12. The power inputs
use congruent representatives at the required precisions. Separate
runs cover the column exchange and the variant with a cycle through 1.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/reset14/_index|the reset at 14]], the [word and table checks](util/reset14.py)
use two separate models. A short binary word exercises the two
switches, the correction after a failed B and the terminal floor 89.
A second example uses strides 9 and 12. It checks the translated
affine rules and follows every raw step for two passive inputs,
both overruns and the A halt. It also checks that an extra prime
preserves the encoded valuation. The general grid placement and
the infinite simulation are proved in prose.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/reset15/_index|the reset at 15]],
[the rate and projection checks](util/reset15.py) use shortened
powers $\delta=60$, $R=\gamma^{40}b_*^{120}$. They check the
equal decrements, stride divisibilities and marker equations.
A separate local example with $\ell=1,r=3,e=7,k=4$ follows both
transfers through their common center. It tests the three possible
columns and the final translation to the reset class. Small passes
exercise the unary counter words and saved input. The full
clock, repetition argument and density result are proved in prose.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/inverse_pair|the inverse pair at 15]],
[the arithmetic check](util/fifteen.py) uses sample values
$C_*=1000$, $M=201$ and $\delta=180$. It checks the rates, the
five J remainders, the overrun identities and the marker equations.
The helper offsets use smaller depths. The stop lift uses
$k=3,5,11$ and $h_H=6$ in the powers of 5. The two inverse rows
are checked at residues 13 and 1. Existence of the full clock and
the simultaneous positivity argument are proved in the derivation.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/reach_one|the reset at 18]],
[the reset check](util/reach_one.py) evaluates the residue tests
and all 3,968 address decisions of the compact example. It runs
short lookups with a small clock and with the full clock factor.
Two prime fields test the transfer rates, both uses of row 15 and
the three returns through row 9. The general proof gives exact
identities and the first-visit argument.

For
[[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|the six-control construction]],
the [[research/models_computation/compact_guard_program|compact program]] supplies the
[hexadecimal integer](assets/program.hex) and [table](assets/six_controls.csv).
The [compiler](util/short_program.py) reconstructs the integer and checks
all 3,968 addresses. The [scalar check](util/short_scalar.py) evaluates
the concrete coefficients modulo two primes and checks the three
exceptional returns and halt cycles in a reduced integer model.
The program counts are specific to this example. The general
six-control proof uses the same row formulas with different program
parameters.

For [[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|the six-cycle construction]],
[the arithmetic check](util/eighteen.py) reconstructs
[the affine rules](assets/table18.csv), checks both interpretations
of rows 3 and 6, and follows the three returns through row 9.
It also checks the six-cycles with the actual rules. For
[[theory/models_computation/L14001_small_universal_maps/derivation/shared_row|the 22-row construction]],
[the shared row check](util/shared_row.py) reconstructs
[the table](assets/table22.csv) and checks the three exceptional
returns and the cycle through row 15. For
[[theory/models_computation/L14001_small_universal_maps/derivation/cycle|the five-cycle construction]],
[the coefficient table](assets/table28.csv) is the symbolic table
supplied with the working note. The [control check](util/cycle.py)
compares both exponents and offsets, checks the positivity bounds
and follows the five-cycle at two inputs. For
[[theory/models_computation/L14001_small_universal_maps/derivation/reset|the resets at 35 and 36]],
[the two allocations](util/rows.py) generate the coefficients
directly from the controls. They check disjoint residues, integer
coefficients in the quotient variable, positivity and the extra
failure rows at 35.

The scalar examples use small substitutes for the symbolic constants.
They visit every residue. They check the arithmetic of selected
paths without executing a universal computation. The proof of the
infinite simulation and the effective construction of program
constants are mathematical arguments in the linked pages.
