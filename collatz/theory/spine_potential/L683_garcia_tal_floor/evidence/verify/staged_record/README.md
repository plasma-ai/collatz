---
name: theory/spine_potential/L683_garcia_tal_floor/evidence/verify/staged_record/README
title: L683 author record and correspondence material
desc: Scope and identity of the L683 author record inspected by the independent fidelity audit.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-09-05T00:54:50Z
---

# L683 author record and correspondence material

***

This directory retains the author record inspected by the independent
fidelity audit. It does not itself warrant a tier; the claim's standing and
the independent assessment are recorded outside this author record.
No priority claim ("first formalization") is established.
`GarciaTalFloor`'s hypothesis (a divergent positive orbit) is
satisfied by no known `n`; nothing here bears on the conjecture itself.

## Mathematical and correspondence decisions

1. **Retained byte set.** The files at
   `lean/Collatz/SpinePotential/L683_GarciaTalFloor/` correct the refuted
   "independent routes" documentation in `Proof.lean` and `Fidelity.lean`.
   The author record identifies the correction as comment-only, with
   equality of the comment-stripped canonical and corrected byte sets.
   The audited files are the eight modules as landed on
   2026-07-31T12:00:15Z, unchanged at the fidelity audit's frozen tree of
   2026-07-31T18:05:36Z; the independent fidelity report records its
   cross-check of this author account.
2. **Declaration binding.** `lean: Collatz.L683.claim` identifies the
   kernel declaration and does not promote the claim by itself.
3. **Independence-sentence correction.** `statement_correspondence.md`
   contains the corrected account of the proof routes.
4. **Quantitative scope.** The census-route numbers are retained, but the
   original author's statement that "consumers do not
   get an explicit bound" was too strong: the dyadic packaging's
   `finiteSum_le_floorBound cvg_gt6Dyadic` bounds every partial sum by
   `floorBound`, closed form `29 + 2·1600 + 6·160000 = 963229`. The staged
   note carries the amended, precise version.
5. **Namespace scope.** Nine generic declarations remain in the plain
   namespace. The author assessment found no fully qualified collision in
   the audited tree. Any future namespace refactoring must preserve the
   statement correspondence and re-run the affected checks.

## Contents

- `statement_correspondence.md` — corrected proof-route and quantitative
  scope notes, the walk-coverage union, axiom assessment, and the canonical
  and corrected byte sets.
- `LANDING.md` — the author assessment's scope and relation to the
  subsequent independent fidelity audit.

## Runnable checks

```sh
cd lean
lake build
lake exe audit --check
```
