---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/certificate_formulation
title: Exemplar certificate push
desc: |
  The rational Q < 1 certificate formulation at the exact 46-dim (7,5)
  exemplar with directed-rounding error control.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Exemplar certificate push

***

For the exact `(7,5)` source residue set `S` and target window
`C=[1,203490]`, evaluate the aggregate theta certificate at `s=1/2`
without enumerating every lattice vector:

`Q = sum_{x in S,c in C} rho_s(Lambda+t_(x-c))/rho_s(Lambda)`.

Swap sums.  Each integer vector `v` contributes its Gaussian weight times
`N(phi(v))`, where `N(r)=#{(x,c):x-c=r}`.  Enumerate every vector of squared
norm 1, 2, or 3 exactly; bound `N(r)<=31939` on the remaining Gaussian tail;
and use `rho_s(Lambda)>=1`.  An upper interval below 1 is a rigorous finite
avoidance certificate modulo the stated decimal pi enclosure.  It remains a
toy/exemplar certificate because obtaining `S` used the existing exhaustive
32,444-configuration census.

