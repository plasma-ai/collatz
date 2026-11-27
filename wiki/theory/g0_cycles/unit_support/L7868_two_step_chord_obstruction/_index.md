---
name: theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction
desc: |
  Two consecutive positive unit steps cannot have a proper accepted endpoint-gcd chord for any odd multiplier.
tags: []
sources: []
id: L7868
statement: |
  Let m>=3 be odd and let positive odd integers N,X,Y satisfy
  m*N+1=2^a*X and m*X+1=2^b*Y with a,b>=1. If g=gcd(N,Y)>1,
  there is no e>=1 such that m*(N/g)+1=2^e*(Y/g).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:45:39Z
---

# theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7868_two_step_chord_obstruction/_proof|_proof]]: Author proof with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
has not been independently reviewed. This intermediate proposition does
not establish the cycle-specific supplier needed for cycle exclusion.



**How to verify.** Read the proof and run the shared
[exact evidence](../L7867_accepted_loop_descent/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7867_accepted_loop_descent/evidence/main.py

The computation checks explicit witnesses and declared finite domains.
Universal assertions rest on the written argument.

## Roadmap

The stated proposition is proved at author standing. Its role, the
controls and the remaining forcing gap are in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/signature_budget|the signature-budget and accepted-loop analysis]].
