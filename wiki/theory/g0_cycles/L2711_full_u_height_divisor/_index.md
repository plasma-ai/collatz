---
name: theory/g0_cycles/L2711_full_u_height_divisor
desc: "The gcd of nonzero half heights forces a divisor of every integer U coordinate and restricts crossing heights."
tags: []
sources: []
id: L2711
statement: |
  Let e be a primitive positive rational unit cycle of length 2t and total
  2a with D=2^a-3^t>0, M=2^a+3^t, and nonzero half-height profile.
  Define h_i=sum of the next t exponents minus a, H_i=abs(h_i),
  ell_i=max(-h_i,0), r_i=max(h_i,0), and
  U_i=2^ell_i*x_i-2^r_i*x_(i+t). Suppose every U_i is an integer.
  Put g=gcd{H_i:H_i>0}, K=2^g-1, K0=K/gcd(K,M).
  Then K0 divides U_i for every i. Every sign crossing U_i*U_(i+1)<0
  satisfies 3*K0+1<2^H_i. In particular, if every H_i belongs to
  {0,H} for one positive H, then gcd(2^H-1,M)>3.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T03:01:05Z
---

# theory/g0_cycles/L2711_full_u_height_divisor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2711_full_u_height_divisor/_proof|_proof]]: The gcd of nonzero half heights forces a divisor of every integer U coordinate and restricts crossing heights.

***

The [proof](_proof.md) unrolls the entire signed anticycle before
canceling the gcd with M. It does not choose congruences separately
at different primes. Its conditional two-height exclusion supplies
no coverage of profiles with several nonzero heights.

**Standing:** author-recorded proof, tier 0. No independent verification or solution of the complete ordinary-unit half-target implication is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/_index|zero-block selection analysis]] explains the role and remaining gap. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/_index|shared executable evidence]] reconstructs the finite controls from exact inputs.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
