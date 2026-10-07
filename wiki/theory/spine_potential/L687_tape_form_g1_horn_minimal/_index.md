---
name: theory/spine_potential/L687_tape_form_g1_horn_minimal
desc: |
  L687: the minimal G1 tape form. L527 is equivalent to TIF*_min: every parity
  word satisfying positional H1 has a 2-adic seed with infinitely many
  nonzero binary digits. The DIV* hypothesis is absent. Equivalent, never a
  reduction; tape coordinate, not keyhole coordinate. Map: T.
tags: []
sources: []
id: L687
statement: |
  Map convention: `T(x) = (3x+1)/2` for odd `x` and `T(x)=x/2` for even
  `x`, on `Z_{>=1}`; the parity word records parity before each step. For
  a parity word `w`, let `ν(w) in Z_2` be L601's 2-adic seed and let
  `H1(w)` be the positional form of L527's condition that checkpoint
  depths tend to infinity along pd times. Define `TIF*_min` to say that
  for every parity word `w`, `H1(w)` implies that `ν(w)` has infinitely
  many nonzero binary digits. Then L527's statement that no divergent
  positive T-orbit has checkpoint depths tending to infinity along pd
  times is equivalent to `TIF*_min`. In particular, no DIV* hypothesis
  occurs in the tape form. An equivalence, never a reduction. [map: T]
status: proved
tier: 0
lean:
depends_on: [L527, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T19:47:48Z
---

# theory/spine_potential/L687_tape_form_g1_horn_minimal

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L687_tape_form_g1_horn_minimal/evidence/_index|evidence/]]: Exact finite H1/pd content checks for L687: checkpoint depth versus odd-run
length, the depth-size bound, and finite pd censuses on canonical orbits.

***

## Significance

This is the first minimal G1 iff-component in the tape chain. It removes the
redundant DIV* hypothesis from the word-side statement: on the finite-support
slice, H1 itself forces divergence.

## Proof

The proof is the Lean theorem `Collatz.L601.l527_iff_tifStarMinimal` (the
card's `lean:` field is empty; see Current standing). [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] first proves
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] equivalent to its original TIF* form. It then proves that a word with H1
and finite binary support is realized by a natural number, that \(0\) cannot
satisfy H1, and that H1 on a natural orbit forces divergence. Consequently the
DIV* premise in TIF* is automatic exactly where finite support could falsify
its conclusion. Thus TIF* is equivalent to `TIFStarMinimal`, and composition
gives the displayed iff with L527.

The hypothesis removal is exact: it does not assert that an arbitrary
non-realized H1 word satisfies DIV*. Such a word already satisfies the
conclusion whenever its seed lacks finite support.

## Scope and sign-site

Equivalent, never a reduction: this row does not prove L527. It is a theorem
about the L601 tape coordinate, not the keyhole coordinate, and asserts no
identification between them. The \(+1\) enters the tape through the cylinder
carry and \(\nu(\operatorname{tail}w)=T(\nu(w))\). The iff consumes that
coordinate dictionary but supplies no sign-dependent exclusion; a future G1
kill must spend the sign-site itself.

## How to verify

The universal proof is
`Collatz.L601.l527_iff_tifStarMinimal`. Finite H1/pd content checks are:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The statement is kernel-held as
`Collatz.L601.l527_iff_tifStarMinimal`, an interior theorem of
L601's namespace — no claim-surface declaration of this card's own exists,
so the ledger row's lean cell is deliberately empty (a lean cell certifies
a claim triple, never a pointer into another claim's namespace). The card/declaration rendering awaits an
independent whole-statement fidelity audit.

## Roadmap

- [x] Minimal iff statement with no divergence binder, proof declaration, and
  finite H1/pd checks.
- [ ] Independent whole-statement fidelity audit.

**Next:**

1. Adversarially falsify the hypothesis-drop rendering, especially the
   finite-support localization and the \(n=0\) boundary.
2. Any G1 kill consumer must spend the \(+1\) at the cylinder-carry sign-site;
   this equivalence alone licenses no kill.
