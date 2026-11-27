---
name: theory/g0_cycles/L2589_integral_simple_cut_roots
desc: 'L2589: an integral zero of a balanced simple affine cut necessarily realizes its complete prescribed odd prefix.'
tags: []
sources: []
id: L2589
statement: >-
  Let L>=1, let e_0,...,e_(L-1) be positive integers, and let m,d
  be odd integers. Define z_0(x)=x and
  2^e_j z_(j+1)(x)=m z_j(x)+d. Let c_0,...,c_L belong to
  {-1,0,1}, have sum zero, and satisfy c_L!=0. The affine form
  F(x)=sum_(j=0..L)c_j z_j(x) has nonzero slope. If F(a)=0
  for an integer a, then every z_j(a), 0<=j<=L, is an odd
  integer. In particular each prescribed exponent is exact.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T15:08:19Z
---

# theory/g0_cycles/L2589_integral_simple_cut_roots

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2589_integral_simple_cut_roots/_proof|_proof]]: Unique least dyadic valuations and even support size force every value through the last support to be an odd integer.

***

The [proof](_proof.md) uses the uniquely least dyadic valuation of the
last supported term and the even support size. It does not assume
positivity. For m,d>0 and a>0, the resulting prefix is positive.
Arbitrary integer multiplicities and odd support size are not covered;
the proof gives counterexamples to these extensions.

This limits the zero handler in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|root
continuation construction]]: a positive integral cut root cannot be
rejected by finding a bad exponent inside its support. Literal continuation
beyond that support or a genuinely different cut is required.

**Verification record.** Complete author-recorded proof, tier 0; no
independent review or formalization. From the repository root run
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
The finite check exhausts spans 1 through 6, exponents in {1,2,3}, and
balanced simple supports containing both endpoints, with first sign +1,
for (m,d)=(3,1),(3,-1),(5,1),(3,5),(3,59). Its 335130 cases are
checks of the argument, not a reduction of the theorem to a finite domain.

## Roadmap

The prefix theorem is proved. It supplies no universal obstruction to
continuing an integral root around a nontrivial cycle.
