---
name: theory/models_computation/pair_trace/L7782_coalesced_period_pressure
desc: "Complete ternary periods of maximal inverse heights have a strict exponential pressure gain below the fair numerator seven."
tags: []
sources: []
id: L7782
statement: |
  For h_n(x)=max{o_n(m):m>=1,T^n(m)=x} in the positive shortcut
  Collatz map, let R_n(v)=sum_{r=1}^{3^n}v^{h_n(r)}.
  For every n>=0 and v>=1,
  R_n(v)<=(3+v)^n and
  R_n(v)<=(1-1/v)(3+v)^n+3^n/v.
  In particular, with rho=3(67/25)^{6/7}<7,
  P_n=R_n(4)<=rho^n for every n>=0.
status: proved
tier: 0
depends_on: [L7781]
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7782_coalesced_period_pressure

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7782_coalesced_period_pressure/_proof|_proof]]: Complete ternary periods of maximal inverse heights have a strict exponential pressure gain below the fair numerator seven.

***

The [proof](_proof.md) combines word congruence counts, a collision floor,
and a concavity estimate. It controls complete periods, not arbitrary
initial windows inside them. Author-recorded, tier 0; no independent review
is asserted.

**Dependency roles.**
[[theory/models_computation/pair_trace/L7781_coalesced_endpoint_transport/_index|L7781 supplies the literal inverse recurrence and its full ternary period]].
The [[research/spine_potential/fixed_source_phase_discrepancy/phase_pressure|phase expansion]]
shows exactly which signed boundary remains outside this pressure estimate.

## Verification

The [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
checks the integer constants and the complete-period identities at the
declared finite depths. The all-depth bound follows from the written argument.

## Roadmap

The period-pressure statement is closed. It supplies no sign for the
ordered phase error in a small initial window.
