---
name: theory/models_computation/recursive_capture/L5857_separated_run_no_gain
desc: "A separated second-run replacement cannot gain the ternary factors needed by the monomial finish."
tags: []
sources: []
id: L5857
statement: |
  In w coordinates let E(0)=F(0)>0 and normalize away initial o
  loops at zero. Consider B_s=u o^s E and D_s=J o^(s+t) F, for all s
  with s>=0 and s+t>=0, with J a nonempty reduced zero head. If
  B_s(0)=D_s(0) identically in s, put d=a_E-a_F and v=d-t.
  Then v>=0, J(0)=3^v*2^(d-v-2), and
  a_D-a_B=a_J-v-1<=0. Equality only splits the same odd run:
  J=u o^v, d=0 and E=F. Thus this separated replacement cannot
  supply a negative outer deficit a_B-a_D; L5853 excludes its paying
  monomial finish. This does not exclude every two-run recursive construction.
status: proved
tier: 0
depends_on: ["L5843", "L5853"]
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T05:02:06Z
---

# theory/models_computation/recursive_capture/L5857_separated_run_no_gain

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5857_separated_run_no_gain/_proof|_proof]]: Exact argument and scope for L5857.

[[theory/models_computation/recursive_capture/L5857_separated_run_no_gain/evidence/_index|evidence/]]: Executable author checks for L5857.

***

The [proof](_proof.md) supplies the exact argument. Standing is
author-recorded, tier 0; no independent review or formal verification is claimed.

This rules out the specified separated recursion. It leaves coupled transitions carrying the actual cofactor and original index available for further construction.

The [[research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/_index|recursive construction]] distinguishes this
result from universal capture and outer termination. The
[[theory/models_computation/recursive_capture/L5857_separated_run_no_gain/evidence/_index|executable evidence]] states its exact finite domains.

## Roadmap

The stated result has no remaining author proof gap. The outer capture
construction remains open; this result supplies only the interface stated above.
