---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/evidence
title: Finite phase and quotient auxiliary witnesses
desc: |
  Retained integer polynomials for shared phase elimination, signed
  q-Pade and full-K quadratic auxiliaries, six improved evaluation
  witnesses, and saturated lattice and descent counterexamples.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T16:27:09Z
---

# Finite phase and quotient auxiliary witnesses

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/evidence/main.py
```

The input `assets/phase_auxiliaries.json` has 22 fixtures containing
integer coefficient vectors produced by exact polynomial or integer-kernel
elimination. The checker reconstructs the defining series independently;
it does not repeat the search or trust a saved success report.

The fixture families are six nonzero shared-phase examples at
(L,M)=(40,57),(80,115),(120,173); five signed q-Pade examples at
(r,m)=(3,2),(6,4),(13,8),(15,8),(31,16); four quadratic full-K examples at
(r,m)=(2,1),(3,2),(5,3),(6,4); six evaluation-section witnesses on the strict
tape and the shallow-burst tape; and the complete four-vector kernel for the
shallow-burst example at (L,M)=(20,57).

All coefficients, window equations, rational evaluations, content, sign or
quadratic-root tests, and residual valuations are checked exactly. The residual
is evaluated modulo a power of two after a monotone tail bound; an exhausted
valuation bound fails. A coefficient mutation must fail the window equation.
For the four-vector kernel, exact matrix rank and Smith normal form certify
that it is the full saturated integer kernel. The greatest common divisor of
its two-by-two evaluation minors is 5*2^75.

The two fixtures in `assets/section_repairs.json` retain the failures of
automatic repeated descent and of a trivial even projection index. At
(L,M)=(120,349), a quadratic section vector and its truncation have simple
roots at 2/3, so division by 3q-2 loses the section condition. At
(L,M)=(200,380), the full linear kernel has rank 21 and its projection
onto coefficient positions 0 through 20 has index of 2-adic valuation 3.
The checker reconstructs every window, checks the simple roots by derivatives,
and certifies the full linear kernel by matrix rank and Smith normal form
before computing the projection determinant.

Dependencies are Python integers, the repository Checker, and python-flint
for rank, determinants and Smith normal form only. No LLL or symbolic search is run.
Runtime is several seconds, also under Python -O. These are finite checks;
they prove no asymptotic supplier, no integer realization of either tape,
and no solution of L527. The linked
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/phase_auxiliaries|mathematical account]]
states their exact implications.
