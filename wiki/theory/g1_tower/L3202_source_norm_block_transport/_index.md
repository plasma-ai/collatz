---
name: theory/g1_tower/L3202_source_norm_block_transport
desc: Joint source refinement and full coefficient norms give an exact paid block comparison, with a two-by-two sufficient matrix certificate.
tags: []
sources: []
id: L3202
statement: |
  At two normal carry cuts N=2n and N'=2m, let h_j be the full
  rational coefficient norm of L3200 in original-x coordinates.
  Choose H_j>=1 and rho_j in Z/2^{H_j}Z, set Q_j=2^{H_j} and
  let B_j have rows (1,0) and (-rho_j,Q_j), and choose U_j in GL_2(Z) whose first
  row is (1,0) modulo 2. Put g_j(w)=h_j(B_j U_j w)/Q_j.
  Let sigma_2(g) be the minimum of max(g(u),g(v)) over independent
  primitive integer u,v with odd first coordinate, and G_j=1/sigma_2(g_j).
  Then C_{n,m}=max_{w!=0}g_m(w)/g_n(w) satisfies G_m>=G_n/C_{n,m}.
  These constants are submultiplicative across any three cuts.
  If g_j(w)=||T_j w||_1, C_{n,m} is the maximum ratio on the
  directions (t_2,-t_1) for nonzero rows t of T_n.
  If T_m has d rows and d T_m^t T_m <= 2^{-2k} T_n^t T_n in
  positive-semidefinite order, then C_{n,m}<=2^{-k}.
  Clearing the unique rational lift of any transported primitive
  image z by L gives full image gcd L and primitive cost h_j(z).
status: proved
tier: 0
lean: Collatz.L3202.claim
depends_on: [L3200]
created: 2026-10-27T03:12:32Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L3202_source_norm_block_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3202_source_norm_block_transport/_proof|_proof]]: Parity-preserving integral charts transport independent pairs, polygon vertices compute the full price, and a Gram comparison bounds it.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
retains primitive odd slopes, complete content and independent replacement.
It asserts a conditional finite comparison, not cofinal contraction. The
declaration named in the `lean:` field, `Collatz.L3202.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). It states every part of the claim,
the attained minimum and maximum, the gain inequality, submultiplicativity
across three cuts, the vertex formula and the Gram bound, and the clearing
clause, and its proof uses L3200 through the Lean declaration of that claim.
No `Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained, so the tier stays as recorded.

**Dependency roles.**
[[theory/g1_tower/L3200_normal_cut_quotient_norm/_index|L3200 supplies the unique rational lift and its complete coefficient norm]].
The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/_index|block estimate]] is a sufficient missing input for the
whole H1 argument. [[theory/g1_tower/L3203_adjacent_paired_monotonicity/_index|L3203 refutes replacing it by one-step monotonicity]].

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/_index|exact finite evidence]].
The latter checks complete polygon comparisons, full integral lifts,
source precision, matrix certificates and actual-root controls.

## Roadmap

The finite comparison is closed at author standing. A cofinal H1 bound
on its accumulated cost, including nonnormal intervals, remains open.
