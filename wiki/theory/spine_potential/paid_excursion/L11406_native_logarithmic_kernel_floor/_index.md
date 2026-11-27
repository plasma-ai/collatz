---
name: theory/spine_potential/paid_excursion/L11406_native_logarithmic_kernel_floor
title: "L11406: An unchanged positive source forces a growing kernel floor"
desc: "Complete finite admission, rational-power isolation and degree descent give a logarithmic lower bound on every integer kernel relation."
tags: []
sources: []
id: L11406
statement: |
  Let p>q>=2 be coprime, rho=p/q, E>=1 an integer, and M,J>=1.
   Suppose qZ_(n+1)=pZ_n+(p-q)e_n holds in positive integers through
   N=M+J-1, with integers 0<=e_n<=E. Choose A>=2 with rho^A>=p,
   B_L>=1 with rho^B_L>=2L, and G_L=B_L(A^(L-1)-1)/(A-1),
   for an integer L>=1. If (Z_0+E)L rho^(J-1)<=q^M and
   2EL p^(G_L)<Z_0 rho^M, then ker_Z(e_(i+j))_(i<M,j<J)
   contains no nonzero vector of coefficient l1 norm at most L.
   Consequently, for one fixed infinite positive source with fixed E,
   if q^3>p^2, then for every 0<kappa<1/log A, all sufficiently
   large M have minimum nonzero integer kernel l1 norm greater than
   floor(kappa log M) at J=2M.
status: proved
tier: 0
depends_on: [L11401, L11405]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:14:01Z
---

# L11406: An unchanged positive source forces a growing kernel floor

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11406_native_logarithmic_kernel_floor/_proof|_proof]]: Complete finite admission, rational-power isolation and degree descent give a logarithmic lower bound on every integer kernel relation.

***

This is an author-recorded source-dependent restriction, tier 0.
 The [proof](_proof.md) keeps the terminal state fixed during polynomial
 degree descent. It does not require a normal index.
 **Dependency roles.** [[theory/spine_potential/paid_excursion/L11401_native_hankel_kernel_price/_index|L11401 supplies integer divisibility and forced-zero state evaluation]];
 [[theory/spine_potential/paid_excursion/L11405_sparse_rational_power_isolation/_index|L11405 supplies the degree-independent rational-evaluation separation]].
 The theorem also holds for a fixed full digit alphabet, where positive
 infinite ceiling orbits exist. It therefore supplies no binary exclusion
 or upper spanning price on its own.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|local evidence entry point]] recomputes the exact finite checks and controls. Its finite coverage does not replace the proof or confer independent standing.

## Roadmap

The statement is settled at author scope; the source-dependent upper price remains open.
The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/kernel_prices|kernel-price argument]] states the remaining implications and failed suppliers.
