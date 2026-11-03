---
name: theory/spine_potential/L686_tape_form_g2p_horn
desc: |
  L686: the G2-prime horn L528 in tape coordinates. L528 is equivalent to
  saying that every DIV* parity word whose 2-adic seed has finite binary
  support satisfies the positional H1 condition. Equivalent, never a
  reduction; tape coordinate, not keyhole coordinate. Map: T.
tags: []
sources: []
id: L686
statement: |
  Map convention: `T(x) = (3x+1)/2` for odd `x` and `T(x)=x/2` for even
  `x`, on `Z_{>=1}`; the parity word records parity before each step. Use
  L601's tape vocabulary: `ν(w) in Z_2` is the 2-adic seed,
  `DIV*(w)` is the positional cylinder-scale divergence condition, and
  `H1(w)` is the positional form of L527's condition that checkpoint
  depths tend to infinity along pd times. Let `L528TapeForm` state that
  for every parity word `w`, if `DIV*(w)` holds and `ν(w)` has finite
  binary support, then `H1(w)` holds. Then L528's statement that no
  divergent positive T-orbit has a bounded-depth pd subsequence is
  equivalent to `L528TapeForm`. An equivalence, never a reduction. [map: T]
status: proved
tier: 0
lean: Collatz.L686.claim
depends_on: [L527, L528, L529, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T20:13:10Z
---

# theory/spine_potential/L686_tape_form_g2p_horn

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L686_tape_form_g2p_horn/evidence/_index|evidence/]]: Exact finite and logical checks for L686: the H1/not-H2 horn substitution,
canonical seed residues, and the all-even/all-ones DIV* boundaries.

***

## Significance

This is the G2-prime iff-component of the tape-coordinate chain. The tape form
puts the horn conclusion on an unrestricted word, with finite support supplying
the realizer condition.

## Proof

The proof is the Lean theorem `Collatz.L686.claim` (see Current
standing). Suppose [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] and let
\(w\) satisfy DIV* with finitely supported seed. L601's finite-support
criterion (a 2-adic seed with finitely many nonzero bits is a non-negative
integer) realizes \(w\) by a natural \(n\); DIV* excludes \(n=0\), and the cylinder
identity makes this a divergent positive orbit. L528 excludes H2 for that
orbit. The [[theory/spine_potential/L527_g1_tower_kill/_index|kernel horn identity]] `Collatz.L527.h1_iff_not_h2`, transported by
the word/seed realization, gives \(H1(w)\).

Conversely, if a divergent positive orbit satisfied H2, its canonical word
would satisfy DIV* and have the finitely supported seed \(n\).
`L528TapeForm` would give H1, contradicting the same exact horn identity.

## Scope and sign-site

Equivalent, never a reduction: L528 remains open. This is the L601 tape
coordinate, not the keyhole coordinate; no coordinate identification is
asserted. The \(+1\) enters through the cylinder carry / seed-tail recurrence.
This iff rearranges the horn and spends no new sign information, so it licenses
no G2-prime kill by itself. Any consumer must spend at the carry sign-site.

## How to verify

The universal proof is
`Collatz.L686.claim`. Finite statement-content checks are:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The declaration named in the `lean:`
field, `Collatz.L686.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide);
it reuses [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s tape
vocabulary and realization bridges and
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]'s divergence
predicate `L529.DivergentOrbit` (so `depends_on` lists L529), and the same equivalence is also held
as L601's interior theorem `Collatz.L601.l528_iff_l528TapeForm`. No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of
that declaration are retained (no report, grade or decision record naming
its subject date, paths, scope and verdict), so the card stays
author-recorded (tier 0).

## Roadmap

- [x] Exact iff statement, proof declaration, and finite horn checks.
- [ ] Independent whole-statement fidelity audit.

**Next:**

1. Adversarially falsify the DIV*/finite-support/H1 binder translation and the
   H1/not-H2 use.
2. A future horn kill must spend the \(+1\) at L601's carry recurrence; this
   equivalence alone licenses none.
