---
name: theory/g1_tower/L11762_contact_boundary_reversal/_proof
desc: "Boundary divisibility certifies separation, while integral source reversal transports the rational root."
tags: []
sources: []
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T15:45:00Z
---

# theory/g1_tower/L11762_contact_boundary_reversal/_proof

***

Let G be an integer polynomial of degree at most T-1 and let U=(Q,R)
be an integer contact, QG-R=X^T E_U. All cross residuals
Delta(U,V)=E_U Q_V-Q_U E_V are integral.

## Arithmetic at the two boundaries

If w=A/B is nonzero in lowest terms, B>0, and a nonzero Delta vanishes
at w, the primitive polynomial BX-A divides it in Z[X]. Thus B divides
its leading coefficient. Write Delta=X^e P with P(0)!=0. Since w!=0,
BX-A also divides P, so A divides its lowest nonzero coefficient P(0).

For a nonzero contact of own grade d put tau(U)=(q_d,r_(d-1)). The
coefficient at degree d(U)+d(V)-1 of det(U,V) is det(tau(U),tau(V));
when nonzero it is the actual leading coefficient. Put pi_0(U)=(q_0,E_U(0)).
Then Delta(U,V)(0)=-det(pi_0(U),pi_0(V)).

For a polynomial-rank-two family S let F be the primitive gcd of its
nonzero residuals. The family has no separating pair at w if and only if
BX-A divides F. In that event B divides the gcd I_tau of all own-top
minors, and A divides the gcd I_0 of all bottom minors. We take v_p(0)
to be infinity. At the prescribed clocks, either

    v_a(I_tau)<2k+18 or v_2(I_0)<2k+25

therefore suffices for separation. Finite v_2(I_0) already entails a
nonzero constant residual; an extra X-not-dividing-F hypothesis is redundant.
Failure of both tests is not equivalent to a root: BX+A has both forced
divisibilities, but its value at A/B is 2A. Actual trace-contact families
with this residual are checked in the finite evidence.

## Complete reversal

Fix (T+1)/2<=h<T and |G_i|<=1. Pad every Q to degree h and every R,E
to degree h-1. Put

    Gstar(X)=X^(T-1)G(1/X),
    rho_h(Q,R)=(X^h Q(1/X), X^(h-1) E_U(1/X)).

Multiplying the reversed contact identity by X^(T+h-1) gives

    Qstar Gstar-Rstar=X^T X^(h-1)R(1/X).

This is an integral involution K_h(G)->K_h(Gstar). The high ordinary
convolution map Q->E has at most h(h+1) coefficients of absolute value
at most one, so its operator norm is at most sqrt(h(h+1)). Hence both
rho_h and its inverse have complete norm distortion at most h+2.
For the residual, direct substitution yields

    Delta_star(rho_h U,rho_h V)(X)
       =-X^(2h-1-T)Delta(U,V)(1/X).

The fixed padded top and bottom maps are exchanged. The root w is
transported to 1/w. For the trace word, the clean reversed signs are
(-1)^Tr(alpha^(-1)(alpha^(-1))^i), with the central flip still central.
This is generally a different prescribed source. Transporting back also
transports the clock back; the involution alone gives no second evaluated
direction on the original source. A planted factor BX-A becomes B-AX,
up to a monomial and sign, and stays a root at the transported clock.
