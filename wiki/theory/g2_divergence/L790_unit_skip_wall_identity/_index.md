---
name: theory/g2_divergence/L790_unit_skip_wall_identity
desc: |
  L790: a four-row polynomial identity computes a Toeplitz-wall entry
  through an even condensation pivot whenever two earlier diagonal
  entries are units. It gives a fixed-radius finite-ring branch at
  arbitrary row height; larger nonunit regions remain uncovered.
tags: []
sources: []
id: L790
statement: |
  For a bi-infinite sequence over any commutative ring, put
  S_(m,n)=det(theta_(n+j-i))_(0<=i,j<=m) for m>=0,
  S_(-1,n)=1 and S_(m,n)=0 for m<-1. Fix m>=2 and n. Write
  d=S_(m,n), c=S_(m-1,n), b_j=S_(m-2,n+j),
  a_j=S_(m-3,n+j), and t=S_(m-4,n). Then the polynomial identity
  a_(-1) a_1 d = -t c^2 - b_0^3 + 2 a_0 b_0 c
    + b_(-1)^2 b_2 + b_(-2) b_1^2 - b_0 b_(-2) b_2
  holds, including at zero or nonunit b_0. In Z/(2^q), q>=1,
  whenever a_(-1) and a_1 are odd it uniquely determines d from
  the displayed earlier-row residues using only unit inversions.
  The ordinary Desnanot-Jacobi branch determines d when b_0 is odd.
  Together these are radius-four rules independent of m,n and every
  conductor/order, for precisely their stated unit conditions. They
  determine d mod 2^q and min(v_2(d),q), with the latter capped at q
  when d=0, but do not distinguish exact integer zero from a nonzero
  multiple of 2^q. No completeness claim for all nonunit pivots is made.
status: proved
tier: 0
lean: Collatz.L790.claim
depends_on: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L790_unit_skip_wall_identity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L790_unit_skip_wall_identity/_proof|_proof]]: Desnanot-Jacobi proved as a universal polynomial identity, then eliminated
to cancel the problematic pivot symbolically before specialization.

[[theory/g2_divergence/L790_unit_skip_wall_identity/evidence/_index|evidence/]]: Direct determinant checks of the universal four-row identity and legal
finite-ring branches, with an even nonzero pivot witness and explicit
refusal of uncovered first-pair parity windows.

***

**Standing.** Complete author argument by Plasma AI, tier 0; no independent
review. The [proof](_proof.md) derives the polynomial identity before any
specialization. Its symbolic cancellation is not division by an even
residue. The declaration named in the `lean:` field,
`Collatz.L790.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0).

This advances the nonunit branch of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/_index|the carry-sensitive wall sketch]].
It complements
[[theory/g2_divergence/L789_reciprocal_carry_strip/_index|L789's independent digit construction]]:
the present rule has bounded radius at arbitrary row height, whereas
L789's complete direct decoder has a fixed height parameter. Neither
claims a complete ring frame algorithm.

An isolated parity-zero condensation pivot has the required earlier
diagonal units when its full immediate parity frame is nonzero. Larger
parity-zero squares can fail both branches. In particular the first-pair
target entries at row 8, column 76 fail both unit tests at both signs.
That is an uncovered case, not evidence that a broader rule is impossible.

**How to verify.** From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L790_unit_skip_wall_identity/evidence/main.py
```

The driver checks polynomial identities, legal finite-ring inversions,
and explicit nonunit controls from direct determinants. The field frame
theorems are comparison material only; no unexamined proof is imported.

## Roadmap

The displayed identity and conditional local rules are proved at author
standing. L793 handles completed finite parity windows through a growing
inverse carrier, including the two named failures. A fixed scalar wall
constructor and any exact-zero information its consumer needs remain
separate obligations.
