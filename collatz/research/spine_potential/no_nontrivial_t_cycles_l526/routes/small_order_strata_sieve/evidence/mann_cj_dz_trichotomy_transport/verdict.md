---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/evidence/mann_cj_dz_trichotomy_transport/verdict
title: Tier-0 probe verdict
desc: |
  Probe verdict: zero exceptions across 106,854 supports; every
  relation space equals its polygon span; rank certified over Q.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Tier-0 probe verdict

***

The classifier-layer sharpening survived.  Exhaustive translation-reduced
enumeration covered 106,854 support sets of sizes 5 and 6 at the route's
recorded inhabited orders `d=6,18,28`.  For every support, the exact rational
kernel of evaluation at a primitive `d`-th root equaled the span of the signed
prime-polygon relations contained in that support.  There were no exceptions.

Ranks were computed modulo 1,000,003 but are certified equal to rational
ranks: all relevant minors have order at most 6 and entries of absolute value
at most 1, so Hadamard bounds every nonzero minor by 216, strictly below the
prime.  Negative coefficients were correctly absorbed by the half-turn
`-zeta^i=zeta^(i+d/2)` before polygon classification; omitting this produces
spurious apparent exceptions.

This does not execute the survey's original word-level probe: its harness is
absent.  In particular, it does not show that a modular third-branch witness
lifts to characteristic zero, does not enumerate support-5/6 route witnesses,
and does not establish that prime-polygon components hand off to the claimed
cycle strata.  It only corroborates the proposed finite pattern classifier at
the exact orders on record.

