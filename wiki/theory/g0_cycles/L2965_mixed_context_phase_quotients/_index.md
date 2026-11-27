---
name: theory/g0_cycles/L2965_mixed_context_phase_quotients
desc: >-
  Exact two-sided residue extension and cyclic phase-quotient equations retain the shifted exponent clock, with ordinary offset excursions limiting carry-only exclusion laws.
tags: []
sources: []
id: L2965
statement: >-
  For odd multiplier mu>=3, odd forcing c and a declared f-row future of weight F and p-row past of weight E, the ordinary odd root class has least positive representative r modulo M=2^(F+1)*mu^p. Appending future exponent e gives r_F=r+M*u with 0<=u<2^e determined by mu*y+c+2*mu^(f+p+1)*u congruent to 2^e modulo 2^(e+1); prepending exponent g gives r_P=r+M*v with 0<=v<mu determined by 2^g*z-c+2^(g+E+F+1)*v congruent to 0 modulo mu, where y,z are the endpoint labels of r. The two extension orders obey u+2^e*v_F=v+mu*u_P. On one closed source, use the actual contexts at every phase and define t_i=(x_i-r_i)/M_i and h_i=(mu*r_i+c-2^(e_i)*r_(i+1))/M_i. Then h_i is integral and 2^(e_(i+f))*t_(i+1)=mu*t_i+h_i, including closure with the f-rotated exponent weights. A positive ordinary source has nonnegative integral t_i. For mu=3,c=1, 1-2^(e_(i+f))<=h_i<=2. The specified native and offset cycles have nonzero nonnegative quotient excursions from t_0=0; even the unit carry range does not alone exclude a positive offset source.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:10:49Z
updated: 2026-10-27T22:15:54Z
---

# theory/g0_cycles/L2965_mixed_context_phase_quotients

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2965_mixed_context_phase_quotients/_proof|_proof]]: Exact two-sided residue extension and cyclic phase-quotient equations retain the shifted exponent clock, with ordinary offset excursions limiting carry-only exclusion laws.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the general deductions and identifies its finite inputs. The executable
checks are author checks, not independent verification or formalization.
No solution of L526 is asserted.

**Scope.** The recurrences are exact for the stated native multipliers and signs. The offset controls refute generic carry-only termination, not the full unit-source implication. The same source must supply both seams, every residue and every quotient.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py
```

The entry point reconstructs the retained words, symbolic identities,
ordinary controls and declared finite domains. General conclusions use
the written proof; saved output is never an input premise.

## Roadmap

The scoped statement is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/sparse_green_minors/_index|simultaneous nonvanishing, context and source-height supplier]]
for every hypothetical positive ordinary unit cycle remains open.
