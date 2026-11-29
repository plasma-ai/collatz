---
name: theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay
desc: "Revealing any quarter-horizon prefix preserves exponential decay of the killed fair reference at each fixed original time."
tags: []
sources: []
id: L7000
statement: |
  Let T(x)=x/2 for even positive integers and (3x+1)/2 for odd ones.
  Fix N=2^k, k>=1, I_N={N+1,...,2N}, t>=0, x_u(m)=T^u(m), and
  tau_m=min{u>=1:x_u(m)<m}, with infinity allowed. Define
  p_0(x,m)=1_(x>=m) and p_(l+1)(x,m)=1_(x>=m)*
  (p_l(x/2,m)+p_l((3x+1)/2,m))/2 on rational x.
  For every L>=1 choose, separately for each m with tau_m>t, an integer
  j_m(L) in [0,floor(L/4)]. Put
  M(t,L)=sum_(m in I_N,tau_m>t) 1_(tau_m>t+j_m(L))*
  p_(L-j_m(L))(x_(t+j_m(L))(m),m).
  There exist finite C_(N,t)>0 and rho_N in (0,1), independent of L
  and all these choices, such that M(t,L)<=C_(N,t)*rho_N^L.
  No assertion of a bound on C_(N,t) uniform in t is made.
status: proved
tier: 0
lean: Collatz.L7000.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7000_quarter_horizon_reference_decay/_proof|_proof]]: A high-height passage estimate followed by fixed-height killing controls every allowed revealed height.

***

The choices may depend on the horizon and each actual trajectory. They
need not be stopping times. The decay is uniform over these choices at
fixed N and t; it does not require that an actual start descends.

This supplies the decay part of the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/adaptive_revelation/_index|adaptive first-return comparison]].
It supplies no bound on the actual signed defect.

## Verification

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L7000.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide); no `Fidelity.lean` pins and no independent
whole-statement fidelity audit of it are retained, so the tier stays as
recorded. The linked research owner's `evidence/main.py`
checks the exact drift margin and finite reference enclosures; the
infinite-horizon assertion is proved analytically, not inferred from
those computations.

## Roadmap

The stated uniform decay is proved at author standing. The signed
arithmetic estimate remains separate.
