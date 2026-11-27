---
name: theory/g1_tower/L3725_source_fibre_residual_corrections
title: Complete corrections from source fibres and timed relations
desc: Growing formal supports are quotiented at one integer source, with both circuit arms, full residual repairs and exact enclosures of the complete finite minimum.
tags: []
sources: []
id: L3725
statement: |
  For odd a>=3 and c in {-1,1}, take a positive ordinary shortcut ax+c
  prefix. Mark odd states by z_t=(a-2)x_t+c and even states by
  z_t=(a-2)x_t, assume z_t>0, and set Phi=sum_(t<N)s^t chi(z_t).
  Put Q=(1-s chi(a/2))(1-s chi(1/2)) and W=Q Phi. Let K contain 1 and
  finitely many positive-time monomials, and require p_0 identically 1.
  In a basis of distinct monomials its complete Gram is
  G_ij=<Q m_i,Q m_j>+<W m_i,W m_j>. If every monomial in K has
  time at most L, then for a normalized trial v write r=(Gv)_(i>0) and
  C_L=(L+1)(L+2)/2. Then the minimum on this whole space belongs to
  [E(v)-C_L^2||r||^2,E(v)]. This holds for the free affine-source
  group and its actual-source quotient, with all product rows charged.
  Full source fibres, both paths of a timed multiplicative relation,
  and every previous-cut direction can be adjoined without changing
  normalization. For the full positive-time residual
  R=P_+(conj(Q)Qp+conj(W)Wp), rho=||R||^2 and
  gamma=||QR||^2+||WR||^2, a nonzero R gives the finite normalized
  correction p-(rho/gamma)R of complete energy E(p)-rho^2/gamma.
  Retained exact coefficient witnesses exhibit positive but decreasing
  source advantage across the actual source-9 cuts 11 and 14.
status: proved
tier: 0
depends_on: [L3724]
created: 2026-10-27T20:08:25Z
updated: 2026-10-27T20:08:25Z
---

# Complete corrections from source fibres and timed relations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3725_source_fibre_residual_corrections/_proof|_proof]]: The truncated inverse of the two-branch prefactor bounds the full finite minimum and preserves signed source and return accounting.

[[theory/g1_tower/L3725_source_fibre_residual_corrections/evidence/_index|evidence/]]: Retained exact coefficients replay both complete norms, all Gram residuals, minimum intervals, source quotients and nested return balances without an optimizer.

[[theory/g1_tower/L3725_source_fibre_residual_corrections/finite_sources|finite_sources]]: Certified complete minima, both-path circuit repairs and full residual steps on fixed ternary sources, with signed and quinary periodic controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete finite certificates, source quotients and growing
construction. The [evidence](evidence/_index.md) reconstructs their
supports and verifies retained exact coefficients, both squared norms,
full gradients and terminal rows. No independent verification is recorded.

These are time-Hardy corrections with Laurent prime-character
coefficients and the strict normalization h_0=1 for h=Qp. They are
not asserted to be polynomials in the original spatial bidisk variable.
Every actual graph and every actual correction belongs to its stated
ordinary positive integer source. Reference computations use only
that prefix's affine word; they do not supply a different actual source.

The [finite-source account](finite_sources.md) gives the certified
intervals, cumulative return balances and periodic controls. It
disproves monotone accumulation of the source advantage in these
spaces. It does not refute larger growing spaces or an H1 supplier.

## Roadmap

The construction supplies an explicit growing correction for the
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block L527 sketch]].
The remaining input is a cofinal bound on the signed boundary costs
minus the full Schur savings for one H1 source. Neither the finite
certificates nor the necessary fourth-moment budget in L3724 supplies
that estimate. The
[[theory/g1_tower/L3726_independent_block_character_norms/_index|all-degree equality criterion]]
explains why some arbitrarily deep complete returns provide no
source-specific advantage at any polynomial degree.
