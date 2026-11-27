---
name: theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction
title: An originally paid triad has unbounded projective carry
desc: An exact fixed-anchor family defeats a carry bound depending only on the paid third original, even with a displayed original forward floor.
tags: []
sources: []
id: L4863
statement: |
  For three actual shortcut orbits with y_0=x_0+M and m_0=M,
  write y_t=A_t x_t+B_t m_t+C_t, initialized by A_0=B_0=1,C_0=0,
  and evolve the coefficients by the exact parity cocycle in the proof.
  Eliminating the third track gives exactly the usual two-source affine
  residual recurrence. C_t may have either sign. Even when M=1 and
  x_0=T^11(n), y_0=T^10((n-1)/2) for one positive odd ordinary
  original n, there is no uniform bound abs(C_t)<=K(M)(1+A_t+B_t)
  under a forward floor through the displayed comparison. More
  precisely, for every odd k>=3 there are arbitrarily large L>=4k+20
  and such n with t=L+k, original floor through 11+t, and
  C_t/(1+A_t+B_t)>((3/2)^k-2)/2. These examples have
  D_n(0)>=3L-22; no full-input-depth-sensitive bound is refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:42:01Z
---

# An originally paid triad has unbounded projective carry

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/_proof|_proof]]: Complete argument, hypotheses and limitations of the claim.

[[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence/_index|evidence/]]: Exact arithmetic checks and their finite mathematical scope.

***

**Standing.** Author-recorded, tier 0. The complete
[proof](_proof.md) establishes the stated conditional result or obstruction.
No independent examination, formal verification or whole-L528 proof is claimed.



## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|actual-return sketch]] explains the
role of this result and retains the source-wide occurrence and terminal gaps.
The stated result is complete at author standing; it does not supply a
return sequence on an arbitrary hypothetical divergent H2 original.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence/main.py
```

The [[theory/g2_divergence/L4863_paid_triad_projective_carry_obstruction/evidence/_index|evidence scope]] separates
exact finite checks from the universal deductions in the written proof.
