---
name: theory/spine_potential/L684_tape_form_cycle_shell
desc: |
  L684: the G0 cycle shell in tape coordinates. The orbit statement L526 is
  equivalent to saying that every periodic parity word with a positive
  integral 2-adic seed has seed 1 or 2. Equivalent, never a reduction; the
  coordinate is the tape coordinate, not the keyhole coordinate. Map: T.
tags: []
sources: []
id: L684
statement: |
  Map convention: `T(x) = (3x+1)/2` for odd `x` and `T(x)=x/2` for even
  `x`, on `Z_{>=1}`; the parity word records parity before each step. For a
  parity word `w : N -> {0,1}`, let `ν(w) in Z_2` be L601's 2-adic seed,
  and call `w` periodic when there is a `p >= 1` such that
  `w(k+p)=w(k)` for every `k`. Let `L526TapeForm` be the statement that
  for every periodic `w` and every natural number `n >= 1`, if
  `ν(w)=n`, then `n=1` or `n=2`. Then the statement that every positive
  T-periodic point is 1 or 2 (L526) is equivalent to `L526TapeForm`. An
  equivalence, never a reduction. [map: T]
status: proved
tier: 0
lean: Collatz.L684.claim
depends_on: [L526, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T19:56:39Z
---

# theory/spine_potential/L684_tape_form_cycle_shell

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L684_tape_form_cycle_shell/evidence/_index|evidence/]]: Exact finite corroboration for L684: exhaustive binary-word census through
period 16, with the cylinder equation returning only positive seeds 1 and 2
and every admitting word checked against its seed's actual parity word.

***

## Significance

This is the G0 iff-component of the tape-coordinate equivalence chain. It
removes the orbit quantifier from the cycle shell without changing its logical
strength.

## Proof

The proof is the Lean theorem `Collatz.L684.claim` named under How to verify.
Its two mathematical directions are as follows.

If [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] holds and a \(p\)-periodic word has \(\nu(w)=n\ge1\), the seed-tail
recurrence iterated \(p\) times gives
\(\nu(\operatorname{tail}^p w)=T^p(n)\). Periodicity makes the left side
\(\nu(w)=n\), so \(n\) is a positive \(T\)-periodic point; L526 gives
\(n=1\) or \(n=2\).

Conversely, if \(T^p(n)=n\), the canonical parity word of \(n\) is
\(p\)-periodic and its 2-adic seed is \(n\). Applying `L526TapeForm` gives
\(n=1\) or \(n=2\), which is L526.

## Scope and sign-site

Equivalent, never a reduction: this row proves no cycle kill. The coordinate
is the L601 tape coordinate \(\nu\), not the windowed coset-minimum/keyhole
coordinate; no coordinate identification is asserted. The Collatz \(+1\)
enters the word side through \(T\) in the seed-tail recurrence, equivalently
through the cylinder carry. This iff uses that recurrence to transport
periodicity but supplies no sign-consuming cycle obstruction. Any consumer
claiming a kill must spend at that carry sign-site.

## How to verify

The universal proof is `Collatz.L684.claim` in
`lean/Collatz/SpinePotential/L684_TapeFormCycleShell/Proof.lean`, with the
statement transcribed in the sibling `Statement.lean`; the same iff is also
`Collatz.L601.l526_iff_l526TapeForm` in
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean`. The evidence is
finite statement-content corroboration:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The declaration named in the `lean:`
field, `Collatz.L684.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it
builds on the seed lemmas of [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s
Proof module. No `Fidelity.lean` pins are retained for it, and no independent
whole-statement fidelity audit of that declaration is retained (no report,
grade or decision record naming its subject date, paths, scope and verdict),
so the card stays author-recorded (tier 0).

## Roadmap

- [x] Exact iff statement, proof declaration, and finite content check.
- [ ] Independent whole-statement fidelity audit of this card against the Lean
  declaration.

**Next:**

1. Adversarially falsify the card-to-declaration rendering; retain tier 0 until
   a non-author audit survives.
2. A future cycle-kill consumer must spend the \(+1\) at L601's cylinder-carry
   recurrence; this equivalence alone licenses no kill.
