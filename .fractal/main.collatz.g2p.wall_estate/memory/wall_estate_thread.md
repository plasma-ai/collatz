---
name: wall_estate_thread
desc: |
  The leaf's working state: what each iteration landed on the d2_d3
  wall-estate docket, the margin_events door's current shape, and the
  frontier the next PLAN poses from. Rewritten in place, newest state first.
created: 2026-07-29T23:44:56Z
updated: 2026-07-30T01:57:04Z
---

# wall_estate_thread

## State after iteration 21.2

**The posed route (simultaneity kill via head elimination): DEAD BY
THEOREM, not budget.** Two proved obstructions: (a) the bump level moves
only the companion, so l = 1 and l = 2 events at one base epoch share one
center and elimination is identically zero — and blocking permits exactly
that case; (b) at unequal epochs the eliminated residue is the same
linear combination of the same two margins as the triangle bound
(3^q m_k - 2^p m_j = (2^(q+d) - 3^q) B_k - C_{j,k}), so elimination
extracts nothing; the Bezout gap-one CRT family kills coarse unit-class
bounds at every exponent pair. Filed on the door with brick
(carry-to-boundary separation) and reopening conditions.

**The door (completion requirement 2): MOVED HARD — obstruction filed
AND the obligation reshaped; status stays open.** The door page now
carries, beyond 21.1's envelope/centers/exhibits:

- the drift threshold (T1-T6, CONVERGE): eta_j word-determined, every
  event needs |eta_j| > 1, hence zeta_j > 1 (word envelope); gap-0 words
  event-free by theorem (the family that refuted the cap R3 cannot
  produce events); threshold crossable only at a_j >= 1;
- the window law (RESOLVE): in-window iff j + S_j <= beta_j + 2l - 2 —
  a pure word condition, no deep counts, no archimedean input;
- the EXPLICIT IN-WINDOW FAMILY: head_t = (3^(t+3)+5)/16, every
  t = 0 mod 4, in-window l = 2 event at epoch t+2, state 3*2^t - 1,
  m = -1, window t+3 (last row); members t = 4/8/12 ARE the three known
  events (137, 11072, 896807 — the third found this iteration); first
  member above 2^60 at t = 40; verified through t = 600; firing proved
  (closed-form companion orbit + contraction q_{j+1} < q_j/3). So the
  floor-guarded archimedean-avoidance arm is REFUTED AS POSED — no floor
  protects against single l = 2 events;
- the l = 1 kill: no m = -1 event is EVER inside the l = 1 window
  (j + S_j >= beta_j + 2, gate + post-gate gaps irremovable);
- the sharpened remaining obligation: **no in-window l = 1 event with
  |m| >= 5 at any legal head** (m = -1 killed by theorem; |m| in
  {2,3,4} impossible mod 2/3; m = +1 needs eta <= -1, seen only far
  out-of-window). Such an event needs zeta_j > 5 (heavy word) AND
  j + S_j <= beta_j (light window) simultaneously — the quantified
  tension is BRICK 3, the next pose's target;
- corrected readings: the 22-bit l = 1 zero is a window-truncation
  artifact (open-window counts 170/206/165 through 14 bits), NOT
  structural protection — l = 1 emptiness as an unqualified claim is
  probably false and is not a route.

**Audit (this session): SURVIVED** — central claim the family lemma;
hand re-derivations (integrality, members, gate/steer, firing closed
form, window arithmetic, first-ness via zeta < 1) + fresh re-runs
(family_firing 100 members; spine_inventory audit box, JSON
independently interrogated: in-window set == family exactly, zero
in-window l = 1, zero both-l heads). One label fixed at filing: the
addendum's "firing is a conjecture" line predated RESOLVE's closure.

**Mint-grade staged for the parent (no mint ids on this leaf), all in
`memory/mint_stage/`:** 21.2 adds `drift_threshold_lemma` (+
`drift_threshold_main.py`) and `spine_window_lemma` (+
`spine_inventory.py`, `family_firing.py`). Parent ruling of record
(msg 401FF5E3): candidates stay staged here, adopt through its PREPARE
merge, ids from its L643+ block; keep claim-complete. RESOLVE radioed
the spine package (509F6475, priority 7). 21.1 packages untouched.

**Verify debt (named, handed up):** all 21.2 product tier 0,
chain-verified only; the repaired L195/L200 rows enter the parent's
verify pool docket #3 after merge (parent's ruling); root-radio
criterion not met by any 21.2 result (no fresh-context pass yet).

**Iteration 3 frontier (the standing thread to push):**

- Primary: **BRICK 3** — the in-window l = 1 |m| >= 5 emptiness
  (zeta_j > 5 vs j + S_j <= beta_j tension). Ground: the spine makes
  state-first search complete (one deterministic forward chain per
  (t, m)); the box t <= 600 / |m| <= 23 has zero such events; both laws
  are exact word conditions, so the tension is quantifiable (a gap-word
  sum argument, possibly L260/L261 terrain). Twin question owed at pose.
- Secondary: the rung-inventory question — whether family heads (or any
  in-window event heads) occur as z-ladder rung STAGE heads; the family
  kills avoidance at the stage-head level where the page stated it, but
  blocking still needs both levels at ONE rung head.
- Incoming (parent, next PREPARE): L584 canonical-word values-form kill
  prices every band-narrow window at every scale/intercept — dock
  value-side before deriving anything near-Sturmian.
- NOT targets: head-elimination two-log route (dead by theorem);
  l = 1 emptiness unqualified (probably false); universal cap (R3,
  refuted); finite-certification extension; N2's three shortcuts.

## Standing cautions

- The deep/shallow predicate is measured at the STEERED value; M(x) at
  the unsteered state — they agree by doubling-invariance (proved and
  exhaustively checked; any staged statement must carry this step).
- M(x) = 0 is impossible on legal unit states (3 | 3*2^(b-2)) — why the
  certificate is non-vacuous AND why every event needs |eta| > 1; state
  it wherever used.
- T2's sign consequence (eta > 0 forces deep base / shallow companion)
  carries the hypothesis e_i >= 1 throughout — without it, it is the
  REFUTED unconditional "drift is sign-forced" claim (394 violations).
- N2's other killed shortcuts stand: first events NOT always
  deep->shallow (81 witnesses); windows NOT l-independent (worst 1.769).
- The -1/3 drift of E(i) is a uniform-lift model fact; only its two
  model-free consequences are consumable.
- Descent-legality (a(u)+1 = v2(3x+1)) selects gap-0-dominated words,
  which are event-free by theorem — any search reaching high heads by
  placed descent is structurally blind; search state-first via the
  spine or word-first with gap-rich words.
