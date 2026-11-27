---
name: theory/g1_tower/L3886_paid_bank_residue_norm
desc: Full content and reduced outside denominators give an exact reciprocal coefficient lattice minimum and sharp source-sensitive real norm bounds.
tags: []
sources: []
id: L3886
statement: |
  Let M>0 and q>=2 distinct increasing Q_i in Z[1/3] give positive rational
  reciprocals R_i=1/(M+Q_i)=3^e_i/(2^N_i n_i), with integers e_i,N_i,
  N_i>=0 and n_i positive prime to six. Put T=max N_i, e_*=min e_i,
  ell=3^e_*/2^T, L=lcm n_i and Z_i=(R_i/ell)L. For primitive integer
  vectors c with sum c_i=0 and R(c)=sum c_i R_i nonzero, let D_out(c)
  be the reduced prime-to-six denominator of R(c). Then
  D_out(c)=L/gcd(L,Z.c), and the minimum of ||c||_infinity D_out(c)
  equals min ||v||_infinity over integral v with sum v_i=0,
  Z.v=0 modulo L and Z.v nonzero. Each paid price is at least
  ell/B, where B=min_t sum_i |R_i-t|. The one-norm price is at least
  2ell/(max R_i-min R_i). These prices include full residue content.
  The unconditioned minima along an increasing infinite prefix family
  are nonincreasing positive integers and eventually stabilize; this
  conclusion supplies no improving reduced-image precision.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:45:38Z
---

# theory/g1_tower/L3886_paid_bank_residue_norm

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3886_paid_bank_residue_norm/_proof|_proof]]: Full content and reduced outside denominators give an exact reciprocal coefficient lattice minimum and sharp source-sensitive real norm bounds.

[[theory/g1_tower/L3886_paid_bank_residue_norm/two_row_image|two_row_image]]: The exact two-row reciprocal image lattice, coefficient price, and affine source-root identity.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. No
whole-target conclusion or strictly weaker keystone is asserted.

**Significance.** This decides a stated construction step in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source reciprocal proof sketch]],
while retaining its ordinary-source and cofinal gaps.

**How to verify.** Read the complete proof and its scope qualifications.
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/_index|exact finite controls]]
exercise the algebra and named witnesses; infinite statements rest on
the written argument, not on finite testing.

## Roadmap

The exact paid norm identity is proved. The simultaneous full-history height, useful image precision and original-source root estimate remains open; finite improvements do not supply it.
