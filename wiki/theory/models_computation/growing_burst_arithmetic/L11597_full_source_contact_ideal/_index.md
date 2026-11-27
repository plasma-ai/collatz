---
name: theory/models_computation/growing_burst_arithmetic/L11597_full_source_contact_ideal
desc: "L11597: The complete nonlinear source-contact ideal."
tags: []
sources: []
id: "L11597"
statement: "Let p>q>=2 be coprime integers, c!=0, M>=1 and E_M=sum_(j<M)e_j X^j with integer digits. Suppose the integer endpoints satisfy p*y_0+c*E_M(beta)=p*beta^M*y_M, beta=q/p. Set u_0=-p*y_0/c, H_M=E_M-(p*y_M/c)X^M and F_M=X^M(pX-q). In Q[X,U], the polynomials Phi with Phi(X,E_M)=0 modulo X^M and Phi(beta,u_0)=0 form exactly the ideal (U-H_M,F_M). Substitution U=H_M followed by remainder modulo F_M gives a unique degree-at-most-M polynomial R preserving contact through M and point value. For full-contact Phi, R=kX^M and k*beta^M=Phi(beta,u_0). No bound independent of the original endpoint is asserted for its height."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# theory/models_computation/growing_burst_arithmetic/L11597_full_source_contact_ideal

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11597_full_source_contact_ideal/_proof|_proof]]: Complete author argument for the complete nonlinear source-contact ideal.

***

Let p>q>=2 be coprime integers, c!=0, M>=1 and E_M=sum_(j<M)e_j X^j with integer digits. Suppose the integer endpoints satisfy p*y_0+c*E_M(beta)=p*beta^M*y_M, beta=q/p. Set u_0=-p*y_0/c, H_M=E_M-(p*y_M/c)X^M and F_M=X^M(pX-q). In Q[X,U], the polynomials Phi with Phi(X,E_M)=0 modulo X^M and Phi(beta,u_0)=0 form exactly the ideal (U-H_M,F_M). Substitution U=H_M followed by remainder modulo F_M gives a unique degree-at-most-M polynomial R preserving contact through M and point value. For full-contact Phi, R=kX^M and k*beta^M=Phi(beta,u_0). No bound independent of the original endpoint is asserted for its height.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11597_full_source_contact_ideal/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence/_index|finite exact checks, with their stated scope and controls]]. These computations do not establish any infinite exclusion.

## Roadmap

The displayed algebraic result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/_index|source-value construction]] retains the missing cofinal primitive height and native Gamma-price estimate.
