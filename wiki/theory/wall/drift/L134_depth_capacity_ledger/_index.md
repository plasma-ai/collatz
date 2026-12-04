---
name: theory/wall/drift/L134_depth_capacity_ledger
desc: |
  L134 (span depth-capacity ledger): the exact span transport
  identity 2^{e_S} n_{t2} = 3^{a_S} P_S n_{t1} prices any germ's
  end-of-span depth: 2^{d2+e_S} <= q 3^{a_S} P_S n_{t1} +
  2^{e_S}|r|, with the +1 funding mass P_S exact and
  packing-capped under distinctness. Base balance: the trivial
  cycle's funding exactly offsets drift, so deficit readings need
  an off-base floor; the 5x+1 mirror gains. Accounting only -- it
  forces nothing and excludes no schedule. Proved; map: C.
tags: []
sources: []
id: L134
statement: |
  Map: C, the charter map (n/2 on even n, 3n + 1 on odd n; the
  shared tools package fixes the definition). Orbit (n_j)_{j>=0},
  n_0 a positive integer. A SPAN is an index pair 0 <= t1 < t2;
  over j in [t1, t2), a_S and e_S count odd and even steps
  (a_S + e_S = t2 - t1) and P_S = prod over odd steps j of
  (1 + 1/(3 n_j)) (exact rational; empty product = 1, so P_S = 1
  iff a_S = 0). A GERM is a pair (q, r), q an odd positive
  integer, r an integer; the arrival depth of n at (q, r) is
  d = v_2(q n - r) whenever q n != r. (i) SPAN TRANSPORT IDENTITY:
  2^{e_S} n_{t2} = 3^{a_S} P_S n_{t1} exactly, on every positive
  orbit, no hypotheses. (ii) SPAN DEPTH-CAPACITY LEDGER: for any
  germ (q, r) with q n_{t2} != r, writing d2 = v_2(q n_{t2} - r):
  2^{d2 + e_S} <= q 3^{a_S} P_S n_{t1} + 2^{e_S} |r| exactly.
  Budget reading, nothing asserted beyond the display:
  end-of-span depth capacity is bounded by span odd drift
  (3^{a_S}) times funding (P_S, the span's +1 mass) times carry-in
  (n_{t1}), plus the germ-size term; each even step repays one
  factor 2 on the left. (iii) FUNDING CAP UNDER DISTINCTNESS: if
  the span's odd values are pairwise distinct, with k_S = a_S >= 1
  and V_S the span's smallest odd value, then P_S <= C(k_S) =
  prod_{i=1..k_S} (1 + 1/(3(2i-1))) and P_S <= (1 + 1/(3 V_S))^{k_S}
  (both exact), and log P_S <= 1/2 + (1/6) log k_S. Distinctness
  holds on every span of a non-eventually-periodic positive orbit
  (a value repeat makes the orbit eventually periodic; L29
  terrain) and on every span of the pre-periodic part of any
  orbit. (iv) NATURAL-DENSITY WEDGE SIGN, certificates only, at
  the composition e_S = 2 a_S: (a) drift arithmetic, no orbit
  content: 3^{a_S}/2^{e_S} = (3/4)^{a_S} loses a_S (2 - log2 3)
  bits, > 1/8 bit per step (certificate 3^8 = 6561 < 8192 = 2^13);
  (b) BASE BALANCE, why (a) alone yields no orbit-level deficit:
  on the trivial-cycle span 1 -> 4 -> 2 -> 1 (a_S = 1, e_S = 2,
  P_S = 4/3) the full ledger factor is 3 * (4/3)/4 = 1 EXACTLY --
  the +1 funding at the base restores the entire drift deficit,
  and any deficit reading of (a) requires a value floor; (c)
  OFF-BASE DEPLETION: if every span odd value is >= 3 then
  P_S <= (10/9)^{a_S}, so 3^{a_S} P_S / 2^{2 a_S} <= (5/6)^{a_S}
  (exact identity 3 * (10/9)/4 = 5/6; strictness 10 < 12):
  depletion >= log2(6/5) bits per odd step, > 1/12 bit per step
  (certificate 6^4 = 1296 > 1250 = 2 * 5^4); (d) MIRROR GAIN, no
  floor needed: the 5x+1 mirror satisfies (i) verbatim with
  3 -> 5, P_S -> P5_S built from (1 + 1/(5 n_j)), and already the
  P5-free factor 5^{a_S}/2^{2 a_S} gains > 1/16 bit per step
  (certificate 5^16 = 152587890625 > 34359738368 = 2^35), P5_S > 1
  only strengthening it. (v) SCOPE: accounting only. The ledger
  forces no repayment, predicts no depth increment, excludes no
  arrival schedule, and asserts nothing about which spans occur;
  the bound is germ-relative (strength varies with q, |r|)
status: proved
tier: 1
depends_on: [L63]
created: 2026-07-23T20:45:00Z
updated: 2026-12-04T02:10:50Z
---

# theory/wall/drift/L134_depth_capacity_ledger

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L134_depth_capacity_ledger/_proof|_proof]]: Proof of L134 (span depth-capacity ledger): (i) by telescoping
the per-step identities over the span; (ii) by the valuation
bound 2^{d} <= |q n - r| and substitution of (i); (iii) by the
distinct-odd majorization and the termwise floor bound; (iv) by
exact integer and rational certificates, each named; (v) is
scope prose.

[[theory/wall/drift/L134_depth_capacity_ledger/evidence/_index|evidence/]]: Machine evidence for L134: the span transport identity on dense
span grids of long rides, the depth cap on a germ x value grid,
the ledger at thousands of span-x-germ instances, both funding
caps on pre-periodic spans with a repeated-value negative
control that violates the cap, every (iv) certificate as an
exact comparison (including base balance computed from the
orbit), and the 5x+1 mirror identity.

***

**Significance.** The ledger is the accounting backbone of the
drift/accounting stratum: one span-local exact display in which the
three budget quantities — drift (3^{a_S}), funding (P_S, the span's
+1 mass), repayment (2^{e_S}) — are separately certified objects on
any positive orbit, priced against any germ. The transport identity
(i) is [[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]'s telescoping
restricted to a span; the funding cap (iii) is the same packing
mechanism span-locally. What the ledger adds is the germ-aware form
(ii): depth capacity at the end of a span is priced by the span's
drift, funding, and carry-in, with the even steps' repayment sitting
explicitly on the capacity side. The base-balance clause (iv)(b) is
the claim's sharpest lesson: the drift coefficient alone is a
statement about a number, never about an orbit — at the trivial
cycle the +1 funding restores the drift deficit exactly, so every
deficit reading must carry an off-base value floor as a hypothesis,
and (iv)(c) shows the exact price above the floor. The 5x+1 mirror
(iv)(d) needs no floor: its gain is funded by the drift coefficient
alone, and its funding term only helps — the sign of the wedge
coefficient 2 - log2 m decides which side of the ledger the mx+1
family sits on.

**Conventions.** Everything is stated for the charter map C; spans
are index intervals of a C-orbit, and a_S, e_S, P_S are span-local
(never prefix) quantities. Depth is 2-adic valuation of q n - r,
defined directly — no periodic-point machinery is consumed (the
depth-value lock connecting d to v_2(n - r/q) is L110 terrain,
informative only). Every inequality carries an integer or rational
certificate; the machine evidence consumes only those forms. The
log shape in (iii) rides L63's certificate chain (termwise
log(1 + x) <= x, the odd-harmonic reduction, and the classical
harmonic bound), evidenced on the L63 page.

**Scope.** Accounting only, and deliberately so: clause (v) is part of the
statement. The ledger cannot by itself exclude any arrival schedule — a schedule
evades it exactly by keeping spans odd-rich (a_S large relative to e_S), and
whether such spans OCCUR on real orbits is entry-tracking territory (L65, L94
terrain), untouched here. Cycles untouched; window discrepancy untouched. This
page prices spans, it does not count them: see the
[[research/wall/drift/depth_capacity_ledger_l134/doors/which_spans_occur/_index|which_spans_occur]]
door. Distinctness in (iii) is a real hypothesis, not decoration — a span
that covers an odd cycle value twice has repeated odd values and the cap can
fail there (the machine evidence carries a negative control).

**Area frame.** [[theory/wall/_index|The wall chapter frames the
depth-capacity ledger as the drift family's accounting backbone:
span-local pricing that forces nothing by itself — the occurrence
law is the open door]].

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)). Machine
evidence green in quick and full modes: the span identity on all sampled
spans of long rides, the depth cap on a germ grid, the ledger at thousands
of span-x-germ instances, the packing majorization on pre-periodic spans
with the repeated-value negative control and the ride-of-3 equality case
(P_S = C(3) = 128/81 attained exactly -- the cap is sharp on a real span),
every (iv) certificate as an exact integer or rational comparison including
the base-balance identity computed from the orbit itself, and the 5x+1
mirror identity. The whole statement survived an independent fresh-context
refutation-charge review as of 2026-09-18 (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed**), graded **PASS**
by a separately spawned fresh-context grader (Claude Fable 5.1), distinct
from author and reviewer; the record is retained under
[[theory/wall/drift/L134_depth_capacity_ledger/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency row read. The review
re-derived all five clauses -- the span identity (i) by telescoping,
checked integer-cleared on 8000 random spans of 400 random orbits; the
ledger (ii) from the valuation bound and the triangle inequality on 2556
random span x germ instances with r of either sign and r = 0, the 990
equality instances of the author's grid located (all at n_{t2} = 1 with
q - r = 2^{d2}); the packing majorization and both caps of (iii) with the
equality case (ride of 3, P_S = C(3) = 128/81), both negative controls, a
search over about 18000 random spans finding no distinct-odd span above the
cap, and the harmonic chain exact to a = 399 with the display to k = 200000
(minimum slack 0.2123, natural log); every (iv) certificate recomputed from
the rates; and the 5x+1 mirror on 2000 random spans -- reran the author
evidence in both modes and planted five controls on it, each caught; the
grader re-derived the two load-bearing steps by hand and by its own program
(exact arithmetic except the final log scans), confirmed the extraction
against the frozen revision, reran the evidence, the reviewer's code and
the planted controls, and ran the content test for independence. Seven
findings, none load-bearing: the Scope sentence "a cycle-containing span
has repeated odd values" is not literally true -- the span [109, 113) of
the 27-orbit contains a traversal of the trivial cycle with the single odd
value 1, and the cap holds there with equality -- while (iii) itself
carries the correct distinctness hypothesis (Finding 1, minor); the proof's
(iv)(c) cites (iii)'s conditional second bound where the unconditional
one-line floor argument is meant (Finding 2, minor, presentation);
"pre-periodic part" is defined in the proof, not the statement, and the
evidence docstring's "before cycle entry" is imprecise for a leg that is
conservative and checks distinctness explicitly (Finding 3, minor); a
planted cap 2i + 1 is caught only by the equality-case leg, which pins the
cap's exact form (Finding 4, observation); the extraction carried
only L63's standing row, and L29 is cited as terrain and not consumed
(Finding 5, disclosure);
`from tools import Checker, evidence_parser` needs the third-party `typer`
(Finding 6, environment); "log" in (iii) has no stated base, the
Conventions paragraph fixing it as the natural log, the reading the chain
proves (Finding 7, note). The grade's PASS is the tier-1 acceptance: this
card cites the grade (`grade.md`) and the report (`report.md`) and asserts
no tier of its own. It applies to the statement field with its Conventions
and Scope paragraphs, [_proof.md](_proof.md), `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18. Since that date this
folder has changed only in this card's tier line, `updated:` stamp and body
(Standing and Roadmap), the `verify/` row and `updated:` stamp in
`evidence/_index.md`, the added `evidence/verify/` record, a retained copy of
the reviewed `evidence/main.py` under `evidence/assets/frozen_subject/` for
that record's reconstruction lines, and three finding repairs, each an edit to
a reviewed byte that the filed report did not review: the Scope sentence on
cycle-containing spans reads as Finding 1 proposes; `_proof.md` (iv)(c) cites
the one-line floor argument rather than (iii)'s conditional second bound
(Finding 2); and the `evidence/main.py` docstring's leg-4 parenthesis reads
"t <= 111 on the 27-orbit: before the first repeated value n_112 = n_109 = 4;
cycle entry is index 109" in place of "t <= 111 on the 27-orbit, before cycle
entry", as Finding 3 proposes; none touches the statement field, a proof
step's mathematics or any check. The other findings' wording and harness
suggestions (Finding 7's "natural log" in (iii), Finding 6's environment note)
are not applied; when any is made, it is an edit to a reviewed byte disclosed
here. The grade's first condition: L63, the one declared premise (its (ii)
certificate chain carries the log shape of (iii); L29 is terrain whose
one used direction the proof proves itself), stood proved at tier 1 with
no stale mark in the live ledger at this filing, on its own retained
record under
[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/_index|its card's evidence/verify/refutation_review/]];
the acceptance is in force in that order, L63 first and then L134. If L63
later falls to tier 0 for want of a retained record rather than by
refutation, this acceptance stays in force and this card discloses L63's
live standing; a grade written conditional on a premise's tier is governed
by its condition; if L63 is refuted or its proof fails, L134 becomes stale.
One statement-vs-proof note stands: the stated log shape
log P_S <= 1/2 + (1/6) log k_S is a benign weakening of the proof's sharper
log(k_S - 1) form -- the statement is the committed claim and the slack
direction is safe. An earlier fresh-context review -- re-deriving the
five clauses, re-running the
evidence with two mutations caught, and pressing three attack legs
including an equality-seam leg on the ledger display -- left no retained
record and conferred no tier. No Lean declaration exists for this claim, so
tier 2 is not in question.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, eleven attacks and verdict refutation-failed, the
  reviewer's programs, transcript and five planted controls, with the
  outputs captured at filing, the grader's check, and the grade PASS by a
  grader distinct from author and reviewer.
- [ ] The review's remaining non-blocking suggestions, each an edit to a
  reviewed byte to be disclosed on the standing line when made, the filed
  report never edited to imply it reviewed the repair: write "natural log"
  once in (iii) (Finding 7); keep the equality-case leg on the ride of 3,
  the leg that pins the cap's exact form (Finding 4). Findings 1 (Scope
  wording), 2 (`_proof.md` (iv)(c) citation) and 3 (`main.py` docstring
  cycle-entry wording) were repaired and are disclosed on the standing
  line.
- [x] Machine evidence green in quick and full modes; the packing cap is
  attained exactly on the ride of 3 (the equality-case leg); the ledger
  display (ii) is checked as an inequality only, its sharpness
  untested -- the review counted 990 equalities among the 11223
  instances of the quick-mode grid, all at n_{t2} = 1.
- [x] Disclosed statement-vs-proof note: the stated log shape is a
  benign weakening of the proof's sharper log(k_S - 1) form — the
  slack direction is safe.
- [ ]
  [[research/wall/drift/depth_capacity_ledger_l134/doors/which_spans_occur/_index|which_spans_occur]]
  (open): the occurrence law the accounting cannot supply — which spans real
  orbits realize (L65, L94 terrain).
- [ ] The Conventions sentence says that every inequality carries an integer
  or rational certificate and that the classical harmonic bound is evidenced
  on the L63 page. L63's Conventions say that this bound, H_m <= 1 + log m, is
  cited, not certified. Wording the sentence as L63's reads would close this.
  It is an edit to a reviewed byte, disclosed on the standing line when made.

**Next:**

1. Fund the which_spans_occur door: a quantitative law on the spans
   realized between successive deep arrivals, to multiply against this
   price list — the ledger's terms become a budget a schedule must
   actually pay.
2. If a consumer's margin needs the sharper funding-cap constant, land
   the proof's log(k_S - 1) form as a successor claim, never an
   in-place edit.

## Research

Approaches and exploratory work concerning L134 are collected in
[[research/wall/drift/depth_capacity_ledger_l134/_index|its research collection]].
