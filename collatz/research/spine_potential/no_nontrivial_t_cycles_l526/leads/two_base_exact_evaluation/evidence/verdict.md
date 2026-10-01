---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/two_base_exact_evaluation/evidence/verdict
title: Tier-0 probe verdict
desc: |
  Probe verdict: the channelized law survived; scalar and
  visible-affine died 47/100 block tests with both exact controls
  passing.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Tier-0 probe verdict

***

The crude scalar q-Lucas extrapolation is falsified.  Across 100 exact block
tests (25 per modulus), the no-3 control and the correctly channelized
deformed concatenation law had zero failures, while the scalar transport to
the true carries failed 47 times.  The first failure already occurs at
`a=1,k=2` for every modulus.  Its cause is structural: suffix cardinality
`l` forces the factor `3^l` on the prefix carry, so an order-2 block cannot be
collapsed to one scalar channel unless that dependence is somehow eliminated.

The independent exact phase-ledger proxy also found no nonidentity affine
stabilizer `t -> 2^j t+b` of any complete toy carry multiplicity vector.
The `(7,11)` twin retained exactly 11 zero-fiber words, so the test did not
manufacture a false exclusion.

This kills only the stated visible scalar law / affine-symmetry
instantiation.  The exact channelized law survives (indeed is the defining
concatenation identity), and a nonlocal or corner-specific reduction could
still exist.  Re-entry should require a proved mechanism that eliminates or
controls the `l mod ord_m(3)` channel dependence, rather than another toy
period fit.

