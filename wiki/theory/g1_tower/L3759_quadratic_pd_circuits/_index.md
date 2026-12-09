---
name: theory/g1_tower/L3759_quadratic_pd_circuits
desc: An exact quadratic phase circuit has only two positive ternary realizers; its deep present-dominated signed credit does not pay its full block.
tags: []
sources: []
id: L3759
statement: |
  Let one positive shortcut 3x+1 source have successive full block
  depths r,s,D followed by q zero-depth blocks, r,s,D,q>=0. Put v_0=n+1,
  z=v_2 at t_2=r+s+2, and v_* at t_*=t_2+D+1+q. With
  w=s_time chi(3/2) and eta_j=s_time^(t_j)chi(v_j/v_0), require
  eta_*=w^k eta_2^2, k=t_*-2t_2=D+q-r-s-1. The only realizers are
  n=97 with (r,s,D,q)=(1,1,3,1), k=1, and n=146 with
  (r,s,D,q)=(0,1,3,1), k=2. Both final labels are 48, of depth four.
  For source 97 the time-9 head is globally present-dominated. Let B
  contain its rows 0..8, Z its rows 0..13, and Z_free add one independent
  common phase to rows 9..13. For M_lambda(P)=integral log(1+lambda|P|^2)
  and lambda=1/1000, the signed credit kappa_bar=M_lambda(Z)-M_lambda(Z_free)
  lies between -27643/375000000 and -41333/1500000000<0, whereas
  M_lambda(Z)-M_lambda(B)>=4589/1000000>0. No sign at unit scale,
  classification of other circuits, or cumulative H1 bound is asserted.
status: proved
tier: 0
depends_on: [L3752, L3753, L3755]
created: 2026-10-28T22:58:58Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3759_quadratic_pd_circuits

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3759_quadratic_pd_circuits/_proof|_proof]]: A fixed-scale signed credit is bounded by exact moments, and all positive integer realizers of the stated quadratic block circuit are classified.

[[theory/g1_tower/L3759_quadratic_pd_circuits/evidence/_index|evidence/]]: Exact finite evidence with complete source prefixes and optimization-immune obligations; universal claims remain the written proofs.

***

Author-recorded, tier zero. The [proof](_proof.md) gives a complete
classification of the stated circuit and exact moment bounds for its
signed and complete prices. The [evidence](evidence/_index.md) recomputes
the finite residual cases, actual orbit, moment counts and control identities.
The result does not exclude other mixed corrections.

**Dependency roles.**
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies complete blocks in the shifted chart]].
[[theory/g1_tower/L3753_conditional_character_corrections/_index|L3753 identifies the integrated conditional signed correction]].
[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_index|L3755 supplies the independently marked moment interpretation and full-price distinction]].
The logarithmic remainder inequalities and integer classification are
derived here without external theorem inputs.

The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections|longer-relation repair]]
has actual depth-six witnesses outside this class and an open cumulative price.

## Roadmap

The stated quadratic phase-circuit classification and moment bounds are closed at author standing (tier 0; no independent review or Lean formalization). Bounding the cumulative price of longer mixed corrections in [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/even_corrections|the even-corrections repair]] remains open.
