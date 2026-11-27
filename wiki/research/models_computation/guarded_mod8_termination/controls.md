---
name: research/models_computation/guarded_mod8_termination/controls
desc: "Cycle-preserving 3x-1 and 5x+1 controls and the finite-numeral integrality boundary."
tags: []
sources: []
created: 2026-10-24T11:22:40Z
updated: 2026-10-24T11:27:40Z
---

# research/models_computation/guarded_mod8_termination/controls

## 3. Controls and the positive-integer input

For 3x-1, use the guarded SINGLE-DIGIT labelled system with tR->1R,
excluding odd sources 1 mod 8. The literal triple-suffix variant misses
the small numerals 5,7 and is not a valid cycle control. The corrected
system contains the explicit rewrite loop

    LftR -> Lf1R -> L0tR -> LttR
          -> Lt1R -> L2fR -> LftfR -> LftR,

with values 5 -> 7 -> 10 -> 5 at its dynamic steps. Prefix labelling
lifts this entire loop. Therefore a complete B- or D-removal certificate
for that corrected control cannot exist.

The 5x+1 base-5 analogue retains the trajectory

    17 -> 43 -> 108 -> 54 -> 27 -> 68 -> 34 -> 17.

Every odd source is 1,3 or 5 mod 8 and every value has at least three
digits below its leading 1, so the triple-suffix control retains the
cycle. Its canonical carry derivations use B, and all steps use D;
neither removal mode can complete. The local evidence checks these finite rewrite cycles exactly.

On the full T system, dimension-1 success is an encoding-error signal.
The finite checks below are certificate replays and cycle checks; they make no SAT/UNSAT claim about that full system.

The rewriting equivalence uses a finite numeral with a left boundary
equal to 1. It does not apply to left-infinite 2-adic words. The arctic
obstruction also uses genuine positive finite numerals, through the
Terras residues and a finite positive high parameter. It proves an
inability of a specified certificate class, so it implies no false
termination statement on either cyclic control.
