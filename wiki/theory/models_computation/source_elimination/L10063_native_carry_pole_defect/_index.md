---
name: theory/models_computation/source_elimination/L10063_native_carry_pole_defect
desc: "Exact rational carry approximants acquire poles whose vanishing residues leave a nonzero value defect; pole removal loses the required rational value."
tags: []
sources: []
id: L10063
statement: "Let p>q>=2 be coprime and q*u_(n+1)=p*u_n+c_n be a sequence of positive integers with bounded nonnegative integral c_n. Put theta=q/p. At every N>=2 with c=c_(N-1)>0, A=u_(N-1), B=u_N and a=A/B, the integral polynomials Q_N=A-Bz and P_N=sum_(i<N)(A*c_i-B*c_(i-1))*z^i, with c_(-1)=0, satisfy P_N(theta)/Q_N(theta)=-p*u_0 and match the first N coefficients of the carry series. Their genuine pole a has theta-a=c/(pB) and residue -c*a^N. If the positive sequence is infinite, eta=lim u_n*theta^n>0 exists and |Res|/(theta-a) tends to p*eta along these N. The approximants converge locally uniformly to C(z)=sum c_n*z^n on |z|<1 away from theta. Removing each principal part gives polynomials converging locally uniformly throughout |z|<1, but changes their value at theta to -p*u_0+p*A*a^(N-1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:00:38Z
updated: 2026-10-28T22:13:47Z
---

# theory/models_computation/source_elimination/L10063_native_carry_pole_defect

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10063_native_carry_pole_defect/_proof|_proof]]: Exact rational carry approximants acquire poles whose vanishing residues leave a nonzero value defect; pole removal loses the required rational value.

***

Let p>q>=2 be coprime and q*u_(n+1)=p*u_n+c_n be a sequence of positive integers with bounded nonnegative integral c_n. Put theta=q/p. At every N>=2 with c=c_(N-1)>0, A=u_(N-1), B=u_N and a=A/B, the integral polynomials Q_N=A-Bz and P_N=sum_(i<N)(A*c_i-B*c_(i-1))*z^i, with c_(-1)=0, satisfy P_N(theta)/Q_N(theta)=-p*u_0 and match the first N coefficients of the carry series. Their genuine pole a has theta-a=c/(pB) and residue -c*a^N. If the positive sequence is infinite, eta=lim u_n*theta^n>0 exists and |Res|/(theta-a) tends to p*eta along these N. The approximants converge locally uniformly to C(z)=sum c_n*z^n on |z|<1 away from theta. Removing each principal part gives polynomials converging locally uniformly throughout |z|<1, but changes their value at theta to -p*u_0+p*A*a^(N-1).

The [proof](_proof.md) is author-recorded, tier 0; no independent
verification or whole-target conclusion is asserted.



This identifies a failed passage from local coefficient matching and rational value matching to real convergence at that value. It does not assert that every analytic rigidity approach fails.

From the repository root run
`uv run --no-sync python -O wiki/research/models_computation/native_quotient/evidence/main.py --part analytic`.
The finite exact checks test the stated constructions and counterexamples;
the universal conclusions use the written argument.

## Roadmap

The displayed statement is proved at author scope. The
[[research/models_computation/native_quotient/_index|general original-priced selector and same-integer exhaustion]]
remain open; this result does not supply either obligation.
