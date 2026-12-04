---
name: theory/models_computation/L9648_full_conductor_phase_transport
desc: "Two Farey phase jumps detect full numerator divisibility even when length and weight have a common divisor."
tags: []
sources: []
id: L9648
statement: |
  For a positive exponent word of length K and weight A, write
  K=gk and A=ga with gcd(k,a)=1 and retain D=2^A-3^K with |D|>1.
  Choose k a'-k'a=1, 0<=k'<k. Over Z/|D| let tau=2^a 3^(-k)
  and omega=2^a' 3^(-k'). The phase polynomial P and reduced jumps
  J_0=(X-1)P and J_1=(XY-1)P in the proof retain every prefix of the
  one complete word and every phase modulo g. Its original numerator rho_0
  satisfies two explicit transfer identities with coprime multipliers
  d'=2^a'-3^k' and d''=2^(a'+a)-3^(k'+k). Consequently D divides rho_0
  if and only if J_0(omega,tau)=J_1(omega,tau)=0 modulo |D|.
  For coprime K,A this reduces to one unit-multiplier jump. Christoffel
  words have unit jump; in the positive-conductor range K<A<2K the proof
  gives an even-sum literal residual of support at most three, with explicit
  mass and height costs. No nonvanishing claim for arbitrary words is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T11:01:12Z
---

# theory/models_computation/L9648_full_conductor_phase_transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9648_full_conductor_phase_transport/_proof|_proof]]: Exact argument, hypotheses, costs and limits.

***

The [proof](_proof.md) gives the full scope, exact arithmetic and limitations.

## Standing and verification

Author-recorded proof, tier 0. No independent examination or Lean construction
is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|shared exact evidence]]
recomputes the stated finite tests from retained inputs; these tests do not
replace the unbounded written argument. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/main.py
```

## Roadmap

The stated result is proved at author standing. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/_index|closure-arithmetic sketch]] retains the exact ordinary-cycle
gap and does not infer L526 from this result.
