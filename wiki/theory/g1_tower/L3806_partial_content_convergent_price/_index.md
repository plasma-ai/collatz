---
name: theory/g1_tower/L3806_partial_content_convergent_price
desc: A proper source-bank cofactor enters the convergent target while the original source and endpoint-alignment prices remain fully charged.
tags: []
sources: []
id: L3806
statement: |
  Let 2^K_i m_(i+1)=3^D_i m_i+C_i be a finite positive integer path
  with positive exponents and banks and tolls prime to six. Put M=m_0,
  N_i=sum_(t<i)K_t, S_i=sum_(t<i)D_t, U_i=2^N_i m_i/3^S_i.
  Fix e<j, L=N_j-N_e, T=S_j-S_e, q0=U_e-M,
  P0=(M+1)H(q0). Choose g dividing m_e, h=m_e/g, and integers
  s,z,w>=0, b,r>=1 with s<L, B=T+z-w>0, zw=0,
  gcd(r,6g)=gcd(b,3h)=gcd(b,r)=1, and b odd when s>0.
  Set d=2^s3^z r and u=g3^w b-m_j d. Then u/d is reduced,
  and the fully primitive pair and price of L3798 are
  P=h3^B r, Q=2^(L-s)b-P, W=P0 H(u/d)abs(Q), with Q prime to six.
  If b/r is a proper continued-fraction convergent of
  R=h3^B/2^(L-s), with next complete quotient tau, previous denominator
  r_minus and a_next=floor(tau), then, writing gamma=H(u/d)/d,
   W=P0 3^z 2^L gamma/(tau+r_minus/r)
    >P0 3^z 2^L gamma/(a_next+2).
  Thus W<=2^((1-delta)N_j) requires
   a_next+2>m_e 3^z gamma 2^(delta N_j).
  Also, with f=1-U_e/U_j, the exact endpoint alignment is
   u/d=-m_j f+g3^(w-z)Q/(2^L r).
  [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: [L3798, L3800]
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T13:04:48Z
---

# theory/g1_tower/L3806_partial_content_convergent_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3806_partial_content_convergent_price/_proof|_proof]]: A proper source-bank cofactor enters the convergent target while the original source and endpoint-alignment prices remain fully charged.

***

The [proof](_proof.md) establishes the stated scope. This is an
author-recorded result, tier 0, with no independent review or formal
verification. It does not settle L527 or L3797.

**Dependency roles.** [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|L3798 supplies the global primitive-price convention]]; [[theory/g1_tower/L3800_prefix_content_convergent_cover/_index|L3800 supplies the prefix boundary estimate and elementary convergent criterion used for cheap candidates]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/_index|word-return and center-selection approach]] explains
how the result constrains the open one-integer argument. Its
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|portable finite evidence]] checks the identities
and controls without asserting any infinite realization.

## Roadmap

The stated result is closed at author standing. The cofinal selection and
arbitrary-length per-bank minimum-clock obligations remain open.
