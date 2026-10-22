---
name: theory/g0_cycles/L934_inverse_rate_basin_stopping_time
desc: |
  The positive inverse decay rate can only fall along a forward orbit.
  At the root one it is a logarithmic bound on total odd stopping
  times, so a strict inverse rate at every positive root, as the cycle
  consumer states it, implies such a bound with constant below 600000.
tags: []
sources: []
id: L934
statement: |
  Let U(z)=(3z+1)/2^(v_2(3z+1)) on positive odd integers and, for u>0,
  T_u f(n)=sum_{a>=1, 3 divides 2^a n-1} (3/2^a)^u f((2^a n-1)/3). For a
  positive odd z whose U-orbit reaches one let tau(z) be the least k>=0
  with U^k(z)=1. (a) For every u>0, positive odd n and m>=0,
  T_u^m 1(n)<=(2^a/3)^u T_u^(m+1) 1(U(n)), where a=v_2(3n+1).
  (b) If u>0, d>0, C<infinity and T_u^m 1(1)<=C e^(-dm) for every m>=0,
  then for every K>u/d there is B<infinity with tau(z)<=K ln z+B for every
  positive odd z whose U-orbit reaches one. (c) Conversely, if
  0<K<600000, B<infinity and tau(z)<=K ln z+B for every positive odd z
  whose U-orbit reaches one, then for every u>600000/(600000-K) and every
  d with u/600000<d<min((u-1)/K, u ln(4/3)) there are finite C(n) with
  T_u^m 1(n)<=C(n)e^(-dm) for every positive odd n whose U-orbit reaches
  one and every m>=0. (d) Consequently, if for some u>0 and d>u/600000
  there are finite C(n) with T_u^m 1(n)<=C(n)e^(-dm) for every positive
  odd n and every m>=0, then there are K<600000 and B<infinity with
  tau(z)<=K ln z+B for every positive odd z whose U-orbit reaches one,
  and L526 holds.
status: proved
tier: 0
depends_on: [L933]
created: 2026-10-21T11:35:38Z
updated: 2026-10-21T11:42:20Z
---

# theory/g0_cycles/L934_inverse_rate_basin_stopping_time

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_proof|_proof]]: Each root is a child of its forward image, so inverse rates fall
along orbits. First arrivals at one telescope to reciprocal starting
values, which turns a rate at one into a logarithmic stopping-time
bound and back.

[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence/_index|evidence/]]: The child relation behind rate monotonicity, the exact factorization of
depth weights at the root one along actual trajectories, and the
parameter intervals of the converse.

***

**Scope.** As in L933, every actual positive integer inverse branch,
every exponent and every length is retained, and the constants
`C(n)` are arbitrary finite numbers. The stopping-time bounds concern
only integers whose orbit is known to reach one; no orbit is assumed
to reach one. Part (d) concerns the strict rate at every positive odd
root, including one and the other verified roots.

**Standing.** Plasma AI author work at tier 0, without independent
verification. The proofs are analytic, apart from L933's finite entry
check used in (d). None of the rates or stopping-time bounds is
asserted.

**Dependency roles.**
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933
supplies the path identity, the polynomial bound on the positivity
product along distinct values, and the implication from a strict rate
outside its verified set to L526]]: (b) applies the first two to first
arrivals at one, and (d) applies the last.

**Significance.** The full-cycle consumer of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|nonlinear
inverse sketch]] and the fixed-endpoint transfer of
[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_index|L908]]
state their strict inverse premise at every positive odd root. Part
(d) shows that this premise contains a logarithmic bound on the total
odd stopping time of every integer that reaches one, with constant
below `600000`, in addition to L526. By (a) and (c), within the basin
of one the premise is equivalent to such a bound. Since the shortcut
stopping time of an odd `z` is its first-arrival exponent sum, which
the path identity puts within `O(log tau(z))` of
`tau(z)log_2 3+log_2 z`, the bound is a finite upper bound on the
stopping constant `gamma` that
[[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias and
Weiss define as the upper limit of the depth over the logarithm of the
least label in the backward tree of one]]: `K<600000` gives
`gamma<=600000 log_2 3+1/ln 2`, about `950979`. That card records only
lower bounds on `gamma` as theorems about the map, with the model value
`41.677647` as their Conjecture 1, and the
[[../library/applegate_lagarias_2003_total_stopping_time/theorem_1_1|Applegate-Lagarias
lower bound, giving infinitely many convergent inputs whose total
shortcut stopping time is at least 6.14 times their logarithm]], also
bounds the constant only from below. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|positive
inverse gain sketch]] uses this to assess its hard link.

**How to verify.** Read the [proof](_proof.md), then run the
[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence/_index|evidence
entry point]] from the repository root with
`uv run --no-sync python wiki/theory/g0_cycles/L934_inverse_rate_basin_stopping_time/evidence/main.py`.
It checks the child relation used in (a) and the exact factorization of
depth-`m` weights at the root one used in (c) on every odd start at
most `100001`, and the parameter intervals of (c) and (d) in exact
rational arithmetic.

## Roadmap

The implications are proved at author standing. No upper bound on
the stopping constant is held in the corpus, and these implications do
not supply one.
