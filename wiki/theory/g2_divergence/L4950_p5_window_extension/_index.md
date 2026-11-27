---
name: theory/g2_divergence/L4950_p5_window_extension
title: "A fixed-source extension of the P5 windows"
desc: |
  L4950: An infinite positive P5 orbit meets every finite future window and every
  linear past window of slope below 1/(log2(3)-4/3) in all large bands.
tags: []
sources: []
id: L4950
statement: |
  Put D={z>=4:v2(z) in {2,3}} and f_d(z)=(3^d z+2^d)/2^(d+1).
  For every integer b>=3 prescribe a finite shortcut threshold L'_b>=1
  and a nonnegative odd-count threshold K'_b<=kappa*b+kappa_0, where
  0<=kappa<1/beta and beta=log2(3)-4/3. If one fixed positive ordinary
  anchor z_0 has an infinite P5 orbit (successive exact depths in {2,3}
  and one even step after each odd run), then in every sufficiently large
  band [2^b,2^(b+1)) an anchor has a literal future of length at least
  L'_b with terminal in D and a positive past from z_0 of odd count
  at least K'_b. Consequently a sublinear cumulative joint count for
  these windows, or a sublinear cumulative past count, excludes infinite P5.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# A fixed-source extension of the P5 windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4950_p5_window_extension/_proof|_proof]]: L4950: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Scope.** This extends the window choice in
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016's P5 eventual-hit criterion]].
Its elementary growth argument is given here in full; no additional theorem
is imported.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/windows_counts|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The conditional window extension is complete. A useful absolute count for
these growing windows is open; extending their lengths alone supplies no such count.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
