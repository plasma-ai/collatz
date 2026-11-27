---
name: theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound
desc: "A normalized carry bound of five on every tight pre-contraction prefix is refuted by source 183067; a bound of three in residue one modulo six also fails."
tags: []
sources: []
id: L6014
statement: |
  For the positive shortcut 3x+1 map, let x_t=T^t(n),
  A_t=3^O_t/2^t, L_t=x_t/A_t and S(n)=min{t>=1:A_t<1}.
  Let kappa be the actual positive-source maximum of L6008.
  For every odd positive integer n with finite S(n), if
  kappa(x_t)=A_t for every 0<=t<S(n), then L_t-n<=5
  for every 0<=t<S(n).
status: refuted
tier: 0
depends_on: [L6008]
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:20:19Z
---

# theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_refutation|_refutation]]: Complete finite positive-source pools certify tight prefixes with normalized carry above the proposed thresholds.

[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/evidence/_index|evidence/]]: All candidate positive-source glides are completed and compared exactly with the tight prefixes of 19567 and 183067.

***

The source \(n=183067\) has \(S(n)=92\), is tight at every
pre-contraction endpoint, and has normalized carry exceeding five.
The [refutation](_refutation.md) and [exact evidence](evidence/_index.md)
certify all possible improving attainers, across all inverse lengths.

**Dependency role.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 reduces any improving maximum to an attained noncontracting head]].
The finite pool is then completed to its first coefficient
contractions; no unproved convergence statement is used.

## Verification

Author-recorded refutation, tier 0, without independent review or
formalization. The evidence checks every source in \(1,\ldots,183072\).
It also checks the separate threshold-three example at 19567.

## Roadmap

The displayed finite-prefix assertion is false. This does not refute
an infinite-NE-only bound, a larger universal constant, or
[[theory/models_computation/pair_trace/L6015_noncontracting_source_order/_index|source order]].
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order|construction page]]
retains the failed implication from a small carry threshold to a
forced gain.
