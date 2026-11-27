---
name: theory/g0_cycles/L2687_periodic_minimum_carry
desc: "The periodic minimum of the paired source gives exact full-U and joint-integrality entry tests and a periodic target-carry equation."
tags: []
sources: []
id: L2687
statement: |
  Let e be a primitive positive exponent word of length 2t and sum 2a,
  with D=2^a-3^t>0. Its closed rational unit source has phases x_i,
  h_i=sum_(j=i)^(i+t-1)e_j-a, ell_i=max(-h_i,0), r_i=max(h_i,0),
  H_i=abs(h_i), alpha_i=e_i-ell_(i+1)+ell_i,
  P_i=2^ell_i*x_i, Q_i=2^r_i*x_(i+t), S_i=P_i+Q_i, U_i=P_i-Q_i.
  Put B_i=min(P_i,Q_i), C_i=max(P_i,Q_i), periodically modulo t,
  L_i=2^alpha_i*B_(i+1)-3B_i and J_i=2^alpha_i*C_(i+1)-3C_i.
  Then 1<=L_i,J_i<=2^H_i, J_i=1+2^H_i-L_i. At a U sign crossing,
  L_i=1+3*abs(U_i); elsewhere L_i is a source boundary forcing.
  For A_i=sum_(j<i)alpha_j and c_i=3^(t-1-i)*2^A_i,
  N_B=sum c_i*L_i=D*B_0 is integral iff every U_i is integral;
  N_B belongs to D*Z iff every x_i is an ordinary integer.
  For an ordinary unit source, R=B+k satisfies the periodic target
  recurrence 2^alpha_i*R_(i+1)=3R_i+2^q_i iff
  2^alpha_i*k_(i+1)-3k_i=2^q_i-L_i with k_t=k_0.
  Its telescoped equation is D*k_0=N(q)-N_B, N(q)=sum c_i*2^q_i.
  No legal periodic q has N(q)=N_B or N(q)=D*C_0.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2687_periodic_minimum_carry

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2687_periodic_minimum_carry/_proof|_proof]]: The periodic minimum of the paired source gives exact full-U and joint-integrality entry tests and a periodic target-carry equation.

***

The [proof](_proof.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** This is an exact reduction and a fixed-numerator obstruction. It supplies no half-target existence theorem.

From the repository root run the shared exact checks:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage and
separates general mathematical arguments from finite witness verification.

## Roadmap

The carry acceptance step remains open. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/periodic_correction|The correction attempts]] retain the two source input gates and record precisely which finite selection rules fail.
