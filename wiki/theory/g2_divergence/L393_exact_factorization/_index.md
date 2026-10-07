---
name: theory/g2_divergence/L393_exact_factorization
desc: |
  L393 (exact floor factorization): FLOOR <=> kill(DIV) AND
  kill(FD) by the R_p dichotomy; the fake-DIV cell (cofinally
  tame, convergent run mass, divergent) is empty, with a
  quantified dip cost; the V1 converse is a provability gap,
  fenced over Z_2
  and +1-exclusive at the deficit-ledger layer; kill(FD) reduces
  to the two-band residual that owns kill(S). Proved (the
  reduction clause conditional on a recorded weld); map: T /
  Syracuse odd points.
tags: []
sources: []
id: L393
statement: |
  Setting as in L325: T(x) = (3x+1)/2 for odd x, x/2 for even x;
  odd points x_0, x_1, ... in Syracuse form; e_p = sum_{j<p} v_j,
  R_p = 3^p/2^{e_p}, P_p = prod_{j<p}(1 + 1/(3 x_j)),
  y_p = x_p/R_p; FLOOR := every divergent positive T-orbit has
  sum_j 1/x_j < infinity (equivalently, by L325(c), finite P_inf /
  y_inf / reciprocal-R sum / dyadic occupancy); an orbit is
  COFINALLY TAME iff liminf_p R_p < infinity (equivalently: some W
  has infinitely many W-tame times in the sense of L325(e)).
  (a) EXACT FACTORIZATION: classify divergent orbits by
  (R_p -> infinity vs liminf R_p < infinity) x
  (sum 1/x_j < infinity vs = infinity). Then FLOOR <=> kill(DIV)
  AND kill(FD), where kill(DIV) := the cell (cofinally tame,
  divergent reciprocal sum) is empty -- the floor-program form of
  the DIV face -- and kill(FD) := no divergent orbit has
  R_p -> infinity with divergent reciprocal sum, a disjoint-scope
  second factor. (b) THE FAKE-DIV CELL IS EMPTY: no divergent orbit
  is cofinally tame with CONVERGENT reciprocal sum -- tame
  cofinality forces the divergent-sum side (one direction only: the
  converse, divergent sum forcing cofinal tameness, is not claimed);
  the partition alone makes the displayed factorization exact;
  clause (b) additionally identifies kill(DIV) with emptiness of the
  whole cofinally-tame side. Quantified
  dip cost: a W-tame time p with x_p >= 2^d has banked reciprocal
  mass sum_{j<p} 1/x_j >= 3 ln 2 (d - W - log2 x_0). (c) V1 IS A
  PROVABILITY GAP and +1-EXCLUSIVE: any counterexample to the
  converse "kill(DIV) => FLOOR" is a divergent orbit, so that
  converse can never be absolutely refuted short of refuting the
  conjecture -- the relative (underivability) form is the strongest
  possible statement; the word-level converse is FALSE over Z_2 --
  Terras lifting integer-realizes every finite prefix of any
  never-tame parity word by a full residue class mod 2^N (T-clock
  depth N), nested over N with a 2-adic limit point, so no
  word-level,
  2-adically-stable, or finite-depth-3-adic argument can prove the
  converse; the fence is DISJUNCTIVE: an instrument escapes it
  exactly by consuming Archimedean seed-size input (as L346's
  Proposition U does). The twin (3n-1) analog of the gap closes
  by ledger positivity: the phenomenon is +1-exclusive at the
  deficit-ledger layer. (d) REDUCTION: kill(FD) reduces to exactly
  the two-band residual that owns kill(S) -- every inhabitant of
  the (R_p -> infinity, divergent-sum) cell carries its run mass on
  residuals (I) corridor middle band and (II) far band up to a
  summable remainder, and closing both bands at the 2^j/j^{2+eps}
  count shape yields FLOOR via L343's single-residual reduction
  plus L330's run-mass identity -- no new residual; tameness-
  consuming routes are vacuous on the kill(FD) cell. Dependency
  cone, explicit: L330 + L343 + L341 (filed;
  [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]) and
  the chain-pin weld
  [[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], open
  (the tree holds its statement and no proof), so the reduction (d) is
  conditional on L535; (a)-(c) stand regardless.
status: proved
tier: 0
depends_on:
  - L325
  - L330
  - L341
  - L343
  - L346
  - L535
created: 2026-07-24T11:54:19Z
updated: 2026-10-07T20:25:21Z
---

# theory/g2_divergence/L393_exact_factorization

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L393_exact_factorization/_proof|_proof]]: The exact factorization FLOOR <=> kill(DIV) AND kill(FD) from the
R_p dichotomy, the fake-DIV cell emptied by the tame-value bound
of the equivalence package (with the quantified dip cost, one
line from the L325(c) constants), and the Z_2 realizability fence
behind the V1 provability gap. The reduction clause (d) is a
recorded composition; its cone is stated, not re-derived.

[[theory/g2_divergence/L393_exact_factorization/evidence/_index|evidence/]]: Machine evidence for L393: the clause-(a) cell logic (16-mask
factorization computed from definitions, the (1,0,0,0) clause-(b)
independence witness), the ledger transfer and tame-value bound
behind the fake-DIV emptiness, the dip-cost chain P_p >=
2^{d-W}/x_0 at every scanned tame index, and the Terras-lifting
fence realizing the all-odd never-tame word by genuine integer
orbits to 2-adic depth 200. verify/ holds the adopted independent
verification harness. Exit 0 = green.

***

**Significance.** This claim is the DIV face's bookkeeping theorem:
it factors the reciprocal-sum floor EXACTLY into the two kills the
face's program attacks, and it answers the direction question (V1)
that hung over the program -- whether kill(DIV) needs the floor at
all. The factorization (a) says the floor program is not one
monolith but two disjoint-scope cells indexed by the R_p dichotomy;
the emptiness (b) says the decomposition has no slack -- a cofinally
tame divergent orbit cannot hide behind convergent run mass, because
every deep tame return burns reciprocal mass linearly in the dip
scale (the L325(c) constants make this one line). Clause (c) is the
face's honesty theorem: the converse direction is a PROVABILITY gap
-- it can never be refuted short of refuting the conjecture, and no
word-level or 2-adically-stable instrument can close it, because
Terras lifting realizes every never-tame word prefix by full residue
classes; an instrument escapes the fence only by consuming
Archimedean seed size, which is exactly what
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]]'s
Proposition U does (the one banked instrument every hypothetical
fake-DIV witness must be screened against). Clause (d) reduces the
second cell to terrain already under attack: kill(FD)'s run mass
rides the same two bands, the corridor middle band and the far band, to
which the open L535 weld reduces kill(S);
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]],
refuted as stated and re-scoped in place, records kill(S)'s closing
shape only as a conditional cashing lemma under five named financing
hypotheses. The floor itself is held by
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683]] (tier 0,
kernel-checked); a two-band closure would still buy, on the
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]] weld
(open) that reduces kill(S) to these bands, kill(S) and, through (d), a second
route to the floor beside L683.

**How to verify.** [_proof.md](_proof.md) derives (a) and (b) in full
from the filed equivalence package
([[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](c)/(e))
and proves (c)'s realizability fence self-contained (the Terras
lifting argument); (d) is recorded as a composition with its
dependency cone stated -- the run-mass identity of
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]], the
single-residual reduction of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]], and the
filed census backbone
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]] -- its
filed weld input
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]] named, and nothing here
re-deriving the band decomposition. `evidence/main.py` verifies the
never-tame greedy word's integer realizability by nested residue
classes on genuine orbits (the machine-verified core of (c)), the
dip-cost inequality against exhaustively scanned tame times of
reference orbits, and the (b)-emptiness mechanism (tame values
bounded by x_0 2^W P_inf) numerically on orbit prefixes.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L393 as the DIV face's bookkeeping theorem: the reciprocal-sum floor
factored exactly into the two kills the face's program attacks, with
the direction question answered]].

**Current standing.** Recorded by its author in this corpus; row
tier 0. Clauses (a)+(b) carry a tier-1 fragment warrant, the owner's
grade on two independent fresh-context cycles cited by date in
the verification record below; clauses (c) and (d) have no
independent verification, and since the ledger's single tier column
prices the whole statement, they hold the row at 0. Clause (d)'s
standing is also conditional and stated so: its cone includes the
corridor weld
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], open since
2026-10-07 because the tree holds its statement and no proof, and the
window-count row
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]; clause (d)
is a reduction conditional on L535, and on 2026-10-07 the statement's gloss
on L535 was corrected from "filed at tier 0" to that condition. The
factorization, emptiness, and fence stand on
filed claims alone. Two reading caveats are part of the claim's
citable form and are folded into (c)'s wording: the Z_2 fence is
DISJUNCTIVE (cite it as "word-level closure is impossible; escape
requires Archimedean input", never as a bare "Archimedean input
mandatory" -- Proposition U shows the escape route is real), and
"+1-exclusive" is a deficit-ledger-layer statement (the twin's gap
closes at that layer by ledger positivity; other layers of the twin
comparison are not claimed). No integer divergent orbit is asserted
anywhere: every witness object behind (c) is a profile or a
residue-class family, and the fence itself is what blocks promoting
them to integers. On 2026-09-17 the statement text was reworded to
remove predecessor identifiers and stale standing glosses; its
mathematical content is unchanged (see the verification record).

Three later changes are disclosed here. On 2026-09-05 the Significance
and 'Scope and later progress' paragraphs of L325's card body, which
both records under `evidence/verify/` read as the sole substantive
premise of (a)+(b), were rewritten to record that L683 supplies the
reciprocal-sum floor and that L325(e) composes with it to exclude the
tame face; L325's statement, proof, evidence and tier were unchanged by
that rewrite. On 2026-09-17 this card's Current standing paragraph was
rewritten to record the tier-1 fragment warrant of clauses (a)+(b) and
that clauses (c)+(d) hold the row at tier 0, the Significance paragraph
to read clause (d) as a second route to the floor beside L683, and the
post-L683 reading and the scope paragraph to record that L683 with
L325(e) and clause (a) empties both factorization cells, a contextual
consequence that takes no tier from this row; none of those edits
touched the statement or the proof. On 2026-10-07 the body's descriptions
of L565 were corrected from a financing of the two bands, and the proof's
closing pointer to it in (d) from the band-closure target, to the re-scoped
conditional cashing lemma its card carries; the statement and the proof's
mathematics are unchanged.

**Post-L683 reading.** [[theory/spine_potential/L683_garcia_tal_floor/_index|L683]]
(tier 0, kernel-checked) gives the reciprocal-sum floor on every
divergent positive orbit. Combining that theorem with
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325]](e)
(tier 1 in the live ledger on the refutation review filed under its
`evidence/verify/`; it was lowered to tier 0 on 2026-09-18 for want of a
retained record and returned to tier 1 on that review)
empties the whole cofinally-tame side. Hence both the narrow cell reading of
kill(DIV) used in (a) and the whole-side reading identified by (b) hold
on that chain of one kernel-checked tier-0 row and one tier-1 row. L683
read through the factorization (a) also yields kill(FD): the
(R_p -> infinity, divergent-sum) cell is empty. That reading rests on
L683 (tier 0, kernel-checked) and clause (a)'s fragment warrant (see the
verification record); it takes no tier from this row and, like the
DIV-face composition recorded on the research side
([[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/_index|post_floor_residual]]),
has no claim card of its own. These contextual consequences do not
alter L393's own tier-0 warrant; whole-row verification of this
claim, with its open clauses (c) and (d), remains separate.

**Repair record.** The statement's earlier consequence sentence ("the
cell's emptiness is what makes the factorization exact") was refuted
as stated by independent adversarial verification (an isolated
fresh-context verification, report filed on 2026-07-30T06:48:14Z, with
the verdict accepted by a non-author grader): the displayed
equivalence holds by the partition alone, in both directions, with
clause (b) used in neither — exhaustive cell logic,
the A-only occupancy (1,0,0,0) as the independence witness. The
statement and proof now carry the repaired attribution; `evidence/`
carries the clause-(a) truth-table leg and the adopted independent
verify harness. The consumer sweep behind keeping the narrow kill(DIV)
definition (repair shape 1) was a source-text dependency audit over
the eight in-area consumers, not a whole-statement verification of any
consumer.

**Verification record (clauses (a)+(b), the owner's grade).** The
REPAIRED statement of clauses (a)+(b) has survived TWO independent
fresh-context adversarial cycles: the batch fresh-context
verification whose subject 1 was this statement (report of record filed on
2026-07-30T18:52:59Z; its readable copy is
`evidence/verify/assets/batch_report.md`, with provenance
and substitutions recorded on
[[theory/g2_divergence/L393_exact_factorization/evidence/verify/_index|the
verification home]]), and a separate regrade verification (disjoint
harness, git-archive isolation, blind to the first cycle; verdict
REFUTATION-FAILED on the complete bounded repaired (a)+(b)
statement; report of record filed on 2026-07-30T19:55:18Z, readable copy
`evidence/verify/assets/regrade_report.md` on the same
home). The tier-1 warrant for clauses (a)+(b) therefore stands on
this tree with both verdicts cited. The ROW's tier is held at 0 solely
by clauses (c) and (d), which carry no independent verification — the
ledger's single tier column prices the whole statement, and this card
never claims above it. Clauses (a)+(b) carry landed kernel content
(three plain-namespace modules at
`lean/Collatz/G2Divergence/L393_ExactFactorization/`, zero claim
surface, no `lean:` pin by design — a `Collatz.L393.*` triple would be
statement drift because the filed row includes clauses (c)+(d)); the
statement-correspondence record at `evidence/verify/staged_record/`
awaits its non-author fidelity audit.

**What this claim does NOT assert.** It does not close either kill: the
factorization names the two cells, and their emptiness comes from the post-L683
reading above (L683 at tier 0, kernel-checked, with L325(e) at tier 1, and
with (a)), not from this row's own warrant. It does not assert the two-band
closure (which no filed row asserts:
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]], refuted
as stated and re-scoped in place, is a conditional cashing lemma), only the
reduction TO it. The obstruction inventory for the two-band
route to kill(FD) lives on the
[[research/g2_divergence/exact_factorization_l393/doors/two_band_residual/_index|two_band_residual]]
door.

## Roadmap

- [ ] The corridor weld clause (d) rides is
  [[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], open (no
  proof in the tree); clause (d)'s conditional cone is wholly named on
  filed claims, and (d) holds once a proof of L535 is filed; (a)--(c)
  stand
  regardless.
- [ ]
  [[research/g2_divergence/exact_factorization_l393/doors/two_band_residual/_index|two_band_residual]]
  -- close the two bands at the 2^j/j^{2+eps} count shape, against the O0-O4
  obstruction inventory.
- [x] Clauses (a)+(b) received an independent fresh-context
  adversarial verification (the isolated fresh-context pass reporting on
  2026-07-30T06:48:14Z): refuted-as-stated on the exactness-attribution
  sentence alone; the factorization, emptiness, one-way scope, and dip
  cost all survived; repaired in place (shape 1, narrow kill(DIV) kept).
- [x] The REPAIRED (a)+(b) statement survived two further independent
  fresh-context cycles (the batch verification reporting on
  2026-07-30T18:52:59Z; the separate regrade reporting on
  2026-07-30T19:55:18Z, refutation-failed, disjoint harness) — the tier-1
  warrant for (a)+(b) stands on the tree; see the verification record. The
  row's tier is held at 0 by (c)+(d) alone.
- [ ] Tier 0: clauses (c) and (d) have no independent fresh-context
  adversarial verification — the one remaining bar between this row
  and tier 1.

**Next:**

1. two_band_residual -- the same bands the L535 weld reduces kill(S) to;
   one closure would give the floor a second route beside L683
   (tier 0, kernel-checked), screened first against the Proposition-U law.
2. Adversarial verification of L535 and clause (d)'s composition.
3. Adversarial verification of clause (c) -- (a)+(b) already hold
   their fragment warrant (see the verification record); (c) and
   (d) are the two clauses holding the row at tier 0.

## Research

Approaches and exploratory work concerning L393 are collected in
[[research/g2_divergence/exact_factorization_l393/_index|its research collection]].
