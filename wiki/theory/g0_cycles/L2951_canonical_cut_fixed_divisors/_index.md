---
name: theory/g0_cycles/L2951_canonical_cut_fixed_divisors
desc: >-
  Canonical cyclic cuts give a valid least-common-multiple fixed divisor, with exact homogeneous clearing and forcing charges.
tags: []
sources: []
id: L2951
statement: >-
  For a nonzero n by n cyclic minor Theta whose columns are integer monomials of homogeneous degrees d_j in labels of one ordinary closed orbit 3x+c=2^a x_next, form at each cut c0 the polynomial P_c0=2^b_c0 Theta_c0 in one seed by representing each phase exactly once in that cut's period. Put d=sum d_j and G_c0=core_6(gcd(P_c0(0),...,P_c0(d))), where core_6 removes powers of two and three. Then Gamma=lcm G_c0 divides Theta in Z[1/2]. A cut crossing an unused phase leaves G unchanged, so cuts zero and immediately after used phases suffice. If all labels have absolute value at most H>=1, abs(Theta/Gamma)<=n! H^d/Gamma. For a rational unit-offset cycle with common reduced denominator q coprime to six, its clearing with forcing q satisfies N(Theta_clear/Gamma_q)=q^d Gamma_1 N(Theta/Gamma_1)/Gamma_q, where N(z)=abs(z)_infinity abs(z)_2 abs(z)_3 and Gamma_q is recomputed with the changed forcing.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:24:38Z
updated: 2026-10-27T13:24:38Z
---

# theory/g0_cycles/L2951_canonical_cut_fixed_divisors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2951_canonical_cut_fixed_divisors/_proof|_proof]]: Newton fixed divisors at every canonical cut are compatible on one closed ordinary source.

***

**Standing.** Author-recorded, tier 0. The argument has no independent
verification or formalization. It does not prove or refute L526.

The [[theory/g0_cycles/L2951_canonical_cut_fixed_divisors/_proof|proof]] states the definitions,
identities, hypotheses and limitations. The
[[research/g0_cycles/cyclic_lag_minors/_index|cyclic-lag-minor argument]]
explains which part of the whole-target sketch this result supplies.

## How to verify

Read the proof and run the shared
[[research/g0_cycles/cyclic_lag_minors/evidence/_index|exact evidence]], which
reconstructs the literal inputs and tests the named controls:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/evidence/main.py
```

The finite checks support the explicit witnesses and test the identities.
The stated general conclusions use the written arguments, not an extrapolation
from a finite census.

## Roadmap

A uniform rule selecting a nonzero certificate with a sufficiently small height
on every hypothetical nontrivial ordinary positive closed source remains open.
