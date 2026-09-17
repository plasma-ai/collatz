---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/formulation
title: Formulation actually probed
desc: |
  The exact ledger formulation: G_d and H_d through D = 100000, both
  mass sums, digest reproduction, and the stated qualifiers.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Formulation actually probed

At the corner

\[
K=205632218873398596256,
\quad A=325919355854421968365,
\quad \Delta=2^A-3^K,
\]

put

\[
H_d=\gcd(2^d-1,3^d-1),\qquad
G_d=\gcd(\Delta,H_d).
\]

The committed small-order route proves the identity interpreting (G_d) as
the full-modulus stratum where the cell generator has order dividing (d).
The exact probe is:

> Compute (H_d,G_d) for every (1\le d\le D), with target
> (D=100000), and emit both ledger masses
> (M_G(D)=\sum_{d\le D}\log_2G_d) and
> (M_H(D)=\sum_{d\le D}\log_2H_d).  Compare certified bit ceilings with
> the corner budget (A-74).  The first is the measured full-modulus
> intersection (with repetitions at multiples); the second is a
> factorization-free upper ledger for the radical of the distinct
> small-order primes.  Neither quantity is a phase decider.

The script reproduces the digest of the computed `G_d` sequence for
(d\le20000), as the succinct-identity scan reports it, before accepting
the extension.  It has both a range bound and a monotonic
wall-clock bound on its command line; if time expires, the last completed
(d) is the result.  Floating logarithms are reported only as measurements.
The integer inequalities

\[
\sum(\operatorname{bitlen}(X_d)-1)
\le \sum\log_2X_d <
\sum\operatorname{bitlen}(X_d)
\]

are the certified comparison.

