---
name: theory/wall/wallk/L284_diagonal_exact_mu
desc: |
  L284 (diagonal exact mu): for q = 3 INTO-1 odd chains in orbit
  order with margin identity 3^r v_0 + c rho = 2^E, the diagonal
  cell (r, E = r) at c = -1 holds exactly one word (all-ones),
  realized by the constant chain at 1, with
  mu_-(r, r) = 3^r - 2^r for all r >= 1; the +1 diagonal is empty
  for every r (entry-letter parity). Exact ladder rung in both
  word-extension forms. The +-1 pair is a per-cell sign read forced
  by entry-letter parity. Proved; map: charter M_{3,c}, Syracuse
  block form.
tags: []
sources: []
id: L284
statement: |
  Work in the charter family M_{q,c} at q = 3 (odd step
  x -> 3x + c, even step x -> x/2; c = +1 the Collatz side, c = -1
  the 3n-1 cousin), in Syracuse block form on odd v:
  v -> (3v + c)/2^e with e = v_2(3v + c) >= 1. An INTO-1 odd chain
  of depth r is v_0 -> v_1 -> ... -> v_r = 1, all v_t odd
  positive, with letters e_t = v_2(3 v_{t-1} + c) and steps
  3 v_{t-1} + c = 2^(e_t) v_t; word w = (e_1, ..., e_r) in orbit
  order; S_t = e_1 + ... + e_t, E = S_r;
  rho(w) = sum_{t=1..r} 3^(r-t) 2^(S_{t-1}); unrolled margin
  identity 3^r v_0 + c rho(w) = 2^E. Interior states may equal 1
  (forward-orbit convention: the all-ones chain is the 1-loop
  ride). The (r, E) cell at sign c is the set of words of depth r
  and budget E realized by an INTO-1 chain;
  mu_c(r, E) = min rho over the cell. Then for every r >= 1:
  (i) the diagonal cell (r, E = r) at c = -1 contains exactly one
  word, the all-ones word (1, 1, ..., 1) -- a composition of r
  into r parts >= 1 is unique -- realized by v_0 = 1 with the
  constant chain v_t = 1 (the T_{-1} 1-loop orbit), and
  mu_-(r, r) = rho(all-ones) = 3^r - 2^r. (ii) The realizing chain
  of any word is unique: v_0 = (2^E - c rho)/3^r is forced by the
  word via the margin identity. (iii) The diagonal cell (r, E = r)
  at c = +1 is EMPTY for every r >= 1: the anchor-entry letter at
  c = +1 is even (3v + 1 = 2^e with v odd forces 2^e = 1 mod 3,
  e even) and the all-ones word needs entry letter 1;
  equivalently, v_0 = (2^(r+1) - 3^r)/3^r is a non-integer at
  r = 1 and negative for r >= 2. (iv) Ladder rung, exact in both
  word-extension forms: mu_-(r+1, r+1) = 3 mu_-(r, r) + 2^r
  (append) = 3^r + 2 mu_-(r, r) (prepend). The +-1 diagonal pair
  (one-word-realized vs empty) is a per-cell sign read forced by
  entry-letter parity. Fences: the closed form is c = -1 only (the
  +1 diagonal is empty, not mu-valued); q = 3 only; off-diagonal
  cells E > r are not covered; any mu-exact sub-family beyond the
  diagonal is a lead, not a claim [map: charter family M_{3,c},
  Syracuse block form; the shared tools package fixes the
  definitions].
status: proved
tier: 0
lean: Collatz.L284.claim
depends_on: []
created: 2026-07-23T22:20:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/wall/wallk/L284_diagonal_exact_mu

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L284_diagonal_exact_mu/_proof|_proof]]: Proof of L284 (diagonal exact mu): the composition count pins the
cell to the all-ones word, the geometric telescope evaluates its
rho, the unrolled margin identity forces v_0 and realizes the
1-loop chain at c = -1, entry-letter parity (or direct evaluation
of the forced v_0) empties the +1 diagonal, and two lines of
algebra give both ladder-rung forms.

[[theory/wall/wallk/L284_diagonal_exact_mu/evidence/_index|evidence/]]: Machine evidence for L284: the one-word diagonal cell with its
realization and mu values, the geometric telescope, the forced-v_0
uniqueness sweep over realized cells, the empty +1 diagonal with
the entry-letter parity split, both ladder-rung forms at
big-integer depth, and the sign-split off-diagonal cell replay
with exact witnesses.

***

**Significance.** The first exact closed form in the census
stratum's mu tables: a cell family where the minimum is a formula,
not a table entry. The diagonal E = r is the cheapest-budget edge of
the census -- every letter at its floor of 1 -- and there the c = -1
census collapses to a single word realized by the 1-loop orbit of
the 3n-1 map, with mu_-(r, r) = 3^r - 2^r for all r, while the
c = +1 cell is empty at every depth. The pair is the cell-level face
of the entry-letter parity read: the one bit that separates the
signs' ledgers (exhibit E2 of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]], whose
depth-1 case is the anchor-entry parity) decides, per cell, whether
the diagonal is inhabited. The rung identity (iv) anchors the
trailing-one ladder of the chain-structure corpus
([[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] and its family)
with an all-r exact column, and the prepend form (an append in
L263's word orientation) is the depth-floor case of the channel
append recursion identified on
[[theory/wall/wallk/L263_ola3_termwise_identification/_index|L263]]. The
sign split of nearby off-diagonal cells is real and strict -- the
evidence replays the (2, 10) cell with mu_- = 11 against mu_+ = 7,
exact witnesses on both sides, the fixed-cell disjointness face
recorded in the definability corpus
([[theory/models_computation/L274_per_r_buchi_definability/_index|L274]],
[[theory/models_computation/L275_per_r_decider_artifact/_index|L275]]) --
but off-diagonal closed forms are a lead, not a claim.

**Conventions.** Charter family M_{q,c} at q = 3; Syracuse block
form on odds with full extraction e = v_2(3v + c) >= 1; words in
ORBIT order INTO 1, the house form of
[[theory/wall/wallk/L223_ola1_face_identification/_index|L223]] (the
walk-order convention of
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273]] reads the
same chains in the opposite direction; each page names its own).
Interior states may equal 1: the forward-orbit convention admits the
1-loop ride, and the diagonal realization IS that ride. The margin
identity is re-derived in the proof where used. The shared tools
package fixes the map definitions.

**Scope.** All four clauses hold for every r >= 1 -- no window. The
machine evidence exercises r <= 10 by complete cell enumeration,
r <= 400 for the rung algebra, and r <= 5, E <= 12 for the
uniqueness and parity sweeps; those caps bound the exhibits, not the
theorem. The claim covers exactly the diagonal cells: nothing is
asserted about mu_c(r, E) at E > r beyond the replayed (2, 10)
witness data, about other q, or about which further cell families
admit closed forms.

**Area frame.** [[theory/wall/_index|The wall chapter's per-cell sign
bookkeeping gains its first exact closed form here: the diagonal
mu column is a formula inhabited only on the minus sign — the twin
rides its 1-loop at the budget floor while the +1 diagonal is
empty by entry-letter parity — a one-bit sign read graded as
cell-level bookkeeping, with off-diagonal closed forms fenced as a
lead, not a claim]].

**Standing.** Proved (see
[[theory/wall/wallk/L284_diagonal_exact_mu/_proof|_proof]]) -- a complete
elementary argument, self-contained on the page. Machine evidence
green in quick and full modes: the one-word cell with realization
and mu values (1, 5, 19, 65, 211, 665, 2059, 6305, 19171, 58025 at
r <= 10), the forced-v_0 uniqueness sweep, the empty +1 diagonal
with the 48-vs-54 zero-break parity split, both rung forms exact at
big-integer depth, and the off-diagonal sign-split replay -- all in
exact integer arithmetic. The declaration named in the `lean:` field,
`Collatz.L284.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0).

## Roadmap

- [x] All four clauses proved for every r >= 1, no window: the
  one-word c = -1 diagonal with mu_-(r, r) = 3^r - 2^r realized by
  the 1-loop ride, forced-v_0 uniqueness, the empty +1 diagonal by
  entry-letter parity, and both exact ladder-rung forms.
- [x] Machine evidence green in quick and full modes (complete
  cells to r <= 10, rung algebra to r <= 400, uniqueness and
  parity sweeps, the (2, 10) off-diagonal sign-split replay); the
  grade is the author's (tier 0).
- [ ] A second mu-exact cell family beyond the diagonal:
  [[research/wall/wallk/diagonal_exact_mu_l284/doors/mu_exact_subfamily/_index|mu_exact_subfamily]]
  (dormant).

**Next:**

1. Test the near-diagonal bands E = r + k at fixed small k, the
   door's first candidate -- polynomially many compositions,
   thinned by realization; any closed form there must carry the
   sign explicitly, since the (2, 10) split (11 vs 7) is the
   exhibited obstruction to transporting it.
2. Chase images of the diagonal under the exact append/prepend
   word-extension ladders -- the diagonal's rung is the depth-floor
   case of the channel append recursion of
   [[theory/wall/wallk/L263_ola3_termwise_identification/_index|L263]].
3. Try the maximal-budget edge of the defined window at fixed r,
   the door's remaining named candidate.

## Research

Approaches and exploratory work concerning L284 are collected in
[[research/wall/wallk/diagonal_exact_mu_l284/_index|its research collection]].
