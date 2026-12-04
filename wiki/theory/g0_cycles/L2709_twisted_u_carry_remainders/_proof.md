---
name: theory/g0_cycles/L2709_twisted_u_carry_remainders/_proof
desc: "An integer half-target carry has periodic Euclidean remainders and odd antiperiodic centered U coefficients, with an explicit S-reset term for local lifts."
tags: []
sources: []
created: 2026-10-28T01:19:42Z
updated: 2026-10-28T01:19:42Z
---

# theory/g0_cycles/L2709_twisted_u_carry_remainders/_proof

***

Euclidean division by abs(U_i) gives a unique remainder eta_i and an
integer A_i with k_i=A_i U_i+eta_i, also for negative U_i. Source closure
gives P_t=Q_0=P_0-U_0 and U_t=-U_0. Target closure therefore gives
k_t=k_0+fU_0. The two remainders have the same modulus and residue, so
eta_t=eta_0; comparing coefficients yields A_t=-A_0-f. A periodic A
would require 2A_0=-f, impossible for odd f.

The two source equations give

```text
2^alpha_i*U_(i+1)-3U_i=epsilon_i=2^ell_i-2^r_i,
2^alpha_i*k_(i+1)-3k_i=f*(2^q_i-2^ell_i).
```

Substitute k=A U+eta in the second and use the first. This gives the
stated forcing identity with the term
2^alpha_i U_(i+1)(A_(i+1)-A_i) retained. Finally P=(S+U)/2 yields
2R=fS+(2A+f)U+2eta. Thus C=2A+f is odd, C_t=-C_0, and

```text
2f*2^q_i=f*(1+2^H_i)+C_i*epsilon_i
 +2^alpha_i*U_(i+1)*(C_(i+1)-C_i)
 +2*(2^alpha_i*eta_(i+1)-3eta_i).
```

If only the local U seam is known, P_t=Q_0+Delta/2. Then
k_t=k_0+fU_0-fDelta/2, and substituting the two Euclidean divisions
gives exactly the claimed modified seam. Periodicity of eta is not
asserted for an arbitrary nonzero Delta.

The identities do not choose A, eta or q. Conversely, data satisfying the
forcing equation and the closed-source seam reconstruct a periodic
solution; literal target acceptance still requires the stated legal q
and ordinary positive strip conditions. At unit forcing these are the
original target-selection obligations, not consequences of a Bezout
representation. The complete remainder terms and seams are replayed on
all 107 targets in five retained controls, and the nonzero local reset
is checked on three ordinary local source lifts.

**Verification standing:** author-recorded argument and exact finite checks.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/evidence/_index|retained checker]] uses corpus inputs only;
its successful execution is not independent review.
