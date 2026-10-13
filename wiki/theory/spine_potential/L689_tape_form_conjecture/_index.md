---
name: theory/spine_potential/L689_tape_form_conjecture
desc: |
  L689: the charter conjecture entirely in tape coordinates. It is equivalent
  to L526TapeForm and DivStarTapeForm, and equivalently to the split conjunction
  L526TapeForm, TIF*_min, and L528TapeForm. Equivalent, never a reduction;
  tape coordinate, not keyhole coordinate. Map: C/T.
tags: []
sources: []
id: L689
statement: |
  Map convention: `C(n)=3n+1` for odd `n` and `C(n)=n/2` for even `n`;
  `T(x)=(3x+1)/2` for odd `x` and `T(x)=x/2` for even `x`, on
  `Z_{>=1}`; a parity word records parity before each T-step. Use the
  tape predicates of L601's kernel namespace `Collatz.L601`:
  `L526TapeForm` says that every periodic word (some period `p >= 1`)
  whose seed is a positive integer `n` has `n = 1` or `n = 2`;
  `DivStarTapeForm` says that every DIV* word has a seed with infinitely
  many nonzero binary digits; `TIF*_min` says this for every H1 word,
  with no DIV* hypothesis; and `L528TapeForm` says that every DIV* word
  with finite-support seed satisfies H1. Then the charter statement
  `CollatzConjectureC` that every positive C-orbit reaches 1 is equivalent to
  `L526TapeForm AND DivStarTapeForm`. Equivalently, it is equivalent to
  the split conjunction
  `L526TapeForm AND TIF*_min AND L528TapeForm`. These are equivalences,
  never reductions, and the coordinate is the tape coordinate.
  [map: C/T]
status: proved
tier: 0
lean:
depends_on: [L315, L526, L527, L528, L529, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T20:38:16Z
---

# theory/spine_potential/L689_tape_form_conjecture

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L689_tape_form_conjecture/evidence/_index|evidence/]]: Exhaustive exact Boolean composition check for L689's two-factor and split
tape forms over all truth assignments to the three L315 shells.

***

**Dependency roles.** [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] is the
first shell factor in L315's displayed three-factor reformulation;
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] is the second
shell factor;
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] is
the third shell factor;
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] is the
shell identified with the conjunction of the second and third factors by
the cited kernel theorem. These are target statements in the equivalence.

## Significance

This is the tape-coordinate statement of the full charter conjecture. It
composes, without reshaping L315, the G0 tape bridge and the assembled
divergence tape bridge. The same theorem split through L688 gives one word-side
factor per L315 shell.

## Proof

The two-factor proof is the Lean declaration
`Collatz.L601.collatzConjectureC_iff_tape_forms` (the card's `lean:` field is
empty; see Current standing).
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]] gives

\[
 \mathrm{CollatzConjectureC}
 \;\Longleftrightarrow\;
 L526\wedge L527\wedge L528.
\]

Its kernel theorem `noDivergentOrbit_iff_kills` identifies
\(L529\Longleftrightarrow L527\wedge L528\). Rewriting by [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s declarations
`l526_iff_l526TapeForm` and `l529_iff_divStarTapeForm` gives the two-factor
statement. Rewriting the three shell factors by
`l526_iff_l526TapeForm`, `l527_iff_tifStarMinimal`, and
`l528_iff_l528TapeForm` gives the split statement. The split declaration is
`Collatz.L601.collatzConjectureC_iff_tape_forms_split`.

## Scope and sign-site

This is an equivalence, never a reduction, and proves no factor or charter
conclusion. Its \(\nu\) is the L601 tape coordinate, not the windowed
coset-minimum/keyhole coordinate; nothing here identifies the two. The \(+1\)
enters through \(T\) in the cylinder carry and seed-tail recurrence. Logical
composition does not itself spend that sign-site. A future proof of any tape
factor must consume sign information there (or through another named carrier);
the equivalence alone cannot kill a shell.

## How to verify

The universal proofs are
`Collatz.L601.collatzConjectureC_iff_tape_forms` and
`Collatz.L601.collatzConjectureC_iff_tape_forms_split`. The propositional
composition check is:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The statement is kernel-held as
`Collatz.L601.collatzConjectureC_iff_tape_forms`, an interior theorem of
L601's namespace — no claim-surface declaration of this card's own exists,
so the ledger row's lean cell is deliberately empty (a lean cell certifies
a claim triple, never a pointer into another claim's namespace). Both displayed card statements await
non-author whole-statement fidelity audit against their Lean declarations.
On 2026-10-07 the statement's predicate clause was corrected from "the
tape predicates defined in L601" to the tape predicates of L601's kernel
namespace `Collatz.L601`, each defined in prose as its declaration in
`lean/Collatz/G1Tower/L601_TapeInfinitudeForm/Minimal.lean` states it,
since the L601 card defines none of the four by these names.

## Roadmap

- [x] Two-factor and split tape statements, named proof declarations, and
  exhaustive propositional composition check.
- [ ] Independent whole-statement fidelity audit of both forms.

**Next:**

1. Adversarially falsify both card-to-declaration renderings, including
   conjunction association and the no-natural-quantifier scope.
2. Prosecute the factors only with an instrument that spends the \(+1\) at a
   named carrier; this equivalence itself licenses no Collatz conclusion.
