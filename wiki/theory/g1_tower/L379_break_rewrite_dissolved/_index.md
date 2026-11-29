---
name: theory/g1_tower/L379_break_rewrite_dissolved
desc: |
  L379 (THEOREM U dissolves the break rewrite): the unified hop
  identity m'*2^(d'+v) = 3^d*m + (2^v - 1) — one lane, one sign,
  tight iff v = 1 — kills the predecessor's obstruction, and the
  all-tight kit promotes to general chains and cycles as the dagger
  set (A/S/K/L/R; general deep-top cycle thresholds d*_gen = 80 at
  10^12, 662 at 10^100). EIM SPLICE E1: no positive T-cycle with
  all anchor depths >= (143/10) log2 D + 9, unfenced — the first
  L328 consumption on the cycles side. Proved; map: T.
tags: []
sources: []
id: L379
statement: |
  Anchor convention on the shortcut map T (T(x) = (3x+1)/2 for odd
  x, x/2 for even), hop-boundary convention explicit: an anchor is
  an odd orbit value arrived at from an even value (or the segment's
  initial odd point) — the first odd value once the halvings end;
  write x = 2^d m - 1 with depth d = v_2(x+1) >= 1 and odd mantissa
  m (plus lane; twin lane 3x-1 has anchors x = 2^d m + 1). A hop
  runs anchor to next anchor: d odd steps to the even value
  3^d m - 1, then v = v_2(3^d m - 1) >= 1 even steps to
  x' = 2^{d'} m' - 1; the hop is tight iff v = 1, a break iff
  v >= 2. Over a W-hop chain: D = sum d_i, X = sum (v_i - 1) the
  deficit, A = sum (d_{i+1} + v_i) = D - d_0 + d_W + W + X,
  n_1 = #(depth-1 hops), L3 = log2(3). THEOREM U (unified hop
  identity): every hop, tight or break alike, satisfies
  m'*2^{d'+v} = 3^d*m + (2^v - 1), with carry 2^v - 1 always
  positive on the plus lane (negated on the twin lane) and telescope
  factor f = 1 + (2^v - 1)/(3^d m) in [1 + 1/(2x'+1), 1 + 1/x'),
  left equality iff tight — the break rewrite (the predecessor
  obstruction: "the geometric +1 carry sum is lost at breaks; a
  two-lane alternating telescope is needed") is dissolved: the carry
  compounds into 2^v - 1, one lane, one sign. Dagger promotions of
  the all-tight kit, on the plus lane: LEMMA A-dagger (general
  telescope over any W-hop chain of a positive T-orbit:
  m_W 2^A = 3^D m_0 + C with C > 0, the index identity above, and
  per-hop carry ratio (2^{v_i} - 1)/(3^{d_i} m_i) < 1/x_{i+1});
  THEOREM S-dagger (every positive T-cycle satisfies exactly
  (W + X) - D(L3 - 1) = log2 P with P in (1, prod(1 + 1/x_i)),
  hence W + X > D(L3 - 1) and n_1 + 2X > (2 L3 - 3) D > (4/25) D;
  all-deep cycles (n_1 = 0) need X > (L3 - 3/2) D > (2/25) D; if
  x_min >= W/ln2 the integer X is forced: X = ceil(D(L3-1)) - W);
  THEOREM K-dagger (every plus mantissa return m_W = m_0 with all
  hop depths >= 2 satisfies (d_W - d_0) + X > D(L3 - 3/2) —
  nonvacuous: break-funded all-deep returns exist, the sub-2*10^6
  first-return witnesses being x_0 = 3, 23, 39, 5631, every one
  paying with a negative spike covered by X); LEMMA L-dagger
  (backward-CRT realization: every (depth, deficit) word with
  d_i, v_i >= 1 is realized with exact valuations by exactly one odd
  congruence class of m_W mod 2*3^D — the general strata are
  inhabited and deficit supply is combinatorially free); LEMMA
  R-dagger (the signed steering read survives breaks on full
  T-orbits: log2(m_i/m_0) = D_i L3 - A_i + log2 P_i with strictly
  one-sided error, per-hop budget 3^{-d_k}/m_k on tight hops and
  1/x_{k+1} at breaks — sign, lattice, and side of the rotation
  orbit are break-stable). Certified general deep-top cycle
  thresholds (fenced, consuming the kappa = 57 fenced measure of
  L376): no positive T-cycle with D <= Q has all anchor depths
  >= d*_gen(Q), where d*_gen(10^12) = 80 and d*_gen(10^100) = 662
  (criterion-exact minima for (2^d - 1) d ln2 >= 57 Q^2). EIM
  SPLICE E1 (unfenced; consumes the L328 depth law
  eim(14.3, 360, 1) — the first L328 consumption on the cycles
  side): no positive T-cycle exists whose anchor depths all satisfy
  d_i >= (143/10) log2 D + 9, for EVERY D, no fence; companions E2
  (the fenced 80/662 rederived depth-floor-only, no height import)
  and E3 (unfenced tight-stratum kill at d_min >= (143/10) log_3 D
  + 6). All statements are cycle or mantissa-return statements;
  nothing here claims anything about divergent orbits. [map: T]
status: proved
tier: 1
lean: Collatz.L379.claim
depends_on: [L376, L328]
created: 2026-07-23T21:10:00Z
updated: 2026-11-24T18:27:42Z
---

# theory/g1_tower/L379_break_rewrite_dissolved

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L379_break_rewrite_dissolved/_proof|_proof]]: Proof of L379: THEOREM U (unified hop identity, factor window,
equality characterization), the five dagger promotions (general
telescope, cycle ledger with pinning, spike-or-break law, fenced
thresholds 80/662, backward-CRT realization, steering read), and
the EIM splices E1/E2/E3 consuming L328. Self-contained given the
L376 fenced measure and the L328 unfenced measure as cited
inequalities.

[[theory/g1_tower/L379_break_rewrite_dissolved/break_ledger|break_ledger]]: The dissolution history and the residual of record for L379: what
the break-rewrite obstruction got wrong and right; THE BREAK
LEDGER (deficit funding along the orbit's own mantissa sequence)
in its sharpest joint form, with the coset-minimum routing and the
E1 band confinement; the folded predecessor pass record (nine
statements sound, the 41/24 twin repair); and the singleton
contributions (swap lemma, Mersenne-carry word criterion,
interpolating duty law, twin witnesses).

[[theory/g1_tower/L379_break_rewrite_dissolved/evidence/_index|evidence/]]: Machine evidence for L379: THEOREM U with window and equality
characterization exhaustively on both lanes, the dagger
promotions on raw-orbit chains and exact cycles, the K-dagger
census with break-coset congruences, the 80/662 and 51/418
threshold minima, the E1/E2/E3 splices on exact grids, the
realization constructor, and negative controls.

***

**Significance.** The predecessor cascade-death kit (the fenced
deep-top caps, the duty separatrix, the cascade-death law, the
realization constructor, the steering read) was proved on the tight
stratum only, and its author named the blocker exactly: at break
hops (v >= 2) the clean geometric +1 carry sum of the tight-hop
telescope seemed lost, and a two-lane alternating telescope seemed
needed to cross. THEOREM U ends that: composing each hop to the next
true anchor — the hop-boundary convention this page states
explicitly, because stopping at the intermediate half-mantissa is
exactly the error that created the obstruction — restores one lane
and one sign, with the carry compounding into the Mersenne term
2^v - 1. The identity is elementary (Syracuse in x+1 coordinates);
the content that earns the row is what rides on it: the dagger
promotions of the whole kit to general chains and cycles, the
certified general thresholds 80/662, and EIM SPLICE E1 — the first
consumption of [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
on the cycles side, confining the surviving cycle stratum to the
logarithmic depth band 2 <= delta < (143/10) log2 D + 9. What the
promotion does NOT give is stated with the same care: the tight-hop
germ-tower mantissa recursion genuinely does not cross breaks (any
consumer needing that exact recursion still stops at the tight
stratum), and the priced-but-unproved residual is THE BREAK LEDGER
(see [break_ledger.md](break_ledger.md) and the open door), G1's
cycle-side successor charge.

**Pages.** [_proof.md](_proof.md) carries THEOREM U with the factor
window and equality characterization, the five dagger promotions
with self-contained proofs, the threshold criterion with its
certified minima, and the three EIM splices E1/E2/E3.
[break_ledger.md](break_ledger.md) carries the dissolution history
(what the obstruction got wrong and what it got right), the
break-ledger residual in its sharpest joint form with the
coset-minimum routing and band confinement, the folded predecessor
pass record (nine statements sound; the one real defect and its
certified 41/24 repair), and the singleton contributions (the swap
lemma, the Mersenne-carry word criterion, the interpolating duty
law, the twin witnesses).

**Doors.**
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|break_ledger]]
(open — the residual of record: deficit funding along the orbit's own mantissa
sequence; coset-minimum routing; band confinement) and
[[research/g1_tower/break_rewrite_dissolved_l379/doors/terminal_depth_drop_bit/_index|terminal_depth_drop_bit]]
(walled — the retracted terminal depth-drop bit, an x-currency decomposition
artifact).

**How to verify.** Every proof in _proof.md is elementary given
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]'s fenced measure and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s unfenced
measure, both consumed as cited inequalities. `evidence/main.py`
re-derives the machine-checkable steps: THEOREM U with window and
equality characterization exhaustively on both lanes; the general
telescope on chains harvested from raw T-orbits; the exact cycle
ledgers, two-sided pinch, and deficit pinning on the trivial and
both twin cycles; the all-deep first-return census below 2*10^6
(witness set {3, 23, 39, 5631}, spike/deficit payment, and the
break-coset congruence at every break); the threshold minima
80/662 (and the tight 51/418) as certified bracket comparisons; the
E1/E2/E3 constants and exact minimal-hypothesis grids; the
realization constructor with prescribed deficits run forward on the
raw map; the mantissa-1 fiber notes; and a planted-defect negative
control. Exact integer and Fraction arithmetic throughout.

**Current standing.** Proved at tier 1. The whole statement survived
an independent fresh-context refutation-charge review as of 2026-09-18
(reviewer: fresh-context session, Claude Fable 5.1),
first graded **WITHHELD** on dependency standing alone by a
separately spawned fresh-context grader (Claude Fable 5.1) while
L376 and L328 read tier 0, then graded **PASS** by a second
separately spawned fresh-context grader (Claude Fable 5.1), distinct
from author, reviewer and first grader, once both premises stood at
tier 1 on filed records; the record is retained under
[[theory/g1_tower/L379_break_rewrite_dissolved/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the
reviewer and both graders by role and model, and the dependency
rows read. The reviewer disclosed that printing the card whole exposed
its body beyond the statement field — the report and both grades name
the Significance, Doors, Current standing and Roadmap prose as it then
read, recounting earlier unretained passes; the printed file also
carried the Pages, How to verify, Area frame, Next and Research
paragraphs and the `desc` field; the first grader resolved the
exposure "as no breach" and the regrade ruled it "**not a
contamination.** The card is the claim's own committed page and part
of the exact subject; ... the exposed text recounts earlier unretained
passes and records that no report or grade is retained, and
carries no mathematics beyond the statement, no attack and no
verdict detail", adding that "Nothing in the report could only have
come from excluded material"; the record's filing page states
both rulings. The review re-derived THEOREM U with its window and
equality case, the five dagger promotions and each consequence
sentence, recounted the all-deep first returns below 2*10^6 by an
uncapped raw-map census, recomputed the threshold minima and the
E1/E3 constants exactly, and proved the consumed fenced measure by
an exact continued-fraction certificate; its verdict is
**refutation-failed**, with seven findings, none a counterexample or
an unproved load-bearing step. The regrade's PASS is the tier-1
acceptance, in the order L328, L376, L379: the L328 and L376 cards
record the pair L328 then L376, and this card records the third
place; this card cites the regrade (`grade.md`) and the report
(`report.md`) and asserts no tier of its own. The consumed clauses
and their inherited scope: the fenced thresholds 80/662, C-dagger
and E2 consume
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]'s fenced
measure as LEMMA PW of its `_proof.md` section 1 (kappa = 57 on
1 <= q <= q_217 - 1); the reviewed proof's section 0 cited L376's
card for that clause, which L376's statement field does not state —
the review's Finding 1, resolved as citation precision, the clause
being proved in L376's proof, by the record's own `cf_exact.py` and
by the regrader's third route. E1 and E3 consume
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]'s
measure EIM(14.3, 360, 1) and inherit exactly L328's tier-1 scope
(Rhin's Proposition consumed as published; Rhin's proof not
certified). THEOREM U, A-dagger, S-dagger, K-dagger with its census,
L-dagger and R-dagger consume nothing beyond elementary arithmetic.
The reviewed text is the current text of the statement field, of
[_proof.md](_proof.md), of [break_ledger.md](break_ledger.md) and of
the evidence, except for four edits to the proof. Its section 0
consumed-inequality item now also cites LEMMA PW in L376's `_proof.md`
section 1 for the fenced measure (the regrade's fifth condition; no
mathematics changed). Its closing scope note now limits the
unconditional full-stratum death to deep-top all-tight cycles
(S-dagger (a)) and says that all-tight cycles with a depth-1 hop, the
trivial cycle among them, are not excluded; this narrows examined
proof text. Section 9 of the proof no longer lists Eliahou under the
irrationality-measure mechanism, since his bounds use the explicit continued
fraction of log2 3 (attribution only; no mathematics changed). Section 7
of the proof credits L-dagger to Everett's Theorem 1 and Terras's
Theorem 1.2, with L93's Lemma V (V1) as the in-corpus forward form, and
section 9 lists the realization constructor among the classical
ingredients rather than the new content (attribution only; no
mathematics changed). Apart from path moves and `updated:` stamps, since the
review the folder has also changed in this card's tier line and body,
the `verify/` index row in `evidence/_index.md` and the added
`evidence/verify/` record. Earlier passes on this row left no retained
record and carry no standing. The review's non-blocking repairs
(Findings 3 to 7) are open Roadmap items; each is an edit to a
reviewed byte and is disclosed here when made. The statement's scope
discipline is deliberate: S/K-dagger, the thresholds, and E1/E2/E3 are
cycle or mantissa-return statements — no claim about divergent orbits
rides this row.

The declaration named in the `lean:` field, `Collatz.L379.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). Its proof draws the fenced measure
of L376 and the unfenced measure of L328 from their Lean-backed claims
(`Collatz.L376.claim`, `Collatz.L328.claim`) rather than taking them as
hypotheses, so the Lean proof uses both. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
and the tier stays as recorded above.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the depth side's identity theorem: what depth production is
(THEOREM U's one-lane hop identity), the dagger promotions the
cycles face rides, and the first cycles-side consumption of the
depth law]].

## Roadmap

- [x] Proved: THEOREM U with the factor window and equality
  characterization, the five dagger promotions, the certified
  thresholds 80/662, and the EIM splices E1/E2/E3 (the first
  cycles-side consumption of L328); evidence green.
- [x] Tier 1: filed at `evidence/verify/refutation_review/`
  — the subject revision and paths, the fresh-context reviewer's
  report with its restatement, attacks and verdict refutation-failed,
  the reviewer's legs and planted controls with recorded outputs, the
  first grade WITHHELD on dependency standing alone, and the regrade
  PASS by a grader distinct from author, reviewer and first grader,
  whose acceptance took effect once L328 and L376 stood at tier 1, in
  the order L328, L376, L379.
- [ ] The review's non-blocking repairs, each an edit to a reviewed
  byte to be disclosed on the standing line when made: the proof's
  section 3(d) remark "W/187" should read W/186 and evidence check 4's
  label "via 3^2226 > 2^3528" overstates (Finding 3); the census leg
  should assert that its 200-hop cap was never reached (Finding 4);
  the twin-lane pole x' = 1 is excluded in the proof but not on the
  statement surface (Finding 5); "C > 0 over any W-hop chain" needs
  W >= 1 (Finding 6); and the E1a leg is decoration (Finding 7). None
  affects the verdict.
- [x] Citation repair (the regrade's fifth condition): the proof's
  section 0 cites L376's `_proof.md` section 1 (LEMMA PW) for the
  fenced measure, disclosed on the standing line.
- [x] The break-rewrite obstruction is dissolved, with the
  hop-boundary convention stated explicitly; the predecessor pass
  record and the certified 41/24 twin repair are folded on
  [break_ledger.md](break_ledger.md).
- [x] The terminal depth-drop bit is retracted and walled
  ([[research/g1_tower/break_rewrite_dissolved_l379/doors/terminal_depth_drop_bit/_index|terminal_depth_drop_bit]])
  so it is not re-derived.
- [ ]
  [[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|break_ledger]]
  — the cycle-side residual of record: deficit funding along the orbit's own
  mantissa sequence, coset minima inside the E1 band.
- [ ] The tight-hop germ-tower mantissa recursion does not cross
  breaks: consumers needing that exact recursion still stop at the
  tight stratum.

**Next:**

1. Lower-bound the deficit funding sum v_2(3^{d_i} m_i - 1) along a
   cycle's own mantissa sequence inside the E1 band — the door
   records why counting alone cannot close it.
2. Work the coset-minimum route: -1's <2>-coset mod 3^d realized as
   break targets, the same object the shared break ledger (L428)
   reads on the divergent side.

## Research

Approaches and exploratory work concerning L379 are collected in
[[research/g1_tower/break_rewrite_dissolved_l379/_index|its research collection]].
