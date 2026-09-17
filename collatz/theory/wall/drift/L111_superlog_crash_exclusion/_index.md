---
name: theory/wall/drift/L111_superlog_crash_exclusion
desc: |
  L111 (super-logarithmic crash exclusion): along every divergent
  positive C-orbit, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6
  for every p >= 1, hence liminf D_p/log p >= -1/(6 log 6); any
  golden-mean word with liminf D_p(w)/log p strictly below that
  threshold is the itinerary of NO divergent positive orbit --
  every super-logarithmic decay profile dies, not only linear.
  The threshold itself is out of reach: no exclusion at equality,
  no realizability claim above. Proved; map: C.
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
  out of reach of this argument: a word with liminf exactly
  -1/(6 log 6) is NOT excluded (the n_0-dependent constant
  absorbs any fixed offset), and no realizability claim is made
  for words above the threshold
status: proved
tier: 0
depends_on: [L63]
created: 2026-07-23T20:20:00Z
updated: 2026-09-05T00:54:50Z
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
in both directions. At equality: the floor (i) permits
D_p = -(log n_0 + 1/2 + (1/6) log p)/log 6 itself, whose
D_p/log p -> -1/(6 log 6), for every n_0 -- the n_0-dependent
constant absorbs any fixed offset, so no word-intrinsic
contradiction arises at liminf exactly -1/(6 log 6). Above the
threshold: nothing here claims realizability -- the squeeze
constrains the crash stratum, it does not empty it, and it says
nothing about window discrepancy or any upper bound on D_p.
Sharpening past the threshold needs input this floor does not have
(see the doors of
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
Recorded by its author (tier 0). This card describes a fresh-context
refutation review that re-derived (i)-(iv) — the k_p <= p bridge used in
the safe direction, no dropped log 6, the threshold constant re-deriving
exactly, and the fence correctly disclaiming equality and above — re-ran
the evidence green under a mutation audit, and pressed two attack legs
without refutation: a threshold word-family leg (Beatty families with
gamma < alpha excluded for every n_0 up to 2^100 + 3 with violation cuts
scaling as predicted; at-threshold floor-rider absorption verified, so
there is no bite for large n_0; the above-threshold log-rate rider
biting in the reachable (n_0/N)^6 window), and an original 2-adic
min-realizer lifting leg on exact minimal realizers of distinct-value
words to depth 2048 — where the cycle word (001)^m realizes its minimum
at n_0 = 4 with the floor violated there, witnessing that the
distinct-values hypothesis (iv) is load-bearing, while the floor holds
on every minimal realizer of a distinct-value word. No record of that
review (revision, scope, verdict, grade) is retained under
`evidence/verify/`, so it confers no tier.

## Roadmap

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [x] Machine evidence green in quick and full modes; the evidence page
  says exactly what is and is not machine-checked.

Nothing mathematical is open; the threshold is out of reach of this mechanism
by the claim's own fence, and the continuation past it is recorded on L63's
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door.
