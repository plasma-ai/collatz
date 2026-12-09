---
name: theory/g1_tower/L3436_corner_determinantal_divisors
desc: |
  Local binary corner changes preserve smaller Gaussian determinantal
  divisors, with exact formulas for the two endpoint defects.
tags: []
sources: []
id: L3436
statement: |
  Set R=Z[1/6], q=(2/3)^4 and
  F_n=product_(j=1..n-1)(2^(4j)-3^(4j))^(n-j), F_0=F_1=1.
  For s>=1,n>=1 and affine coefficients c_j^0=2^(2j^2+8j)/3^(2j^2+7j),
  every k-square minor of (c_(s+i+j)^0)_(i<n,j<=n) is divisible
  by F_k in R, for 1<=k<=n. In the binary coefficient block of
  L3435, suppose the local bits (b_(s+1),...,b_(s+2n-1)) vanish
  after their first r positions, 0<=r<=n. Then F_(n-r) divides
  every coefficient cofactor in R, the normalized evaluated pair
  content C, and gcd(D_(s,n),D_(s+1,n)) in Z.
  The normalized determinant D_(s,n) depends only on its local word
  w=(b_(s+1),...,b_(s+2n-2)). For n>=2 its two endpoint words obey
  3D(10...0)=F_n+2^(2n(n-1)-1)F_(n-1) and
  D(0...01)=3F_n-2^(2n(n-1))F_(n-1).
  Each of their gcds with F_n is exactly |F_(n-1)|.
status: proved
tier: 0
depends_on: [L3435]
created: 2026-10-26T17:20:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3436_corner_determinantal_divisors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3436_corner_determinantal_divisors/_proof|_proof]]: Newton evaluation diagonalizes the affine minor ideals; corner
perturbations and rank-one expansions give exact surviving divisors.

***

**Standing.** Author-recorded proof, tier 0. The
[[theory/g1_tower/L3436_corner_determinantal_divisors/_proof|proof]]
uses the exact normalization and local condensation of
[[theory/g1_tower/L3435_bordered_bit_bank_pairs/_index|L3435]].
An explicit Newton basis supplies the affine minor divisors; expansion
by perturbed columns supplies the corner result. There is no
finite-computation premise.

This conclusion preserves F_(n-r), not the full F_n. A bit in the
interior can have rank n and make the lower divisor trivial. Even a
fixed nonzero corner width can remove order n^2 bits of the affine
divisor. A positive approximation margin does not follow from this
divisibility statement.

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|short-coset route]]
retains finite sharpness tests and the still-open repair coupling local
divisors to exact prefix transport. Word period alone does not control
this content: the length-15 word 100000000000000 has full least period
but an adjacent determinant gcd of bit length 353.

**Controls and integrality.** This is a local algebraic content theorem,
not an exclusion of an integer bank. The evaluated pairs still refer
to the one original binary bank. No orbit, finite residue family, or
rational approximation is substituted for that integer in the final
norm argument. The actual constant-bank controls for 3x+1, 3x-1 and
5x+1, and Delta(s)=9(s-7)/4096, are unaffected.

## Roadmap

The stated local corner-divisor identities and endpoint defects are closed at author standing (tier 0; no independent review or Lean formalization). Coupling local determinantal divisors to exact prefix transport with positive approximation margin in [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/_index|the short-coset route]] remains open.
