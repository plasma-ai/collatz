---
name: theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_proof
desc: |
  Proof of L258: the assembly argument — the twenty-class kill map
  is exactly the union of the three committed shape verdicts, each
  kill an instance of one of the seven structural walls, and the
  six-clause replacement spec is forced clause-by-clause by the
  walls; the vise (W-DET above, BS-3 below) prices the residual
  face.
tags: []
sources: []
created: 2026-07-24T05:45:00Z
updated: 2026-10-07T20:09:20Z
---

# theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_proof

[[theory/wall/wallb/d4_d5/L258_flip_atom_face_obituary/_index|..]]

***

Conventions as in the statement (charter family; the admission bar
and leg-(iii) protocol are stated on the card and bind the three
shape rows). This row is an assembly theorem: every mathematical
input is a committed, machine-run verdict or lemma of L255, L256,
or L257, and the proof consists of (a) exhibiting the kill map as
exactly the union of the three rows' class tables, (b) exhibiting
each kill as an instance of a structural wall proved on its source
row, and (c) deriving the replacement spec from the walls. Nothing
below re-proves a shape-row lemma.

## 1. The kill map is exactly the union of the shape verdicts

L255 (f2) names six classes f2-a..f2-f and kills each with a named
leg; L256 (f1) names six classes f1-a..f1-f likewise; L257 (f3)
names eight classes f3-a..f3-h likewise. The kill map on the card
lists these twenty classes, ids in order, each with its shape row,
killing leg, and one-clause mechanism transcribed from the row's
committed statement. Completeness is structural: the three shapes
are the program's registered candidate shapes (no shape was added
after registration), and each row's class list is that row's fenced
inventory of its shape's named observables. So the map neither adds
nor drops a class: 6 + 6 + 8 = 20. The evidence leg validates the
arithmetic and the per-row attribution mechanically.

## 2. Each kill is an instance of a structural wall

The seven walls, each a lemma proved (exact, and uncapped where its
row says so) on its source row:

- **W-DET** = Lemma F2-D (L255): the pole choice is a coordinate of
  realized fixed data — one-step linear recovery
  c = 2^{e_0} v_1 - q v_0, aggregate sign recovery; corollary: no
  (v_0, word) tuple realized at both c. The provenance bracket
  (corollary entailed by F2-S + step equation + L252's M0; framing
  new) rides every citation.
- **W-SEP** = Lemma F2-S (L255): the forced first letters at c and
  -c always differ; same-word membership flips are letter-zero pole
  geometry.
- **W-COH** = Lemma F1-COH (L256): sign(2^{E_b} x_{b+1} -
  q^{ell_b} x_b) = c on every realized block and sub-segment; block
  and window structure add zero pole resolution beyond the single
  global coordinate bit.
- **W-SK** = Lemma F1-SK (L256): the duty's Lambda_b-signs are
  (q, ell_b, E_b) skeleton — c-free, mu-portable; duty-signs mix
  while pole-signs are constant.
- **W-ONE** = Lemma F3-T (L257): one invariant signed system; the
  c-slot of every labeled read is target-point location; the shift
  identity, rewritten invariantly, has no c-slot.
- **W-CONG** = Lemmas F3-P + F3-M (L257): the last-letter parity
  bit is the mod-3 layer of C2'a membership; membership at full
  congruence depth IS realization; strict-sense blocked is empty.
- **W-LOC** = Lemma F3-W (L257) plus the r = 1 degeneracies:
  shift-paired witnesses never share v_0 (the 4-vs-2 valuation
  obstruction) nor words; the pairing has no common domain at fixed
  integers.

Instance check, class by class (mechanism column of the kill map):
f2-a, f2-b, f2-f and the T2-side kills f1-b, f1-e, and f3-a's
secondary read are data-determination instances of **W-DET**; f2-d and
the letter-zero half of f2-e are **W-SEP**; f1-a is C2'a at block
granularity and f2-c is C2'a verbatim — congruence-genre kills whose
walled form is **W-CONG** at their granularities (the automatic-FAIL
genre of leg (iv)); f1-c is **W-SK**; f1-d and f2-e's regeneration
half are location reads — **W-ONE**'s genre at the orbit level (exact
localization BSD(c; n) = BSD(+1; c*n)) with W-SEP supplying the stream
regeneration; f3-a, f3-e, f3-h die by **W-CONG** (F3-M/F3-P); f3-b
dies by **W-ONE**'s transport clause (SPA == MA); f3-c, f3-g, and
f3-h's location half die by **W-ONE**'s reconstruction; f3-d's value
read dies by **W-DET** (selector bit = F2-D margin sign of the
selected chain) and its pairing read by **W-LOC**; f3-f's pacing read
is the pole label itself (leg (i)) and its E-pacing is C2'a-genre
transport. The two T1 chart-label deaths, f1-f's cell selection (legs
(i)/(iii) on L256) and f3-f's pacing read, land on no wall: each dies
by definition at leg (i). Every other kill lands on a wall; no kill
needs a wall not listed; the walls' lemmas and source rows are
validated mechanically in the evidence.

## 3. The replacement spec is forced by the walls

Let O be an exact observable that consumes the pole choice at fixed
integers — i.e. O concludes differently at c and -c on the same
fixed integer data, beyond congruence bookkeeping, one-bit
skeleton, and localization signature. Then:

1. O cannot read c from realized-chain data: on realized data c is
   a coordinate (W-DET), and reading a coordinate back is
   data-determination, not consumption. So O reads c on NON-realized
   (counterfactual or family) evaluations — clause (1).
2. O cannot factor through block/window granularity: every window
   of every realized chain reads the same single orientation bit
   (W-COH) — clause (2).
3. O cannot factor through word skeleton: the duty-sign series and
   every letter-sum/comparison read are c-free (W-SK), and one-bit
   skeleton is the automatic-FAIL genre — clause (3).
4. O cannot factor through labeled tables or fibers of the one-map
   presentation: there the c-slot is target-point location (W-ONE),
   and location reads are localization signature — clause (4).
5. O cannot factor through realization/membership congruence: that
   read is C2'a verbatim at full depth (W-CONG), the automatic-FAIL
   genre — clause (5).
6. O cannot read the shift pairing at fixed integers: the pairing
   has no common domain there (W-LOC) — clause (6).

Each clause cites a distinct wall, and no clause is entailed by the
others: the walls govern pairwise different factorization channels
(realized data, windows, skeleton, labeled fibers, congruence, the
pairing's domain), and for each clause the corresponding shape rows
exhibit observables killed by that wall and no other. So the spec
is exactly the conjunction, none redundant.

## 4. The vise

The realized side is walled from ABOVE by W-DET: no flip with both
sides realized exists at fixed (integers, word) — else the margin
identity 2^E v_r - q^r v_0 = c*rho with rho > 0 (L252's M0) breaks.
The unrealized side is priced from BELOW by the BS-3 fence (the
atlas floor: a surviving candidate needs MORE than (shell, phase)
resolution — cited as a fence, never consumed as a bound). Both
jaws are theorem-grade. What remains for any surviving consumer is
the strip between them: order data coupled to the pole on
non-realized evaluations, beyond location, membership congruence,
and skeleton — the missing mechanism named by the parent program
(order-coupled point-anchored value data), specialized to the
pole-choice face. That strip is this row's open door.

## 5. Why this cannot work (the dead-end summary)

Twenty named ways to read the pole at fixed integers were defined
exactly, run against the five-leg bar kill-first, and each died at a
named leg; the deaths are not twenty accidents: all but the two T1
chart-label deaths are instances of seven structural walls, each an
exact lemma of a committed row. Any successor candidate faces the
six-clause spec, with both sides of the vise theorem-grade. The
named-class NO is final on its terrain; the residual outside the named
classes is open, priced, and inherited by any successor program — a
fence-bounded not-found is a fence datum, never a non-existence datum.
