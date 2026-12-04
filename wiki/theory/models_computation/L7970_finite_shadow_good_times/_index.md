---
name: theory/models_computation/L7970_finite_shadow_good_times
desc: |
  L7970: Positive growth at one terminal time supplies linearly many
  suffix minima with uniformly bounded finite real shadows.
tags: []
sources: []
id: L7970
statement: |
  For a binary word b_0,...,b_(N-1), put K_n=sum_(j<n)b_j,
  P_n=3^K_n/2^n, S_n=log2(P_n), and alpha=log2(3)-1.
  Suppose S_N>=rN with 0<u<r<alpha. At least
  (r-u)N/(alpha-u) indices j<N satisfy
  S_j-uj=min_(j<=h<=N)(S_h-uh). At each such index
  epsilon_j=(P_j/3)sum_(j<=h<N)b_h/P_h
  is at most 1/(3(1-2^(-u))). For the affine orbit
  x_(n+1)=(3^b_n x_n+b_n)/2 with any real x_0,
  x_j+epsilon_j=theta_N P_j, where
  theta_N=x_0+(1/3)sum_(h<N)b_h/P_h.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:17:52Z
updated: 2026-10-27T23:17:52Z
---

# theory/models_computation/L7970_finite_shadow_good_times

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7970_finite_shadow_good_times/_proof|_proof]]: Count the increasing suffix minima, bound their geometric tails and
telescope the exact affine shadow identity.

***

The terminal parameter theta_N depends on N. This theorem supplies
finite future-window bounds without assuming exponential growth at
every time, or the existence of a bounded infinite shadow. It does
not exclude any positive integer orbit.

**Standing.** Author-recorded proof, tier 0. The
[[theory/models_computation/L7970_finite_shadow_good_times/_proof|suffix-minimum argument]]
is unreviewed. Its
[[research/record_depth_duality/evidence/_index|exact finite tests]]
check the count, shadow bound and affine identity at three terminal
records. The
[[research/record_depth_duality/finite_shadows|FAST continuation]]
states the missing original-source arithmetic input and the symbolic
failure of transferring record rate to every-time rate.

## Roadmap

The finite selection lemma is proved at author standing. A uniform
arithmetic exclusion along one prescribed positive integer remains open.
