---
name: theory/g2_divergence/L1018_bounded_repetition_formal_h2
title: Formal H2 tapes with bounded repetition score
desc: "A nonempty class of aperiodic depth-two-or-three tapes has exponential multiplier growth and every raw repetition score below sixty. This refutes a formal H2 repetition supplier, not integer-orbit exclusion."
tags: []
sources: []
id: L1018
statement: |
  There exist infinite binary tapes obtained by concatenating blocks
  1^d0 with d in {2,3} such that every repeated block at positions
  a,...,a+kp-1, with a>=0, p>=1 and k>=2, satisfies
  kp-p log_2 3-a log_2(3/2)<60.
  Every such tape is aperiodic, has depth at most three and cofinally
  many present-dominated depth-three starts, and has exponential growth
  of P_t=3^O_t/2^t, where O_t is the number of ones before time t.
  In particular it satisfies formal DIV*, and the real
  series sum_(t:omega_t=0)2^t 3^(-O_t) converges.
  Under independent fair choices of d in {2,3}, the class has probability
  greater than 3/4. No member is asserted to have a positive integer seed.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:20:58Z
updated: 2026-10-24T23:24:20Z
---

# Formal H2 tapes with bounded repetition score

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1018_bounded_repetition_formal_h2/_proof|_proof]]: A nonempty class of aperiodic depth-two-or-three tapes has exponential multiplier growth and every raw repetition score below sixty. This refutes a formal H2 repetition supplier, not integer-orbit exclusion.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination or Lean warrant is claimed. The whole L528 target remains open.

Depth d_t means the length of the consecutive run of ones starting at
t, with depth zero at a zero bit. A time t is present-dominated when
`3d_(t+u)-2u<=3d_t` for every u>=0. H2 asks for cofinally many such
times below one fixed depth bound. Put
`S_t=sum_(j<t,omega_j=1)2^j/3^O_(j+1)`; formal DIV* is
`P_t(1+S_t)->infinity`. These definitions concern tapes without
assuming an ordinary integer realization.

This is a countermodel theorem for one proposed supplier. It leaves
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/periodic_continuations|the full-content periodic and joint height problem]]
open and does not refute L528. The probability space consists of formal
tapes, never refreshed integer lifts or a claimed distribution of one orbit.

## Roadmap

A nonempty class of aperiodic depth-two-or-three tapes has exponential multiplier growth and every raw repetition score below sixty. This refutes a formal H2 repetition supplier, not integer-orbit exclusion.

**How to verify.** Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence]] checks the declared finite
identities and witnesses; the infinite conclusion rests on the written proof.
