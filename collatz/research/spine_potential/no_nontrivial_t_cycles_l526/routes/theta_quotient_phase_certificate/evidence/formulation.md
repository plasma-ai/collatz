---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/formulation
title: Formulation fixed before probing
desc: |
  The theta-quotient formulation at the literal phase, fixed before
  probing.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation fixed before probing

***

Original survey formulation:

> For the cyclic kernel lattice `Lambda=ker(phi)` at the wall's toy
> moduli, evaluate the literal-coset theta quotient
> `F_s(r)=rho_s(Lambda+r)/rho_s(Lambda)` at known hit and avoiding
> phases for `s in [1/2,2]`.  Flatness would kill the analytic
> phase-certificate genre at toy scale; separation would isolate the carry
> recursion as the remaining evaluation problem.

Tested sharpening (the finite component that is fully specified by the wall
models): for the exact partitions at `N=101,431,1967`, let
`Lambda={v in Z^n:a.v=0 mod N}` and

`F_s(r) = sum_{a.v=r mod N} exp(-pi||v||^2/s^2) /
          sum_{a.v=0 mod N} exp(-pi||v||^2/s^2)`.

For a phase `t`, compute the certificate aggregate
`Q_s(t)=sum_{p in P,c in C_m} F_s(phi(p)-c-t)` at
`s in {1/2,1,2}`.  A hit phase must have `Q_s(t)>=1`; an upper interval
`Q_s(t)<1` at an avoiding phase is a sound finite theta certificate.
The same battery includes the inhabited `c=-1` twin cell `(K,A)=(7,11)`,
split as `(5,3)+(6,4)`: its actual phase `t=0` must return the hit verdict.
Gaussian sums are truncated to `||v||_infinity<=12`; the log records a
conservative analytic upper bound for the omitted tail.  This does not
estimate the 46-dimensional exemplar or the corner smoothing parameter, so
survival is only toy-scale and does not establish scalable evaluation.
