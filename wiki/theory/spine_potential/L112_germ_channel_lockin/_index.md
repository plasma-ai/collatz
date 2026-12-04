---
name: theory/spine_potential/L112_germ_channel_lockin
desc: |
  L112 (germ channel lock-in, stage 2): entry at exact depth d
  locks the orbit to the germ's channel through a divergence
  block at consumed = d + (A-B)^+ >= d; in-horizon arrivals at
  other germ points are capped at the local height except at
  ties (depth >= H+1, unbounded), and the boundary consumed = d
  is inhabited at every target depth. Episode budget
  sum(d_i - r_i) <= e(K), r_i <= H_max = 5, and 2^{e(K)} <= 4^p
  n_0 exact on prefixes. Proved; map: Syr.
tags: []
sources: []
id: L112
statement: |
  Let Syr(n) = (3n + 1)/2^{v(n)} on odd n. A germ is a negative
  rational T-periodic point xi with odd denominator (an odd 2-adic
  unit); its channel is its periodic Syracuse v-word rotated to
  xi's phase. The known Collatz germ system is the three known
  negative cycles: -1 with word (1); (-5, -7) with word (1, 2);
  (-17, -25, -37, -55, -41, -61, -91) with word
  (1, 1, 1, 2, 1, 1, 4). For odd n and germ point x,
  depth(n, x) := v2(n - x); the local height of germ point xi'
  seen from cycle point c != xi' is H(c, xi') := v2(c - xi');
  H_max := max over ordered pairs of distinct points = 5 for the
  known system, attained at H(-5, -37). Let n be odd with exact
  entry depth d = depth(n, xi) >= 1. Then: (i) LOCK-IN: n's v-word
  agrees with xi's channel until a first divergence block with
  valuations (A, B) (orbit's vs channel's, A != B); at every
  in-lock odd point after h agreement halvings the residual depth
  is exactly d - h; the residual at the divergence point is
  exactly min(A, B); the halvings consumed THROUGH the divergence
  block are exactly d + (A - B)^+ >= d, with equality iff A < B
  (undershoot exit); divergence always occurs, and every odd orbit
  point with consumed < d is in-lock. (ii) HEIGHT CAP / TIE
  DICHOTOMY: at every in-lock odd point m with residual r >= 1,
  against every germ point xi' != c of the system (c the flowed
  cycle point at that phase; same cycle included): if
  r != H(c, xi') then depth(m, xi') = min(r, H(c, xi')); if
  r = H(c, xi') (the tie) then depth(m, xi') >= H(c, xi') + 1,
  with no upper bound. Hence strictly inside the halvings horizon
  (consumed < d), above-height arrival <=> tie, and the
  above-height, non-tie, in-horizon region is EMPTY. (iii)
  BOUNDARY SHARPNESS: for every ordered pair of germ points
  (xi_1, xi_2) (same cycle allowed), every exit configuration (j
  full periods plus i blocks of xi_1's word, next channel
  valuation B := W_1[i] >= 2), and EVERY target depth d2 >= 1, the
  composite word U = W_1-prefix (e_agree halvings) . (A = B - 1) .
  W_2-prefix (e_2 halvings) . closing divergence block is realized
  by exactly one nonempty odd class mod 2^{e(U)+1}, and every
  member n satisfies depth(n, xi_1) = e_agree + A =: d1 exactly,
  consumed at the exit point m' = d1 exactly (undershoot), and
  depth(m', xi_2) = d2 exactly. Since d2 may exceed H_max, these
  are above-height non-tie arrivals AT the horizon boundary
  consumed = d: no congruence obstruction exists there, from every
  germ point whose word has a valuation >= 2 slot (all points of
  both nontrivial cycles; from the fixed point -1, word (1), the
  boundary is unreachable -- exits from -1 always overshoot). (iv)
  EPISODE BUDGET (prefix form): for any collection of
  block-disjoint completed episodes (entry depth d_i >= 2, exit
  residual r_i: 0 at divergence exits, the last in-lock residual
  <= H_max at tie exits) inside a K-block PREFIX of the orbit of
  n_0 with p odd steps and e(K) total halvings:
  sum_i (d_i - r_i) <= sum_i consumed_i <= e(K), and
  2^{e(K)} <= 4^p n_0 exactly (positive orbits; logarithmic
  paraphrase 3 e(K) <= 2k + log_2 n_0, k = p + e(K)). The charge
  inequality is window-safe (episode-local bookkeeping); the cap
  is PREFIX-ONLY -- for a mid-orbit window it holds with the
  window start x_s in place of n_0 and is FALSE with n_0 [map:
  Syr]
status: proved
tier: 0
lean: Collatz.L112.claim
depends_on: [L92, L93]
created: 2026-07-23T12:55:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/spine_potential/L112_germ_channel_lockin

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L112_germ_channel_lockin/_proof|_proof]]: Proof of L112 (germ channel lock-in): (i) by the exact
divergence formula and difference transport, (ii) by the
ultrametric sum rule at in-lock points, (iii) by explicit
Lemma-V composite words, (iv) by episode-local charge accounting
and the renormalized product identity.

[[theory/spine_potential/L112_germ_channel_lockin/evidence/_index|evidence/]]: Machine evidence for L112: self-verified germ cycle data, the
height spectrum, lock-in and dichotomy fuzz over engineered
exact-depth entries, pinned and fresh boundary witnesses, the
episode ledger with the prefix cap and the mid-orbit window
counterexample exhibit, map-genericity on 5n+1, and mutation
falsifiability.

***

**Significance.** Stage 2 of the family line: what happens AFTER an orbit
enters a germ's shadow.
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]]
manufactures entries at prescribed depths; this page proves the ride is
deterministic -- entry depth d buys exactly d halvings of channel agreement,
paid back through the divergence block with an exact ledger
(consumed = d + (A - B)^+), and while locked in, every arrival depth at
every other germ point of the system is read off by pure ultrametrics:
capped at the local height off-tie, unbounded exactly at ties. The
dichotomy kills congruence-style obstructions to deep cross-germ handoffs:
the above-height non-tie region is empty strictly inside the horizon and
inhabited at its boundary at every prescribed depth via explicit nonempty
Lemma-V classes -- the true obstruction to handoff chains is the exact
halvings LEDGER, not connector-class arithmetic. The episode budget (iv)
converts lock-in into the additive, LP-consumable form: total charged
depth is capped by total halvings, and total halvings are capped by
2^{e} <= 4^p n_0 on orbit prefixes -- exact integer inequalities with a
per-episode tie correction bounded uniformly by H_max = 5.

**Conventions.** Germ points are odd 2-adic units (odd numerator and
denominator), so for odd integers n the depth v2(n - xi) is finite and
computed on numerators: v2(n den(xi) - num(xi)). The channel word at phase
i is the cycle's v-word rotated by i. The cycle data table (three cycles,
words (1), (1, 2), (1, 1, 1, 2, 1, 1, 4)) is self-verified data: each
point is re-derived as the periodic point of its rotated word, not taken
as input. "Consumed" counts halvings from the entry, through and including
the divergence block. Everything is proved from Lemma V (V1 nonempty exact
classes, V2 transport, V3 exact divergence) of
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]] plus the product
identity (i') of
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] for the
budget cap; no other input.

**Scope.** (i)-(iii) are sign-blind and map-generic: the proofs read only
odd multipliers, exact halvings, and ultrametrics, and the machine legs
check (i)-(ii) verbatim on the 5n+1 map's positive cycle (13, 33, 83),
word (1, 1, 5). This page is infrastructure, not a certificate: it claims
no decrease anywhere. The T-side extension holds at intermediate even
states (difference transport through x -> 3x + 1 preserves v2, through
x -> x/2 shifts it by -1 while the residual is >= 1), so (i)-(ii) also
read at T-states against even cycle points. Relation to other rows: (ii)
and (iii) settle the strict-horizon forbidden-region question raised by
L94's handoff trichotomy (the horizon convention -- strict at consumed < d
-- is the entire content), and (iv) re-derives the budget constant of
L65's clause (ii) inside this chain with the sharper per-episode
correction r_i <= H_max; both are relations, not dependencies.

**Standing.** Proved (see
[[theory/spine_potential/L112_germ_channel_lockin/_proof|_proof]]). Machine
evidence green in quick and full modes; the lock-in identities, dichotomy,
boundary witnesses, episode ledger, prefix cap, and the mid-orbit window
counterexample that pins the prefix-only scope are all checked in exact
integer arithmetic. Author-recorded at tier 0. An independent
fresh-context refutation review -- the height spectrum recomputed over
all 90 ordered pairs of distinct germ points (H_max = 5 attained only
between -5 and -37); 760 engineered exact-depth entries covering every
phase of all three cycles at depths 1 through 12, each checked for the
exact consumed ledger consumed = d + (A - B)^+, the exact in-lock
residual d - h, and overshoot on every exit from -1; the tie dichotomy
exercised at 3708 in-lock points against every germ point of the system
with all 4382 ties landing at depth >= H + 1 (tie depths engineered up to
H + 12) and the above-height non-tie in-horizon region confirmed empty;
an independently written realizer for Lemma V's (V1) brute-checked
against direct enumeration of all odd residues below 2^13; boundary
classes confirmed nonempty at every exit configuration with exact d1,
consumed, and d2, including targets d2 > H_max; the prefix cap replayed
on a seed battery spanning the long-excursion champions, with the
mid-orbit window counterexample (the tail window of the orbit of 27 from
3077, where 2^26 > 4^9 * 27) reproduced; a self-designed dual-ledger
episode leg running pseudo-random tie-exit decompositions with
episode-local versus global halving recounts, the charge inequality
checked on nested and abutting cuts, and every tie residual confirmed
<= H_max; and external mutations on evidence copies caught alongside the
built-in falsifiability leg -- is described here as having failed to
refute the claim; no report, grade or verification record of that review
is retained in this repository, so it warrants no tier, and the claim
stands as author-recorded until a record is filed under
`evidence/verify/`.
[[theory/spine_potential/L112_germ_channel_lockin/_proof|_proof]] states the
tie-exit accounting exactly: at tie exits the charge equals the
consumed halvings (the episode closes in-lock, so consumed = d - r
there); the theorem's charge bound is unaffected. The declaration named in
the `lean:` field, `Collatz.L112.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses
[[theory/spine_potential/L93_entry_sequence_realizer/_index|L93]]'s Lemma V
(V1) for the nonempty exact classes of (iii). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays at 0, author-recorded.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the family line's charge ledger: the lock-in
dichotomy and episode budget that the wedge price composes into the
LP hook]].

## Roadmap

- [x] Proved: lock-in with the exact consumed ledger, the
  height-cap/tie dichotomy, boundary sharpness at every target depth,
  and the episode budget with the prefix-only cap.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject's
  paths and date, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes (760
  engineered entries, 3708 in-lock points, an independently written V1
  realizer, the mid-orbit counterexample reproduced) left none.
- [x] All three doors are walled:
  [[research/spine_potential/germ_channel_lockin_l112/doors/refute_lockin_ultrametrics/_index|refute_lockin_ultrametrics]]
  and
  [[research/spine_potential/germ_channel_lockin_l112/doors/connector_class_obstruction/_index|connector_class_obstruction]]
  by theorem,
  [[research/spine_potential/germ_channel_lockin_l112/doors/window_budget_cap/_index|window_budget_cap]]
  by exact counterexample; the prefix-only scope is fenced in the claim.
- [ ] `evidence/main.py` checks with 34 bare `assert` statements and keeps no
  explicit pass or fail record. Under `python -O` every check is removed, and
  the program still prints its pass line and exits 0. Recording each check
  through the shared `Checker`, and ending with its exit status, would close
  this.

Closed on the mathematics -- every door is walled and the sound
window-start form is already carried in the statement; open only on
standing, where no verification record is filed, and on the evidence
item above.

## Research

Approaches and exploratory work concerning L112 are collected in
[[research/spine_potential/germ_channel_lockin_l112/_index|its research collection]].
