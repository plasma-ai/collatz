---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence
desc: |
  Exact balanced digits, finite integer orbits, endpoint carries,
  contact-transfer failures and two continuation controls.
tags: []
sources: []
created: 2026-10-20T23:22:20Z
updated: 2026-10-20T23:22:20Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for
[[theory/g1_tower/L764_balanced_literal_orbit/_index|L764]]
and the supporting
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/continuation_controls|continuation
controls]]. From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/main.py
```

Default and `--quick` have the same fixed domain and should
finish within one minute on one thread. All mathematical
inputs and algorithms are in `main.py`. Its complete
runtime imports are Python standard-library modules,
`python-flint`, and `tools.Checker` and
`tools.evidence_parser` with ordinary package initialization.
Installed dependencies are specified in `uv.lock`. The
program reads and writes no files and consults no cache.

## Balanced digits and literal transitions

Five depths 6,8,10,21,46 and four common degrees 1,2,3,8
use nine signed boundary values: plus or minus D^h,
their inward neighbors, plus or minus D, plus or minus
one, and zero. Every case checks the homogeneous value,
the coefficient bound, and the constant residue modulo x.
A separate control requires the result to change if the
actual polynomial degree is wrongly used in homogenization.

Three specified finite words are 0110 at depth 6,
1001011 at depth 10 and 1011000101 at depth 21, using
common denominators 1,5,7 respectively. Modular arithmetic
constructs an integer numerator in each finite 2-adic
cylinder. These examples are not asserted to satisfy the
logarithmic moving-height hypothesis. The checker verifies
the complete finite orbits, exact depth at their first M
positions, all proper lifted degrees, evaluations and
heights, every carry and its top coefficient, and the
telescoping identity. Adding one to a dividend must break
divisibility by Dz-x.

Constant words at depth 6 use (b,h)=(0,2),(1,2),(1,4).
These cover zero, negative and positive endpoint carries.
The b=0 case also recomputes the exact polynomials
P=-63+364z and Q=65-302z-364z^2 and its constant carry
one. Its failure of formal contact is checked explicitly.

Two integer size calculations at n=1024,2048 verify
the degree bound h<M/8 using C'_nu=2^20. They also check
the positive surplus of variables in the constrained
carry system, its returned coefficient-price allowance,
its literal size margin with B<=2^20, and the independent
lower bound that forces its cheap numerator to vanish. They construct
only size parameters, not words or enormous coefficient
boxes. The universal eventual inequalities are the
arguments on the owning page, not extrapolations from
these two cases.

## Continuation controls

An order-six pair over the constant binary word has
determinant z^6(Dz-x). The checker applies the divided-series
map, recomputes its two contact identities and quotient
heights, and obtains determinant -Qz^6 with nonzero
evaluation. These are rows for the carry series. Its
finite value has reduced denominator 729^5 while the
literal denominator is 601, both checked exactly. This
is a control for the change of arithmetic interface,
not a row at the commissioned degree price.

Four small integer boxes test the exact rounding and
strict inequality in the pigeonhole bound, including no
equations and surplus one. The constant-word case M=20,
r=10 checks a cheap constrained return whose numerator
is divisible by Dz-x. The M=6 truncation instead gives
a nonzero returned literal form B N x^6, but has degree
five rather than the allowed cap three. A unit mutation
must break contact. These distinguish the proved return
identity from the refuted cheap nonzero-numerator selector.

The delayed-pulse model with p=17,r=18 is reconstructed
symbolically and dilated by T=1,2,5. The checker verifies
reducedness, exact degrees, the unchanged coefficient
height 3*2^33, every coefficient through the first bad
ratio, and that this first ratio is three at index 611T.
Replacing that ratio by two must break polynomial contact.
Exact evaluations at depths 8,10,21 respectively test the
bounded positive value used to distinguish this failure
from a literal counterexample.

The tropical control takes the first 200 valuations of
the explicitly defined sequence, with raised entries at
even indices 18,54,162. It checks binary slopes and every
minimum-twice condition in that range. Lowering the entry
at index 54 preserves the conditions; adding an adjacent
raised entry at index 20 breaks them. The exact polynomial
recurrence with coefficients 1,0,2,0,4 is required to be
nonzero. Nonperiodicity and absence of a rational generating
function are proved on the owning page; no finite check
claims to establish those infinite conclusions.

## Endpoint and gap-row selectors

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/coefficient_selection|coefficient
selection controls]] use the explicit two-run formula at
(M,d,u,v)=(64,10,11,13) and (1928,17,361,362). The
second is the actual longer window at k=2^11 and fits
its plateau. Both cases check formal contact, the exact
residual, coefficient bounds and normalized integer-row
membership after the stated dyadic scaling.

Multiplying the period row by Dz-2x makes both primitive
endpoint divisibility tests pass while its determinant
evaluation stays nonzero. Adding Dz-x times the period
row to the residual row gives a formally independent,
deliberately collapsed pair at the same affordable price.
The unmodified period/residual pair still certifies
non-collapse. These tests concern specified pairs, not
an enumeration of every short row in a height box.

A constant-word gap row with gap four, initial shift two
and retained contact thirty checks the exact relative-width
lower bound and its fixed-denominator consumer. The
general signed implication is proved on the owning page.

All checks use exact integers or rational numbers and
remain active under Python optimization. The controls
test the stated identities and failed inferences; they
do not establish uniform row selection or an independent
verification tier.
