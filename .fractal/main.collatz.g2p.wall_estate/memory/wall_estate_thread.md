---
name: wall_estate_thread
desc: |
  The leaf's working state: what each iteration landed on the d2_d3
  wall-estate docket, the margin_events door's current shape, and the
  frontier the next PLAN poses from. Rewritten in place, newest state first.
created: 2026-07-29T23:44:56Z
updated: 2026-07-30T04:31:25Z
---

# wall_estate_thread

## State after iteration 21.3 (the planned last full productive iteration)

**The pose (close the l=1 arm: P+ positive margins, P- heavy negatives):
NOT closed — landed as an obligation-sharpening on the door, strictly
improving the 21.2 baseline.** No status flip; no counterexample found.

**What is now on the door page** (filed this iteration, all tier 0):

- the OFFSET VARIABLE d := (j + S_j) - beta_j + 2: in-window l = 1 iff
  d <= 2, l = 2 iff d <= 4; F1 is "d >= 4 on m = -1"; open-class
  exhaustive minima d >= 7 (m <= -5) / d >= 8 (m > 0) through 2^28,
  d >= 6 through 2^30 (evidence, NOT floors — m > 0 minimum moved
  33 -> 16 -> 12 inside the tested range);
- the LOCATION FORM: supercritical price 3^(j+1) < 2^(j+D+2) at every
  event => in-window l = 1 needs j/bitlen(h) in [1/2, 1/log2 3), deep
  density in [0.585, 1] — and the corridor ceiling is SHARP at the
  (3^(t+3)+5)/16 family (its ratio -> 1/log2 3 from above; every
  measured min-j/b minimiser IS a family member);
- the GATE FORM (the gate theorem, RESOLVE 21.3, audited SURVIVED):
  below the margin's own 2-adic gate the chain's deviation IS the
  margin's signed Syracuse orbit (steering legality decided by
  m_k mod 9 alone); every m < 0 event fires strictly post-gate, within
  d steps (k*+1 <= j <= k*+1+d); an in-window l = 1 |m| >= 5 event is
  confined to a <= 3-step boundary layer at Q in [t, t+2];
- the P+ ARM half-closed by lemma P1 (CONVERGE, rung Proved, exact):
  eta_j = zeta_j - zeta'_j 2^(-e_j) (defect identity N1), so e_k >= 1
  throughout => eta_j >= zeta_j/2 > 0 => margin negative. P+ open
  EXACTLY on the e-drop configurations; the named wall is the
  base-vs-companion carry comparison at word-divergence epochs;
- SIGN: the d >= 4 floor fails on the twin at every scale (the
  (9^(k+2)-1)/8 family, d = 3, m = +1, verified to 83 bits); the
  door-sufficient d >= 3 is sign-generic on present evidence — sign
  carried upstream by the backward-window datum (L146/L147 terrain);
- extended coverage: exhaustive heads < 2^30 (zero in-window l = 1,
  no d <= 3 anywhere, only m = -1 below d = 6); box t <= 500,
  |m| <= 1001 (125 in-window, all m = -1 l = 2); the algebraic locus
  h = (3^(j+1)+r)/2^dd swept clean to 136 bits on the small-|r| slice;
  family 3-adically rigid under perturbation; gate law asserted on all
  466 events < 2^16 + 13,334-margin orbit box.

**The attack's brick was corrected before filing** (CONVERGE downgrade,
adopted at REVIEW): the "one integer gap d=3 vs d=4" framing sits
entirely on the m = -1 class that F1 already kills — the open classes
sit >= 5 integers from the window. NOT filed; do not re-buy.

**Audit (this session): SURVIVED** — central claim the gate theorem
(G1-G4); hand re-derivations (carry induction, governance valuation
split, both strictness joints, gate consumption, k = j boundary,
t - Q_{k*} <= 0 corner, e0 adjustment) + fresh re-run of
governance_check.py on a digest-matched copy (309 events, 303 m < 0
all post-gate, gate law asserted, EXIT=0, numbers exactly matching the
RESOLVE record). The CONVERGE-vs-RESOLVE disagreement adjudicated:
RESOLVE correct — the lead route's "S_j >~ sqrt(j)" form is REFUTED
(|m_k| grows like (3/2)^k under governance, no S_j-only cap; correct
yield only Omega(log j)); the gate theorem supersedes the route for P-.

**Mint-grade staged for the parent (no mint ids on this leaf), all in
`memory/mint_stage/`:** 21.3 adds `gate_theorem` (+ governance_check.py)
and `drift_carry_identity_and_p1` (+ p1_lemma.py, independent_l1.py,
twin_family.py, scan_ext_c.md [C source fenced, sha256 pinned],
corridor_hunt.py, offset_is_logratio.py, val1_rigidity.py; wrapper
carries the sqrt-route refutation note).
21.1/21.2 packages untouched. Parent ruling of record (401FF5E3):
candidates adopt through its PREPARE, ids from its L643+ block.

**Verify debt (named, handed up):** all 21.3 product tier 0,
chain-verified only; root-radio criterion not met (no fresh-context
pass); the gate theorem + P1 are the first verify targets. L195/L200
repairs still queued for the parent's verify docket #3.

**Frontier for any successor (terminal — this node winds down; full
handoff in `memory/terminal_handoff.md`):**

- P- BOUNDARY LAYER: enumerate gate configurations
  (w = t - Qm_{k*}, layer valuations) with the companion constraint —
  which margins m <= -5 have orbits spine-legal to their gate AND <= 2
  spare valuation units in the layer? Finite per configuration; the
  gate theorem makes this the whole P- obligation.
- P+ E-DROP SIDE: the base-vs-companion carry comparison at
  word-divergence epochs (the exact wall named in CONVERGENCE.md's
  post-verification leg). P1 closes e >= 1; the 394 T2 violations are
  exactly the open complement (structural substitution recorded —
  row-by-row reconciliation never done, owed only if wanted).
- Cheapest unrun computation: extend the locus probe past |r| <= 4000 /
  j <= 85. Falsification targets, monotone: first mismatch with
  j/bitlen(h) < 1/log2 3, or d <= 2.
- NOT targets: the d=3/4 "one integer gap" brick (misdirected, on the
  F1-killed class); the sqrt(j) route form (refuted); head-elimination
  two-log route (dead by theorem); unqualified l=1 emptiness for open
  windows (false); universal cap R3 (refuted); L328 consumption (the
  family proved no measure strengthening helps); mechanical-word
  narrowing of the [0.585, 0.667] corridor (L584 prices it).

## Standing cautions

- The deep/shallow predicate is measured at the STEERED value; M(x) at
  the unsteered state — they agree by doubling-invariance (proved and
  exhaustively checked; any staged statement must carry this step).
- M(x) = 0 is impossible on legal unit states (3 | 3*2^(b-2)) — why the
  certificate is non-vacuous AND why every event needs |eta| > 1; state
  it wherever used. Same fact gives the STRICTNESS of the gate
  theorem's event inequalities (m(y_j) != 0).
- T2's sign consequence (eta > 0 forces deep base / shallow companion)
  carries the hypothesis e_i >= 1 throughout — without it, it is the
  REFUTED unconditional "drift is sign-forced" claim (394 violations).
  P1 turns that hypothesis into a proved case boundary; the violations
  are the open P+ side, not a defect.
- N2's other killed shortcuts stand: first events NOT always
  deep->shallow (81 witnesses); windows NOT l-independent (worst 1.769).
- The -1/3 drift of E(i) is a uniform-lift model fact; only its two
  model-free consequences are consumable.
- Descent-legality (a(u)+1 = v2(3x+1)) selects gap-0-dominated words,
  which are event-free by theorem — any search reaching high heads by
  placed descent is structurally blind; search state-first via the
  spine or word-first with gap-rich words.
- Driver hazard (recorded by CONVERGE): the head h = 2 is degenerate
  (base path reaches 1 at epoch 1) and is silently dropped by the
  attack-era scanners; correct but unstated in their output.
