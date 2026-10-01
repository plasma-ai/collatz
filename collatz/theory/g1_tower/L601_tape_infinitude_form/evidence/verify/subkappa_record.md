---
name: theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_record
title: Terminating-tape quantifier audit — reviewer-filed record (not graded)
desc: |
  A reviewer-filed, not graded verdict on the commissioned sub_kappa
  subject and its plausible referent, L601's terminating-tape
  quantifier surfaces: refuted-as-stated — the name resolves to no
  pinned object, "pd times recur" accepts a singleton inventory, and
  a residue corruption leaves the aggregate green. The finite-support
  realization, divergence transfer, TIF* equivalence, H1 quantifier
  order, vacuity convention, and H1-implies-DIV* collapse survived
  re-derivation. No grading iteration ran.
tags: []
sources: []
created: 2026-08-04T23:27:19Z
updated: 2026-09-05T00:54:50Z
---

# Terminating-tape quantifier audit — reviewer-filed record (not graded)

***

**Standing: reviewer verdict filed; not graded; no tier asserted.** An
isolated fresh-context reviewer filed this verdict at commit
`aca633b3f2da7d2e677e98f97ccf10bf3372f157`; no grading iteration ran
on it, so it stands at reviewer-filed standing only — never as an
accepted grade. No tier move; the L601 row stands as the ledger states
it.

**Verdict as filed: refuted-as-stated**, on these surfaces:

1. **Name resolution (as-filed defect).** The commissioned `sub_kappa`
   name resolves to no object on the permitted pinned surfaces — the
   pinned ledger, the complete L601 tree, and the source
   tape-infinitude lead. Scope fence: this says nothing about
   `sub_kappa` objects elsewhere in the corpus
   (`spine_potential/L527_g1_tower_kill/leads/sub_kappa_stratum_kill`
   exists and was not a permitted surface at the pin).
2. **On L601 as the designated plausible referent (evidence
   surfaces):** the "pd times recur on every tested orbit" label gates
   only `all(v[1] > 0)` — truncating every pd list to `pd[-1:]` still
   prints green, an existential witness accepted for a recurrence
   quantifier; and an isolated low-bit residue corruption changes
   every one-bit tally (33 -> 32) while `main.py` stays green. The
   exact-identity gate IS red-capable (`x_N + 1` gives 120 mismatches
   per seed).

**Surviving, independently re-derived:** the finite-support
realization with no quantifier swap (one fixed `n`, not a sequence
`n_N`), the exact divergence transfer `x_N = P_N(n + S_N)` with its
sandwich, the TIF* equivalence (L527 iff every DIV*-and-H1 word has
infinite seed support), the literal H1 quantifier order with its
deliberate pd-free vacuity, and the H1-implies-DIV* collapse.

**Dual dependency reading, filed with the verdict:** substantively,
L527/L529 are not premises of this card; under a literal reading of
L601's `depends_on` list, the dependency leg would fail because both
are open.

The reviewer's instruments are adopted beside this record:
`subkappa_check_quantifiers.py` (independent exact leg — residue-first
enumeration, structurally disjoint from the author's affine bit-lift;
green on the live tree) and `subkappa_audit_author_gating.py` (the
defect reproducer, taking this card's `evidence/` path). Rerun from
the repository root:

```sh
python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_check_quantifiers.py --max-word-length 10
for CASE in dictionary tape saturation quantifier; do
  ! python3 collatz/theory/g1_tower/L601_tape_infinitude_form/evidence/verify/subkappa_check_quantifiers.py \
    --max-word-length 10 --negative-control "$CASE"
done
```

The quantifier failing input is the singleton pd inventory `{3}` at
threshold `K = 4`: existence is true somewhere but recurrence
(`forall K, exists k >= K`) is false. Each negative control exits
nonzero.
