---
name: theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment
title: Pure-even terminal payment at an original half entry
desc: The original ternary valuation forces every pure-even half-companion terminal to have a smaller canonical forward price.
tags: []
sources: []
id: L10283
statement: >-
  Let T be the positive shortcut 3x+1 map, let R=2^i w with i>=2,
  w>0 and gcd(w,6)=1, and put U=3^i w. Suppose the original half
  companion endpoint z=U/3-1 equals 2^e for an integer e>=0.
  Then e is positive and odd, i=2+v3(e), and R=2^i(2^e+1)/3^(i-1).
  While z follows E^e to its first 1, the source endpoint U-1 follows
  (EO)^((e-1)/2) E to y=3^((e+1)/2)+1. With
  kappa(a)=2^v3(a)*a/3^v3(a) and rho(n)=kappa(oddpart(n)+1),
  rho(y)<R. Thus this terminal has a literal common future with a
  canonical head of rank below the unchanged original R. The assertion
  requires the original-entry equation, not merely a later affine
  relation x=3z+2.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:59:08Z
updated: 2026-10-28T04:59:08Z
---

# Pure-even terminal payment at an original half entry

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/_proof|_proof]]: Complete valuation, native terminal word and an elementary exponential comparison prove the original pure-even payment.

[[theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/evidence/_index|evidence/]]: Exact replay of original terminal branches, complete valuations, strict price thresholds and control cycles.

***

Read physical words from left to right, with E(n)=n/2 on even n and
O(n)=(3n+1)/2 on odd n. The rank R belongs to one original head R-1.
Its half companion has rank R/2 and first-even endpoint z.

The [complete proof](_proof.md) retains the full ternary valuation and
proves a strict price inequality at every possible exponent. This closes
the pure-even terminal case in the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/terminal_transport|original-companion clock construction]].
It does not close that construction's one-odd or general terminal cases.

**Standing.** Author-recorded proof, tier 0. Exact finite checks support
the exposed induction; no independent review, formalization, keystone
classification or convergence result is claimed.

## Controls and integrality

The ordinary original forces i=2+v3(e); an arbitrary affine profile
does not. For 3x-1 the positive pair (10,4) reaches (7,1) after two
steps, and 7 lies in the cycle 5,7,10. The plus valuation and endpoint
inequality therefore cannot be replaced by a map-independent deadline
argument. The 5x+1 cycles also remain outside the assertion.

## Evidence

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/source_elimination/L10283_pure_even_original_terminal_payment/evidence/main.py
```

The shared exact checker verifies the induction base, all small exceptions,
selected large valuations, native words and controls. It also checks the
neighboring one-odd family. The all-exponent conclusion follows from the
written induction, not sampling.

## Roadmap

The stated terminal case is complete. General terminal closure must retain
the same original price after every later return and companion switch.
