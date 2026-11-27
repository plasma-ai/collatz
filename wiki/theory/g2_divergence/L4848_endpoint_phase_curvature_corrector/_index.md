---
name: theory/g2_divergence/L4848_endpoint_phase_curvature_corrector
title: "An endpoint weight with a bounded logarithmic corrector"
desc: "A uniformly convergent endpoint expansion, positive rational weight approximation and bounded potential corrector retain the exact terminal curvature."
tags: []
sources: []
id: L4848
statement: |
  On the normalized two-torus let F_N=sum_(t<N)s^t u^(x_t),
  m_N=s^N u^(x_N), Y_N=|F_N|^2, for any integer sequence x_t
  and nonnegative integer N. All scalar inequalities below have
  real y,z>=0 and integer J>=0. Put
  D(y)=sqrt(y^2+4), alpha(y)=2/(y+2+D(y)),
  beta_N=alpha(Y_N) conjugate(F_N), and
  Phi(y)=(y-D(y)+2)/2+log((D(y)+2)/4).
  Then 1+|F_N+m_N|^2=alpha(Y_N)^-1 |1+m_N beta_N|^2,
  |beta_N|<=sqrt(2)-1, and the endpoint logarithm has an
  absolutely uniform harmonic expansion. Truncating it after
  H_N=2ceil(log_2(N+1))+6 has total error at most1/16 over all N.
  With C_j=binom(2j,j)/(j+1), the rational sums
  alpha_J(y)=sum_(j=0)^J C_j y^j/(y+2)^(2j+1) satisfy
  0<=alpha-alpha_J<=2^-J/(y+2).
  Moreover 0<=log(1+y)-Phi(y)<=log4-1 and Phi'=alpha.
  Define B_Phi(y,z)=Phi(y)+alpha(y)(z-y)-Phi(z)>=0,
  P_N=integral Phi(Y_N), A_N=integral alpha(Y_N),
  H1_N=integral m_N beta_N and D_N^Phi=integral B_Phi(Y_N,Y_(N+1)).
  Exactly P_(N+1)-P_N=A_N+2Re H1_N-D_N^Phi.
  Replacing alpha by alpha_(J_N), J_N=2ceil(log_2(N+1))+7,
  in integral alpha(Y_N)(Y_(N+1)-Y_N), leaving D_N^Phi exact,
  has total error at most1/64 over all N.
  These identities do not bound P_N or logarithmic mass on an orbit.
status: proved
tier: 0
lean: Collatz.L4848.claim
depends_on: []
created: 2026-10-28T04:45:00Z
updated: 2026-11-23T20:33:20Z
---

# An endpoint weight with a bounded logarithmic corrector

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4848_endpoint_phase_curvature_corrector/_proof|_proof]]: Exact endpoint factorization, uniform rational weights and the bounded curvature corrector.

***

**Standing.** Author-recorded proof, tier 0. The declaration named in the
`lean:` field, `Collatz.L4848.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, and no independent
examination is retained, so the tier stays as recorded (tier 0).

The corrector costs at most log4-1 at the outer boundary. The exact new
density remains in B_Phi; the theorem does not replace it by a mean.
[[theory/g2_divergence/L4849_original_endpoint_curvature_controls/_index|L4849 tests the retained signs and shows why the curvature cannot be discarded]].
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/construction|The original-source sketch states the remaining cumulative signed estimate]].

## How to verify

Read the proof, then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/evidence/main.py
```

The all-parameter and infinite-tail assertions are proved algebraically.
The driver checks rational instances, exact original-source transport and
the separately stated finite controls; it does not replace those proofs.

## Roadmap

The stated identities and error bounds are complete at author standing.
The arithmetic payment of their signed sum and L528 remain open.
