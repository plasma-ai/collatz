---
name: theory/g0_cycles/shifted_gcd/L11927_induced_offset_obstruction/_proof
title: "Proof: Induced offsets need the full source"
desc: "Induced offsets need the full source."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Proof: Induced offsets need the full source

***

Let a=3^266,b=2^422,alpha=a/b,beta=3a/(2b). Use the exact K,N of
the source-switching owner. Set f=1111011011111000 and p=0.
Let gamma modulo 3^532 be its prescribed past class, and beta_f modulo
2^F its least future representative. Define

    rho=beta_f+2^F*((gamma-beta_f)*2^(-F) mod 3^532),
    M=2^F*3^532,
    Z0=rho+M*(-rho*M^(-1) mod 5).

This is an exact specification of the witness. Its full integer and
u=((Z0/2^17)-N)/3^82 are retained in
evidence/assets/induced_return_source.json at the research owner. The
entry point recomputes them and checks positivity, u=2 modulo 243,
five-divisibility, the ordinary A predecessor and all sixteen future
inputs. It verifies that Z0 is the minimum of this finite path. The
specified A-landing returns are at positions 5,8,15; the first A landing
in the third return is outside the cross-section. The appended A ensures
that position 15 has the valid next input with valuation 422. These
finite exact inequalities are computational parts of the witness proof.

Put c=1/(beta-1)=2b/(3a-2b), kappa=(beta-alpha)/(beta-1)=a/(3a-2b)
and W=Z+cK. The two original branches become

    B: W -> beta*W,        A: W -> alpha*W+kappa*K.

Consequently B^k A has additive term kappa*K for every k, while
B^5 A^2 has additive term kappa*(1+alpha)*K. The first two return
slopes differ, so equality of their translated additive terms uniquely
forces this c. The third term is different. Equivalently the three
coefficient pairs (p_i,q_i), for maps p_i Z+q_i K, are not collinear.

Deleting the third map's excess changes its endpoint by

    alpha*kappa*K = a^2*K/[b*(3a-2b)].

The numerator and the factor 3a-2b are odd, so this rational has
two-adic valuation -422. Subtracting it from the actual integer endpoint
gives valuation -422, not the required 422. The simplification therefore
loses ordinary integrality and the next future input.

The witness makes no cyclic closure assertion, and no fixed-radius
zero-source qualification is used. It refutes the proposed unconditional
inducing step, not the remaining source-conditioned escape estimate.
