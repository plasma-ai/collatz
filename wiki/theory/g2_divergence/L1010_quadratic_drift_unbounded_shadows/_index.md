---
name: theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows
title: Quadratic multiplier growth with unbounded shadows
desc: |
  L1010: an explicit bounded-depth tape has positional divergence and a
  convergent real seed series, while its shadow tends to infinity at every
  time. Its two-adic seed is not classified as a positive integer.
tags: []
sources: []
id: L1010
statement: |
  Set C=64, O_N=min{o>=0: 3^o C^2 >= 2^N(N+C)^2},
  omega_N=O_(N+1)-O_N, and P_N=3^O_N/2^N, for N>=0.
  Then omega is a binary word with no 00 or 111, and its remaining
  one-run depths d_t are at most two. It has cofinally many positions t
  with 3d_(t+s)-2s<=3d_t for every s>=0. Also
  (N+C)^2/C^2 <= P_N < 3(N+C)^2/C^2, so P_N tends to infinity
  with log(P_N)/N tending to zero. The real series
  F_R=sum_(i>=0) omega_i 2^i/3^O_(i+1) converges. Its shifted values
  epsilon_t=P_t sum_(i>=t) omega_i/(2P_(i+1)) satisfy
  (t+C)^2/[12(t+C+2)] <= epsilon_t <= 3(t+C)/2 for every t>=0.
  Consequently no cofinal sequence of positions has bounded shadow.
  This is a statement about one formal tape, not a positive integer orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:31:52Z
---

# Quadratic multiplier growth with unbounded shadows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1010_quadratic_drift_unbounded_shadows/_proof|_proof]]: L1010: an explicit bounded-depth tape has positional divergence and a
convergent real seed series, while its shadow tends to infinity at every
time. Its two-adic seed is not classified as a positive integer.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The statement and its
proof have no independent examination or Lean warrant. The finite checks
calibrate the stated identities and examples; they do not certify an
asymptotic claim or settle L528.

For a binary tape without an infinite one-run, its depth is zero at
a zero symbol and the remaining length of the one-run at a one symbol.
A position is present-dominated (pd) if every future depth satisfies
`3d_(t+s)-2s<=3d_t`. Thus this tape satisfies H2 with V=2 and even a
global depth ceiling. The displayed multiplier bound also implies the
positional divergence condition `P_N(1+S_N)->infinity` for the
nonnegative partial real seed sums S_N.

The construction refutes a bounded-shadow supplier based only on those
positional hypotheses, including a supplier that chooses a cofinal
subsequence. It does not refute an implication with the additional
hypothesis that the tape is realized by one positive integer. Neither
that hypothesis nor its negation is proved for this tape.

## Roadmap

The stated counterexample is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/shadow_limits|restricted positive-growth repair]]
explains the extra hypotheses under which bounded shadows can be aligned
with pd times; an arithmetic exclusion is still missing.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
