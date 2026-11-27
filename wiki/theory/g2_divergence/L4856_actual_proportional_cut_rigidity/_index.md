---
name: theory/g2_divergence/L4856_actual_proportional_cut_rigidity
title: Proportional cuts on one actual pair and the finite-mantissa limit
desc: Ternary units force weight conservation at proportional returns; two different two-one gaps force coalescence, and fixed dyadic mantissas reduce to finite states.
tags: []
sources: []
id: L4856
statement: |
  Let x_t,z_t be two ordinary positive shortcut Collatz orbits. Fix a_0>0
  rational, put a_t=a_0*3^(s_z(t)-s_x(t)), and b_t=z_t-a_t*x_t, where
  s_x,s_z count odd steps. A proportional cut is a time with b_t=0.
  Between two such cuts, if the input starts at a ternary unit and has
  exactly one odd step, the slope is a power of two and the orbits meet.
  If two segments between proportional cuts each start with both values
  ternary units and have two input odd steps, with different numbers of
  intervening zero steps, their common slope is a power of two and the
  orbits meet. The segments need not have adjacent gap lengths.
  If a fixed input-zero interval uses at most N affine states, its slope
  ratio is at most 3^K (K>=0 integral), h=max(0,max(-v2(a_t))), and its
  length G is at least h+(K+1)N+K, then b=0 at the cut exactly h steps
  before its end. Finally, on a fixed ordinary pair, if the slopes belong
  to a fixed finite positive rational set and every nonzero intercept is
  2^k beta for integral k and beta in a fixed finite nonzero rational set,
  then the actually attained affine states form a finite set.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:20:00Z
updated: 2026-10-27T11:29:12Z
---

# Proportional cuts on one actual pair and the finite-mantissa limit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_proof|_proof]]: Exact segment identities prove the cut theorem, while ordinary integrality turns finitely many dyadic mantissas into a finite state bank.

[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence/_index|evidence/]]: Exact ordinary-pair enumeration under three maps and explicit unit, offset and pole-side counterexamples.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/_proof|proof]]
retains the actual original pair and the unit hypotheses. No independent
verification or whole-L528 proof is claimed.

## Roadmap

This is conditional rigidity for the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|variable-gap sketch]].
Actual finite-state companions and flanking long zero runs can supply the
cuts. Neither those companions nor those input windows are supplied by H2.
The same cut algebra also survives the signed and quinary controls, so
rigidity alone cannot prove convergence or exclude their cycles.

The finite-mantissa conclusion eliminates one proposed unbounded-offset
escape on a fixed ordinary pair. It leaves unbounded odd mantissas,
unbounded slopes and unbounded time delay untreated. Local positive
windows with slope 17/32, and a pole-side slope-changing example, are
retained in the proof to prevent stronger inferences.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence/main.py
```

The [[theory/g2_divergence/L4856_actual_proportional_cut_rigidity/evidence/_index|evidence scope]]
is exact actual-pair controls and explicit counterexamples to omitted
hypotheses. The universal assertions are proved algebraically.
