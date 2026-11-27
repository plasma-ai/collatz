---
name: theory/g1_tower/L3920_deferred_reference_conductor
desc: Exact reference denominators retain every incoming cut and show why integral-reference continuations cannot pay cofinally below a fixed source.
tags: []
sources: []
id: L3920
statement: |
  For the native coordinate Z=(a-2)x+c of the shortcut maps
  (a,c)=(3,1),(3,-1),(5,1), fix one ordinary source n with
  Y=(a-2)n+c nonzero. Let an actual original prefix have length t,
  s odd letters and row Z_t=(a^s Y+C)/2^t. At any positive integral
  inverse cut of length ell with q odd letters, put
  lambda=2^(ell-t)*a^(s-q). Applying those same inverse affine letters
  to rho_0=C/2^t gives Z_cut=lambda Y+rho, and the reduced denominator
  of rho is exactly
  2^max(t-ell-v2(abs(Y)),0)*a^max(q-s-va(abs(Y)),0).
  No integrality condition on rho is required. In particular the
  a-denominator is permanent once q>s+va(abs(Y)).
  For the positive ternary map, suppose a compiled unshifted state is
  X=2^L Y+p, with Y=n+1, L>=0 and p a positive integer. Any incoming
  tail of m letters and q odds that keeps both X and p positive
  integers has q<=r=v3(Y) and source u>2^L*(2/3)^r*Y.
  It cannot have u<n when 2^L*(2/3)^r>=1, in particular when L>=r.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T09:37:48Z
---

# theory/g1_tower/L3920_deferred_reference_conductor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3920_deferred_reference_conductor/_proof|_proof]]: Proof and scope of L3920.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed or formally verified.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|occupied-source argument]] explains how this result constrains the source-descent sketch and what remains open. No whole-H1 conclusion follows.

## How to verify

Read the complete [argument](_proof.md) and run the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|shared exact evidence]] from the repository root. The finite checks exercise the stated controls and do not prove an infinite forcing assertion.

## Roadmap

The statement is closed at author standing. A paid incoming word on an arbitrary fixed H1 source remains open.
