---
name: wall/wallb/d2_d3/L645_drift_threshold
desc: |
  L645 (the drift-threshold lemma, T1-T6): the normalized companion
  drift eta_j of a 4^l-bumped head is word-determined; the companion
  margin is m(y_j) = 2^(e_j)(m_j + eta_j) exactly; the margin-event
  criterion is an exact interval condition; every event requires
  |eta_j| > 1 and zeta_j > 1 (the word envelope); gap-0 words are
  event-free at every head and every bump level; the Case A/B split
  of the margin_events door obligation. Candidate proof, tier 0.
  Map: T, q = 3.
tags: []
sources: []
id: L645
statement: |
  CONVENTIONS (L247's backward search, restated in-statement).
  q = 3; T is the shortcut map; the steered backstep on odd units
  mod 3 is 3 x_{j+1} = 2^(a_j+1) x_j - 1 with a_j the least a >= 0
  such that (x_j << a) mod 9 lies in {2, 8} (the legal unit-child
  steering). Let h be a legal odd head, a unit mod 3, l >= 1 a bump
  level, x_j the backward odd itinerary of h and y_j the itinerary
  started from 4^l h. Put beta_j = bitlen(x_j),
  B_j = 3*2^(beta_j - 2), m_j = x_j - B_j (the signed margin; deep
  iff m <= 0, a doubling-invariant cut),
  e_j = bitlen(y_j) - bitlen(x_j), and
  eta_j = (y_j - 2^(e_j) x_j)/2^(e_j) (the normalized companion
  drift). A margin event at epoch j is the first
  deep(x_j) != deep(y_j).
  (T1, drift law.) eta_0 = 0 and
  eta_{j+1} = (2^(a_j+1) eta_j + 1 - 2^(-e_{j+1}))/3. In particular
  eta_j is a function of the gap word a_0..a_{j-1} and the
  bit-length differences e_1..e_j alone - the head does not appear.
  (T2, companion margin.) m(y_j) = 2^(e_j)(m_j + eta_j), exactly.
  (T3, exact event criterion.) A margin event occurs at epoch j if
  and only if -eta_j < m_j <= 0 (when eta_j > 0) or
  0 < m_j <= -eta_j (when eta_j < 0).
  (T4, drift threshold.) m_j is a unit mod 3, hence |m_j| >= 1;
  therefore a margin event at epoch j requires |eta_j| > 1.
  (T5, word envelope.) eta_j < zeta_j where
  zeta_j = sum_{k=0}^{j-1} 2^(k + G_k)/3^(k+1) and
  G_k = a_{j-k} + ... + a_{j-1}. zeta_j depends on the gap word
  alone; consequently a margin event at epoch j requires
  zeta_j > 1.
  (T6, gap-0 words are event-free.) If a_i = 0 for every i < j then
  zeta_j = 1 - (2/3)^j < 1, so no margin event occurs at any epoch
  <= j, at any head, for any bump level. More generally, if
  eta_j < 1 then eta_{j+1} < (2^(a_j+1) + 1)/3, which is at most 1
  exactly when a_j = 0: the drift can cross the event threshold
  only at an epoch whose steering gap is at least 1.
  SIGN CONSEQUENCE, stated with its hypothesis (the unconditional
  form is refuted): if e_i >= 1 for every i <= j then eta_j > 0 for
  j >= 1, so by T3 every margin event at such an epoch has base
  deep and companion shallow.
  MACHINE CAPS. T1-T3 asserted at every epoch of every trace over
  all 5459 unit heads through 13 bits, both bump levels, window
  3*bitlen; 243 genuine margin events exercised, each satisfying
  |eta| > 1, |m| < |eta| and eta < zeta; the three events of record
  (heads 137, 11072, 896807 at l = 2, epochs 6, 10, 14) recovered
  with m = -1; gap-0 zeta = 1 - (2/3)^j asserted for j <= 40; the
  crossing sups (2^(a+1)+1)/3 asserted per gap. All arithmetic
  exact (int / Fraction). [map: T; q = 3 committed domain]
status: proved
tier: 0
depends_on:
  - L247
created: 2026-07-30T11:30:29Z
updated: 2026-07-30T11:48:33Z
---

# wall/wallb/d2_d3/L645_drift_threshold

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L645_drift_threshold/_proof|_proof]]: Proof of the drift-threshold lemma T1-T6 and the sign
consequence: the steered backstep telescoped on both itineraries
gives the drift recurrence (T1); the cut identity gives the
companion margin (T2); T3-T5 are exact interval and envelope
reads; T6 evaluates the envelope on gap-0 words.

[[wall/wallb/d2_d3/L645_drift_threshold/evidence/_index|evidence/]]: Machine evidence for L645: T1-T3 asserted at every epoch of every
trace (all unit heads through 13 bits, both bump levels, window
3*bitlen; 243 events fired), the three events of record recovered
with m = -1, the gap-0 evaluation zeta_j = 1 - (2/3)^j and the
crossing sups per gap. Exact int/Fraction arithmetic, standard
library only; exit 0 = green.

***

Author-recorded (tier 0); every clause is a candidate proof — exact
arithmetic throughout, no analytic input — pending fresh-context
adversarial verification. The lemma is the fence instrument of
[[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events/_index|margin_events]]
(L247's F-a door): it turns "when can the 4^l-bumped itineraries
diverge" into exact word conditions.

**Consequence for the door (the Case A/B split).** By T3, T4 and T5
any margin event splits into: **Case A — gap-poor word
(zeta_j < 2)**: |m_j| = 1 is forced, and eta_j > 0 gives m_j = -1,
i.e. x_j = 3*2^(beta_j-2) - 1 exactly; substituted into the door's
event-center identity the head satisfies an exact 2-adic
divisibility per (word, beta_j) — a reduction from archimedean
approximation to exact divisibility. **Case B — gap-rich word
(zeta_j >= 2)**: the gap tail must carry excess weight,
sum_k (2/3)^(k+1) 2^(G_k) >= 2, where the gap-free value is below
1 — a condition on the object
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]] /
[[wall/wallb/d1/L261_cf_ladder/_index|L261]] price. Case A is a
genuine reduction; Case B is at present a restatement whose
tractability is not established, so the split is a case
decomposition with only Case A called a reduction.

**Wall-custody pricing.** L260 (tier 2, schedule rigidity) and L261
(tier 2, the certified CF ladder) are the terrain the previous
route needed and this one does not: T1-T6 consume no
continued-fraction data and no irrationality measure, so
[[g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1) is
not consumed at all — the substantive content of the Case-A
reduction. [[wall/strips/L321_twin_strip_finiteness/_index|L321]]
(tier 1) prices the sign consumption: the +1 of 3n+1 enters T1 as
the +1 in the drift recurrence's numerator; on the 3n-1 twin that
term becomes -1, moving eta's fixed point from +1 to -1 and
inverting T6 — the lemma is sign-consuming, not sign-blind. The
constant-stride ghost (L34, bare id) has no state satisfying the
steered +1 backstep relation, so it has no eta at all. No
divergence-only conclusion is drawn: this is a chain-existence
statement inside L247's F-a fence.

**How to verify.** Run from the repo root (standard library only,
~5 s):

```sh
python3 math/wall/wallb/d2_d3/L645_drift_threshold/evidence/main.py
```

## Roadmap

- [x] T1-T6 and the sign consequence recorded with proofs; machine
  leg green (243 events, exhaustive through 13 bits, both levels).
- [x] Case A/B split filed on the margin_events door as a case
  decomposition.
- [ ] VERIFY DEBT: fresh-context adversarial verification owed —
  this claim enters the node's verify docket; tier 0 until that
  pass lands.

**Next:**

1. Prosecute Case A's exact divisibility per (word, beta_j) on the
   m = -1 class — the spine form ([[wall/wallb/d2_d3/L646_spine_window_family/_index|L646]])
   already settles that class's l = 1 arm.
2. Price Case B against the L260/L261 terrain: what the gap-tail
   excess sum_k (2/3)^(k+1) 2^(G_k) >= 2 costs a word that must
   also stay supercritical.
