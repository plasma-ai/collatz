---
name: theory/g2_divergence/L4879_unit_carry_depth_rebuilding
title: "One ordinary source rebuilds unit-carry depth"
desc: "A fixed positive original rebuilds interior unit-minus-one carries of depths 2, 4, 8 and 12 within lag [0,2]; a second source produces an interior entry after all its source bits are fixed."
tags: []
sources: []
id: L4879
statement: |
  For shortcut 3x+1, let n>=3 be odd and ordinary, h=(n-1)/2,
  X_t=T^(t+1)(n), Y_t=T^t(h), a_t=s_n(t+1)-s_h(t), and
  c_t=3^max(-a_t,0)(X_t+1)-3^max(a_t,0)(Y_t+1).
  The ordinary source n=269082880852794390897586022395 has, at
  pair clocks 5,18,41,83, respectively, a_t=1 and c_t=-2^j for
  j=2,4,8,12, with v2(X_t+1)=j<v2(Y_t+1).
  Through pair clock 96 its lag lies in [0,2] and every original
  input value through time 97 is at least n. Every available
  consecutive-odd inverse ancestor of each of those values is also
  at least n. The source is 3 modulo 4 and is not 2 modulo 3.
  Its original depth is v2(n+1)=2, so neither the initial-depth-plus-2K
  bound nor nonincrease of successive unit-minus-one entry depths
  follows from these displayed floor and lag conditions.
  Separately n=5535 has at pair clock 16 the exact state
  (X,Y,a,c)=(22447,2495,2,-16), with remaining runs 4 and 6,
  an original floor of 5535 through the run, and all source binary
  digits already fixed. A new nonzero source digit is therefore not
  necessary for such an interior entry. Both examples converge;
  no counterexample to a whole-source price or to L528 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:30Z
---

# One ordinary source rebuilds unit-carry depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/_proof|_proof]]: Frozen connecting words, whole-original floor and inverse checks, and a zero-lift entry after the original's last binary digit.

[[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/_index|evidence/]]: A frozen original and its full parity word, exact entry endpoints and prefix multipliers, connector replay, original and inverse floors, and certified positive periodic tails.

***

**Standing.** Author-recorded, tier 0. The finite arithmetic witnesses
are fixed ordinary sources, not changing completions. They disprove
only the specified local invariants. They satisfy finite necessary
conditions for a least divergent source, not full minimality or
divergence.

The [proof and exact construction](_proof.md) retain the entire output
word, the connecting words, and both original prefix multipliers.

## Roadmap

The finite counterexamples are complete. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|sourcewise repair]]
allows rebuilding between quiet cuts and seeks payment at a cofinal
subsequence. The
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|conditional consumer]]
does not require a monotone carry or a bound from the initial depth.

## How to verify

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/main.py
```

The [[theory/g2_divergence/L4879_unit_carry_depth_rebuilding/evidence/_index|evidence scope]]
documents the frozen witnesses, exact replay and certified periodic tails.
The discovery search is not needed to verify them.
