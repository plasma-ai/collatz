---
name: theory/g1_tower/L592_moving_threshold_bridge_height
desc: |
  L592 (the moving-threshold bridge-height law; candidate proof,
  import-conditional on u ≠ 1 via L591's C1, the u = 1 face on L328
  alone): the W-uniform endpoint bridge-height law composed with the
  (H-REC)/(H-DROP) height recursion yields two effective moving
  thresholds for bounded-bank endpoint returns on late consecutive-pd
  stretches — K_M(t_-), linear in the stretch-minimum exit height,
  and H_0^M(Q), logarithmic in the current clearance. A lower SPACING
  law, not a payment/supply law. Map: T.
tags: []
sources: []
id: L592
statement: |
  THE MOVING-THRESHOLD BRIDGE-HEIGHT LAW (candidate proof,
  IMPORT-CONDITIONAL on the u ≠ 1 face: that face consumes L591's
  interface C1 ((I.1)–(I.2)); the u = 1 face runs on L328 alone,
  import-free, via (1.5)).
  §1 THE W-UNIFORM ENDPOINT LAW. Use the fiber-condition lead's notation
  for an arbitrary anchor pair A → B on a positive shortcut-T orbit. The
  pair spans N steps, O of them odd, and H >= 1 consecutive-anchor hops.
  Its endpoint depths and odd mantissas are d_A, d_B, m_A, m_B, and

      nu = N + d_B - d_A,    u = m_B/m_A = b/a in lowest terms,
      B_w = max(O, nu),
      X = min{x_r : r is an anchor in (A, B]}.

  L580's iterated bridge identity has no intermediate mantissa:

      2^nu m_B = 3^O m_A + c',
      c' = Σ_{i<H} (2^{g_i} - 1) 2^{A_i} 3^{D_{i+1}} > 0 odd.       (1.1)

  Thus, with

      Phi = 2^nu m_B / (3^O m_A),    epsilon = log2 Phi,

  the fiber-condition identity and L579(vi)/L379 give

      O log 3 - nu log 2 - log u = -epsilon log 2 ≠ 0,
      0 < epsilon < (14427/10000) H/X.                              (1.2)

  Fix M >= 1 and suppose m_A, m_B <= M.  Define

      C_M = C_A log 3 log 2 max(log M, 0.16),
      C_A = 24*(7/5)*30^6*3^{9/2}.

  ENDPOINT BRIDGE-HEIGHT LAW (candidate proof, import-conditional: the
  u ≠ 1 face consumes L591's interface C1). If u ≠ 1, then, for every H,
  without a fixed-term or fixed-hop qualification,

      X < (14427/10000) H (eB_w)^{C_M}.                             (1.3)

  Equivalently,

      B_w > (1/e) (10000 X / (14427 H))^{1/C_M}.                    (1.4)

  If u = 1, the import is not consumed.  L328 gives

      epsilon = |O log2 3 - nu| > 1/(360 O^{133/10}),

  and therefore

      X < 520 H O^{133/10}.                                         (1.5)

  Derivation: in the u ≠ 1 case the import interface gives
  |O log 3 - nu log 2 - log u| > (eB_w)^{-C_M}; since log 2 < 1, (1.2)
  gives (eB_w)^{-C_M} < epsilon < 14427 H/(10000 X), which is (1.3). In
  the u = 1 case, multiply L328's |log2 3 - nu/O| > 1/(360 O^{143/10})
  by O and combine with (1.2); the safe integer 520 exceeds
  (14427/10000)*360 = 519.372. This is genuinely W-uniform in the
  intended sense: the imported bound is applied once to the endpoint
  form. The 2H + 2 term count of L580's expanded S-unit sum never
  enters, and neither do the intermediate mantissas. The +1 sign-site
  enters in (1.1): every 2^{g_i} - 1 is a Mersenne carry, and their
  positive odd sum makes epsilon > 0.
  §2 THE STANDING BUDGETS. Now take a late stretch of J >= 1
  consecutive-pd witness windows on a divergent orbit under H1. Write
  delta_i, tau_i for the source depth and post-exit length of window i,
  and

      t_i = log2 x_{e_i} + 1,    t_- = min_{i<J} t_i,    t_+ = max_{i<J} t_i.

  Let H be the total number of all-anchor hops in the stretch, so
  J <= H. The following bookkeeping is the strongest W-uniform cap
  supplied by the standing rows:

      B_w < 153 Σ_{i<J} t_i + 134 J <= H (153 t_+ + 134).           (2.1)

  Indeed, the time between consecutive pd anchors is delta_i + tau_i.
  L578(d) gives tau_i < 90 t_i + 80, while delta_i < t_i. At a
  positive-clearance pd anchor, L578(a) and the canonical-witness
  identity give

      3 delta_{i+1} = Q_i + 2 tau_i <= 5 delta_i + 2 tau_i,

  so delta_J < 62 t_{J-1} + 54.  Finally

      B_w <= N + delta_J < Σ_{i<J} (91 t_i + 80) + 62 t_{J-1} + 54,

  which implies (2.1). No reset-toll or record-drop account appears.
  The witness windows cover every anchor of the stretch after its
  source: there is no anchor inside the source odd run, and the
  canonical next-pd windows concatenate. L578(c) and tail-halving
  therefore give

      X > 2^{(2/5) t_- - 1}.                                        (2.2)

  Zero-clearance pd intervals do not invalidate this late composition:
  L577(E)'s TENDING conclusion makes every late pd clearance positive.
  Before that eventual onset no assertion is made. Combining (1.3),
  (2.1), and (2.2) yields the strongest import-conditional collision
  furnished by these budgets:

      2^{(2/5) t_- - 1} < (14427/10000) H (e H (153 t_+ + 134))^{C_M},    (2.3)

  on the u ≠ 1 face; on u = 1 the same collision runs through (1.5)
  and is import-free.  Equivalently,

      t_- < (5/2) [1 + log2((14427/10000) H) +
                   C_M log2(e H (153 t_+ + 134))].                  (2.4)

  §3 THE REPAIRED THRESHOLDS. The source route originally recorded, as
  its exact obstruction to K(Q), the arrow (3.1): late t_- → ∞ =/=>
  log B_w = o(t_-) uniformly in the tested stretch, on the ground that
  the standing cap (2.1) sees t_+ while H1 controls only the tail
  minimum. Both halves of that obstruction are repaired from the
  standing rows alone, with no new import and no H1 content: the
  cross-window height recursion and drop floor — elementary from
  L578(a)–(d) plus the odd/even step arithmetic — read, for every window
  of the stretch,

      t_{i+1} < 102 t_i + 89,                                       (H-REC)
      t_{i+1} > (2/5) t_i,                                          (H-DROP)

  giving t_+ < 102^{J-1} (t_- + 1) (2.5), hence
  B_w < 2H 102^H (t_- + 1) (2.6); and (H-DROP) iterated from the stretch
  source gives the geometric tail floor (with the stretch beginning at
  the pd anchor p_0 carrying clearance Q:
  t_0 >= L3 delta_0 >= (L3/5) Q > (19/60) Q, by L578(a))

      t_- > T(H, Q) := (19/60) (2/5)^{H-1} Q,                       (3.4)

  which replaces the monotonicity the current-clearance seam was thought
  to need. MOVING-THRESHOLD LAW, MINIMUM-HEIGHT CURRENCY (candidate
  proof; import-conditional on the u ≠ 1 face): with

      K_M(t) = floor( ((2/5) t - C_M (log2(t+1) + 5)) / (9 C_M) ),  (3.2)

  if both endpoint mantissas of the stretch are <= M and u ≠ 1, then

      H > K_M(t_-).                                                 (3.3)

  K_M(t) → ∞ effectively — linearly, slope 1/(22.5 C_M) — and it is
  non-trivial from t ≈ 200 C_M. CLEARANCE-INDEXED MOVING THRESHOLD
  (candidate proof, import-conditional): with

      H_0^M(Q) = max{H >= 1 : H <= K_M(T(H, Q))}    (0 if none),    (3.5)

  no bounded-bank (m <= M, u ≠ 1) endpoint return occurs within
  H_0^M(Q) consecutive-anchor hops of a late pd anchor of clearance Q;
  and H_0^M(Q) → ∞ effectively, with logarithmic growth
  H_0^M(Q) ~ log_{5/2}(Q/C_M).
  SCOPE, STATED LOUD (the verdict of record; the door's height column
  carries the same split). The law is a lower SPACING law — bounded-bank
  two-sided returns must lie far apart — NOT a payment or supply law:
  "exits infinitely often" (L579(iv)) composed with "bounded-bank
  returns increasingly far apart" is fully consistent — no divergent sum
  of height increments follows, and no contradiction with L578's linear
  height budgets. The four named blockers: single-sided low returns are
  outside the endpoint law; high-bank excursions are outside its
  bounded-M antecedent; H_0^M(Q) grows only logarithmically; H1 gives an
  ineffective onset, not exit density. Neither threshold is a rate: the
  onset index of the eventually-always statement stays ineffective,
  because H1 supplies no rate at which the clearances grow — by L577's
  fence (2), making it effective is a rate statement that would overlap
  L528's H2. NOTHING DOWNSTREAM MAY TREAT THIS ITEM AS ESTABLISHED:
  every downstream composition statement carries the u ≠ 1
  import-conditionality inline. [map: T]
status: proved
tier: 0
depends_on: [L591, L328, L379, L577, L578, L579, L580, L381, L29]
created: 2026-07-30T02:45:00Z
updated: 2026-10-07T20:15:27Z
---

# theory/g1_tower/L592_moving_threshold_bridge_height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L592_moving_threshold_bridge_height/_proof|_proof]]: Proof of L592's recursion legs: (H-REC) and (H-DROP) from
L578(a)–(d) plus the odd/even step arithmetic, the derived caps
(2.5)/(2.6), the K_M collision in the minimum-height currency, the
geometric tail floor and the clearance-indexed threshold H_0^M, and
the import-free u = 1 face — with the H2-overlap check run and
recorded. The endpoint law's derivation rides in the statement's §1.

[[theory/g1_tower/L592_moving_threshold_bridge_height/evidence/_index|evidence/]]: Machine evidence for the moving-threshold bridge-height law, in two
runnable legs under one aggregating entry point: the W-uniform
endpoint bridge law with its budget legs, countermodels, and
schedules (endpoint_law/), and the cross-window height recursion
with the certified threshold collisions in both currencies
(height_recursion_law/). The imported linear-forms bound (L591) is
consumed as published and never sampled.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the recycling
program whose bounded-bank return spacing this claim prices]].

**Dependency roles.** In the statement's §2 setting,
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29(i)]] supplies
the divergence input for a late stretch of `J >= 1` consecutive-pd witness
windows on a divergent positive shortcut-`T` orbit under H1, past L577's
initial-segment fence and the value-floor index (every odd value in the
span `>= 6`, L578(c)'s hypothesis). Divergence is consumed at that input
and nowhere else in this setting.

## Significance

The effective refinement of
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](b)'s return-hop
conclusion: where L580(b) gives ineffective fixed-(M, K) finiteness, this
law gives two explicit moving thresholds — no bounded-bank endpoint return
within `K_M(t_-)` hops (linear in the stretch-minimum exit height), nor
within `H_0^M(Q)` hops of a late pd anchor of clearance `Q` (logarithmic,
via the geometric tail floor). It extends
[[theory/g1_tower/L595_pd_pair_three_log_exclusion/_index|L595]]'s engine from
`W = 1` to all `W`: the import ([[theory/g1_tower/L591_linear_forms_import_row/_index|L591]],
interface C1) is applied once to the endpoint form, because the bridge
identity cancels every intermediate mantissa. On the rank-1 door
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]],
the height/bank-LEVEL column) this is an F-2-style fragment upgrade, not a
door opening: the statement's scope block carries the
spacing-not-payment verdict and its four named blockers verbatim.

## How to verify

[_proof.md](_proof.md) proves the recursion legs — (H-REC), (H-DROP),
(2.5), (2.6), the two threshold collisions, and the import-free `u = 1`
face — from [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](a)–(d), [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](E), [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi), and L328, with the import
consumed as published at L591's interface C1; the endpoint law's
three-line derivation is in the statement's §1 ([[theory/g1_tower/L381_u2_collar/_index|L381]] LEMMA LOCK's pair
ledger supplies the fiber-condition identity, [[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U the hop
product). `evidence/main.py` runs both evidence legs and fails if either
fails: exact integers and `Fraction` only, saturation skeletons to
`N = 200`, certified rational `log2` brackets for every threshold
collision, and nine planted mutations across the legs that must fire. The
endpoint leg re-runs L591's `evidence/main.py` as a subprocess and gates
on its exit code, so the import row's own checks execute live on every
run; nothing is read from a cached summary. The check runs the row's
driver rather than comparing copied constants because the leg consumes
only the row's verdict, not a number. Each leg writes disposable
`output/results.json` beside itself; the import row's fresh results land
in `endpoint_law/output/`.

## Current standing

Proved, tier 0 — author-recorded, at rung candidate proof,
IMPORT-CONDITIONAL on the `u ≠ 1` face (L591's interface C1); the `u = 1`
face runs on [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
(tier 1, read live) alone and carries no astronomical constant. An
independent fresh-context adversarial pass, charged to refute and reading
only bytes at the pin of 2026-07-30, re-derived the
endpoint laws, the height recurrences, and both moving thresholds on
structurally disjoint routes (target-first reverse hop ledger; right-Riemann
`log 2` brackets) and refuted no displayed theorem; its two findings are
repaired here — the proof page's threshold-onset note carries the exact
`K_3(200 C_3) = 2` certificate with the evidence's lower surrogate named,
and the evidence's `H_0^M` search helper fails loudly on cap exhaustion
instead of returning the cap. Tier stays 0: the batch dependency-ordered
pass over the consumed rows has run, but of those rows only L577 and L579
hold tier 1 (read live; L579 on the retained review of its card as of
2026-09-18T03:50:30Z, having read tier 0 as of 2026-09-18T05:42:56Z); L578 and
L580 read tier 0 for want of a retained record of their own (as of
2026-09-18T00:26:09Z they read tier 1), and this row's own tier gate — the
roadmap's tier-assertion item: the consumed-row leg plus the L591 interface —
is not adjudicated for this card, and the `u ≠ 1` face stays
import-conditional (L591's interface C1). No novelty assertion of any kind is
made here; L580's novelty flag is discharged, and L580 claims corpus-internal
novelty of its assembly only, against three named contacts.

## Roadmap

- [x] Statement, proof, and two-leg runnable evidence filed; the source
  route on L427's ladder and its height-recursion engine page point here.
- [x] Independent fresh-context adversarial pass (run at the pin above;
  no displayed theorem refuted; the threshold-onset note and the `H_0^M`
  helper's fail-loud contract repaired from its findings).
- [ ] Tier assertion: gated on the batch dependency-ordered verify pass
  over the consumed rows (L577, L578, L579, L580) and the L591 interface.
- [ ] The named open gaps live on their owners, not here: the onset rate
  is fenced (L577 fence (2); L528's territory), and the supply-side
  recurrence/density law is the rank-1 door's open height column.

**Next:**

1. Retained tier-1 records for the consumed rows still at tier 0 (L578,
   L580), then adjudication of this row's own tier gate.
2. Consumers compose at the door's height column only with the
   conditionality carried inline.
