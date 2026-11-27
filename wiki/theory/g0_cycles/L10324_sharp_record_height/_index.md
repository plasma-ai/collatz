---
name: theory/g0_cycles/L10324_sharp_record_height
desc: The exact maximum rational source at a specified homogeneous record is a dyadic ceiling sum.
tags: []
sources: []
id: L10324
statement: |
  For integers K>=1 and E with 2^E>3^K, put rho=3^K/2^E and L=log2(3).
  Among all positive integer exponent words of length K and total E for
  which phase zero is a homogeneous record, the maximum positive unit
  rational fixed-point source is
  H_sharp=[rho+sum_(h=1)^(K-1) 3^h/2^ceil(h*L)]/[3*(1-rho)].
  It is strictly less than H=K/[3*(1-rho)]. The maximum is attained by
  prefix sums S_0=0, S_K=E and S_j=E-ceil((K-j)*L) for 1<=j<K.
  No simplicity or lower bound y_i>1 is imposed in this maximizing domain.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:45:01Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L10324_sharp_record_height

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10324_sharp_record_height/_proof|_proof]]: Record inequalities bound every prefix exponent sum, and one positive exponent word attains all bounds.

***

**Standing.** Author-recorded elementary proof, tier 0. The
[proof](_proof.md) maximizes every proper prefix sum simultaneously.
This page makes no claim of priority. The result does not exclude
integer cycles.

## How to verify

Read the proof. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] checks exact attainment in the two cells
used by the [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/constructions|prescribed-source construction]].

## Roadmap

The envelope is proved. It removes impossible record-source parameter
choices but supplies no uniform overlapping-window compatibility.
