---
name: theory/models_computation/L13481_two_transposition_finite_orbit_decision
desc: |
  L13481 (finite orbits of two class transpositions): for two given
  individual canonical class transpositions it is decidable whether
  every orbit of the group they generate on Z is finite. At most two
  routing patterns reduce the question to one partial affine map or four
  restricted four-step maps, each decided by proper containment of
  progressions. Proved; author-recorded; tier 0.
tags: []
sources: []
id: L13481
statement: |
  Every-orbit finiteness is decidable for two given individual canonical
  class transpositions of the integers. An individual canonical class
  transposition swaps r+mk with s+nk for all integers k, where 0<=r<m,
  0<=s<n, and the two residue classes are disjoint. Let a swap
  A0=r0+m0 Z with A1=r1+m1 Z, and let b swap B0=s0+n0 Z with
  B1=s1+n1 Z; the input comprises these eight integers, and the question
  is whether every orbit of <a,b> on Z is finite. Orbit sizes need not
  be bounded.
status: proved
tier: 0
depends_on: []
created: 2026-11-10T23:06:18Z
updated: 2026-11-26T21:53:56Z
---

# theory/models_computation/L13481_two_transposition_finite_orbit_decision

[[theory/models_computation/_index|..]]

***

## Significance

This is the two-generator variant of
[[problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|Kourovka
18.47(a)]], whose target is three generators; it does not settle that target.
With [[theory/models_computation/L13480_eight_transposition_finite_orbit_completeness/_index|L13480]],
which makes the question Pi^0_2-complete for eight or more generators, it
brackets the generator counts at which the question changes character. This
page makes no claim of priority.

## Proof

The proof of record is on
[[research/models_computation/ct_finite_orbits/two_generators|the
two-generator decision procedure]]. A single canonical partial affine map has
an infinite component exactly when one of its domain and image progressions is
a proper subset of the other (Lemma 1). The b edges route between the classes
of a in at most two of the four endpoint patterns, because three would force a
noncyclic subgroup of a cyclic group (Lemma 2), and each pattern is computed by
generalized CRT. An adjacent routing set reduces the question to one partial
affine map; two opposite routing sets reduce it to four restricted four-step
maps. The proof uses only elementary arithmetic and graph arguments, with no
external premise.

## How to verify

Read the proof of record and the
[[research/models_computation/ct_finite_orbits/evidence/verify/two_generators/report|fresh-context
adversarial review]]. From the repository root,

```sh
uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/main.py
```

runs the decision procedure with exact integer arithmetic on all 2415 unordered
pairs with moduli at most six, among the page's other checks, and checks the
census against the count of pairs with an infinite orbit in each intersection
type in the table of
[[../library/kohl_2011_cycle_structure_products_two_class_transpositions/_index|Kohl's
paper on products of two class transpositions]]. Every
negative answer supplies an integer and a word of length two or four whose
iterates are infinite by the proper-containment criterion. The finite checks
test the implementation, not the universal theorem.

## Current standing

Proved, tier 0: author-recorded. The fresh-context adversarial review of
2026-11-03 examined the page's complete mathematical body with its
implementation and found no substantive defect; its separately written checker
covers all 15225 pairs with moduli at most eight. It is a scoped, ungraded
review that does not verify the historical source attributions, so it raises no
tier. The implementation differs from the one examined in raising its failures
as explicit exceptions and in an added check of the census against Kohl's
per-type infinite-orbit counts, and the examined "Examples and executable
checks" section gained a clause describing that check; neither change touches
the statement or the proof.

## Roadmap

- [x] A complete arithmetic decision procedure for two generators
- [ ] Independent fresh-context adversarial verification with a grade (tier 1)
