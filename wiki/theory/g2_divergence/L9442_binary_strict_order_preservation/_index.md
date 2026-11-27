---
name: theory/g2_divergence/L9442_binary_strict_order_preservation
title: "Strict order persists below the numerator budget"
desc: "For state sums in one conductor class, a nonzero equal-mass difference preserves its sign at budget below P; this propagates zeros backwards but not forwards."
tags: []
sources: []
id: L9442
statement: |
  Let P>Q>=2 be coprime integers, D=P-Q, and let a legal finite
  or infinite integral history satisfy Q y_(n+1)=P y_n-D s_n
  with binary s_n. Let gamma be an integral finite filter with
  sum gamma_i=0 and positive coefficient mass k<P.
  Where both successive shifts are defined, a positive
  N_r=sum gamma_i y_(i+r) stays positive and a negative N_r
  stays negative. Consequently N_r=0 forces every available
  earlier shift to be zero. This does not force later shifts
  to remain zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:16:58Z
updated: 2026-10-28T06:34:56Z
---

# Strict order persists below the numerator budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9442_binary_strict_order_preservation/_proof|_proof]]: For state sums in one conductor class, a nonzero equal-mass difference preserves its sign at budget below P; this propagates zeros backwards but not forwards.

***

**Standing.** Author-recorded proof, tier 0. No independent review or proof
of L528 is asserted.

Let P>Q>=2 be coprime integers, D=P-Q, and let a legal finite
or infinite integral history satisfy Q y_(n+1)=P y_n-D s_n
with binary s_n. Let gamma be an integral finite filter with
sum gamma_i=0 and positive coefficient mass k<P.
Where both successive shifts are defined, a positive
N_r=sum gamma_i y_(i+r) stays positive and a negative N_r
stays negative. Consequently N_r=0 forces every available
earlier shift to be zero. This does not force later shifts
to remain zero.

The [proof](_proof.md) gives the argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/_index|integer-defect route]] explains its role and remaining
selection gap. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/_index|evidence owner]] replays the
finite original-source witnesses and exact arithmetic. From the repository
root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/integer_defects/evidence/main.py`.
These checks do not certify the infinite deductions.

## Roadmap

The sign theorem is complete at author standing. Preventing the first splitting of a tie requires an additional restriction on selected orbit relations.
