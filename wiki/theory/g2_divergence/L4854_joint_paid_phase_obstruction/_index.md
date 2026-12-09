---
name: theory/g2_divergence/L4854_joint_paid_phase_obstruction
title: Four paid phases can have jointly unbounded output envelopes
desc: One rational shadow yields ordinary convergent inputs with envelope 15 and four smaller original outputs with arbitrarily large envelopes.
tags: []
sources: []
id: L4854
statement: |
  For the positive shortcut Collatz map put d_x(t)=v2(T^t(x)+1) and
  D_x(t)=sup_{u>=0}(3*d_x(t+u)-2*u). For every integer r>=1 there
  exists an ordinary positive n, divisible by three and convergent to one,
  such that D_n(0)=15 and the four numbers
  m_P=(17n-15)/32, m_Q=(51n-173)/64,
  m_R=(51n-493)/64 and m_C=(17n-271)/64
  are ordinary integers strictly between zero and n, with
  D_(m_i)(0)>=33r-43 for every i in {P,Q,R,C}.
  The input follows W_r=A B^r 11000, where
  A=11111011100011111100 and B=11000111101, then a finite all-zero
  word leading to one. Every homogeneous input prefix multiplier through
  W_r is at least one, so the actual input does not fall below n during
  the exhibited output bursts. Thus this fixed menu gives no uniform
  same-cut output-envelope bound even on paid ordinary input histories
  with full input envelope 15 and no preceding descent.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-12-09T08:08:24Z
---

# Four paid phases can have jointly unbounded output envelopes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_proof|_proof]]: An explicit rational prefix and cycle give joint pole bursts, and modular power-of-two completions make the inputs ordinary and convergent.

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence/_index|evidence/]]: Verify the four pole words, six ordinary joint bursts and three symbolic ordinary convergent inputs.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_proof|proof gives the complete ordinary construction and its exact scope]].
There is no independent examination or Lean warrant.

The four sources are successive concrete repairs of a pole burst. P is
the 17/32 pole; Q is the Q-entry of
[[theory/g2_divergence/L4853_dyadic_cycle_repair/_index|L4853]].
R transfers the negative -17 phase after one input step. C strips one
available ternary factor from the first Q repair. Since n=0 modulo 3,
C is also the maximal ternary normalization of that first-cycle repair.

The result refutes a uniform envelope selector from this menu at the
displayed original cut. It does not refute H2 preservation on L4853's
language, cofinal later exits, adaptive phase selection, or L528. Every
input here converges, and no divergent ordinary counterexample is given.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_phase_selection|phase-selection argument]]
records the repair that remains open after these tests.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence/main.py
```

The [[theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence/_index|evidence page]]
distinguishes finite ordinary replay from exact symbolic certificates for
the very large convergent completions.

## Roadmap

The stated fixed-menu envelope obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Constructing cofinal later-exit or adaptive phase selectors in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_phase_selection|the phase-selection argument]] remains open.
