---
name: theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean
desc: "A cubic carry bound controls every conditional Haar mean of live inverse words and gives all finite Haar moments."
tags: []
sources: []
id: L9024
statement: |
  For the shortcut map T(n)=(3n+1)/2 on odd integers and n/2 on even
  integers, call a finite parity word live if every nonempty prefix
  has coefficient 3^o/2^t>1. Write its affine map as (3^o n+B)/2^t.
  On Z_3 let H_K(z) count the empty word and all live words with at
  most K odd letters and z=B*2^(-t) modulo 3^o, counting words, not
  distinct integer ancestors. Put H=lim_K H_K, a=483/500, and
  F(K)=1+K(K+1)(2K+1)/18+K(K+1)/2. Then H_K(z)<=F(K) for every
  K>=0 and z in Z_3, and the normalized Haar integral of H-H_K is
  at most a^(K+1)/(1-a). For every o>=0 and residue c modulo 3^o,
  E[H(z) | z=c mod 3^o]<=F(32o)+483/17. Moreover H belongs to
  L^p(Z_3) for every finite real p>=1. These are Haar and finite-word
  bounds; no pointwise bound on H at ordinary positive integers or
  uniform ordinary-integer tail-selection assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:33:45Z
---

# theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_proof|_proof]]: Integer carry intervals bound cylinder multiplicity; an exponential word-mass tail gives the conditional mean and finite moments.

[[theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence/_index|evidence/]]: Exact finite carry, collision, complete-block and native-reflection checks for the conditional Haar mean.

***

The [proof](_proof.md) bounds collisions using the original affine
carry and actual integer predecessors at one positive endpoint.
It then pays the complete infinite word tail. No classification of
long primitive words or numerical extrapolation is needed.

The result supplies the conditional mean missing from the
[[research/spine_potential/paid_excursion/paid_ancestry/shadow_limits|ancestry averaging analysis]].
The remaining selection of an ordinary integer with small full
ancestry is a different obligation. A large value at a measure-zero
set is compatible with every conclusion here.

## Verification

Author-recorded, tier 0. The self-contained proof has no external
mathematical premise. The [finite evidence](evidence/_index.md)
checks carries and endpoint collisions through thirteen odd letters,
exact complete residue blocks, and native sign controls. Those finite
checks do not replace the proof or supply independent review.

From the repository root run
`uv run --no-sync python -O wiki/theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/evidence/main.py`.

## Roadmap

The stated Haar and finite-word conclusions are closed at author
standing. Uniform ordinary-integer tail selection remains open in
the linked research and is not a conclusion of this claim.
