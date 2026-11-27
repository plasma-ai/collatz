---
name: theory/g2_divergence/L9397_native_carry_reset_bursts
title: "Native signed carries produce arbitrarily long paid reset bursts"
desc: "The adjacent-output reset has a signed 7,10,5 carry cycle, yielding ordinary no-descent prefixes with arbitrarily deep middle insertions at full original cost."
tags: []
sources: []
id: L9397
statement: |
  For every L>=2 and positive odd s, pay
  n=2^(L+4)s-5 and m=n-1. At clock four the literal pair is
  (9v+2,v), v=3*2^L s-1. The output has exactly L following
  odd clocks, and during them the carry
  R_t=3^(q_x(t)-q_y(t))(y_t+1)-x_t repeats 7,10,5.
  The source branch word on those clocks repeats 101.
  All source values through clock L+4 are at least n.
  Among their insertions, max min(a_y(t)+1,d_y(t)) >= (L-2)/2,
  where a_y(t) counts the preceding consecutive output odd
  clocks and d_y(t)=v2(y_t+1).
  Thus no source-uniform finite endpoint allowance bounds
  every such pre-descent reset burst. This does not refute an
  eventual bound depending on each fixed original integer.
status: proved
tier: 0
depends_on: [L9396]
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:06:10Z
---

# Native signed carries produce arbitrarily long paid reset bursts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9397_native_carry_reset_bursts/_proof|_proof]]: The shifted carry follows the signed ternary cycle through a long literal output run; exact source formulas retain the original floor.

***

**Standing.** Author-recorded proof, tier 0.
The [proof](_proof.md) supplies an all-parameter finite-prefix family;
neither an infinite ordinary counterexample nor a refutation of L528
is claimed.

**Dependency role.**
[[theory/g2_divergence/L9396_paid_entry_and_adjacent_reset/_index|L9396 supplies the literal adjacent reset and its original price]].

**Scope.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_carry|The transport sketch retains the distinct per-original eventual guard]].
The source changes with $L$ in this family.

## Roadmap

The stated obstruction is proved. Whether increasingly long middle
bursts recur on one hypothetical least divergent H2 original remains
open. The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|evidence replays the paid family and the native signed cycle]].
