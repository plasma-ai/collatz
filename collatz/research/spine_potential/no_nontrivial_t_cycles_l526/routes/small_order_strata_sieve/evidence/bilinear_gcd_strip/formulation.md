---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bilinear_gcd_strip/formulation
title: Formulation fixed before probing
desc: |
  Formulation fixed before probing: the bilinear plus-minus gcd
  identity with the gcd(A,K) = 1 qualifier and control protocol.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation fixed before probing

***

Survey/route formulation, verbatim:

> For exponent pairs `(c,e)`, `c,e >= 1`, at a cell `(K,A)` with
> `Delta = |2^A-3^K|` and `D=Kc-Ae != 0`, put
> `H_d=gcd(2^d-1,3^d-1)`.  Then
> `gcd(Delta,|2^c-3^e|)=gcd(Delta,H_|D|)` and
> `gcd(Delta,2^c+3^e)=gcd(Delta,H_(2|D|))/gcd(Delta,H_|D|)`.

The plan names a recorded 5,814-instance protocol but does not spell out the
box bounds.  The unique natural common-cap reconstruction giving exactly that
count is tested: at each named cell use
`1 <= c <= min(A,44)`, `1 <= e <= min(K,80)`, omitting `D=0`.
This gives per-cell counts 39, 103, 272, 1,804, 3,520, 76 in the plan's
cell order, totaling 5,814 exponent pairs; both sign identities are checked
at every pair.  This reconstruction is stated rather than silently identified
with the lost survey harness.

The same run must (i) reject the planted mutation `H_bad=Delta*H` at a
pre-registered row and (ii) read the committed `d<=20000` scan output afresh
and regenerate the common determinant strip: the minus identity uses `G_d=1`
through `d=10000`, while the plus identity uses `G_(2d)=G_d=1` through
`d=10000` (therefore consumes the scan through index 20000).

