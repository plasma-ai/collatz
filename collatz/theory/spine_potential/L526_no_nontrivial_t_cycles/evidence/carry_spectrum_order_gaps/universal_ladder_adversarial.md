---
name: theory/spine_potential/L526_no_nontrivial_t_cycles/evidence/carry_spectrum_order_gaps/universal_ladder_adversarial
title: Refutation-first audit of the universal-prefix candidate
desc: |
  Same-author refutation-first notes on the universal-prefix
  candidate proof: the dependency chain, the attacks attempted, and
  the surviving scope caveats. Not the independent fresh-context
  audit a tier change requires.
tags: []
sources: []
created: 2026-07-31T19:46:03Z
updated: 2026-07-31T19:46:03Z
---

# Refutation-first audit of the universal-prefix candidate

***

This is a same-author audit, not the independent fresh-context audit required
for a tier change.

## Short dependency chain

1. The map `q_i -> d_i=q_i-i -> e_j=d_{K-1-j}` is a bijection from cell
   words to nonincreasing sequences of length `K` and height at most `A-K`.
2. Direct reindexing gives the exact normalized-deviation identity (1) in
   `universal_ladder_lemma.md`.
3. A universal sequence missing the height constraint costs at least `B_H`;
   one missing the length constraint costs at least `B_L`.  Therefore below
   their minimum the finite cell and universal set are equal.
4. Filed corner inequalities imply `B_H<B_L` and put every live target below
   `D_0`.
5. Seven explicit positive tail increments put eight universal rungs between
   every target and `B_H`, so no unproved gap-density assertion is needed.

## Counterexample attacks

- **Wrong anchor.**  Replacing `m_K` by `3^K` changes the identity by 8.
  The proof uses `m_K` until target offsets are taken; the executable checks
  both anchors at toys.
- **Non-injective universal values.**  Two finite `e` sequences with equal
  `Phi` embed in one larger carry cell.  Least-valuation decoding makes that
  cell injective, ruling out a collision.  The prefix claim would in any case
  remain a multiset equality without this step.
- **A long, low sequence below the height cap.**  This is the serious missing
  case in a height-only argument.  It produces the independent threshold
  `B_L`; the corner comparison `B_H<B_L` is load-bearing and explicit.
- **Equality at the cap.**  The first forbidden height sequence occurs at
  `B_H`, so the theorem is deliberately half-open.  Every constructed rung
  is strictly below it.
- **Fewer than eight successors.**  The sequences `(h,h-4,1^r)`, `0<=r<=7`,
  are eight distinct rungs strictly above the entire band.  Hence the nearest
  eight exist below the cap even without any uniform universal-gap bound.
- **Toy-only cap law.**  The algebra proves the cap exactly.  Independently,
  the four toy mismatch ranks satisfy `R*=rank(B_H)-7` exactly, the indexing
  forced by an eight-entry upper window.
- **Corner window constant too optimistic.**  The proof does not use a
  rounded logarithm.  It uses the exact filed literals `X*` and `t0` and the
  positive rational margin `767/500-X*/t0` written by the audit.
- **Completion/twin false positive.**  The theorem is intentionally
  sign-blind and proves no non-hit.  A twin closure is represented by its
  displacement landing exactly on a universal rung; that live obstruction is
  neither erased nor claimed solved.

## Known barriers

The argument does not form a low-degree polynomial certificate, average over
translations, decode a target's 2-adic digits, or cover candidate phases.  It
therefore does not evade a standing wall by sleight of hand.  Instead it
proves that the route's proposed *shape* coordinate contains no corner cell
address before cap pressure.  The remaining displacement membership problem
is the same distinguished-phase obstruction priced by the p-adic depth wall.

## Residual audit risks

1. REVIEW must check the exact interpretation of the route's “shape layer”:
   the theorem makes the ladder universal, while the displacement still
   selects which universal rank gap is seen.
2. REVIEW must re-read the two filed numeric hypotheses (`Delta/3^K` and the
   live `x` window) from their owning evidence, not trust this scratch copy.
3. A formal kernel proof is absent.  The present verification is exact but
   bounded; it audits algebraic consequences rather than replacing the
   quantified paper proof.
