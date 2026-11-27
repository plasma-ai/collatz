---
name: theory/g2_divergence/L4873_half_source_valuation_locking
title: "Bounded lag and shifted-carry valuation transfer the complete envelope"
desc: "An actual half-source pair with bounded lag and bounded nonzero shifted-carry valuation transfers H2 with an explicit loss; bounded lag alone transfers divergence."
tags: []
sources: []
id: L4873
statement: |
  For shortcut 3x+1 and an odd ordinary n>=3, put h=(n-1)/2,
  X_t=T^(t+1)(n), Y_t=T^t(h), a_t=s_n(t+1)-s_h(t),
  p_t=3^max(a_t,0), q_t=3^max(-a_t,0),
  c_t=q_t(X_t+1)-p_t(Y_t+1), and
  D_z(t)=sup_(u>=0)[3 v2(T^(t+u)(z)+1)-2u].
  Suppose |a_t|<=K for all t>=t0, where K is a nonnegative integer.
  If v2(c_t)<=H whenever t>=t0 and c_t!=0, for a nonnegative integer H,
  then D_h(t)<=D_n(t+1)+5[(2K+1)H+2K] for every t>=t0.
  Under the bounded-lag hypothesis alone, divergence of n implies
  divergence of h. Consequently the two bounds transfer divergent H2
  from n to the same smaller positive ordinary source h.
status: proved
tier: 0
lean: Collatz.L4873.claim
depends_on: [L4506]
created: 2026-10-27T21:15:00Z
updated: 2026-11-23T20:33:20Z
---

# Bounded lag and shifted-carry valuation transfer the complete envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4873_half_source_valuation_locking/_proof|_proof]]: Exact carry transitions bound the delay before a common odd run; a positive-cycle contraction separately transfers divergence.

***

**Standing.** Author-recorded conditional theorem. The uniform valuation
bound is a hypothesis, not a result about an arbitrary divergent source.
No independent verification or L528 proof is claimed. The declaration named
in the `lean:` field, `Collatz.L4873.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506]]
is used only to interpret a cofinally bounded complete depth envelope as
H2. The [proof](_proof.md) derives the arithmetic and divergence statements
directly. The Lean proof imports L4506's modules
for this H2 interpretation and for the finiteness of the envelope. The [[theory/g2_divergence/L4874_half_source_normalized_price/_index|open normalized-price estimate]]
would supply the valuation bound on a bounded-lag tail. It is not a premise
asserted as established here.

## Roadmap

The conditional theorem is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|source-carry continuation]]
separates its open valuation supplier from the unbounded-lag branches.

## How to verify

Read the [locking proof and control discussion](_proof.md). The exact
counterexamples to proposed valuation suppliers are replayed by
[[theory/g2_divergence/L4874_half_source_normalized_price/evidence/_index|the normalized-price evidence]].
Bounded lag with unbounded nonzero valuations, unbounded recurrent lags,
and both escaping-lag branches remain outside this theorem.
