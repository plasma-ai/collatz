---
name: theory/models_computation/pair_trace/L6015_noncontracting_source_order
desc: "Open source-order comparison: before the first coefficient contraction, some maximum-clock actual joining head starts at or below the original positive source."
tags: []
sources: []
id: L6015
statement: |
  For every positive integer n under shortcut 3x+1, write
  x_t=T^t(n), A_t=3^O_t/2^t and S(n)=min{t>=1:A_t<1},
  with infinity allowed. At every 0<=t<S(n), there are
  a positive integer y<=n and an integer M>=0 with T^M(y)=x_t
  whose homogeneous clock 3^P/2^M equals kappa(x_t), the
  supremum over all actual positive integer joining heads.
status: open
depends_on: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6015_noncontracting_source_order

[[theory/models_computation/pair_trace/_index|..]]

***

This is an existence assertion for an attaining source at most \(n\).
It does not assert uniqueness, exclude every larger gaining head,
or assert a strict gain over the original clock \(A_t\).
No relation strictly weaker than the Collatz conjecture has been
established for it.

[[theory/models_computation/pair_trace/L6013_source_order_certificates/_index|Carry and binary-progression certificates]]
prove specified cases across all inverse lengths.
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|Completion and known-gain comparisons]]
cover the entire stated 39-bit progression of the shorter-word witness.
[[theory/models_computation/pair_trace/L6017_dense_run_source_order/_index|The dense-run potential]]
covers every realized concatenation of odd runs of length at
least two separated by single even steps.
[[theory/models_computation/pair_trace/L6014_tight_prefix_carry_bound/_index|Tight large-carry counterexamples]]
prevent replacing the remaining comparison by a small carry bound.

## Verification

Open. Exact finite tests and the proved conditional certificates
do not establish the universal statement. A positive rational
larger-source gain refutes a stronger comparison without ordinary
integrality; it does not refute this integer maximum assertion.

## Roadmap

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_order|source-conditioned construction]]
asks for an actual carry exchange or an exclusion of the entire
competing head when the sufficient carry inequalities are
inconclusive. Even a proof of the statement leaves the independent
obligation to force a strict gain on a tight minimum-completion
representative.
[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_index|The original-horizon alternative]]
and
[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_index|the twice-bit-length forward policy]]
are false at their stated scopes. Neither refutes this source-order
statement or a joint original-and-side construction.
