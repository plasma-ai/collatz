---
name: theory/models_computation/pair_trace/L9186_matched_power_trace_limits
desc: "Matched powers preserve the original trace while exposing exact closure failures."
tags: []
sources: []
id: L9186
statement: |
  For 1<p<2 and integer k>=1 let b=2^p, Z_p=3^(p-1)/(b-1), and nu_(p,k) be the exact
  chronological law with P(a)=(b-1)b^(-a). Then the same-source traces
  obey H_(2,k)<=H_(p,k)=q*Z_p^k*sum_r nu_(p,k)(r)*K_(p,q)(a_r),
  where q=3^k and K_(p,q)(a)=sum_(j>=0)(a+2q*j)^(-p).
  The head through ceil((k*q*Z_p^k)^(1/p)) misses at most
  1/k+zeta(p)/(2^p*(2^p-1)^k), and retains each fixed source eventually.
  At L6000/L7552 scope its vanishing is equivalent to no divergent orbit.
  For p=log_2(5/2), Z_p<1 and input entropy exceeds log 3, but positive
  cumulative domination by the uniform law fails at k=3,x<=17, with
  exact excess 337616967/141285074203. The scalar kernel sublevel
  q*sum sigma*K<=H_(p,0) is not invariant for arbitrary periodic laws:
  a two-atom law on 101 and 4373 at q=2187 gives a counterexample.
  That auxiliary law is not asserted reachable from nu_0.
status: proved
tier: 0
depends_on: [L9184, L9185, L6000, L7552]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:30:52Z
---

# theory/models_computation/pair_trace/L9186_matched_power_trace_limits

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L9186_matched_power_trace_limits/_proof|_proof]]: Complete argument and precise scope for L9186.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L9184_squared_clock_affine_law/_index|L9184 supplies the exact squared law and its full-conductor guards]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion on divergent fixed sources at its recorded scope]]; [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 identifies the original surviving trace and local vanishing]].

## Verification

The [[theory/models_computation/pair_trace/L9185_positive_folded_trace_head/_index|positive folding in L9185 supplies the dyadic boundary comparison used with the auxiliary trace]].

Read the proof with its exact scope. The [[research/spine_potential/reachable_pair_potential/trace_laws/evidence/_index|shared evidence retains the complete reproduction command and witnesses]]. Finite diagnostics do not supply an asymptotic estimate.

## Roadmap

The stated result is closed at author standing. The [[research/spine_potential/reachable_pair_potential/trace_laws/_index|positive-law construction retains the open reachable weighted-excursion estimate]]. L529 remains open.
