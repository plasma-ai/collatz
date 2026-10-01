---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/bcz_gcd_mass_ledger/deepening
title: 'Deepening: aggregate coprimality audit'
desc: |
  The independent aggregate audit: one gcd against the exact
  2,084,082-bit product of all H_d, with a planted-conductor control.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Deepening: aggregate coprimality audit

***

The primary ledger computes each (G_d=\gcd(\Delta,H_d)) separately.  The
independent audit instead forms the exact balanced product
(P_D=\prod_{d\le D,\,H_d>1}H_d) and performs one aggregate calculation

\[
\gcd(P_D,,2^A-3^K)=
\gcd(P_D,,(2^A-3^K)\bmod P_D).
\]

It follows that this gcd is one iff every individual (G_d) is one.  The
product bit length also gives a one-bit-wide certified enclosure for
(\sum\log_2H_d), improving the primary loose sum-of-bitlength enclosure.
The script includes a planted-conductor control whose gcd is the whole
product.

