---
name: theory/g2_divergence/L9389_paid_finite_pole_renewal
title: "Paid finite pole renewal with a level-raising bridge"
desc: "Two exact ordinary parameter cylinders return a fixed gauge to its pole; one proper non-ancestor output makes a level-raising return before original descent."
tags: []
sources: []
id: L9389
statement: |
  For the positive shortcut Collatz map define P_J(s) by
  x=3^J s-1, y=7s-1, with positive integer s and 3^J s>1.
  The 11-step word pair 00000101111/00101110100 is literal at
  P_3(s) exactly when s=883 mod 2048 and returns to P_3(s'),
  s'=(243s+471)/2048. The 21-step pair
  010001011011110111111/011011101111101000100 is literal at
  P_3(s) exactly when s=2039249 mod 2097152 and returns to
  P_5(s'), s'=(531441s+516927)/2097152. All output odd runs
  beginning at insertions end inside their respective words, with
  remaining lengths at most 3 and 4. For the fixed ordinary pair
  n=129155199, m=113010799<n and comparison x_t=T^(t+3)(n),
  y_t=T^t(m), four common odd steps followed by the 21-step word
  give x_25=5032900817, y_25=144980681 at P_5(20711526).
  No original input value through clock 28 is below n. The same
  pair has v2(y_t+1)<=4 at every insertion for all t>=0, and m
  is not an ancestor of n. Both ordinary orbits converge.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:02:37Z
---

# Paid finite pole renewal with a level-raising bridge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9389_paid_finite_pole_renewal/_proof|_proof]]: Exact affine word formulas, binary cylinders, closed insertion runs, and a complete ordinary paid witness.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) combines exact word identities with complete
finite ordinary orbit replay. No independent examination or Lean
warrant is claimed.

**Scope.** This is a finite return construction and a convergent
whole-pair witness. It neither constructs infinitely many returns
from a divergent source nor covers a hypothetical least divergent H2
input. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/pole_renewal|renewal sketch states those separate obligations and the failure of fixed-word repetition]].

## Roadmap

The stated finite families and witness are proved at author standing.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared executable evidence derives both binary cylinders and replays the complete paid pair]]
without a search catalogue or a cached success record.
