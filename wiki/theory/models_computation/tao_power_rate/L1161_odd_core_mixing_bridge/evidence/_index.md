---
name: theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence
title: Exact evidence for the odd-core identities
desc: Finite geometric-word resets and cyclotomic checks of column, doubling, and inverse-dyadic identities.
tags: []
sources: []
created: '2026-10-24T15:44:18Z'
updated: 2026-10-24T15:50:50Z
---

# Exact evidence for the odd-core identities

[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|..]]

[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/evidence/main.py

Full and `--quick` modes have the same small domain and take under ten
seconds with below 100 MiB. The only dependencies are the Python standard
library and the repository `Checker` interface. Inputs are generated
deterministically from the ranges below; no cached output or external
artifact is read. Integer cyclotomic reduction certifies zero sums.
Failures remain active under optimized Python.

| Formula | Exact finite domain |
| --- | --- |
| Phase and size reset | All positive words of lengths one through five with total height at most ten; cores `1,5,13`; crossing heights zero through six: 13,377 cases. |
| Column rule | Heights one through eleven and cores `1,5,7,13,31,101`: 66 cases, using 2,047 compositions per core. |
| Doubling | Depths two through six, heights from the depth through nine, cores `1,5,13`: 90 cases. |
| Inverse-dyadic coefficient tail | Heights one through seven, depths up to the smaller of four and the height, inverse exponents one through three, cores `1,5,13`: 198 cases. |
| Countermodel indexing | 100 columns with rational `b_j=1/(8j^2)` and their exact geometric size envelopes. |

The column check reduces at a primitive `4*3^A` root using
`x^(4*3^(A-1))-x^(2*3^(A-1))+1`. Doubling and inverse-tail checks
use the appropriate `3^M` cyclotomic polynomial. Independent word sums
supply every coefficient. The rational model checks the indexing only;
the superpolynomial nonexponential sequence in L1163 is justified by
its written proof.

These checks support the finite identities of
[[theory/models_computation/tao_power_rate/L1161_odd_core_mixing_bridge/_index|the conditional bridge]]. The arbitrary-parameter proofs,
convergence justifications and exponent transfer are in its proof page.
No uniform odd-core estimate or independent review is supplied.
