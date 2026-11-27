---
name: theory/models_computation/pair_trace/L6029_five_map_tight_prefix
desc: "The five-map source seven is noncontracting and has no better incoming head through 20000 actual steps, with an explicitly conditional infinite extension."
tags: []
sources: []
id: L6029
statement: |
  For T_5(n)=n/2 on even n and (5n+1)/2 on odd n, let
  x_t=T_5^t(7), A_t=5^O_t/2^t and L_t=x_t/A_t. Through t=20000
  the values are distinct, A_t>1 for every t>=1, and the unique
  minimum positive-time clock is A_2=5/4. There are 9950 odd steps,
  x_20000 has 936 decimal digits, and
  75158/10000<L_20000<75159/10000. At every listed endpoint,
  every actual positive integer incoming head, of any length, has
  relative clock at most one, and no equal-clock head has source<7.
  If the orbit is unbounded and its completion is less than 8,
  the same tightness holds at all times. The infinite hypotheses
  are not proved.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6029_five_map_tight_prefix

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/_proof|_proof]]: A closed smaller-source pool and positive-cycle attenuation exclude every incoming length at each exactly checked endpoint.

[[theory/models_computation/pair_trace/L6029_five_map_tight_prefix/evidence/_index|evidence/]]: Exact 20000-step five-map control and complete smaller-source cycle pool.

***

The [argument](_proof.md) turns a finite exact orbit check into
an all-head statement at each checked endpoint by bounding the
possible positive sources. It does not turn 20000 steps into
unboundedness or bound the uncomputed completion tail.

This is a control for source-supply arguments. Positive integrality,
bounded physical height and generic carry identities do not alone
distinguish the three-map from this finite five-map example.
Specialized three-map guards and quantitative count estimates still
need their own transfer audit.

## Roadmap

The finite statement and the conditional implication are proved.
Unboundedness and completion below eight for the five-map source
seven remain unproved here.

## Verification

Author-recorded, tier 0. No independent review or Lean proof is asserted.
The [executable evidence](evidence/_index.md) states its finite scope;
universal conclusions use the written argument.
