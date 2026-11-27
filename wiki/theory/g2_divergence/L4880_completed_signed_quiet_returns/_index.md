---
name: theory/g2_divergence/L4880_completed_signed_quiet_returns
title: "Completed half-source carries and signed quiet returns"
desc: "Exact completion and mass identities, and a conditional quiet-cut consumer using bounded signed return centers."
tags: []
sources: []
id: L4880
statement: |
  For shortcut 3x+1, let n>=3 be odd, h=(n-1)/2, Z_t=T^(t+1)(n)+1,
  U_t=T^t(h)+1, a_t=s_n(t+1)-s_h(t), q_t=3^max(-a_t,0),
  p_t=3^max(a_t,0), c_t=q_t Z_t-p_t U_t, and G_t=3^eZ_t/2^t,
  where eZ_t counts odd steps of T(n) before t. For tau(z)=3z/2
  at even z and (z+1)/2 at odd z, put F(z)=sum_(j>=0,tau^j(z) odd)
  2^j/3^e_j(z). If both ordinary sources diverge, F is finite on their
  tails, G_t tends to infinity, and, with M=(n+1)/2,
  Delta=F(3M)-3F(M)=(3/2)(Lambda(n)-2Lambda(h)), where
  Lambda(x)=lim (T^t(x)+1)/(3^s_x(t)/2^t), one has
  c_t/q_t=G_t Delta+3^a_t F(U_t)-F(Z_t) and c_t/(q_t G_t)->Delta.
  Also sum_(j>=0)2^j/3^e_j(z)=3+4F(z) on every divergent ordinary tail.
  Suppose n is divergent H2 and |a_t|<=K eventually. There exist cofinal
  actual cuts t_i at one lag A with D_n(t_i+1)<=W for one finite W and
  lambda_i=G_(t_(i+1))/G_(t_i)>=2. Let theta_i be the exact center of
  the actual equal-weight carry return between these cuts, as in L4882.
  If |theta_i|<=B for a finite B and Delta=0, then |c_(t_i)|<=B.
  Conditional on exactly the rational Subspace Theorem premise of L4864,
  the same ordinary h<n is then divergent H2. Conversely, bounded carry
  at such cuts bounds their centers by three times the carry bound.
  No source-specific completion equality or bounded-center selection is asserted.
status: proved
tier: 0
depends_on: [L6000, L4873, L4506, L4878, L4882]
created: 2026-10-28T01:00:00Z
updated: 2026-10-28T01:16:09Z
---

# Completed half-source carries and signed quiet returns

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/_proof|_proof]]: Finite prefix cancellation, ordinary completion, total mass and a convex combination of actual signed return centers.

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/analysis|analysis]]: The conditional growth-ladder lemma, fixed normalized exponent pairs and the missing variable-offset rate.

[[theory/g2_divergence/L4880_completed_signed_quiet_returns/evidence/_index|evidence/]]: Exact finite identities and actual signed renewal controls, its exact domain and finite limitations.

***

**Standing.** Author-recorded, tier 0. The completed identities and
signed renewal implication are elementary once the ordinary reciprocal
estimate is available. The final H2 transfer remains conditional on the
exact premise of L4864 consumed by L4878; this is not a proof of L528.

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|The distinct-prefix reciprocal bound]]
supplies finite normalized completions on ordinary divergent sources.
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|Bounded-lag divergence transfer]]
makes the fixed half-source divergent in the stated branch.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|The complete-envelope criterion]]
supplies cofinal input quiet cuts.
[[theory/g2_divergence/L4882_actual_return_center_correction/_index|Actual return centers]] supplies their exact affine recurrence.
[[theory/g2_divergence/L4878_quiet_cut_carry_transport/_index|The conditional one-cut consumer]]
then turns bounded quiet carry into H2 of that same half-source.

Read the [proof](_proof.md) and the [supporting scope distinctions](analysis.md).
[[theory/g2_divergence/L4881_signed_quiet_mass_separation/_index|A fully coupled formal construction]] shows why an absolute
forward-mass condition cannot replace signed cancellation as an equivalence.

## Roadmap

The stated conditional theorem is proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|original-source continuation]] must still select Delta=0
and bounded signed centers on one actual quiet subsequence, or find a
different paid operation. The two conditions are separate. Unbounded
recurrent lag and both escaping branches remain outside this theorem.

## How to verify

Read the complete argument and run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4880_completed_signed_quiet_returns/evidence/main.py`.
The finite checks replay ordinary inputs, both lag signs, complete
depth scores and finite telescoping identities. They do not prove any
infinite ordinary selection theorem or independently review the proof.
