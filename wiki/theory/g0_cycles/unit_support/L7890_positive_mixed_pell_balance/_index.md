---
name: theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance
desc: |
  Chebyshev growth excludes sign changes in an all-odd first-layer dependence; proportional junctions remain the exact exception.
tags: []
sources: []
id: L7890
statement: |
  Let n_i>1 be the distinct pairwise-coprime odd states of a positive ordinary
  3x+1 cycle, 3n_i+1=2^a_i n_(i+1). Suppose every row has odd full Pell index
  j_i>1, and write its fundamental deflation as n_i=u_i W_i^2,
  n_(i+1)=v_i Z_i^2, 3u_i+1=2^a_i v_i, with the odd Pell factors defined in
  the proof. Put N_i=val(n_i), U_i=val(u_i), V_i=val(v_i) away from 2,3.
  Every nonzero rational dependence of the deflated columns modulo the
  original away-prime incidence span has coefficients lambda_i of one sign.
  After scaling them positive it satisfies lambda_(i-1)V_(i-1)=lambda_i U_i
  at every state. Conversely this positive balance gives such a dependence.
  There must be at least two unequal adjacent coefficient ratios, one above
  and one below 1. At an unequal ratio lambda_i/lambda_(i-1)=r/s in lowest
  terms, u_i=g^s, v_(i-1)=g^r with odd coprime r,s and g>1, and
  (r-s)v_p(g)=2(v_p(j_i)-v_p(j_(i-1))) for p|g. Thus g^((r-s)/2) divides
  j_i when r>s and g^((s-r)/2) divides j_(i-1) when s>r. The literal
  Chebyshev equalities in the proof are necessary. At a matched junction
  u_i=v_(i-1)=u, the indices differ and 2u divides
  j_i-(-1)^((j_(i-1)-1)/2) j_(i-1), so u<=(j_i+j_(i-1))/2.
  For a positive balance with mean mu=sum lambda_i*a_i/sum lambda_i, its
  aggregate full ratio vector lies in the original rational ratio span
  exactly when mu=sum a_i/k. No existence or impossibility of the remaining
  proportional junctions is asserted.
status: proved
tier: 0
depends_on: [L7888]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:27:45Z
---

# theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_proof|_proof]]: Chebyshev growth excludes sign changes in an all-odd first-layer dependence; proportional junctions remain the exact exception.

[[theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence/_index|evidence/]]: Exact junction boxes, literal factor laws and rational cone certificates, with conditional support-universe completeness.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is retained
in full. No independent verification or whole-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/unit_support/L7888_pell_index_junctions/_index|L7888 supplies the retained-prime laws, endpoint losses and nonsquare all-odd hypotheses]].

**How to verify.** Read the proof and run the shared exact evidence from the
repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/evidence/main.py

The entry point rebuilds its inputs and checks its declared finite domains;
finite searches do not prove a universal supplier.

## Roadmap

The sign restriction and junction structure are complete at author standing. Simultaneous proportional junctions, coefficient return and literal cyclic realization remain open in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|the mixed-Pell analysis]].
