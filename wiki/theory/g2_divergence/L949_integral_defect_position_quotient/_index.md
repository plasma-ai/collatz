---
name: theory/g2_divergence/L949_integral_defect_position_quotient
title: The complete integral quotient for a moving defect
desc: |
  L949: a single defect in an exact rational prefix has a complete
  integral parameter lattice with an explicit section. A triangular
  correction transports a supplied selector, with its full height cost.
tags: []
sources: []
id: L949
statement: |
  Let r>=2 and F0,G,J be integer polynomials with deg F0<=3r,
  deg G=e=r+1, G(0)=1, leading coefficient of G equal to 1 or -1,
  G(1)=0, deg J<=e, G and J coprime over Q[X], and
  GF0=J modulo X^(3r+1). For 0<=h<=r-1 and a nonzero integer
  delta, put N=3r-h, Fh=F0+delta X^N and
  Kh={Q in Z[X]:deg Q<=2r, [QFh]_j=0 for 2r+1<=j<=3r}.
  Write trunc_h for truncation through degree h and rem_G for the
  degree-below-e remainder. Put U_h=rem_G(X^N J^(-1)), let d>0
  be its least common denominator and u_h=d U_h. For
  z=(k_0,...,k_h,b) in Z^(h+2), define A_z=sum k_j X^j,
  B_z=-delta trunc_h(G A_z)+bX^(h+1), and
  L_h={z:rem_G(u_h B_z) has every coefficient divisible by d}.
  For z in L_h define W_z=rem_G(u_h B_z)/d and
  Q_z=W_z+G trunc_h((A_z-W_z)/G), using integral formal division.
  Then every member of Kh has the unique form
  Q_z+X^(h+1)G S, z in L_h, S in Z[X] of degree<=r-h-2;
  a negative degree allowance means S=0. The lattice L_h has full
  rank h+2, d is independent of h, deg Q_z<=e+h and
  J(1)Q_z(1)=B_z(1). Its exact basis can be constructed by the
  successive one-congruence unimodular updates in the proof.
  If Q* is an integer polynomial of degree<=2r in the kernel for
  F0+delta0 X^(3r), delta0 is nonzero, and epsilon=delta0/delta
  is integral, then
  Q_h=Q*+G trunc_h((epsilon Q*(0)X^h-Q*)/G)
  belongs to Kh and Q_h(1)=Q*(1). With H the coefficient infinity
  norm, W(G) the coefficient 1-norm and
  I_h=sum_(j=0)^h |[1/G]_j|, its entire height is at most
  H(Q*)[1+W(G)(|epsilon|+I_h)]. No small seed or reciprocal
  bound is asserted for an arbitrary sign window.
status: proved
tier: 0
lean: Collatz.L949.claim
depends_on: []
created: 2026-10-21T13:44:56Z
updated: 2026-11-05T19:35:16Z
---

# The complete integral quotient for a moving defect

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L949_integral_defect_position_quotient/_proof|_proof]]: The whole cross polynomial determines all quotient congruences.
Unit leading and constant coefficients pay an integral section,
and the reciprocal weight pays a transported selector.

***

**Standing.** Elementary author proof by Plasma AI, tier 0.
The declaration named in the `lean:` field, `Collatz.L949.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded.
The [proof](_proof.md) identifies the entire integer lattice and
pays the reconstruction. It does not infer height from dimension
or from the lattice index.

The hypotheses describe an exact integer recurrence before a single
defect. In particular a connection over a finite field is insufficient.
The section is a homomorphism from the full congruence lattice, not
a claim that arbitrary integer parameters lift.

The [[theory/g2_divergence/L950_surplus_defect_selection/_index|literal
surplus family uses this quotient and supplies its small reference
vectors]]. Its evidence also compares the quotient with complete
small integer cubes. The universal algebra here is proved directly;
those finite controls do not replace its quantifiers.

## Roadmap

The conditional quotient and transfer are complete at author standing.
The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/surplus_defect_quotient/_index|surplus
investigation]] keeps the general height assertion and source occurrence
of the required integer data open.
