---
name: theory/g1_tower/L12561_contact_surplus_transport/_proof
desc: |
  Exact order, degree, norm and point-image transport for normal quadratics with surplus contact.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12561_contact_surplus_transport/_proof

***

Put rho=2/3, Phi_m(A)=3^(m-1)(P0(rho),P1(rho),P2(rho)), and
||A||_w=sum_(j,a)|P_(j,a)|rho^a.

Multiplication by z^t increases each degree by t, giving the native
caps at m+t. It increases contact to at least 2m-2+s+t, which is
at least 2(m+t)-2 when t<=s. Every coefficient moves t positions,
so the full weighted norm is multiplied by rho^t. Finally,

    3^(m+t-1)rho^t = 2^t 3^(m-1)

proves the point-image equality and normalized congruence class.
There is no scalar content division. If the first nonzero jet
originally has index 2m-2+s, at t=s+1 it has index 2m+2s-1,
one below the required 2(m+s+1)-2. That coefficient remains nonzero.

[[theory/g1_tower/L12563_selected_regeneration_certificates/_index|The exact finite construction]]
supplies seeds (m,s)=(33,10),(43,13) for the full half-clock word,
both in normalized class (4,2,2) modulo 5. It therefore reaches
every order 33 through 56. Affordable further seeds on one actual
positive integer H1 source remain a separate requirement.
