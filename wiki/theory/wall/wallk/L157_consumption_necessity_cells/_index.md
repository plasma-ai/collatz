---
name: theory/wall/wallk/L157_consumption_necessity_cells
desc: |
  L157 (consumption necessity per cell): for the cycle equation
  x(2^A - 3^m) = c rho(V) of the family M_{3,c}, the mirror
  involution (c, x, V) -> (-c, -x, V) makes the two sign fibers
  isomorphic over every sign-blind atom; hence in any cell where the
  3n-1 cousin has a cycle, no sign-blind refutation of c = +1
  positive integrality exists -- an oriented atom (sign(x), c, or
  c sign(x)) must be read. Witness-free cells carry exhaustive
  sign-blind divisibility refutations. Proved; map: charter C.
tags: []
sources: []
id: L157
statement: |
  Fix integers m, A >= 1. The cell (m, A) is the finite inventory of
  cyclic words V = (e_1, ..., e_m) with integer letters e_j >= 1 and
  e_1 + ... + e_m = A. Write D = 2^A - 3^m and
  rho(V) = sum_{j=1}^{m} 3^{m-j} 2^{E_{j-1}} (E_j = e_1 + ... + e_j,
  E_0 = 0), so that one V-lap of the charter family M_{q,c} at q = 3
  (odd step x -> 3x + c followed by e_j halvings; c = +1 the Collatz
  map C, c = -1 the 3n-1 cousin -- the minus-sign member of the
  family pair) sends x to (3^m x + c rho(V))/2^A, and x in Q is a
  fixed point of the lap iff x D = c rho(V) (the cycle equation);
  rho is c-free and rho >= 1. Classify the atoms of solution data:
  sign-blind atoms B = the word V and all word data, |x|,
  integrality of x, and every divisibility statement about
  (D, rho(V)); oriented atoms = sign(x), the fiber label c, and
  c sign(x). A cell is a minus-witness cell if the cycle equation at
  c = -1 has a positive integral solution; at q = 3 the known
  minus-witness cells are (1, 1) [x = 1], (2, 3) [x = 5], (7, 11)
  [x = 17] and their lap multiples (k, k), (2k, 3k), (7k, 11k).
  Then: (I) MIRROR LEMMA: mu: (c, x, V) -> (-c, -x, V) is a
  bijection of the solution set of the cycle equation, and per cell
  it restricts to a bijection of the c = +1 solution fiber onto the
  c = -1 fiber preserving every B-atom; hence a statement built from
  B-atoms alone holds over one fiber iff it holds over the other
  (per one fixed cell). The oriented atom c sign(x) is mu-INVARIANT
  yet sign-carrying: the blindness line is the atom classification,
  not mu-invariance. (II) CONSUMPTION NECESSITY: in every
  minus-witness cell the true statement NoPos+ ("the cycle equation
  at c = +1 has no positive integral solution in this cell") is not
  a semantic consequence of B-atoms; in any sound derivation of
  NoPos+ some predicate reads an oriented atom -- oriented
  x-positivity is consumed. Sign-blind grammars cannot exclude
  c = +1 cycles in any cell where the 3n-1 cousin has one.
  (III) WITNESS-FREE SUFFICIENCY: in each of the cells (2, 5),
  (3, 5), (4, 7), (5, 8), (3, 7), |D| divides rho(V) for NO V in
  the full inventory, so "no integral solution x != 0 at either
  sign" holds there by a B-only divisibility certificate; in the
  minus-witness cell (7, 11) (D = -139) the certificate fails
  exactly at the 7 rotations of the 17-cycle's word
  (rho = 2363 = 17 x 139) and nowhere else in the 210-word
  inventory. (IV) LOCALIZATION: in any cell, some V in the
  inventory has |D| dividing rho(V) iff the cycle equation has a
  positive integral solution at the sign c = sign(D) (forward:
  x = c rho(V)/D; reverse: definitional); hence every cell
  witness-free on both signs carries the full-inventory
  nondivisibility certificate, and sign-consumption is necessary
  for cycle exclusion exactly on the witness cells [map: charter
  C = M_{3,+1} and cousin M_{3,-1}; the shared tools package fixes
  the definitions]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:43:59Z
---

# theory/wall/wallk/L157_consumption_necessity_cells

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L157_consumption_necessity_cells/_proof|_proof]]: Proof of L157 (consumption necessity per cell): the lap recursion
and cycle equation, the mirror bijection and its fiber
B-isomorphism, the necessity theorem by evaluating any B-derivation
of NoPos+ over the minus fiber, the witness-free divisibility
certificates, and the localization equivalence with its
constructive witness.

[[theory/wall/wallk/L157_consumption_necessity_cells/evidence/_index|evidence/]]: Machine evidence for L157: the cycle anchors (charter trivial
cycle, cousin cycles at 1, 5, 17), the exhaustive mirror-bijection
and fiber-B-isomorphism sweep, the five witness-free divisibility
certificates, the (7, 11) rotation-exactness contrast, the
two-directional localization equivalence, and the boundary-example
exhibit.

***

**Significance.** The free-constant observation made exact, per cell:
a refutation of c = +1 cycle certificates that never resolves the
sign would refute the sign-free system, and the sign-free system is
satisfiable wherever the 3n-1 cousin has a cycle. This page is the
wall's first necessity theorem -- "the sign must be read" as a proved
impossibility rather than an empirical failure. It calibrates exactly
what a cycle-exclusion argument must consume: on witness cells there
is nothing sign-blind left to read (Theorem 1), while off the witness
cells sign-blind divisibility already suffices (Theorem 2), so
"reads the sign" and "separates witness cells from witness-free
cells" are the same capability. The localization theorem (IV) closes
the schema: divisibility hits in a cell are exactly the witnesses of
the sign(D) fiber, so the boundary between the two regimes is itself
computable, cell by cell, from sign-blind data -- what is not
computable sign-blindly is which side of the fiber pair the witness
inhabits. Downstream,
[[theory/wall/wallk/L158_two_adic_datum_entailed/_index|L158]] reads this
frame at the 2-adic datum (its Catalan face is the integrality face
of the |D| = 1 cells, among the witness cells only (1, 1) and
(2, 3); the witness cell (7, 11) and the lap multiples lie off it),
and the engine-blindness rows
([[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]],
[[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]] (refuted as
stated; its true legs stand as L182),
[[theory/wall/wallk/L182_engine_gauge_transport/_index|L182]]) instantiate
the same forced-read shape at other surfaces.

**Conventions.** Charter family M_{q,c}: n odd maps to qn + c, n even
to n/2; this page works at q = 3 with c in {+1, -1}, and the +/- pair
convention is part of the statement: c = +1 is the Collatz charter
map C, c = -1 the 3n-1 cousin, the minus-sign member of the family
pair. The cell (m, A) inventories the cyclic halving words of a
candidate cycle with m odd steps and A halvings; the lap form and the
cycle equation x D = c rho(V) are derived from the elementary
recursion (an odd step at accumulated halving depth e contributes
3 rho + 2^e to rho; halvings leave rho unchanged), re-derived in
[_proof.md](_proof.md) so the page load-bears on elementary arithmetic
only. The shared tools package fixes the map definitions. Anchors:
the charter trivial cycle is x = 1, V = (2) in cell (1, 2) (D = 1,
rho = 1, c = +1); the cousin cycles at 1, 5, 17 solve the cycle
equation with c = -1 in cells (1, 1), (2, 3), (7, 11) -- e.g.
17 x (-139) = -2363 with rho = 2363 = 17 x 139. A realized cycle of
M_{3,c} with m odd steps and A halvings yields a positive integral
solution of its cell's cycle equation; the converse (every positive
integral solution is realized by an actual orbit) is standard and
never used -- every statement on this page is about the cycle
equation itself.

**Scope.** Theorem 1 is per-cell and model-theoretic: it is a
statement about which ATOMS the predicates of a refutation may be
built from -- the B-grammar of one fixed cell -- with "consequence"
read semantically (true in every reassignment of the cell's solution
data consistent with the B-truths). The bridge to derivations is
soundness alone: in any sound system, derivable-from-B implies
semantic B-consequence, so the semantic impossibility constrains
every sound proof and nothing more. It is NOT a statement that no
proof of "no +1 cycles" exists -- global arguments that consume
positivity are exactly what it predicts and permits. Nothing here
quantifies over all cells at once; the union over cells is a schema,
and the witness-cell list tracks the cousin's cycle set (an unknown
cousin cycle would add its cell) rather than presupposing knowledge
of it. The mirror lemma and the atom classification are q-generic
and transport verbatim to any M_{q,+-1} pair; the witness and
witness-free cell instances are q = 3 data.

**Area frame.** [[theory/wall/_index|The wall chapter's value-reading
grading cites this claim as the doctrine made a theorem in witness
cells: wherever the twin has a cycle, refuting +1
positive-integrality requires reading an oriented atom — the
chapter's demand that consumption be named is here a proved
necessity, with sign-blind divisibility sufficing exactly off the
witness cells]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author (tier
0). Machine evidence green in quick and full modes: the mirror bijection and
fiber B-isomorphism swept exhaustively over cells, the three witness cells
verified from the cousin's cycles, the five witness-free certificates checked
over full inventories, the (7, 11) rotation-exactness contrast, and the
localization equivalence verified in both directions on every swept cell. The
kill door for this claim -- a candidate B-only refutation inside a witness cell
-- is open at
[[research/wall/wallk/consumption_necessity_cells_l157/doors/b_only_refutation/_index|b_only_refutation]],
with the expected failure mode (a smuggled oriented-atom read) documented there.

## Roadmap

- [x] Proved: the mirror lemma, per-cell consumption necessity, the
  five witness-free divisibility certificates, and the localization
  equivalence (see [_proof.md](_proof.md)). Tier 0
  (author-recorded).
- [x] Evidence green in quick and full modes: the exhaustive
  mirror/fiber sweep, the three witness cells from the cousin's
  cycles, the (7, 11) rotation-exactness contrast, and both
  directions of localization.
- [ ]
  [[research/wall/wallk/consumption_necessity_cells_l157/doors/b_only_refutation/_index|b_only_refutation]]
  (open kill door): a candidate B-only refutation inside a minus-witness cell;
  nothing has passed through it.

**Next:** 1. Stress the kill door: run candidate B-only refutations
through the door's triage (every predicate B-classified under the
mirror lemma's atom inventory), auditing for the two documented
smuggling shapes first. 2. Transport the q-generic half: the mirror
lemma and atom classification hold verbatim at any M_{q,+-1} pair,
so instantiate witness and witness-free cells at another q where a
cousin cycle is known.

## Research

Approaches and exploratory work concerning L157 are collected in
[[research/wall/wallk/consumption_necessity_cells_l157/_index|its research collection]].
