---
name: theory/g0_cycles/L10320_three_ascent_occupancy_region
desc: Positive integer occupancy proves the three-ascent source bound in two explicit logarithmic half-planes.
tags: []
sources: []
id: L10320
statement: |
  For positive integers a,b,c and integers e,f>=2 with b+c>2a, put
  M=2^(b+c+e+f), C=3^(b+1)*(2^(e-1)-1)+(2^(f-1)-1)*2^(b+e),
  and let v0 be the least positive residue of -C*3^(-(a+b+2)) modulo M.
  Write L=log2(3) and lambda=L-1. If either
  (2-lambda)*b-lambda*c >= 2*a+2*L-2 or
  (2-lambda)*c-3*lambda*b >= 2*a+2*L-2,
  then v0^2 >= (3/2)^(b+c-2a).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:50:52Z
---

# theory/g0_cycles/L10320_three_ascent_occupancy_region

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10320_three_ascent_occupancy_region/_proof|_proof]]: The two positive integer run starts give exact source ceilings and the stated logarithmic region.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
uses the least positive integer representatives at the two intervening
ascent starts. It proves only the displayed region.

This is a partial result toward [[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|L10318, whose full parameter range remains open]].

## How to verify

Read the proof. [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|the exact retained evidence]] checks the exact occupancy ceilings and
the residue bound on the stated enlarged-descent box. From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/main.py
```

## Roadmap

The region is proved. The complementary cone still needs a uniform
least-positive-residue lower bound; no hardness classification is asserted.
