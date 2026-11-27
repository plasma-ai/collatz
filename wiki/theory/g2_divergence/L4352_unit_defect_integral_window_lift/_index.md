---
name: theory/g2_divergence/L4352_unit_defect_integral_window_lift
title: "Integral lifting at a unit first window defect"
desc: "A first binary unit defect gives an exact triangular lift with a weighted bound; an odd modular pivot can instead demand an exponentially large integral multiplier."
tags: []
sources: []
id: L4352
statement: |
  Let epsilon be binary with epsilon_(d+s)=epsilon_s for 0<=s<m-1
  and epsilon_(d+m-1)-epsilon_(m-1)=u in {-1,1}. Let
  1<=k<min(m,d+1), n=d+k-1, h=m-k, and r=243/128.
  Reduction modulo X^d-1 gives an integral isomorphism from
  Lambda_m(n) to Lambda_h(d-1). Its inverse is uniquely
  gamma(X)=g(X)+(X^d-1)sum_(j<k)b_j X^j, with unchanged t and
  sum gamma_i=sum g_i. If H=sum|g_i|, then
  |b_j|<=2^(k-1-j)H and
  sum_i |gamma_i|r^i <= sum_i |g_i|r^i+(r^d+1)H(2^k-r^k)/(2-r).
  This hypothesis already supplies equal length-(m-1) windows at 0,d.
  Replacing the unit integer pivot by a nonzero pivot modulo two does
  not justify an integral unit lift: for every odd D>1 and k>=1,
  shifted defects of a binary word yield a bidiagonal matrix with
  diagonal D, subdiagonal 1, and unit-target order exactly D^k.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:20:17Z
---

# Integral lifting at a unit first window defect

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4352_unit_defect_integral_window_lift/_proof|_proof]]: A first binary unit defect gives an exact triangular lift with a weighted bound; an odd modular pivot can instead demand an exponentially large integral multiplier.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) gives the conventions, deductions and scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/_index|weighted-completion sketch explains this result's role in the fixed-seed height problem]].

**How to verify.** Read the proof. From the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|shared evidence specifies the finite inputs and controls]];
the infinite conclusions rest on the written arguments.

## Roadmap

The stated proposition is proved at author standing. A uniform selected-height
bound for one hypothetical positive divergent H2 orbit remains open and is not
part of this proposition.
