---
name: theory/models_computation/pair_trace/L6013_source_order_certificates
desc: "Carry inequalities and completed nearby coefficient glides give sufficient all-length source-order certificates, including fixed binary progressions."
tags: []
sources: []
id: L6013
statement: |
  Use the positive shortcut 3x+1 map and A_t,L_t,S,kappa as in
  L6012. For odd n and t<S(n), put A=A_t and R=L_t-n.
  Any noncontracting joining head from y>n with clock k>A,
  odd count P and gamma=k/A satisfies
  R>3-(2/3)^P>=7/3. If the head attains kappa, put
  delta=4 for n=3 mod 6 and 2 otherwise, g=3/2 for n=5 mod 6
  and 1 otherwise, and let P0 be the least positive integer with
  (3/2)^P0>A. Necessarily
  R>=(g-1)n+g(delta+1-(2/3)^P0), strictly if g=1.
  A violation excludes larger attaining sources.
  Also fix a positive integer n0 and a nonnegative integer T
  with a noncontracting prefix through T, set
  R_t=L_t(n0)-n0, D=max(0,ceil(max R_t)-1), and suppose
  S_d=S(n0+d)<infinity for 1<=d<=D. Choose an integer H>=max(T,S_1,...,S_D)
  and B=2^H. Write x_t=T^t(n0), z_(d,m)=T^m(n0+d),
  a_t=A_t(n0), b_(d,m)=A_m(n0+d).
  Every larger noncontracting strict-gain head at the time-t
  endpoint of N=n0+Bj, t<=T and j>=0 integral, starts at N+d, d<R_t,
  and has m<S_d and
  j=(x_t-z_(d,m))/(B(b_(d,m)-a_t)), with b_(d,m)>a_t.
  If none of these finitely many parameters is a nonnegative
  integer, every endpoint through T has an attaining source <=N.
status: proved
tier: 0
depends_on: [L6008, L6012]
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6013_source_order_certificates

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6013_source_order_certificates/_proof|_proof]]: Exact carry comparison and parity lifting reduce two sufficient source-order tests to fully guarded inequalities and finite equations.

[[theory/models_computation/pair_trace/L6013_source_order_certificates/evidence/_index|evidence/]]: Exact finite equations certify eleven unbounded binary progressions; rational and cycle controls delimit the source-order conclusion.

***

The [proof](_proof.md) gives two sufficient exclusions of larger
sources. Neither exclusion requires that an improvement exists.
The binary progression conclusion concerns each fixed integer in
the progression; it never changes its lift at successive times.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies attainment over all positive integer heads]], and
[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|L6012 supplies the source ceiling and prefix optimality]].

## Verification

Author-recorded, tier 0, with no independent review or formalization.
The [exact evidence](evidence/_index.md) solves all parameter equations
for eleven named binary progressions, retains equal-clock collisions,
and checks rational and \(5x+1\) controls.

## Roadmap

The conditional certificates are proved at author standing.
[[theory/models_computation/pair_trace/L6015_noncontracting_source_order/_index|Universal source order remains open]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order|construction page]]
states why completing nearby glides in each tested case supplies no
termination theorem for an arbitrary NE source.
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|Completion and known-gain comparisons]]
also cover the 39-symbol fixture with only 39 original bits
fixed; that stronger certificate does not assume its later dip.
