---
name: theory/spine_potential/L688_tape_form_horn_partition
desc: |
  L688: the divergence tape form partitions exactly into the minimal G1 tape
  horn and the G2-prime tape horn. DivStarTapeForm is equivalent to
  TIF*_min and L528TapeForm. Equivalent, never a reduction; tape coordinate,
  not keyhole coordinate. Map: T.
tags: []
sources: []
id: L688
statement: |
  Map convention: `T(x) = (3x+1)/2` for odd `x` and `T(x)=x/2` for even
  `x`, on `Z_{>=1}`; the parity word records parity before each step. Use
  L601's tape predicates: `DivStarTapeForm` says that every DIV* word has
  a seed with infinitely many nonzero binary digits; `TIF*_min` says this
  for every H1 word, with no DIV* hypothesis; and `L528TapeForm` says
  that every DIV* word with finite-support seed satisfies H1. Then
  `DivStarTapeForm` is equivalent to
  `TIF*_min AND L528TapeForm`. An equivalence, never a reduction.
  [map: T]
status: proved
tier: 0
lean:
depends_on: [L315, L527, L528, L529, L601]
created: 2026-07-31T03:30:00Z
updated: 2026-10-07T20:05:55Z
---

# theory/spine_potential/L688_tape_form_horn_partition

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L688_tape_form_horn_partition/evidence/_index|evidence/]]: Exact logical composition check for the tape horn partition under the
localization fact H1 plus finite support implies DIV*, with exact boundary
words.

***

## Significance

This is the tape-side horn partition. It packages the two divergence horns
without orbit quantifiers and is the composition joint represented separately
by L685, L687, and L686.

## Proof

The proof is the Lean theorem `Collatz.L601.divStarTapeForm_iff_horns` (the
card's `lean:` field is empty; see Current standing); its kernel term
rewrites the L529 horn partition through the three tape iff-components.
There is also a direct pointwise reading.

If `DivStarTapeForm` holds, `L528TapeForm` is immediate because its finite-seed
premise is impossible. If an H1 word had finite-support seed, localization
would realize it by a natural orbit and the L601 H1 theorem would force DIV*,
contradicting `DivStarTapeForm`; hence `TIF*_min`.

Conversely, assume `TIF*_min` and `L528TapeForm`. If a DIV* word had
finite-support seed, the second statement would give H1 and the first would
forbid finite support, a contradiction. Thus `DivStarTapeForm` holds.

## Dependency audit

The named Lean proof rewrites through
[[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315's theorem]] `Collatz.L315.noDivergentOrbit_iff_kills`, the [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] H1/not-H2 partition, the
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]] and [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] shells, and [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s tape declarations. Those are substantive
proof reads, so all five rows are declared in `depends_on`; the edges are not
decorative lineage.

## Scope and sign-site

Equivalent, never a reduction: the partition kills neither horn. This is the
L601 tape coordinate, not the keyhole coordinate; no coordinate identification
is asserted. The \(+1\) enters through the cylinder carry / seed recurrence,
but this logical partition spends no new sign information. Any consumer
claiming a kill must spend the sign-site independently.

## How to verify

The universal proof is
`Collatz.L601.divStarTapeForm_iff_horns`. The finite/logical corroboration is:

```sh
python3 evidence/main.py
```

## Current standing

Proved, tier 0 — author-recorded. The statement is kernel-held as
`Collatz.L601.divStarTapeForm_iff_horns`, an interior theorem of
L601's namespace — no claim-surface declaration of this card's own exists,
so the ledger row's lean cell is deliberately empty (a lean cell certifies
a claim triple, never a pointer into another claim's namespace). The statement pairing and direct dependency
reading await non-author whole-statement fidelity audit.

## Roadmap

- [x] Exact horn-partition iff, proof declaration, dependency audit, and
  executable logical check.
- [ ] Independent whole-statement fidelity audit.

**Next:**

1. Adversarially falsify the localization-dependent forward implication and
   the exact Lean dependency surface.
2. Any horn-kill consumer must spend the \(+1\) at L601's carry recurrence;
   this equivalence alone licenses none.
