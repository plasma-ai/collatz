---
name: research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height
desc: |
  Open route, partial law: a W-uniform endpoint bridge-height law (the
  three-log import applied once) plus the L578 cross-window height
  recursion give two effective moving thresholds for bounded-bank
  endpoint returns on late consecutive-pd stretches: K_M(t_-), linear
  in the stretch-minimum height, and H_0^M(Q), logarithmic in the
  current clearance. Import-conditional on u != 1; u = 1 runs on L328
  alone. The gap is a rate — H1's TENDING onset is ineffective; an F-2
  fragment upgrade, not a door.
tags: []
sources: []
status: open
created: 2026-07-29T20:00:00Z
updated: 2026-10-07T22:29:00Z
---

# research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height

[[research/g1_tower/recycling_funnel_l427/routes/_index|..]]

[[research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/height_recursion_law/_index|height_recursion_law/]]: The route's engine page: a cross-window height recursion, elementary
from L578(a)-(d), caps the maximum window exit height by the minimum
one, supplying the missing coefficient input and making the W-uniform
endpoint law an EFFECTIVE moving threshold in two currencies — no
bounded-bank endpoint return within K_M(t_-) hops (linear in the
stretch-minimum height) nor within H_0^M(Q) hops of a late pd anchor
of clearance Q (logarithmic). Surviving gaps: a rate (the onset
index) and the supply side.

***

Minted as L592 — see wiki/theory/g1_tower/L592_moving_threshold_bridge_height/.

**Status: open — Partial result: the effective moving-threshold law is
landed at candidate proof, import-conditional.**  The W-uniform
endpoint law of §1 is a candidate proof conditional, on its `u ≠ 1`
face, on the linear-forms import filed as L591 (interface C1).  The
cross-window height recursion (see §3 /
[[research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/height_recursion_law/_index|the
height-recursion page]]) supplies the coefficient input this route
originally recorded as missing, and two effective moving thresholds
follow: `H > K_M(t_-)` in the stretch-minimum-height currency and
`H_0^M(Q) → ∞` indexed by the current clearance.  What remains open is
a rate — H1's TENDING form gives no effective onset index — and the
door-side composition (bar clause 3).  The law is carried as L592
(proved, tier 0, author-recorded; import-conditional on the `u ≠ 1`
face).

The standing rows are read at their live tiers: L577, L328, L29, L379,
L579, and L134 are tier 1; L578 and L580 are tier 0 (as of 2026-09-18
they read tier 1); L381 and L591 are tier 0 and L521 is tier 1 (on the
acceptance record under its card's
`evidence/verify/refutation_review_2/`). Everything new on this page
is author-recorded only.

## 1. The W-uniform endpoint law

Use the fiber-condition lead's notation for an arbitrary anchor pair
`A → B` on a positive shortcut-`T` orbit.  The pair spans `N`
steps, `O` of them odd, and `H >= 1` consecutive-anchor hops.  Its
endpoint depths and odd mantissas are `d_A, d_B, m_A, m_B`, and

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

Fix `M >= 1` and suppose `m_A, m_B <= M`.  Define

    C_M = C_A log 3 log 2 max(log M, 0.16),
    C_A = 24*(7/5)*30^6*3^{9/2}.

**Endpoint bridge-height law (candidate proof, import-conditional).**
If `u ≠ 1`, then, for every `H`, without a fixed-term or fixed-hop
qualification,

    X < (14427/10000) H (eB_w)^{C_M}.                             (1.3)

Equivalently,

    B_w > (1/e) (10000 X / (14427 H))^{1/C_M}.                    (1.4)

If `u = 1`, the L591 import (C1) is not consumed.  L328 gives

    epsilon = |O log2 3 - nu| > 1/(360 O^{133/10}),

and therefore

    X < 520 H O^{133/10}.                                         (1.5)

*Derivation.*  In the `u ≠ 1` case the import interface gives

    |O log 3 - nu log 2 - log u| > (eB_w)^{-C_M}.

Since `log 2 < 1`, (1.2) gives
`(eB_w)^{-C_M} < epsilon < 14427 H/(10000 X)`, which is
(1.3).  In the `u = 1` case, multiply L328's
`|log2 3 - nu/O| > 1/(360 O^{143/10})` by `O` and combine
with (1.2).  The safe integer `520` exceeds
`(14427/10000)*360 = 519.372`.  ∎

This is genuinely W-uniform in the intended sense: Matveev is applied
once to the endpoint form.  The `2H + 2` term count of L580's expanded
S-unit sum never enters, and neither do the intermediate mantissas.
The `+1` sign-site enters in (1.1): every `2^{g_i} - 1` is a Mersenne
carry, and their positive odd sum makes `epsilon > 0`.

## 2. What the standing multi-window budgets actually give

Now take a late stretch of `J >= 1` consecutive-pd witness windows on
a divergent orbit under H1.  Write `delta_i, tau_i` for the source
depth and post-exit length of window `i`, and

    t_i = log2 x_{e_i} + 1,    t_- = min_{i<J} t_i,    t_+ = max_{i<J} t_i.

Let `H` be the total number of all-anchor hops in the stretch, so
`J <= H`.

The following bookkeeping is the strongest W-uniform cap supplied by
the standing rows:

    B_w < 153 Σ_{i<J} t_i + 134 J <= H (153 t_+ + 134).           (2.1)

Indeed, the time between consecutive pd anchors is
`delta_i + tau_i`.  L578(d) gives
`tau_i < 90 t_i + 80`, while `delta_i < t_i`.  At a
positive-clearance pd anchor, L578(a) and the canonical-witness
identity give

    3 delta_{i+1} = Q_i + 2 tau_i <= 5 delta_i + 2 tau_i,

so `delta_J < 62 t_{J-1} + 54`.  Finally

    B_w <= N + delta_J < Σ_{i<J} (91 t_i + 80) + 62 t_{J-1} + 54,

which implies (2.1).  No reset-toll or record-drop account appears.

The witness windows cover every anchor of the stretch after its source:
there is no anchor inside the source odd run, and the canonical next-pd
windows concatenate.  L578(c) and tail-halving therefore give

    X > 2^{(2/5) t_- - 1}.                                        (2.2)

Zero-clearance pd intervals do not invalidate this late composition:
L577(E)'s TENDING conclusion makes every late pd clearance positive.
Before that eventual onset no assertion is made.

Combining (1.3), (2.1), and (2.2) yields the strongest
import-conditional collision furnished by these budgets:

    2^{(2/5) t_- - 1} < (14427/10000) H (e H (153 t_+ + 134))^{C_M},    (2.3)

on the `u ≠ 1` face; on `u = 1` the same collision runs through (1.5)
and is import-free.  Equivalently,

    t_- < (5/2) [1 + log2((14427/10000) H) +
                 C_M log2(e H (153 t_+ + 134))].                  (2.4)

Equations (1.3) and (2.3) are the strongest recorded partial law.

## 3. The obstruction, recorded and repaired

This route originally recorded, as its exact obstruction to `K(Q)`,
the arrow

    L577(E): late t_- → ∞  =/=>  log B_w = o(t_-)
             uniformly in the tested stretch,                     (3.1)

on the ground that the standing cap (2.1) sees `t_+` while H1
controls only the tail minimum — L579's recorded
nonconsecutive-recurrence obstruction.  Both halves of that
obstruction are repaired from the standing rows alone, with no new
import and no H1 content: the cross-window height recursion
(H-REC) `t_{i+1} < 102 t_i + 89` and drop floor (H-DROP)
`t_{i+1} > (2/5) t_i` — elementary from L578(a)–(d) plus the odd/
even step arithmetic — give `t_+ < 102^{J-1}(t_- + 1)`, hence
`B_w < 2H 102^H (t_- + 1)`; and (H-DROP) iterated from the stretch
source gives the geometric tail floor
`t_- > (19/60)(2/5)^{H-1} Q`, which replaces the
monotonicity the current-clearance seam was thought to need.  The
derivations, the resulting thresholds `K_M(t_-)` (linear in
`t_-`) and `H_0^M(Q)` (logarithmic in `Q`), their certified
collisions, and their exact-integer battery live in
[[research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/height_recursion_law/_index|the height-recursion page]].

Of the original obstruction analysis, what survives is: (i) (2.1) by
itself indeed sees only `t_+` — the repair is a NEW comparison, not
a re-reading of (2.1); (ii) the countermodel harness in this route's
evidence shows the `E`-only corollary `E < (3/5) t` is too weak to
pin the multi-window budget (its rows violate the exact
`5E + c_6 O < 3t` budget, `c_6 = 5 - 3 log2(19/6) in (0.0110, 0.0113)`, so
it demonstrates a gap in the WEAKENED budget only); with (H-REC) in
hand, no countermodel family can send `t_+ → ∞` at fixed
`(t_-, J)` at all — at `J = 2`, `t_- = 20` the cap is `2142`.

## 4. What remains open

The surviving gaps are named exactly, and neither is a height
comparison:

1. **The onset index is ineffective, and making it effective is
   fenced.**  H1 is the TENDING form only; an effective index past
   which `Q > V` is a rate statement, which by L577's fence (2) and
   the door's bar clause 2 would overlap L528's H2 and register
   false progress.  This lane cannot close that gap by construction.
2. **The kill needs a supply-side recurrence bound, not a sharper
   threshold.**  The thresholds say returns are far apart
   (`> H_0^M(Q)` hops, growing like `log Q`); a contradiction
   needs them forced to be close — low-bank anchors recurring at hop
   distance `<= H_0^M(Q)` infinitely often.  Nothing standing
   supplies that: L579(v) prices sustaining bounded data, not
   returning to it, and the door's F-2 complement records
   single-sided low returns as fully open.  Against budgets linear
   in `Q`, a logarithmic threshold does not compose to a kill
   (bar clause 3), however sharp its constants.

Sharpening (H-REC)'s constant (real data shows worst growth 5/4
against the allowed ~102) improves `K_M`'s slope linearly and
moves neither gap.

### Why the other two import interfaces do not supply the missing rate

The 2-adic cap (C2) bounds an individual demanded valuation in terms
of the height of its odd rational input — on a stretch that input is
an intermediate mantissa, and (H-REC) already prices those.  The
fixed-type ceiling (C3) is effective only after `(mu, mu', c)` is
fixed, and a high-bank bridge ranges through unbounded types.
Neither touches the onset rate or the supply side.

## 5. Mechanical H2-overlap check

The check has two outcomes.

1. The endpoint law (1.3) and collision (2.3) use no H1 implication
   beyond the explicitly named late-window setup; their arithmetic
   survives deleting H1.  They are therefore fragments and clear no
   rank-1 bar by themselves.
2. The only legitimate tower-horn use is L577(E)'s
   **eventually-always TENDING** assertion, which supplies positivity
   and a growing tail minimum.  Weakening it to “`Q` is unbounded”
   fails on the evidence schedule `Q_n = n` at square indices and
   `Q_n = 0` otherwise.  Conversely, the tending schedule with
   `Q_n = n^3` at square indices and `Q_n = n` otherwise shows that
   TENDING itself supplies no comparison of the current spike with
   the next/tail floor.  Hence the attempted `K(Q_n)` step breaks
   exactly at (3.1), rather than leaking onto H2.

## 6. Scope and fences

- Divergence is consumed only in L578(c)/(d)'s late value-floor
  windows, via L29(i); (1.3) itself is orbit-local.
- L134(iii) is used only through L578's filed span-form budgets.
- L521(d2)'s `Phi`-funded restriction is not enlarged.
- No L381 K5/off-fiber selection, `q_217` argument, reset-toll
  recursion, record-drop expenditure, or L577-initial-segment claim
  occurs.
- The bridge error is endpoint-only.  Intermediate mantissas cancel
  in (1.1); there is no per-hop error summation beyond the already
  filed telescope bracket.
- L580's external novelty flag is discharged by its literature pass
  of record, which supports corpus-internal novelty of the assembly
  only.  This page makes no literature-novelty assertion.

## 7. Relation to neighboring routes and the bar

For `H = 1`, (1.3) is the Diophantine engine of
`pd_pair_three_log_exclusion`; that route additionally has a
single-window coefficient cap in the source depth.  The present route
shows exactly why iterating that argument is not formal: across high-bank
excursions the coefficient cap changes from the one-window `t` to the
multi-window maximum `t_+`.

The result improves the arithmetic side of L580(b) from ineffective
fixed-term finiteness to an explicit endpoint-height inequality, but
does not improve its return-hop conclusion to a function of `Q`.
On the rank-1 door it remains an F-2-style fragment.  The height comparison is no longer missing — the recursion supplies
it.  The door's live demand is now the supply side: a recurrence
bound forcing low-bank returns within the threshold, plus a rate for
the onset (H2's territory, fenced).  On the rank-1 door this route
and the height-recursion page together remain an F-2-style fragment
upgrade, not a door opening.

## 8. Verification

The evidence moved whole to L592 (the endpoint_law leg —
wiki/theory/g1_tower/L592_moving_threshold_bridge_height/evidence/); from that
directory:

```sh
python3 endpoint_law/main.py
```

The driver also re-runs the import row's (L591) `evidence/main.py` as a
subprocess and gates on its exit code, so the Phase-A package's own
checks execute live on every run and nothing is read from a cached
summary.  `--import-driver` overrides the default in-repo path to that
driver; its fresh results land in `output/import_row_results.json`
beside the leg's own output.

The imported lower bound is not numerically tested: its real constant is
astronomical on all sampled windows.  The driver instead checks its
specialization algebra and the exact bridge/floor/cap legs, and labels
the small fake-constant harness only as a mutation control.

## Composed at the exit (the owning area's fragment note)

Composed against the exit census and the divergent-side exit supply on
the rank-1 door
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]],
the height/bank-LEVEL column): the law is a lower SPACING law, not an
additive exit payment — on all 728,779 eligible pd-projected exit
windows of the census both H-REC and H-DROP hold exactly while the
height increment carries BOTH signs (238,640 up / 490,139 down), and
"exits infinitely often" (L579(iv)) composed with "bounded-bank returns
increasingly far apart" (the `u != 1` thresholds, import-conditional) is
fully consistent — no divergent height sum follows. The composition's
missing object is the supply side: a recurrence/density law forcing
low-bank returns inside `H_0^M(Q)`, or a different additive global exit
payment. The verdict, its four named blockers, and the rung split are
recorded on the door's height column; this page stays the law's home.
