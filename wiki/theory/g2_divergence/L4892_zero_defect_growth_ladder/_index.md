---
name: theory/g2_divergence/L4892_zero_defect_growth_ladder
title: "Zero-defect growth ladders and actual last exits"
desc: "Positive lower exponential growth supplies cofinal bounded carry; the slow branch has long actual windows of bounded multiplier."
tags: []
sources: []
id: L4892
statement: |
  For shortcut 3x+1 let n>=3 be an odd divergent ordinary integer and
  h=(n-1)/2, X_t=T^(t+1)n, Y_t=T^t h. Write
  a_t=s_n(t+1)-s_h(t), p_t=3^max(a_t,0), q_t=3^max(-a_t,0),
  c_t=q_t(X_t+1)-p_t(Y_t+1), G_t=3^(s_n(t+1)-1)/2^t.
  Suppose |a_t|<=K eventually for a fixed nonnegative integer K and
  Delta=lim c_t/(q_t G_t)=0. For every
  0<delta<liminf_t log(G_t)/t, there are cofinal clocks t with
  |c_t|<=(3^(3K)+3^K)/(1-exp(-delta)). Consequently, conditional
  on precisely the rational Subspace Theorem premise of L4864 used
  by L4884, a least divergent H2 n satisfying these hypotheses must
  have liminf log(G_t)/t=0, equivalently liminf s_n(u)/u=log2/log3.
  Independently, on any actual path with G_t->infinity and that slow
  limit, the complete-future last exits r_j=max{t:G_t<=2^j} exist for
  all sufficiently large j, increase strictly, have unbounded gaps,
  and satisfy 4/3<G_(r_(j+1))/G_(r_j)<3.
  No completion equality, bounded signed return height, quiet-cut or
  same-lag alignment of these exits, or ordinary descent is asserted.
status: proved
tier: 0
depends_on: [L4873, L4880, L4884, L4887]
created: 2026-10-28T11:40:00Z
updated: 2026-10-28T11:52:23Z
---

# Zero-defect growth ladders and actual last exits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4892_zero_defect_growth_ladder/_proof|_proof]]: Geometric tail bounds at cofinal clocks, with the phase premise and remaining slow branch explicit.

[[theory/g2_divergence/L4892_zero_defect_growth_ladder/boundaries|boundaries]]: Average growth is not a near-unit multiplier, and exact two-window subtraction keeps unequal prefixes and endpoint carries.

[[theory/g2_divergence/L4892_zero_defect_growth_ladder/evidence/_index|evidence/]]: Exact finite feedback windows, unequal-prefix subtraction, complete ordinary histories and native controls.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md) gives the
bounded-carry supplier and the actual last-exit selector. The least-H2
consequence retains the separate phase premise; this is no proof of L528.

**Dependency roles.**
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|Bounded-lag divergence transfer]]
makes h divergent. [[theory/g2_divergence/L4880_completed_signed_quiet_returns/_index|Ordinary completion]]
supplies the exact signed-potential identity and G tending to infinity.
[[theory/g2_divergence/L4884_returning_carry_h2_transport/_index|Returning-carry transport]]
consumes cofinal bounded carry, with exactly the rational Subspace Theorem
premise of L4864. [[theory/g2_divergence/L4887_bounded_lag_formal_carry_controls/_index|The formal feedback control]]
supplies the slow formal counterexample to a rate-only potential bound,
used in the [scope tests](boundaries.md); it is no ordinary-source premise.

## Roadmap

The stated lemma is proved at author standing. On its remaining slow
branch, [original-prefix subtraction](boundaries.md) retains unequal
entries and endpoint carries. A bound on the entire signed numerator
using the actual H1 companion remains open. Delta!=0 and every
unbounded-lag branch remain separate in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|whole argument]].

## How to verify

Read the proof and run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4892_zero_defect_growth_ladder/evidence/main.py

The [evidence description](evidence/_index.md) distinguishes the analytic
last-exit assertion from its finite-horizon diagnostics.
