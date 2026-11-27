---
name: theory/g0_cycles/L2548_formal_polynomial_return_counts/_proof
desc: "Leading coefficients force the count relation; a pointwise quadratic identity shows why evaluated source relations are outside its scope."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2548_formal_polynomial_return_counts/_proof

***

Let the nonzero leading coefficient of P be h and its degree be e.
The coefficient of z^e in the formal intertwining equation is

    h*m^k/2^a = h*(m^K/2^A)^e.

Cancel h. Comparing powers of two gives a=e*A, since m is odd.
Then m^k=m^(e*K) and m>1 gives k=e*K. This proves the claim.
Coefficientwise identities on individual source and target edges imply
this return identity by composition, so the same restriction applies
whenever that formal composition is an actual hypothesis.

For the distinction from pointwise incidence, let a source word have
determinant D=2^A-m^K and phases x_i=N_i/D, with unit or general
integer forcing b. Its edge F_i(z)=(m*z+b)/2^a_i satisfies
2^a_i*N_(i+1)=m*N_i+b*D. Define

    P_i(z)=z+(D*z-N_i)^2.

Then P_i(x_i)=x_i, so all evaluated source edges close. With
s=m/2^a_i, direct subtraction gives the formal defect

    F_i(P_i(z))-P_(i+1)(F_i(z))
       = s*(1-s)*(D*z-N_i)^2.

It is nonzero as a polynomial because m>1 is odd and D is nonzero,
but vanishes at the source phase. The degree-two pointwise identity
therefore does not contradict the formal theorem. It supplies only
the original source cycle, not a changed lower-rank target.
