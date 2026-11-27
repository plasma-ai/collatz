---
name: theory/g0_cycles/unit_support/L7895_coupled_seed_conductors
desc: |
  Equal-budget blocks satisfy an exact two-conductor integrality test; a one-seed class is obstructed modulo 7 and short rotations clear only part of it.
tags: []
sources: []
id: L7895
statement: |
  Let u,v be positive exponent words of common length L and sum E, with
  X=2^E>Y=3^L and respective unit word numerators C_u,C_v. Their
  concatenation normalizes to an ordinary positive unit-3 cycle exactly when
  X-Y divides C_u+C_v and X+Y divides C_u-C_v. For positive odd offset c,
  replace the two moduli by (X-Y)/gcd(X-Y,c) and (X+Y)/gcd(X+Y,c).
  If v is the left rotation of u after ell edges of sum F, the first unit
  condition requires d divides 2^F+3^ell, where d=(X-Y)/gcd(X-Y,C_u).
  In particular any word formed by permuting positive exponents a_i with
  k=45, sum a_i=72 and a_i=1 modulo 3, together with exactly one inserted
  2, has nonintegral unit normalization. This class passes the minimum-17
  mean test for one inserted 2; two or more inserted 2s fail it.
  No ordinary unit source in that class, or universally successful pair of
  rearranged source blocks, is asserted to exist.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7895_coupled_seed_conductors

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7895_coupled_seed_conductors/_proof|_proof]]: Equal-budget blocks satisfy an exact two-conductor integrality test; a one-seed class is obstructed modulo 7 and short rotations clear only part of it.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.



**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7892_fixed_seed_padding/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The proposition is complete at author standing. Its scope and the remaining source-conditioned integrality problem are developed in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/fixed_seed_integrality|the fixed-seed analysis]].
