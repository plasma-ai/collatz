---
name: theory/g0_cycles/L2929_rational_binary_rotation_supplier
desc: "A primitive rational source above 153 defeats every binary macro choice; one additional rotation repairs its full denominator."
tags: []
sources: []
id: L2929
statement: |
  Every primitive positive rational odd 3x+1 cycle with minimum
  greater than 33 and a cyclic decomposition into (1^s,2,2),
  s in {0,1,2}, has a target of the same presented K,A and reduced
  denominator dividing the source denominator, obtained by replacing
  each macro independently by either (1^(s+1),3) or (1^s,3,1).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T12:03:02Z
updated: 2026-10-27T12:03:02Z
---

# theory/g0_cycles/L2929_rational_binary_rotation_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_refutation|_refutation]]: The complete binary failure, its integer-lift separation, and a one-rotation repair.

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence/_index|evidence/]]: A complete binary choice check, an independent residue recurrence, exact integer intervals and a repaired literal target.

***

**Standing.** Author-recorded refutation, tier 0. The exact source has
K=58,A=92, minimum between 153 and 154, and full cancellation
g=2435041. Every one of the 131072 binary choices fails. The source
is nonordinary, with denominator 99230961571191723127.

This defeats the rational, height-guarded extension of the
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer|coupled binary selector]].
It does not refute the selector on ordinary unit-forcing sources.

Allowing the additional word (3,1,1) at the last macro supplies a
positive primitive target of the same full denominator with seventeen
blocks instead of thirty-four. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|integer interval construction]]
keeps this repair and the exact remaining ordinary-source gap.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2929_rational_binary_rotation_supplier/evidence/main.py`.

## Roadmap

The displayed rational supplier is refuted. The ordinary specialization
and a uniform selector in the larger literal rotation dictionary remain open.
Neither an absolute source-height bound nor its normalized changed-forcing
version supplies them.
