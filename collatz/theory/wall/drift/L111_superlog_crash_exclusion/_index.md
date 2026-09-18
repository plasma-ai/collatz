---
name: theory/wall/drift/L111_superlog_crash_exclusion
desc: |
  L111 (super-logarithmic crash exclusion): along every divergent
  positive C-orbit, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6
  for every p >= 1, hence liminf D_p/log p >= -1/(6 log 6); any
  golden-mean word with liminf D_p(w)/log p strictly below that
  threshold is the itinerary of NO divergent positive orbit --
  every super-logarithmic decay profile dies, not only linear.
  The threshold itself is out of reach: no exclusion within a
  bounded offset of it, no realizability claim above. Proved;
  map: C.
tags: []
sources: []
id: L111
statement: |
  Map: C, the charter map (n/2 on even n, 3n + 1 on odd n; the
  shared tools package fixes the definition). Conventions of L63:
  for an itinerary prefix of length p, k_p counts odd steps,
  alpha = log 2 / log 6, D_p = k_p - alpha p (prefix discrepancy);
  for a golden-mean word w, D_p(w) is word-intrinsic (k_p = ones
  among the first p symbols). Let (n_j) be a divergent positive
  C-orbit with initial value n_0. (i) FLOOR IN p: for every
  p >= 1, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6.
  (ii) LIMINF THRESHOLD: liminf_{p -> inf} D_p / log p >=
  -1/(6 log 6); consequently a golden-mean word w with
  liminf_{p -> inf} D_p(w)/log p < -1/(6 log 6) is the itinerary
  of NO divergent positive orbit. (iii) SUPER-LOGARITHMIC
  EXCLUSION: in particular every word whose prefix discrepancy
  decays super-logarithmically (D_p(w)/log p -> -inf) is the
  itinerary of no divergent positive orbit -- e.g. D_p ~ -c p
  (linear, the exclusion stated at L63(iv)), -p/log p, -p^eps for
  any eps > 0, -(log p)^2. (iv) SCOPE: divergence enters only
  through distinct values, so (i)-(iii) hold verbatim for any
  non-eventually-periodic positive orbit. The threshold itself is
  out of reach of this argument: a word whose discrepancy stays
  within a bounded offset of the threshold line,
  D_p(w) >= -(1/(6 log 6)) log p - K for some constant K (in
  particular such a word with liminf D_p(w)/log p exactly
  -1/(6 log 6)), is NOT excluded: for every n_0 with
  (log n_0 + 1/2)/log 6 >= K the floor (i) is satisfied by D_p(w)
  at every p >= 1 (the n_0-dependent constant absorbs any fixed
  offset); and no realizability claim is made for words above the
  threshold
status: proved
tier: 0
depends_on: [L63]
created: 2026-07-23T20:20:00Z
updated: 2026-09-18T21:00:00Z
---

# theory/wall/drift/L111_superlog_crash_exclusion

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/_proof|_proof]]: Proof of L111 (super-logarithmic crash exclusion): (i) by
inserting k_p <= p into the L63 display; (ii) by dividing by
log p and a rational-pivot contradiction argument for the
exclusion; (iii) by specializing (ii); (iv) scope inherited from
L63's distinctness-only hypotheses, with the fence exhibited.

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/_index|evidence/]]: Machine evidence for L111: the floor-in-p display in certified
exact-rational form (LB = 20 < e^3) at every cut of long
verified-distinct rides including the pure-halving k_p = 0
branch, the e^3 lower-bound certificate by exact series, the
k_p <= p insertion step, and per-branch teeth probes on
manufactured data. The liminf and limit examples are calculus, named as
unchecked.

***

**Significance.** This page is the full strength of the drift
floor's crash-stratum squeeze, stated at the exact rate it buys.
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](iv) names the
linear-decay exclusion; its proof is a logarithmic floor, and a
floor kills everything that outruns it. Here the surplus is claimed
in whole: the liminf-rate threshold -1/(6 log 6) is the boundary of
what the packing floor kills, and every golden-mean word strictly
below it -- all super-logarithmic profiles, and the logarithmic
ones with rate constant beyond 1/(6 log 6) -- is the itinerary of
no divergent positive orbit.

**Why a separate claim.** Every display below is a rearrangement of the L63
display, and it is deliberately not folded into L63: statements never grow in
place. A claim's verified statement is the exact object scrutiny covered; a
strengthening -- even one the existing proof already yields -- is a successor
claim with its own id and its own scrutiny, never an in-place edit that would
inherit a warrant it was not examined for. The
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door on L63 records the continuation from the other side.

**Conventions.** C-side counts and discrepancies throughout. The
one constant, 1/(6 log 6) (approx 0.093, commentary only), is
exact; the machine evidence consumes only certified rational forms
of the displays.

**Fence.** The threshold itself is out of reach of this mechanism,
in both directions. At the threshold: the floor (i) permits
D_p = -(log n_0 + 1/2 + (1/6) log p)/log 6 itself, whose
D_p/log p -> -1/(6 log 6), for every n_0 -- the n_0-dependent
constant absorbs any fixed offset, so a word whose discrepancy
stays within a bounded offset of the threshold line,
D_p(w) >= -(1/(6 log 6)) log p - K, satisfies (i) for every n_0
with (log n_0 + 1/2)/log 6 >= K and is not excluded; (ii) cannot
be sharpened to equality by this argument. The fence stops there:
a threshold word whose offset below the line is unbounded is not
covered, and one such word is excluded by (i) for every n_0 (the
witness named in Standing). Above the threshold: nothing here
claims realizability -- the squeeze constrains the crash stratum,
it does not empty it, and it says nothing about window discrepancy
or any upper bound on D_p. Sharpening past the threshold needs
input this floor does not have (see the doors of
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]).

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the drift family's full-strength crash brick: every
super-logarithmic decay profile is the itinerary of no divergent
positive orbit, with the threshold honestly out of reach]].

**Standing.** Proved (see [_proof.md](_proof.md)) -- every step is a
rearrangement of the L63 display plus one-line calculus (k_p <= p,
log monotonicity, division by log p > 0). Machine evidence green in
quick and full modes: the floor-in-p display checked in certified
exact-rational form at every cut of long verified-distinct rides
(both branches, k_p >= 1 and k_p = 0), the certificate for the
rational lower bound of e^3 it consumes, the k_p <= p insertion
step, and per-branch teeth probes showing the certified display is
falsifiable on manufactured data in both the k_p = 0 and k_p >= 1
branches. The limits in (ii)-(iii) are calculus with no
computational content to certify; the evidence page says exactly
what is and is not machine-checked.
Author-recorded (tier 0); this card asserts no tier of its own. An
independent refutation-charge whole-claim review of this claim is retained
under
[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_4b32b39b7/_index|evidence/verify/refutation_review_4b32b39b7/]]:
at subject revision 4b32b39b7 (the statement field with the body's
Conventions paragraph, `_proof.md`, `evidence/_index.md` and
`evidence/main.py`, with the statement fields of L63 and the proof-cited L29
and the L63 standing row) the reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks -- both branches of (i), the log base,
(ii) with its rational pivot, the (iii) profiles and their realizability,
the (iv) extension, the fence sentence, the certified form's derivation,
the evidence's coverage, a reproduction of (i) through the exact identity
n_p = n_0 M_p P_p on every start n_0 <= 3000 and five large starts, five
planted controls on the author harness, and a sanity check of the consumed
L63(ii) constant -- and returned **refutation-failed** with six findings,
none a disproof, the one of substance a precision defect in the statement's
(iv) fence sentence; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) verified the extraction against the frozen
bytes, re-derived (i)-(iv) and the certified form, recomputed the fence
witness with certified 80-digit floors (`grader_spotcheck.py`), reran both
evidence modes, the reviewer's checks and the five planted controls, graded
the report **PASS**, and asserted tier 1 for the reviewed text, to be
recorded on the card only under its condition 1: the fence sentence
repaired to its bounded-offset form at filing and the difference disclosed
here. The repair is made at this landing. The statement field differs from
the reviewed text at 4b32b39b7 by exactly the (iv) fence sentence, which
read "a word with liminf exactly -1/(6 log 6) is NOT excluded (the
n_0-dependent constant absorbs any fixed offset)" and now states that a
word whose discrepancy stays within a bounded offset of the threshold line,
D_p(w) >= -(1/(6 log 6)) log p - K for some constant K, is not excluded,
since for every n_0 with (log n_0 + 1/2)/log 6 >= K the floor (i) is
satisfied by D_p(w) at every p >= 1; `_proof.md` differs from the reviewed
text by exactly the matching repair of its (iv) fence paragraph, whose
conclusion "no word-intrinsic contradiction arises at liminf exactly
-1/(6 log 6) from this bound alone" now carries the same bounded-offset
scope, with (i)-(iii) and the (iv) extension as reviewed. The universal
reading of the reviewed sentence is false: the golden-mean word with
k_p = floor(alpha p - T log(p + 10) - sqrt(log(p + 10)) + 2),
T = 1/(6 log 6), has liminf D_p(w)/log p exactly -T, yet
D_p(w) + T log p <= 2 - sqrt(log(p + 10)) -> -inf, so (i) excludes it for
every n_0 (the report's Finding 1, confirmed by the grade's independent
derivation; exact failing cuts n_0 = 4 at p = 1000 and n_0 = 20 at
p = 10^7). Under the frozen-statement rule (a repaired statement is a new
frozen statement that the record of the reviewed text does not warrant at
any tier, as on L330's record at c4f6a0b77) this card stays author-recorded
until a fresh blind refutation-charge review of the repaired statement is
filed; the grade's tier-1 assertion is recorded on the record page and is
not adopted here. Findings 2-6 (the (iv) extension vacuous as an
enlargement; L29 cited as terrain and not consumed, `depends_on: [L63]`
accurate; (iii)'s "every word" and the c > 0 of the -c p example; the data
legs not exercising the log p term, which the teeth probes do; the `tools`
import chain's `typer` requirement) are observations recorded on the record
page, none applied. L63 is consumed as the record reads it (clauses (i),
(ii) with its distinctness parenthetical, and (iv)) and reads proved, tier
1 with no stale mark in the live ledger at this landing, meeting the
grade's condition 4. An earlier fresh-context refutation review of this
card -- its attack legs were Beatty word families with gamma < alpha,
at-threshold floor-rider absorption, and 2-adic minimal-realizer lifting to
depth 2048, where the cycle word (001)^m realizes its minimum at n_0 = 4
with the floor violated there, witnessing that the distinct-values
hypothesis of (iv) is load-bearing -- is not this record: no record of it
(revision, scope, verdict, grade) is retained, and it confers no tier.

## Roadmap

- [ ] Tier 1: a fresh blind refutation-charge review of the statement as
  it now stands (the (iv) fence sentence in its bounded-offset form),
  under the verification contract, with its report (subject revision,
  paths, scope, verdict, independence section, parts (a)-(e)) and a
  distinct grader's grade retained under `evidence/verify/`. The graded
  review at 4b32b39b7 under `evidence/verify/refutation_review_4b32b39b7/`
  (verdict refutation-failed; grade PASS, tier 1 conditional on the
  repair made at that filing) covers the reviewed text, not the repaired
  statement.
- [x] Machine evidence green in quick and full modes; the evidence page
  says exactly what is and is not machine-checked.

Nothing mathematical is open; the threshold is out of reach of this mechanism
by the claim's own fence, and the continuation past it is recorded on L63's
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door.
