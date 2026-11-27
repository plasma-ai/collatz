---
name: theory/models_computation/pair_trace/L6017_dense_run_source_order
desc: "A shift-five potential proves source order throughout every realized concatenation of odd runs of length at least two separated by single even steps."
tags: []
sources: []
id: L6017
statement: |
  For the positive shortcut 3x+1 map, let a positive integer n
  realize a finite word w=(1^(d_1) 0)...(1^(d_r) 0), where r>=1
  and every integer d_i>=2. Put A_t=3^O_t/2^t, where O_t
  counts odd steps, and let kappa(x) be the maximum clock
  over all actual positive integer heads into x.
  At every prefix time 0<=t<=|w|,
  A_t>=1, (T^t(n)+5)/A_t<=n+5, and there is a positive
  source y<=n of a head attaining kappa(T^t(n)).
  The same conclusions hold on a prefix ending within the
  next odd run of length at least two.
status: proved
tier: 0
depends_on: [L6008, L6012, L6016]
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6017_dense_run_source_order

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6017_dense_run_source_order/_proof|_proof]]: A nonpositive block charge leaves one larger odd candidate, whose only possible improving head cannot meet the original trajectory.

[[theory/models_computation/pair_trace/L6017_dense_run_source_order/evidence/_index|evidence/]]: Exact variable-run and periodic integer replays test the potential, the sole larger candidate, and the plus-five control.

***

The [proof](_proof.md) allows varying run lengths and all inverse
head counts and lengths. It bounds possible sources of an
attaining head, without constructing a strict gain.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008 supplies an attained maximum]].
[[theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_index|L6012 excludes contracting prefixes of attaining heads]].
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|L6016 supplies the shifted source ceiling]].

## Verification

Author-recorded, tier 0; no independent examination or Lean proof.
The [evidence](evidence/_index.md) replays varying-run integer
fixtures, the single remaining possible larger head, periodic
closed forms, and the \(5x+1\) comparison control.

## Roadmap

The comparison is proved for the stated language. It does not show
that every positive integer eventually leaves that language.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|A first gain and the treatment of singleton odd runs remain separate construction problems]].
