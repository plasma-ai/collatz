---
name: theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price
title: L9160 An original pays an exact ceiling for finitely many growth runs
desc: A sharp one-run height ceiling and its iterates price delayed inverse attempts; ternary bridge congruences do not bound the number of runs needed.
tags: []
sources: []
id: L9160
statement: |
  For S(z)=3z/2 on even z and S(z)=(z+1)/2 on odd z, let r>=3
  be an integer. Among all starting integers 2<=u<r, the maximum
  reachable with at most one even run, with any intervening or following
  odd steps before a second run, is H_1=3^floor(log2(r-1)).
  Set H_0=r-1 and H_(m+1)=3^floor(log2 H_m). Every value reached
  from such a u within at most m even runs is <=H_m.
  For an integer endpoint x>=2, an inverse block of ell zero steps and
  k>=1 one steps has ancestor u=2^k(2^ell(x-1)+1)/3^k, and is
  legal exactly when 3^k divides 2^ell(x-1)+1.
  If x=1 modulo 3 no such block exists. Otherwise for each k the
  least permissible ell lies in [0,2*3^(k-1)) and lifts uniquely
  among ell, ell+2*3^(k-1), ell+4*3^(k-1) at k+1.
  A smaller ancestor still requires 2<=u<r; no bound on the number
  of inverse blocks needed for a delayed merger is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9160 An original pays an exact ceiling for finitely many growth runs

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price/_proof|_proof]]: A sharp one-run height ceiling and its iterates price delayed inverse attempts; ternary bridge congruences do not bound the number of runs needed.

***

The [[theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price/_proof|proof]]
records the stated conditional scope.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. This result does not prove L528 or supply an
infinite chain of native returns.

**Research role.** The
[[research/g2_native_remainder/transported_defects/_index|transported-defect argument]]
explains how this result changes the source-payment problem and what remains
unproved.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/transported_defects/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The executable checks the stated finite witnesses and arithmetic identities.
The analytic proof, rather than a finite search, supports the infinite
conditional statements.

## Roadmap

The stated result is closed at author standing. The research argument retains
the original-dependent renewal and future-height obligations.
