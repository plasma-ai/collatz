---
name: theory/g1_tower/L3385_local_module_translation
desc: |
  Integral polynomial translation preserves all odd local modules and
  the centered binary module while aligning a prescribed integer root.
tags: []
sources: []
id: L3385
statement: |
  Let Gamma be a full subgroup of Z[X]_(<=n), n>=1, of index
  Delta=2^e d with d odd, and let rho be in Z_2. For any positive
  integer M choose t in Z with t=0 mod d and t=rho-M mod 2^e.
  Set Gamma_*={Q(X+t):Q in Gamma}. Then Gamma_* has the same
  index, Smith factors and global coefficient content as Gamma.
  At every odd prime ell its full local module equals Gamma tensor Z_ell.
  After centering Gamma_* at M and Gamma at rho, their full binary
  coefficient modules are equal. If t_0 is the binary order of the
  ideal {Q(rho):Q in Gamma tensor Z_2}, then every P in Gamma_*
  with P(M) nonzero has coefficient 1-norm at least 2^t_0/M^n.
  Moreover Gamma_* contains the n independent exact-root polynomials
  Delta(X-M)^j, 1<=j<=n. No canonical-word realization of Gamma_*
  or preservation of coefficient norms under translation is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:47:18Z
---

# theory/g1_tower/L3385_local_module_translation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3385_local_module_translation/_proof|_proof]]: Unimodular translation and local index containment give the exact
module equalities and the original integer root norm obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses
integer translations, the Chinese remainder theorem, and the
containment Delta Z^(n+1) in an index-Delta lattice. No numerical
estimate or external arithmetic theorem is a premise.

The statement preserves the complete odd local modules and the
complete binary module in its centered coordinate, not merely
their invariant factors. It does not preserve the real coefficient
norm or the original word's bank coordinate. A translated bank
X+t carries the full height of that integer.

**Integrality and controls.** The chosen M is a genuine positive
integer root location, but it is not claimed to realize a reset
word. No positive orbit or cyclic control is excluded. Taking M=7
retains that root explicitly.

## Roadmap

In the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/source_minor_images|source-minor
sketch]], local congruence data require an additional bound in the
original-bank coordinate. This theorem tests that distinction; the
[[theory/g1_tower/L3383_actual_minor_repeated_root/_index|actual-chain
example]] separately shows that fixing the canonical coordinate
alone does not guarantee a short squarefree pair.
