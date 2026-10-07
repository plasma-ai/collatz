---
name: theory/g2_divergence/cyc/L237_exact_firing_map
desc: |
  L237 (exact firing map): the all-upper-block exclusion of L235 as
  a function of the verified floor X is a step function -- Fire(X, m)
  iff X >= X_fire(m) = ceil(m*s_{n_req(m)-1}/ln2), strictly
  increasing in m; certified integer table m = 91..140 with closed
  form and direct mechanism agreeing at both sides of every
  threshold. At X_0 = 2^71-1 the band-head fire set is {91, 92}; at
  the corner-closing price X* the set is {91..97} -- five new rows.
  Word-class pricing only. Proved; map: shortcut C.
tags: []
sources: []
id: L237
statement: |
  Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for
  even n; delta = log2 3 with continued-fraction convergents p_n/q_n
  (q_0 = q_1 = 1) and pair sums s_n = q_n + q_{n+1}; for a verified
  floor X >= 1 and minima count m in the band 91 <= m <= 515619,
  n*(X,m) is the least n >= 0 with s_n > X ln 2 / m, and the
  all-upper exclusion fires at (X, m), written Fire(X, m), iff
  q_{n*(X,m)} >= 1.4784 delta^m -- the forced ladder rung
  K >= m q_{n*(X,m)} contradicting the band ceiling
  K < 1.4784 m delta^m. Fire is defined against the printed band
  constant 1.4784: a sharper per-m ceiling would only lower firing
  floors, so X_fire below is exact for the pinned band form and an
  upper bound on the true firing floor. Then: (i) MONOTONE IN X:
  Fire(X, m) and X' >= X imply Fire(X', m). (ii) CLOSED FORM: with
  n_req(m) the least n with q_n >= 1.4784 delta^m (n_req >= 2
  throughout the band), Fire(X, m) <=> n*(X, m) >= n_req(m) <=>
  X >= m s_{n_req(m)-1} / ln 2; the least integer floor that fires
  is X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2), never a tie (a tie
  would make ln 2 rational). (iii) MONOTONE IN M: X_fire(m+1) >
  X_fire(m), so at any fixed floor the firing set within the band is
  the down-closed head {91, ..., m_max(X)}. (iv) CERTIFIED TABLE
  m = 91..140: exact X_fire integers, with closed form and direct
  mechanism agreeing at both sides of every threshold
  (Fire(X_fire(m), m) and NOT Fire(X_fire(m) - 1, m), all 50 rows).
  Endpoints: at X_0 = 2^71 - 1 the fire set within the band head
  m = 91..140 is exactly {91, 92} (m = 91 redundant with Hercher's
  m <= 91 theorem), with X_fire(92) = 615895122750769394857 ~
  2^69.06 -- the mechanism was live below X_0 -- and
  X_fire(93) = 3682196883689853745429 ~ 1.5595 X_0 ~ 2^71.64 the
  first cascade rung. (v) CASCADE: at the corner-closing price floor
  X* = 17233559145553948757361 ~ 2^73.87 the fire set is exactly
  {91, ..., 97} -- raising the verified floor from X_0 to X* fires
  FIVE new rows m = 93..97 beyond the m = 92 row already firing at
  X_0; the cascade stops at m = 98: X_fire(98) =
  18088697898461615511276 > X* (ratio X*/X_fire(98) = 0.9527).
  Word-class pricing only: the map prices the all-upper word class
  per m in floor currency and removes no wedge cell at any floor.
  [map: shortcut C]
status: proved
tier: 0
depends_on:
  - L235
created: 2026-07-23T22:50:00Z
updated: 2026-10-07T20:38:14Z
---

# theory/g2_divergence/cyc/L237_exact_firing_map

[[theory/g2_divergence/cyc/_index|..]]

[[theory/g2_divergence/cyc/L237_exact_firing_map/_proof|_proof]]: Complete self-contained proof: the firing predicate against the
pinned band form, the structure lemma (monotone in X; the
closed-form double equivalence via n_req minimality and strict
pair-sum increase; strict monotonicity in m via the ceil-gap
argument, a proof-level repair), the certified 50-row table
m = 91..140, the X_0 and X* endpoint/cascade arithmetic, and the
rung-geometry observations (coincidences, plateaus,
semiconvergent pricing).

[[theory/g2_divergence/cyc/L237_exact_firing_map/evidence/_index|evidence/]]: Machine evidence for L237: certified CF of delta from fresh series
enclosures with the rung-coincidence and semiconvergent anchors,
the closed-form firing table recomputed and checked against the
pinned 50-row integers, the both-sides battery by direct mechanism
evaluation, the X_0 fire set {91, 92}, and the X* cascade fire set
{91..97} with exact stop ratios.

***

**Significance.** [[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]]
(the mechanism whose firing this claim charts) converts a verified floor
X into an all-upper exclusion at those (X, m) where the ladder rung
q_{n*(X,m)} clears the per-m band ceiling. This claim answers the
inverse question exactly: for each m in the band, WHAT floor buys the
kill? The answer is a step function with a closed form -- the least
integer firing floor is X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2) --
strictly increasing in m, so a floor raise always purchases a
down-closed head of the band. The map converts "m >= 93 open" into an
exact per-m price list in floor currency: the first rung is cheap
(X_fire(93) ~ 1.56 X_0, a 56% floor raise), and the corner-closing
price X* buys five additional all-upper rows (m = 93..97) beyond the
m = 92 row it is priced for -- the cascade answer. The cascade stops
about 5% short of m = 98 (X*/X_fire(98) = 0.9527).

**What X* is here.** X* = 17233559145553948757361 enters this claim
only as a distinguished integer evaluation point of the map -- the
statement's cascade clause is exact arithmetic at that integer,
self-contained. Its provenance (the least floor at which the m = 92
corner cell closes outright via the near-return width machinery) is
consumed and restated on the enclosure claim
[[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]] (sibling
claim in this cyc/ family, which quotes the window theorem and
certifies the product Lambda * X* in (1, 2)).

**Honesty: word-class pricing only.** The map inherits L235's fence verbatim: at
every floor it prices the all-upper WORD CLASS and nothing else -- no wedge cell
(m, K, x_min) is removed at any floor, including X*. The prices are also
CONSERVATIVE by construction: Fire is defined against the printed band constant
1.4784 (its value at the band edge m = 91), so each X_fire(m) is exact for the
band form the corpus pins and an upper bound on the true firing floor a sharper
per-m ceiling would give (the
[[research/g2_divergence/cyc/exact_firing_map_l237/doors/sharper_per_m_ceiling/_index|sharper_per_m_ceiling]]
door records that re-pricing refinement, dormant).

**Proof-level repair (statement unchanged).** The monotonicity leg
(iii) needs more than "the real threshold m s_{n_req(m)-1} / ln 2
strictly increases": two strictly ordered reals can share a ceiling.
[_proof.md](_proof.md) section 3 closes this with the gap argument -- the
threshold increment is at least s_{n_req(m)-1} / ln 2 > 1, so the
ceilings strictly separate. The claim statement is unchanged; only the
argument for (iii) is completed on-page.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
the mechanism and its firing predicate, the structure lemma with the
three-part proof (monotone in X, closed form, strict monotonicity in
m), the certified 50-row table, the endpoint and cascade arithmetic,
and the rung-geometry observations (plateaus priced by a single pair
sum; the coincidences a_37 = 1 and a_39 = 1 that make two pair sums
convergents, settling the ladder-integer provenance q_39 =
27444133206411171953 = s_37). `evidence/main.py` re-derives everything
from a fresh certified continued fraction of delta (exact-rational
series enclosures; no floats in any decided comparison): the closed
form is recomputed per row and checked against the pinned table
integers, the both-sides battery Fire(X_fire(m), m) /
NOT Fire(X_fire(m) - 1, m) runs the DIRECT mechanism (an independent
code path from the closed form), and the X_0 and X* fire sets, the
cascade contiguity, and the ratio brackets are decided by interval
comparisons that raise when undecided.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L237 as the cycle face's price list: the exact step function converting
verified-floor currency into all-upper word-class kills, with the
cascade at the corner-closing price]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The map is
faithful to what it prices: the all-upper word class per (X, m) under
the pinned band form -- the strategic reading (floor currency, cascade
procurement) adds no mathematical content beyond the table and the
step-function structure. On 2026-10-07 the statement's gloss "below
the current floor" was reworded "below X_0"; its mathematics is
unchanged. On 2026-10-07 the proof's equality-unreachable convention
(section 1) was corrected from "target(m) irrational because delta is
irrational", which does not make delta^m irrational, to "delta is
transcendental by Gelfond--Schneider, so delta^m is", and its
X ln 2 / m clause was restricted to integer X; no step of the proof
consumes the convention, and the statement is unchanged.

Author-recorded (tier 0). This card describes a fresh-context refutation
review -- the statement matched to the row of record (the closed form,
strict monotonicity, the certified 50-row table, the fire sets at X_0
and the cascade X*, the ratio and bracket figures, and the ladder
integer settled as the convergent q_39), with the old display-constant
fix verified carried; the proof re-derived hostilely (both directions of
the closed-form equivalence via strict pair-sum increase and n_req
minimality, the never-a-tie irrationality argument, and the declared
monotonicity repair -- the ceil-gap argument -- confirmed genuinely
needed and genuinely working), plus an internal-consistency spot proof
recovering the L235 headline integer through the a_37 = 1 coincidence
exactly where it must resurface; both evidence modes green with three
mutation probes convicting red and fast; the doors and
conservative-pricing honesty checked against the old record with the
filed table identical row-for-row on all sampled anchors; and an
original attack with its own series, CF, and mechanism -- recomputing
the entire 50-row table independently, an own-both-sides battery on all
50 rows, an untested-region extension to m = 141..160 confirming the
structure is no tabulation artifact, the plateau increment law verified
exactly, and X_fire(92) bracketed in (2^69, 2^70) -- that failed to
refute the claim. The review's one precision finding (a _proof.md
display slip: the monotonicity bound cited s_1 = 2 where s_1 = 3 and it
is s_0 that equals 2; the chain holds a fortiori) is folded in
[_proof.md](_proof.md) as it stands. The review's harness is retained
verbatim under
[[theory/g2_divergence/cyc/L237_exact_firing_map/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade (no subject revision,
verdict or grader is retained), so it confers no tier.
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]],
its one dependency, reads tier 0 on the same ground.

## Roadmap

- [ ]
  [[research/g2_divergence/cyc/exact_firing_map_l237/doors/sharper_per_m_ceiling/_index|sharper_per_m_ceiling]]
  (dormant): re-price the map against the literature's per-m band ceiling,
  weakly lowering every X_fire(m).
- [ ]
  [[research/g2_divergence/cyc/exact_firing_map_l237/doors/closed_form_direct_equivalence/_index|closed_form_direct_equivalence]]
  (dormant): the recorded audit angle on the double equivalence, instance-closed
  on all 50 rows by two independent code paths.
- [ ] Tier 1 needs a retained report under `evidence/verify/` of an
  independent fresh-context refutation review (subject revision, paths,
  verdict) with a grade by a separate grader, reading L235 under part (e) of
  the contract; the retained reviewer harness under `evidence/verify/` is a
  leg, not a report.

**Next:**
1. Push
   [[research/g2_divergence/cyc/exact_firing_map_l237/doors/sharper_per_m_ceiling/_index|sharper_per_m_ceiling]]:
   the per-m ceiling is the one refinement the card names that changes the price
   list -- every firing floor drops (weakly), firing rows at lower floors.
2. If the map goes load-bearing beyond the tabulated head, extend the
   certified table past m = 140 (the second route's m = 141..160
   probe already confirms the structure is no tabulation artifact).

## Research

Approaches and exploratory work concerning L237 are collected in
[[research/g2_divergence/cyc/exact_firing_map_l237/_index|its research collection]].
