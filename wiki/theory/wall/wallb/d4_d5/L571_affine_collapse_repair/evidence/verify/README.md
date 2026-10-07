---
name: theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/README
title: L571 — adopted keeper legs of the independent verification
desc:
  The three keeper legs of the batch fresh-context verification's harness carrying L571's
  refutation-failed pass — exact-arithmetic, bound to their audited pages,
  author-independent — with the run commands, GREEN sentinels, and each leg's
  route relation to the author evidence stated exactly.
tags: []
sources: []
created: 2026-07-31T09:25:49Z
updated: 2026-10-07T22:03:13Z
---

# L571 — adopted keeper legs of the independent verification

***

The three legs of the batch fresh-context verification's harness whose
refutation-failed pass carried this row's tier for the statement as it
stood before 2026-10-07 (the card's earlier-verification paragraph holds
the grading record; the row is tier 0 since 2026-10-07), adopted here as
the claim-local keeper home. All verdict paths use exact Python integers and
`fractions.Fraction`; no leg imports the author's evidence or uses
floating point. Each leg names its audited page, read from the tree by
path, before checking anything (as filed, each resolved the page at
the frozen pin of 2026-07-30; the index records the conversion).

Run from the repository root:

```sh
python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/predicate_census.py \
  --root . --max-k 6 --max-period-bits 20 \
  --max-scaling-s 6 --max-scaling-k 4

python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/reverse_word_affine.py \
  --root . --max-s 14 --depth 24 --max-k 12

python3 wiki/theory/wall/wallb/d4_d5/L571_affine_collapse_repair/evidence/verify/farkas_survival.py \
  --root . --max-k 12 --max-odd-modulus 31
```

The bounds are part of the commands. GREEN is all three pass
sentinels with exit 0: `predicate census PASS: 15 cells, ...; 342426
bidirectional scaling memberships` with the five-family total
`13/512` at `(K,m,T) = (1,0,7)`; `reverse/affine PASS: 196596
reverse-generated words through s=14; 7200 signed affine/label checks
at depth 24; 288 invariant odd-label slices through K=12`; and
`Farkas/survival PASS: exact cancellations for K=2..12 and K=1
compound; 720 positive invariant-label CRT slices`.

Route relation to the author evidence, stated exactly.
`reverse_word_affine.py` generates every binary word first and solves
the branch equations backwards for its unique class — the opposite
direction from the author's forward start enumeration — and attacks
the affine identity at large positive and negative starts with the
invariant odd-label slices; `farkas_survival.py` checks the Farkas
cancellations as formal integer polynomials in `L = log_2 3` and
builds the sign-sensitive positive CRT slices — neither shares an
enumeration direction or algorithmic primitive with the author route,
so a wrong class derivation in the author code cannot force either to
agree. `predicate_census.py` is NOT structurally disjoint: like the
author's five-family census it ascends a complete power-of-two
period, builds the five sets from the same divisibility predicates,
intersects them, and counts their union — a broader-grid reproduction
of the census, valuable as reproduction, never counted as a disjoint
route.

Each leg prints the concrete failing input of its mutations, so no
leg passes independently of the audited clauses: the census leg
rejects the erroneous compound parameter price `1/256` in place of
the member price `1/512` and a dropped scaling factor; the reverse
leg rejects an all-ones-anchor sign flip and an affine-carry sign
flip; the Farkas leg deletes the load-bearing EVEN3X1 recession row
and confirms the shifted-observable coefficient no longer cancels.
