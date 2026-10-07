---
name: theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1
desc: |
  L644 (the drift/carry defect identity and the P+ arm): eta_j =
  zeta_j - zeta'_j 2^(-e_j) exactly, so eta_j < zeta_j on every
  agreed itinerary (I); every positive-margin event must spend the
  companion's 2l-bit lead first (P1), forcing S_j >= 2l (C1); the
  H2-conditional epoch corridor for in-window l=1 events (K);
  addenda: the offset is the log-ratio of 3^(j+1)/h (L, a division
  of the door's published identity), valuation-1 run rigidity (V),
  the valuation budget (B). Candidate proof, tier 0. Map: T, q = 3.
tags: []
sources: []
id: L644
statement: |
  CONVENTIONS (the margin_events door's objects, restated
  in-statement). q = 3; steered backstep
  3 x_{i+1} = 2^(a_i+1) x_i - 1, a_i the least a >= 0 with
  (x_i << a) mod 9 in {2, 8}; beta_i = bitlen(x_i); margin
  m_i = x_i - 3*2^(beta_i - 2); deep iff m_i <= 0; companion
  y_0 = 4^l h, e_i = bitlen(y_i) - bitlen(x_i), Y_i = y_i 2^(-e_i),
  eta_i = Y_i - x_i. S_j = sum_{i<j} a_i, A_j = j + S_j,
  D_j = #{i<j : deep(x_i)}, b = bitlen(h), t = beta_j - 2. Carries
  c_{i+1} = 2^(a_i+1) c_i + 3^i, c'_{i+1} = 2^(a~_i+1) c'_i + 3^i,
  c_0 = c'_0 = 0; zeta_j = c_j/3^j, zeta'_j = c'_j/3^j. A margin
  event at epoch j is the first deep(x_j) != deep(y_j); the level-l
  window law (L646 W) is A_j <= beta_j + 2l - 2. Offset
  d_j := A_j - beta_j + 2, so l=1-in-window iff d_j <= 2, and
  d_j = j + D_j - b + 2 (the bit-length ledger).
  (I, defect identity.) For every j >= 1 along an agreed itinerary,
  eta_j = zeta_j - zeta'_j 2^(-e_j)
        = sum_{k=0}^{j-1} (1 - 2^(-e_{k+1})) 2^(A_j - A_{k+1})
          / 3^(j-k),
  while zeta_j = sum_{k=0}^{j-1} 2^(A_j - A_{k+1})/3^(j-k). In
  particular eta_j < zeta_j unconditionally, with exact defect
  zeta'_j 2^(-e_j).
  (P1, the P+ arm on the e >= 1 side.) If e_k >= 1 for every
  1 <= k <= j, then eta_j >= zeta_j/2 > 0 and hence m_j < 0.
  Equivalently: every positive-margin margin event has e_k <= 0 for
  some 1 <= k <= j -- the companion's 2l-bit lead must be spent
  before the event.
  (C1.) At any agreed epoch k, e_k <= 0 forces
  S_k >= S'_k + 2l >= 2l; with P1 and the monotonicity of S, every
  positive-margin event at level l has S_j >= 2l, and S_j >= 2l + 1
  if e_j < 0 at the event epoch itself.
  (K, the epoch corridor -- conditional on H2.) Assume the
  supercritical price 3^(j+1) < 2^(j + D_j + 2) at margin events
  (H2: an inherited candidate proof recorded on the margin_events
  door's location form, machine-asserted at every swept event, not
  proved here). Then, with D_j <= j and the ledger
  d_j = j + D_j - b + 2:
  d_j > (j+1) log2 3 - b        and        2j >= b + d_j - 2.
  Hence an in-window l=1 margin event (d_j <= 2) requires
  (b + d_j - 2)/2 <= j < (b+2)/log2 3 - 1
  and D_j > (j+1) log2 3 - j - 2, i.e.
  D_j/j > (log2 3 - 1) - (2 - log2 3)/j with D_j/j <= 1
  -- asymptotically the band D_j/j in [log2 3 - 1, 1] of relative
  epoch width ~ (1/log2 3 - 1/2) b ~ 0.13 b. THRESHOLD NOTE (grade
  of record): the clean floor j >= b/2 is forced exactly at the
  window boundary d_j = 2 and degrades by (2 - d_j)/2 below it;
  d_j has no proved lower bound, so the floor is stated through
  d_j. A prior draft's forms "2j >= b + 2 - d_j" and
  "D_j/j >= log2 3 - 1" overstated what the argument forces and are
  weakened here to the displayed forms.
  (L, the offset is the log-ratio -- a division of the door's
  published event-center identity, NOT a new theorem; filed with
  that attribution for its usefulness.) Dividing the identity by
  2^t: 2^(d_j) h - 3^(j+1) = 3^j (zeta_j + m_j)/2^t, so
  d_j = log2(3^(j+1)/h) + log2(1 + delta) with
  delta = (zeta_j + m_j)/(3*2^t) exactly. At every margin event
  delta > 0, with delta < zeta_j/(3*2^t) on the m_j < 0 arm (where
  |m_j| < eta_j < zeta_j) and delta <= zeta'_j 2^(-e_j)/(3*2^t) on
  the m_j > 0 arm (where m_j <= -eta_j). The offset is the binary
  logarithm of 3^(j+1)/h pinned to an integer; both known families
  read off: the l=2-in-window family h = (3^(j+1)+5)/16 at d = 4,
  the 3n-1 twin family h = (3^(j+1)-1)/8 at d = 3. The in-window
  l=1 obligation reads: no legal unit head of the shape
  (3^(j+1)+r)/2^dd, dd <= 2, carries a margin event at epoch j.
  (V, valuation-1 run rigidity.) For odd m of either sign with
  m_{k+1} = (3 m_k + 1)/2^(v_k), v_k = v2(3 m_k + 1):
  v_0 = ... = v_{r-1} = 1 iff m == -1 (mod 2^(r+1)). Hence every
  m != -1 sustains an INITIAL run of at most
  r <= log2(|m|+1) - 1 consecutive valuation-1 steps, attained
  exactly at m = 2^(r+1) - 1.
  (B, the valuation budget.) For an odd head,
  sum_{k<j} (v2(3 z_k + 1) - 1) = A_j - j = S_j over the event
  chain z_k = x_{j-k} (an even head 2^(e0) h' adds e0 at the final
  step), so at most S_j of the j event-chain steps have valuation
  >= 2, and by pigeonhole the chain carries a consecutive run of
  r >= ceil((j - S_j)/(S_j + 1)) valuation-1 steps.
  REFUTED COMPOSITION, LOUD. Composing (L), (V), (B) into "an
  in-window l=1 event with m != -1 needs S_j on the order of
  sqrt(j)" is a REFUTED route form: it requires two unproved steps
  -- placing the pigeonhole run pre-gate (so z_k == m_k mod
  2^(r+1)) and handling margins whose orbit enters the (-1) cycle
  (m = -11 -> -1) -- and the composed form failed adversarial
  audit. (L), (V), (B) stand as stated; the composition is a dead
  route, never a lemma.
  MACHINE CAPS AND FINITE-DOMAIN FACTS (Computational evidence, not
  floors). (I) asserted term by term at all 309 first mismatches
  (plus sign, l in {1,2}, heads < 2^14) and in closed form at all
  630 plus and 589 twin first mismatches (heads < 2^18) together
  with the bit-length ledger, the window law and the carry cap; 221
  events with e_k >= 1 throughout all have m < 0 with
  eta >= zeta/2 asserted; the 6 positive-margin events have
  min_k e_k in {-8,-14,-16,-16,-20,-20} with P1 and C1 asserted.
  (L)'s identity asserted at all 243 events with heads < 2^13;
  locus probe of (3^(j+1)+r)/2^dd, dd <= 2: zero first mismatches
  at d <= 2 for |r| <= 600, j <= 60 (committed run; larger sweeps
  |r| <= 4000, j <= 50 and |r| <= 800, j <= 85 also clean). (V)
  asserted both directions plus sharpness for |m| <= 40000, r <= 18.
  Exhaustive C scan (source pinned beside this claim): unit heads
  < 2^30 plus / < 2^28 twin, zero in-window l=1 events either sign,
  no plus first mismatch with d <= 3; below 2^30 the only events
  with d < 6 have m = -1 (minimum 4, head 137); class minima (l=1,
  < 2^28): m = -1 -> 4, m <= -5 -> 7 (head 37367), m > 0 -> >= 8.
  min epoch/bitlen(head) over swept events: 0.7143 (< 2^18) down to
  0.6667 (< 2^30, low-offset slice) -- decreasing with the domain,
  NOT a floor; its minimizers are family members, so the decrease
  is the family walking to its own limit 1/log2 3, not drift toward
  a counterexample. [map: T; q = 3 committed domain]
status: proved
tier: 0
depends_on:
  - L645
  - L646
created: 2026-07-30T11:30:29Z
updated: 2026-10-07T20:20:03Z
---

# theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/_proof|_proof]]: Proofs of the defect identity (unroll both carries), P1/C1 (term
positivity, the ledger, S-monotonicity), the H2-conditional epoch
corridor with the grade-of-record threshold corrections, the
offset-is-log-ratio division with per-arm delta bounds,
valuation-1 run rigidity (2-adic induction, both directions), and
the valuation budget (telescoped excess plus pigeonhole).

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/_index|evidence/]]: Machine evidence for L644, six legs: the (I)/P1/C1 identity walk
(every first mismatch, heads < 2^14), the independent l=1
re-derivation with both-sign census (heads < 2^18), the offset
log-ratio identity and locus probe, valuation-1 rigidity both
directions, the twin offset-3 family, and the corridor hunt near
the family (report-only). Standard library only; exit 0 = green.

[[theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/scan_ext_c|scan_ext_c]]: The exhaustive C head scanner behind L644's finite-domain facts
(unit heads to 2^30 plus / 2^28 twin; offset floors, class
census, in-window zeros). Verbatim C source in the fenced block
below — a wiki page-name rule bars raw .c files, so the source
ships fenced; extract to scan_ext.c and compile with cc -O3.

***

Author-recorded (tier 0); (I), P1, C1, (V), (B) are candidate
proofs, (K) is a candidate proof conditional on H2 (named in the
statement), and (L) is a division of the
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin_events]]
door's published event-center identity — all pending fresh-context
adversarial verification. This claim is the P+ arm's instrument and
the corridor fence for L247's F-a door; the door page carries the
consequences (the P+ arm section and the location form).

FRAGMENT-SURVIVAL NOTE. A batch fresh-context verification
independently rederived (I),
P1/C1, the event-side carry identities, and the stated local
clauses on 55 genuine first events. The repaired L645 row changes
only the transition out of a margin event. L644(I) and every
consequence on this card are explicitly restricted to the agreed
itinerary ending at that event, so they consume the surviving
equal-drop specialization of L645 and no post-event recurrence.
The refuted sqrt-composition remains dead. This repair is
author-recorded and does not replace the owed fresh whole-row
verification.

CONSUMPTION-EXPOSURE NOTE. The batch fresh-context audit of L645
rules that its
T8'(iv) word-only quarter-cut and its stated negative-arm identity
consume L644(I) LOAD-BEARING at this row's tier-0, author-recorded
standing -- neither proved locally there nor a same-batch result --
so that consumption fails the evidence contract's dependency gate
outright, and T8'(iv) is refuted-as-stated in part on exactly this
citation (its stated proof also covers only the agreed prefix while
the clause quantifies every run-opening row). Nothing in that pass
audits or refutes (I) itself; this row stays tier 0 with its fresh
whole-row verification owed, with a named downstream consumer
gated on it.

SCOPE EXTENSION OF (I) (author-recorded). (I) is filed for every
j >= 1 along an agreed itinerary. On the machine record below the
exceptional set is exactly one epoch per mismatch pair; that it is
so in general is the Roadmap's open item. Writing sigma_j for L645(T0)'s
drop mismatch: (I) holds at every epoch j >= 1 except those
immediately following a pair-opening mismatch row — the epochs at
which eta_j alone carries the head (L645 T7/T9), while zeta_j and
zeta'_j are word data. It is restored at the next epoch by the
carrier cancellation, so a chain that skips the spike epoch may use
(I) past a margin event. Over all 5459 unit heads through 13 bits,
both bump levels, horizon 3*bitlen + 12 (524232 epochs with
j >= 1): (I) is asserted at all 518524 agreed-prefix epochs, holds
at 5236 of the 5708 post-mismatch epochs, and fails at exactly
472 — precisely the 472 pair-opening rows' successor epochs.
Failure witness, exact: head 4, l = 1, j = 5, the epoch after that
trace's first event at j = 4: eta_5 = -723/256 while
zeta_5 - zeta'_5 2^(-e_5) = 86455/62208. Consequence used
downstream: nothing here changes P1, C1, K, L, V, B or the refuted
sqrt-composition fence; the negative-margin arm of (L) keeps
|m_j| < eta_j < zeta_j at the FIRST event on the strength of T3
and (I) as already filed.

**Grading note (statement-strength audit of record).** Two
thresholds in the source draft of (K) were found stronger than the
argument forces and are weakened in the statement: the second
display (now 2j >= b + d_j - 2; D_j <= j with the ledger forces
exactly this, and the draft's "2j >= b + 2 - d_j" coincides with it
only at d_j = 2), and the density floor (now carries its exact
-(2 - log2 3)/j boundary term). (L)'s uniform bound
"|delta| < 2 zeta_j/(3*2^t)" was likewise unproved on the m > 0 arm
as drafted and is replaced by the per-arm bounds displayed.

**Wall-custody pricing.**
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] (tier 0,
author-recorded, kernel declaration retained) /
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] (tier 0,
author-recorded, kernel declaration retained): (K) is a
word-and-ledger condition, not a CF-ladder decision — it prices the
supercritical corridor these separators govern and claims nothing
about the ladder itself.
[[theory/wall/strips/L321_twin_strip_finiteness/_index|L321]] (tier 0,
author-recorded): the sign enters at the carry
c_{i+1} = 2^(a_i+1) c_i + 3^i and the backstep numerator -1; (I) and
P1 are stated at the plus sign; the identity's form is sign-generic
(a fence lemma whose sign consumption is carried upstream by the
backward-window datum), and the executed twin family (9^(k+2)-1)/8
shows the offset floor is NOT sign-generic — said plainly, not
hidden. The constant-stride ghost (L34, bare id) has no
steered-backstep state, hence no a_i, c_j, e_j, d_j; nothing here is
a divergence-only claim.
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
dock respected: no canonical-word / band-narrow / near-Sturmian
form is derived; (K) is a ledger inequality on (j, D_j, b).
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1):
not consumed.

**What is explicitly NOT claimed.** No door closure: P+ is closed
only on the e_k >= 1 side; the e_k <= 0 side and the whole
|m| >= 5 arm remain open. No unbounded offset floor: (K) is a
necessary condition on in-window events, not a proof that none
exist. The sqrt-composition of (L)/(V)/(B) is refuted as a route
form (see the statement's loud note); it must never be cited as a
lemma.

**Dependency roles.**
[[theory/wall/wallb/d2_d3/L646_spine_window_family/_index|L646 W supplies the
level-l window law A_j <= beta_j + 2l - 2]] fixed among the statement's
conventions.

**How to verify.** Run from the repo root (standard library only,
~2 min):

```sh
python3 wiki/theory/wall/wallb/d2_d3/L644_drift_carry_identity_and_p1/evidence/main.py
```

The exhaustive 2^30/2^28 finite-domain facts re-run from the fenced
C source (see the scan_ext_c page; ~minutes at -O3).

## Roadmap

- [x] (I), P1, C1, (K weakened to forced thresholds), (L), (V),
  (B) recorded with proofs; six machine legs green.
- [x] Refuted sqrt-composition fenced loudly in the statement.
- [ ] VERIFY DEBT: fresh-context adversarial verification owed;
  tier 0 until that pass lands. L645's T8'(iv) repair is gated on
  this row's (I) (the consumption-exposure note above).
- [ ] OPEN (from the extension): prove that (I)'s failure set is
  exactly the spike set rather than merely containing it; the
  one-epoch-per-pair characterization is machine-asserted on 524232
  epochs and follows from
  [[theory/wall/wallb/d2_d3/L645_drift_threshold/_index|L645]](T7) wherever the
  carriers apply.

**Next:**

1. Attack the open P+ side: the base-vs-companion carry comparison
   at word-divergence epochs (the door's P+ brick).
2. Prove or refute H2 as its own claim — (K)'s only hypothesis;
   its machine record is universal over every swept event.
3. Probe the (L) locus at larger |r|: the swept slice is small-|r|
   only and |r| is a priori unbounded.
