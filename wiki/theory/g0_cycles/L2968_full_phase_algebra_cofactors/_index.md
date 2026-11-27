---
name: theory/g0_cycles/L2968_full_phase_algebra_cofactors
desc: "The full phase algebra keeps noncoprime components and makes every selected cyclic cofactor affine in the source minimum after its forcing factor."
tags: []
sources: []
id: L2968
statement: >-
  For a closed odd cycle mu*x_i+c=2^e_i*x_(i+1), with odd integer mu>=3, nonzero integer c and positive exponents, put K=len(e), A=sum(e), ell_t=ceil(At/K), V_t=2^B_t*x_t, P(X)=sum_t 2^B_t X^(K-1-t), and Q(X)=sum_t V_t X^(K-1-t). In R=Q[X]/(X^K-2^A), (X-mu)Q=cP. The basis E_t=2^ell_t X^(-t) has absolute determinant 2^((K-gcd(A,K)-A(K-1))/2) relative to the X power basis. The multiplication matrix of G=X^(-(K-1))Q has entries 2^(ell_t+ell_v-ell_u-A[u<v])*2^(B_t-ell_t)*x_t, t=(u-v) mod K. Every selected n-minor, also after fixed linear row operations over Z[1/(2mu)], has the form c^(n-1)(a*m+b*c), with a,b in Z[1/(2mu)], on the same closed source. For integral row operations its unit-source non-dyadic denominator divides the reduced root denominator q, while literal clearing still has degree n and factor q^n. Primitive positive rational words need not have nonzero full-algebra norm: the two explicit four-block words in the proof have ranks 9/12 and 15/20 and minimum greater than one.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:58:36Z
updated: 2026-11-26T21:53:56Z
---

# theory/g0_cycles/L2968_full_phase_algebra_cofactors

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_proof|_proof]]: The full phase algebra keeps noncoprime components and makes every selected cyclic cofactor affine in the source minimum after its forcing factor.

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
claim of priority or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

**Conventions and scope.** The [complete proof](_proof.md) defines every
matrix and residue convention. All components, indices, forcing factors
and native multipliers are retained. Positivity and integrality are
separate hypotheses. Finite controls do not imply an all-cycle selector.

## How to verify

Read the complete proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/main.py
```

## Roadmap

The stated identities and bounds are complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/_index|uniform ordinary-source certificate and height supplier]]
remains open; these results do not settle it.
