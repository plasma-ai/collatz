---
name: theory/g2_divergence/L568_coset_minimum_reduction
desc: |
  L568 (elementary coset dictionary + conditional reduction --
  refuted as stated by batch fresh-context verification, re-scoped
  in place): for every odd D >= 3 and unit b, the
  zero-run/twin/sieve dictionary holds unconditionally; IF an
  exhaustive bidirectional inventory theorem carries lift,
  anchor, and the 2/3-prime identification across every rung,
  THEN windowed-minimum lower bounds transfer to exactly that
  class. The bound stays the missing object. Map: T + 3n-1 twin.
tags: []
sources: []
id: L568
statement: |
  For odd D >= 3 and b with gcd(b, D) = 1, write b<2> for the
  cyclic coset {b 2^i mod D}, m(C) for the least element of a
  coset C (representatives in (0, D)), and call D an S-unit
  conductor when D = |2^A - 3^K|. Map: T + 3n-1 twin.
  (ELEMENTARY COSET DICTIONARY, unconditional, for every odd
  D >= 3 and unit b mod D): (1) ZERO-RUN DICTIONARY: in the
  least-significant-first 2-adic digit recurrence for -b/D, the
  zero run opened at state b_t has length exactly v_2(b_t); the
  full-period longest run is z_max = floor(log2(D / m(C))); and
  maximal runs are in census bijection with the run-closing odd
  coset elements {y in C : y odd, 2y < D}. (2) TWIN DICTIONARY:
  replacing b by -b gives the 3n-1 mirror; the twin's geometry is
  the negated coset -b<2>, and the two full cosets coincide iff
  -1 in <2> mod D. (3) SIEVE LEMMA: a nonprincipal coset minimum
  has no nontrivial divisor lying in <2>; otherwise division
  gives a smaller representative in the same coset. (CONDITIONAL
  REDUCTION): separately, suppose a theorem gives an exhaustive
  bidirectional inventory from a precisely stated class of
  residual orbit geometries to signed, indexed, anchored windows
  in a recursively specified family C_{k,s} at
  D_k = |2^{A_k} - 3^{K_k}|, carries the integer lift and window
  anchor across every rung, and supplies the required 2/3-prime
  identification. Then lower bounds for those windowed minima
  transfer to exactly that inventoried class. NOT asserted: that
  the inventory theorem exists, that the family is exhaustive or
  unique, or that any windowed minimum grows. (FINITE DATA ONLY):
  the pinned 18-cell anchored table is data on the ruled b = 0,
  doubling, [0, 200000), chain-head (least odd y with 2y < D per
  chain), per-prime (<2>-side family), chain-deduped, nine-rung
  reading -- with an independent exact recomputation in the live
  evidence tree -- not a theorem about all indices, primes, or
  rungs.
status: proved
tier: 0
depends_on: []
created: 2026-07-27T12:52:50Z
updated: 2026-10-13T14:02:09Z
---

# theory/g2_divergence/L568_coset_minimum_reduction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/_index|evidence/]]: Machine-evidence aggregate for L568's identity clauses and the
maintained windowed_table_convention pin. The identity checks cover
the zero-run law, z_max formula, run census, twin negation, sign-split
criterion and sieve property at sampled conductors and ladder rungs.
The pin checks live card fragments.
Exit 0 requires every identity check and the pin; the nine-rung
minima table and windowed constants keep their recorded standing.

***

**Retained route artifacts.** The researched
[planted-S-unit route](../../../research/g2_divergence/coset_minimum_reduction_l419/routes/planted_sunit_avoidance/_index.md)
and
[transport-window route](../../../research/g2_divergence/coset_minimum_reduction_l419/routes/transport_window_induction/_index.md)
remain at their predecessor paths. They target L568's corrected object, but no
local L568 route directory is asserted. The planted-S-unit probe fired that
route's declared kill condition at its probed range (A,K <= 12; the surviving
terrain A,K <= 8 is small-sample), and the route page records the route dead.

**Significance.** This is the board's center gate, carried at its warranted
strength. The elementary coset dictionary -- zero-run law, z_max formula, run
census, twin negation with the sign-split criterion, and the sieve lemma --
holds unconditionally for every odd conductor and unit, with proof on this
page. The exact-and-bidirectional reduction this id once asserted -- every
residual geometry the earlier record names, an offset-windowed
small-representative event for ONE recursive coset family -- is refuted as
stated: no such inventory theorem exists in this corpus, and the defect record
below carries the exact findings. What remains of the reduction is the honest
conditional: IF the inventory theorem lands (exhaustive, bidirectional,
lift-and-anchor-carrying, with the 2/3-prime identification), THEN
windowed-minimum lower bounds transfer to exactly the inventoried class. One
lower-bound increment on a windowed coset minimum still pays every lane the
inventory covers; the four-gap template
[[theory/g2_divergence/L566_carry_four_gap_reduction/_index|L566]] and the funnel
transfer [[theory/g2_divergence/L567_deep_funnel_identification/_index|L567]] both
name this door as their DEEP hypothesis. Fund repulsion AND the inventory:
statement design is NOT closed by any theorem on this page.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L568 as the endpoint reduction of its CARRY program: the funnel
narrowed to a coset-minimum question with its identity clauses
machine-verified]].

**The twin-split fence is a shared predicate.** The TWIN DICTIONARY
clause's split criterion -- twin and plus data are independent iff
-1 is not in <2> mod D -- is the same subgroup fence
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273 names
as the condition of its anchored-census transport (-1 in <2> mod
q^r, exact, both sides inhabited; the transport theorem is proved
at q = 3 only)]], and the classification
and density of odd q across that fence is the named unbuilt item of
[[research/wall/wallk/anchored_census_transport_l273/doors/general_q_transport/_index|L273's
general-q transport door]]. One classification pays both walls: it
decides at which conductors this claim's 3n-1 twin geometry (always
the negated coset -b<2>) is independent data rather than a
relabeling of the plus data -- the same predicate the
windowed-minimum door's sign-economy rider reads (prefer sign-blind
conductors, -1 in <2>, twin data free) -- and it answers L273's
transport-blindness boundary. At a prime factor p the fence reads
exactly "ord_p(2) even" (-1 is the cyclic unit group's unique
involution), and on the primes of this family
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73's Legendre case
table pins the p mod 8/12/24 classes of primes p | 2^a - 3^b]] --
the in-corpus evaluation tool, one-sided: (2|p) = -1 forces
ord_p(2) even -- with
[[theory/g0_cycles/L74_forced_prime_classes/_index|L74's forcing table
landing a prime factor in the +-3 mod 8 cells on the K-odd rows]],
where that symbol is -1 and the per-prime fence holds. The
conductor-level fence at composite D is stricter than its per-prime
reads; the edge asserts navigation, no standing moves.

**Standing (refuted as stated; re-scoped in place).** Recorded by its author;
tier 0. The row's original statement was **refuted as stated** by independent
batch fresh-context verification charged to refute it, whose report of
record is committed at this claim's
`evidence/verify/report.md`, with its
runnable harness beside it at
`evidence/verify/harness/`. The statement now
carried is the re-scoped warranted clause set: the unconditional elementary
dictionary plus the conditional reduction. The original statement is
superseded -- retained in git and quoted whole in the report's
restatement -- and, per the L416--L419 precedent, a superseded statement stays
citable, never relied on. The elementary layer stands with proof: in the
inverse-doubling digit recurrence an even state is halved until it first
becomes odd, so the zero run opened at state b_t has length v_2(b_t); the
least representative m = m(C) is odd (else m/2 is a smaller element of the
same coset); if y = 2^z u < D lies in C then its odd part u lies in C, whence
m 2^z <= y < D, and conversely doubling m without wrap realizes every exponent
through floor(log2(D/m)) -- the longest-run formula; a run closes at an odd
state y precisely when its predecessor in the recurrence is the even
representative 2y < D, so the closers are exactly {y in C : y odd, 2y < D};
negating b negates every coset state, and C = -C exactly when -1 in <2>; and
if 1 < q divides m(C) with q in <2>, then m(C)/q is a smaller positive
representative of the same coset, a contradiction. These arguments are
universal; the sweeps test their implementation and edge conventions.

**How to verify.** From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L568_coset_minimum_reduction/evidence/main.py
```

The default run checks the full identity sample and ladder scope documented
in the driver, then runs `windowed_table_convention/main.py` to check the
maintained live-card fragments. The aggregate fails if an identity check or
the convention leg fails. Add `--quick` for the driver's smaller identity
sample and ladder scope; the maintained convention check still runs. These
checks leave the mathematical coverage and recorded standing of the composed
clauses unchanged.

The frozen [independent windowed-table rerun recipe](evidence/windowed_table_independent/README.md)
remains separate. Its README records the historical inputs, conventions,
and rerun procedure. Follow its “Frozen input and interpreter” setup and
“Exact rerun” command for that archived subject. The maintained convention
leg above checks the current card; the frozen reconstruction is not part of
this top-level aggregate.

**Verification notes (author-side; tier language unchanged).** The elementary
layer carries three independent re-derivations beyond the author leg. First,
the batch verification's structurally disjoint exact-arithmetic harness
(`evidence/verify/harness/`) -- 13,230 unit
pairs over odd 3 <= D <= 255, 909,774 small-case digits, and both signs at
four selected S-unit conductors -- found no defect in the dictionary clauses
(1)--(3). Second, a separately written author-side re-derivation re-walked the
whole derivation independently with its own harness, reproduced the batch
verification's sweep totals exactly from an independent implementation, and
added two riders: the exactness identity S*D = b*(2^P - 1) tying one period's
digit polynomial S to the expanded rational -b/D, and the no-all-odd-coset
lemma (no coset of <2> is all-odd in canonical representatives, so z_max >= 1
always). Both are
author-side verification notes: the row stays tier 0, and only an isolated
verify child moves tiers. Third, the elementary layer and the 18-cell
table carry the structurally disjoint reproduction leg at
[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/disjoint_harness/_index|evidence/verify/disjoint_harness/]],
adopted with a later isolated non-author pass (a fresh-context
verification dedicated to this row, pin of 2026-07-30) that returned
refuted-as-stated on the pinned finite-data/reproducibility surface -- the
elementary dictionary, the conditional reduction clause, and all 18 exact
cells surviving by name -- see
[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/verification_record|evidence/verify/verification_record]].
The 18-cell anchored table additionally carries the
independent exact recomputation at
[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/windowed_table_independent/_index|evidence/windowed_table_independent/]]
(two disjoint generators byte-identical, all three mutations fired); its
bounded consistency rider also reproduced the window-sieve scope
counterexample 39/3 = 13, whose quotient occurs only at offset 202742 --
outside the ruled window -- so the sieve lemma is a full-period statement,
never a windowed one.

**Defect record (from the batch verification report).** The exact defects of
the superseded
statement, each with the audit's finding:

| Defect | Audit finding |
|---|---|
| Central REDUCTION | No bidirectional map sends every hover/corner/locked-wall/kernel/twin event to an anchored L568 window. |
| Full-period to offset | The connecting corollary is admittedly unwritten; the rung_transfer_break lead shows it loses an integer lift and an anchor. |
| Recursive domain | Eight transitions and nine rungs are finite data; no all-rung inventory/recurrence theorem is in the target evidence. |
| BOTH PRIMES | The "one rational" joint 2/3-side ledger is source-only and absent from the evidence. |
| Scope overlap | Locked-block conductors and ladder conductors are not shown to share the required domain. |
| Exhaustiveness | "No sixth generator" is explicitly a source-program judgment, not theorem warrant. |
| Shape uniqueness | Finite failures/calibrations rule out tested forms only; they do not prove uniqueness among all forms. |
| Least-chain-head consequence | The divisor lemma does not define or prove that every search may be restricted ONLY to least chain heads. |
| Evidence prose | The old "exact integers in every verdict" sentence was false because the author leg used one float logarithm; the adjacent integer bracket happened to protect the tested formula. |
| Contract (e) | L545 is open and the other source ids have no ledger rows. |

**Doors.**
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
(THE object),
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_table_pass/_index|windowed_table_pass]]
(cheapest promotion), and
[[research/g2_divergence/coset_minimum_reduction_l568/doors/scope_fence_overlap/_index|scope_fence_overlap]]
(the fences' seam).

**What this claim does NOT assert.** No windowed coset minimum is
lower-bounded. No inventory theorem exists: the reduction clause is
conditional on one, and the defect record prices exactly what it must carry
(bidirectionality, the integer lift, the window anchor, the 2/3-prime
identification, domain overlap). The exhaustiveness and shape-uniqueness
judgments of the earlier record are not asserted at any strength. Nothing here
asserts the windowed table's constants beyond finite data at recorded
standing. L545 is cited in the defect record as a bare id only -- read
context, not consumption.

## Roadmap

- [x] Refuted as stated by batch fresh-context verification and
  re-scoped in place onto the warranted clause set: the elementary
  dictionary (unconditional, with proof above) plus the conditional
  reduction. The defect record above carries the exact findings.
- [x] The elementary layer's derivation independently re-walked twice
  (the batch verification's structurally disjoint harness; a second
  author-side re-derivation with identical sweep totals and the
  S*D = b*(2^P - 1) exactness rider) -- author-side notes, tier unchanged.
- [x]
  [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_table_pass/_index|windowed_table_pass]]
  -- MET at recorded standing: the independent adversarial recomputation is
  the evidence leg at `evidence/windowed_table_independent/` (two disjoint
  exact-integer generators, byte-identical; convention reading ruled on the
  door). Consumers lean on the leg's constants at recorded standing.
- [ ]
  [[research/g2_divergence/coset_minimum_reduction_l568/doors/scope_fence_overlap/_index|scope_fence_overlap]]
  -- locked-block conductors beyond the ladder family; the
  full-period-to-windowed transport corollary unwritten -- and now
  MEASURED as a genuine seam, not a formality: the full-period law loses
  exactly the integer lift of the transported carry, and the pinned-window
  membership interface is 0-hit dead at two rungs (the
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/_index|rung_transfer_break
  lead]]). Any corollary written here must carry the lift or change
  interface. This is the same obligation the conditional reduction's
  lift-and-anchor hypothesis names.
- [ ]
  [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
  -- THE object: no repulsion mechanism lower-bounds any windowed coset minimum.
- [ ] The inventory theorem itself -- the conditional reduction's
  hypothesis: an exhaustive bidirectional map from a precisely stated
  class of residual orbit geometries onto signed, indexed, anchored
  windows, carrying lift and anchor across every rung, with the
  2/3-prime identification. Two results outside this subtree bear on
  it, both at tier 0 (they inform, never support). BRICK:
  the naive identification -- reading H1 depth off the unanchored
  numerator residue/coset -- is refuted with five-conductor witnesses
  ((D,b) = (13,1), (5,1), (7,1), (11,3), (25,9); valuation pairs
  (0,2), (0,2), (0,1), (0,3), (0,4)): the valuation is not a class
  function of the coset, so any inventory map must carry the integer
  lift at the correct window anchor (the
  [[theory/spine_potential/L692_two_rung_decoder/derivation/_index|L692
  keyhole-coordinates derivation]] lead's sharpened L568 coordinate-gap
  section; what is proved is that
  this particular map fails, not that no identification exists).
  SERVICE: a reading-only cross-rung lift filter (E_{J+1} = top-rung
  lifts filtered by reduction into E_J, exact seed fibers on any (LC)
  spine, machine-certified exhaustively to 2^19 on the transport
  prefix and on twenty fresh ladders -- filed in this tree as
  [[theory/spine_potential/L693_bare_spine_fiber_enumeration/_index|L693]],
  with the bare-spine composition (on the spine L(6)) as
  [[theory/spine_potential/L694_bare_spine_composition/_index|L694]],
  both proved at tier 0, informing this hypothesis but not supporting
  it) supplies exactly the lift-carrying step the
  [[research/g2_divergence/coset_minimum_reduction_l568/leads/rung_transfer_break/_index|rung_transfer_break]]
  lead records the period-reduced transfer as losing. NOT supplied,
  and unchanged as this hypothesis's obligations: window-anchor
  selection, bidirectional exhaustivity of the residual-geometry
  class, and the 2/3-prime identification.

**Next:**

1. [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|windowed_minimum_bound]]
   -- the transport-recursion induction's probe family is EXHAUSTED (the
   rung_transfer_break lead: lift loss by witness, repairs circular by
   identity, membership 0-hit at two rungs); the door's next pose buys
   position/anchor content (the dominance interface) or a different
   repulsion species. L337's N1/N5/N5-general closed forms remain the
   proved arithmetic under any successor.
2. [[research/g2_divergence/coset_minimum_reduction_l568/doors/scope_fence_overlap/_index|scope_fence_overlap]]
   -- statement work with measured content: the windowed transport
   corollary must now be written against the lead's exact loss law, or the
   fence redrawn; it is the first construction step toward the inventory
   theorem the conditional reduction assumes.
3. The co-tending leads, ranked into the inventory obligation (adoption
   recorded; CONSUMPTION fenced behind independent verification, as the
   fence below records):
   [[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_transport_inventory/_index|anchor_transport_inventory]]
   (the carriage layer's three-field bijection and budget-reach pincer --
   read with
   [[research/g2_divergence/coset_minimum_reduction_l568/leads/anchor_lift_budget/_index|anchor_lift_budget]]
   it poses the Zone-II non-lift selection functional as the open hatch),
   order_coupling_law, deep_stratum_self_lift +
   full_class_inventory_no_go, and the SVP refinement on
   [[research/g2_divergence/coset_minimum_reduction_l568/routes/fiber_lattice_repulsion_svp/_index|fiber_lattice_repulsion_svp]]
   (the absence heuristic falsified 13/14 with exact certificates; the
   surviving obstruction is LOCATION/ANCHORING -- the refine is
   zero-anchor coupling or the frequency-side h <= 2^{2S}/q). The
   E-4/imprimitive_telescope ruling (the non-coprime compatibility
   fiber) is open, not yet made.
   SECOND CO-TENDING GROUP (adopted into this same
   obligation; same consumption fence):
   [[research/g2_divergence/coset_minimum_reduction_l568/leads/import_triviality_frontier/_index|import_triviality_frontier]]
   ADOPTED (the import bar strengthened -- on initial intervals the
   Riemann hypothesis for Dirichlet L-functions, a theorem
   ([[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
   Lean proof that makes the lead's character-sum row unconditional]]),
   controls character sums below Burgess range, and an orthogonality
   barrier still keeps per-character counts out of the deep regime;
   generic-demand refutation at 330 argmin exponents / 475 Zone-II heads;
   decision-relevant to the G3/import frontier, ranked first of the
   four),
   [[research/g2_divergence/coset_minimum_reduction_l568/leads/r_shadow_law/_index|r_shadow_law]]
   ADOPTED with grade (exact shadow-residue transport on
   anchor_transport_inventory's three-field coordinate; the 61,380-cell
   sweep is evidence-strength lead language, not a theorem),
   [[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/_index|selection_independent_floors]]
   ADOPTED (per-slab supply cap + covering cardinality/height floors
   close bounded and scale-matched selection; the surviving enemy shape
   -- full-density described selection -- is the same enemy-space frame
   as the census instrument's c = 2 flagship on the L528 board), and
   [[research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|nonlift_congruence_cover]]
   poses the open rung-uniform cover theorem, alongside the SVP refinement,
   E-4/imprimitive_telescope and the T8'(iv) quarter-cut.
   CONSUMPTION FENCE: these contributions require independent verification
   of the anchor_transport_inventory they consume. Its independent audit
   (a later batch fresh-context verification) found anchor_transport_inventory
   refuted-as-stated -- item 1's licensed-record iff fails at the exact
   witness u = 3^5 = 243 between rungs (8,5) -> (19,12) (every unit and
   budget filter passes while licensed membership holds only at the
   target), and item 5's unqualified Zone-I consequence is contradicted
   by the lead's own B = 2^128 - 1 full-reach row -- while the ambient
   coordinate bijection with its inverse/lift/budget inequalities, the
   collision decidability and six-rung census, the capped
   canonical-offset counts, and the budget-reach lemma survived
   refutation, recorded at tier 0 (no promotion). The consumption fence
   STANDS, sharpened: no consumer cites item 1's licensed-record iff or
   item 5's Zone-I sentence in its refuted form; both are corrected in
   place on the lead, and the corrected text awaits a fresh check, so the
   surviving arithmetic stays adoption-recorded at tier 0 until that
   check passes.

## Research

Approaches and exploratory work concerning L568 are collected in
[[research/g2_divergence/coset_minimum_reduction_l568/_index|its research collection]].
