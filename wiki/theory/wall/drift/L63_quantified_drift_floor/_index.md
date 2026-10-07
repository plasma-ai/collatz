---
name: theory/wall/drift/L63_quantified_drift_floor
desc: |
  L63 (quantified drift floor): along any positive C-orbit the
  exact identity n_p = n_0 M_p P_p floors the prefix discrepancy,
  D_p >= -(log n_0 + E_p)/log 6; on divergent orbits distinct odd
  values cap E_p <= 1/2 + (1/6) log k_p unconditionally. Density
  edge at every p with O(log p / p) error; linear-decay crash
  words like (100)^inf are itineraries of no divergent orbit.
  Sign-directional: the 3n-1 mirror floor is stronger. Proved;
  map: C, 3n-1 mirror in-statement.
tags: []
sources: []
id: L63
statement: |
  Map: C, the charter map (n/2 on even n, 3n + 1 on odd n; the
  shared tools package fixes the definition). For a positive
  C-orbit (n_j)_{j>=0} and a cut p >= 0: k_p and e_p count odd and
  even steps among the first p steps, alpha = log 2 / log 6,
  D_p = k_p - alpha p (prefix discrepancy),
  M_p = 3^{k_p} / 2^{e_p} = 6^{D_p} (window multiplier), and
  P_p = prod over odd steps j < p of (1 + 1/(3 n_j)) (exact
  rational; empty product = 1), E_p = log P_p >= 0. (i) EXACT
  FLOOR, an identity on every positive orbit: n_p = n_0 M_p P_p
  exactly; hence, since n_p >= 1, M_p >= 1/(n_0 P_p),
  equivalently D_p >= -(log n_0 + E_p)/log 6. (ii) UNCONDITIONAL
  PACKING CAP, per window: if the odd-step values among the first
  p steps are pairwise distinct -- as holds at every p when the
  orbit repeats no value, in particular when it is divergent --
  they are k_p distinct odd positive integers, so P_p <= C(k_p)
  := prod_{i=1..k_p} (1 + 1/(3(2i - 1))) exactly, and
  E_p <= 1/2 + (1/6) log k_p for k_p >= 1 (E_p = 0 at k_p = 0). (iii) DENSITY EDGE AT EVERY p:
  on such an orbit, for every p with k_p >= 1, k_p >= alpha p -
  (log n_0 + 1/2 + (1/6) log k_p)/log 6; hence k_p/p >= alpha -
  O(log p / p) with the explicit constants shown -- the density
  edge log 2/log 6 holds at every p, refining the liminf edge (L31
  terrain) and deriving it. (iv) CRASH-STRATUM SQUEEZE: on such an
  orbit D_p >= -(log n_0 + 1/2 + (1/6) log k_p)/log 6 for
  k_p >= 1, and D_p >= -(log n_0)/log 6 outright while k_p = 0:
  prefix discrepancy decays at most logarithmically. Consequently
  no divergent positive orbit realizes a word whose prefix
  discrepancy decays linearly: (100)^inf, with prefix
  D_{3m} = m(1 - 3 alpha) < 0 linearly (certificate 2^3 = 8 > 6),
  is a word germ realized by positive integers at every finite
  depth yet is the itinerary of no divergent positive orbit.
  (v) SIGN DIRECTION, 3n-1 mirror: under the mirror odd step
  m -> 3m - 1 the per-odd-step factor is (1 - 1/(3 n_j)), so
  P_p^- <= 1 always, with P_p^- < 1 exactly when k_p >= 1 (the
  empty product at a pure-halving cut equals 1); the mirror floor
  M_p >= 1/(n_0 P_p^-) is >= 1/n_0 always, strict once an odd
  step has occurred, and the pure-halving boundary is attained
  (orbit of 8 under 3n-1: M_3 = 1/8 = 1/n_0 exactly). The +1
  system may dip below 1/n_0 by at most the logarithmic budget of
  (ii); the -1 system cannot dip at all: the decay budget's
  direction consumes the sign of the additive constant
status: proved
tier: 1
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T20:20:51Z
---

# theory/wall/drift/L63_quantified_drift_floor

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L63_quantified_drift_floor/_proof|_proof]]: Proof of L63 (quantified drift floor): (i) by telescoping the
per-step identities; (ii) by distinctness and the monotone
packing majorization, with the odd-harmonic rational reduction;
(iii)-(iv) by rearranging (i) + (ii); (v) by running the same
telescope on the 3n-1 mirror, where the per-odd-step factor
flips below 1.

[[theory/wall/drift/L63_quantified_drift_floor/evidence/_index|evidence/]]: Machine evidence for L63: the exact identity at every cut of
long charter rides, the packing cap with its attained tightness
witness (orbit of 3, C(3) = 128/81), the certified headline cap
shape P_p^6 <= e^3 k_p on data, the density-edge certificate of
(iii) at every cut, the odd-harmonic rational reduction, the
crash certificates with the trivial and
nontrivial (100)^12 realizers, the corrected 3n-1 mirror floor
with its attained pure-halving boundary, and a corrupted-data
probe.

***

**Significance.** The drift floor is the quantitative anchor of the
drift/accounting stratum: it converts the bare exact orbit identity (i) into an
unconditional constraint on how fast the prefix discrepancy of a divergent
positive orbit can fall. The cap (ii) is bought from distinctness alone -- a
divergent orbit repeats no value (L29 terrain), so its odd-step values pack no
tighter than the odd integers 1, 3, 5, ... -- with no verification floor and no
external input. Two consequences carry the weight: the density edge (iii) holds
at *every* cut with explicit constants, strictly finer than a liminf statement
(L31 terrain, derived here); and the squeeze (iv) puts a logarithmic floor under
prefix-discrepancy decay, so the crash stratum of realized divergent orbits
excludes every linear-decay word outright. The squeeze localizes the wall, it
does not consume it: the crash stratum stays nonempty as a word class, and the
full sub-threshold exclusion this floor buys is stated at its successor claim
(see the
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door).

**Conventions.** Everything is stated for the charter map C; step
counts and discrepancies are C-side (never comparable across maps).
The identity M_p = 6^{D_p} is the dimensionless form of the window
multiplier (L44 terrain). Logs are exact reals; every inequality a
claim depends on carries a rational or integer certificate form, and
the machine evidence consumes only those forms. The headline cap
shape E_p <= 1/2 + (1/6) log k_p is what every downstream consumer
uses; nothing finer is claimed or needed.

**Scope.** (i) is an identity for every positive orbit -- no divergence
hypothesis. (ii)-(iv) consume distinctness only, so they hold verbatim for any
non-eventually-periodic positive orbit. The squeeze bounds D_p from below only:
it says nothing about window discrepancy and nothing bounds D_p from above.
Word-germ realizability is untouched -- and is real: (100)^inf is the full
itinerary of n_0 = 1 (the 1-4-2 cycle), and nontrivial positive realizers of its
finite prefixes exist at every depth (e.g. n_0 = 2^25 + 1 rides (100)^12
exactly); the exclusion is of divergent realizations only. The packing is
deliberately floored at the smallest odd integers: with a verified value floor V
as an additional conditional input the constant improves (L10 terrain,
informative only -- nothing here consumes it); the unconditional claim is the
one stated. See the
[[research/wall/drift/quantified_drift_floor_l63/doors/value_floor_cap/_index|value_floor_cap]]
door.

**Adversarial standing (attacked, held).** The floor has survived a deliberate
adversarial review designed against each clause on inputs its author never
sampled: the identity (i) probed at every cut of engineered orbits (a
deep-germ-entry seed 401659; the nontrivial (100)^12 realizer n_0 = 2^25 + 1,
whose prefix discrepancy decays linearly on its window -- the excluded profile,
realized at finite depth, with the floor holding at every cut as it must); the
cap (ii) probed on adversarial distinct-value configurations and at the
small-value seam; the mirror note (v) probed across 3n-1 orbits including the
pure-halving boundary. All attacks failed, and the review returned structural
information rather than damage. The cap (ii) is TIGHT: the orbit of 3 has odd
values {3, 5, 1} -- the three smallest -- so P = C(3) = 128/81 is attained
exactly; no improvement is possible without a value floor. (The orbit of 3 is
eventually periodic; its window is distinct until the cycle re-enters, which is
exactly the per-window hypothesis of (ii) -- the witness attains the cap in
scope.) The display of (iii) is self-referential in k_p -- legitimately: it is
equivalent to the certificate 3^{6 k_p} n_0^6 k_p e^3 >= 2^{6 e_p}, integer but
for the factor e^3, which a rational lower bound decides, and a consumer
wanting a closed form in p alone iterates it. The log-form
headline constant 1/2 is generous against the rational object: C(k)^6 / k stays
below 5.62 for all k <= 5000 (attained at k = 1) against e^3 = 20.08..., about
0.21 nats of room -- the rational cap C(k_p) is the tight object, and downstream
margin bookkeeping (L111 terrain) may consume the difference. The same review
observed that the proof of (iv) yields strictly more than the stated
linear-decay exclusion; by the discipline that statements never grow in place,
that strengthening is a separate claim (the
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door records the continuation). The mirror boundary in (v) is stated in its
corrected form above: an earlier phrasing asserted P_p^- < 1 unqualified, which
fails at pure-halving cuts (empty product; witness n_0 = 8 with M_3 = 1/n_0
exactly) -- the corrected boundary is the honest one, and the ledger sentence
"the -1 system cannot dip at all" is the non-strict form, unaffected.

**Area frame.** [[theory/wall/_index|The wall chapter frames the drift floor
as the drift family's quantitative anchor: the packing brick under
every crash-stratum exclusion the family grades]].

**Standing.** Proved at tier 1 (see [_proof.md](_proof.md)). Machine
evidence green in quick and full modes: the exact identity at every cut of
long rides, the packing cap with its tightness witness, the certified
headline cap shape in exact rational form, the odd-harmonic rational
reduction, the crash certificates with the nontrivial realizer, and the
mirror floor with its attained boundary. The one classical input, the
harmonic-integral bound H_m <= 1 + log m, is cited, not machine-checked;
everything else in the certificate chain is checked exactly. The whole
statement survived an independent fresh-context refutation-charge review as
of 2026-09-18 (reviewer: fresh-context session, Claude Fable 5.1;
verdict **refutation-failed**), graded **PASS** by a separately spawned
fresh-context grader (Claude Fable 5.1), distinct from author and reviewer;
the record is retained under
[[theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, and the dependency row read. The review
re-derived all five clauses -- the identity (i) by the additive integer
form on every start n_0 <= 3000 and on the 63728127 ride; the packing
majorization with its equality case and the headline constant in its own
units (C(k)^6 <= LB(e^3) k exactly to k = 1500, the margin at least 0.21
for k <= 10^6, the S-chain margin exactly 1/6 at k = 1); the (iii) and (iv)
displays over every distinct-window cut of every start n_0 <= 200000 (exact
to n_0 <= 20000, floats above) with the equality census of the cap over
n_0 <= 20000 (k in {1, 3} only); the (100)^inf realizer sentences, the log
floor crossing the linear line for n_0 = 2^25 + 1 from p = 196 on; and the
3n-1 mirror on every orbit n_0 <= 10000 with the boundary's full equality
set {(2^a, a)} -- reran the author evidence in both modes and planted two
controls on it; the grader re-derived the cap and the log chain by hand and
by its own exact-arithmetic program, confirmed the extraction against the
frozen revision, reran the evidence, the reviewer's code and the planted
controls, and ran the content test for independence. Four findings, none
load-bearing: the last sentence of (v) carries (ii)'s distinctness
hypothesis only through the words "of (ii)" and fails read free-standing on
the orbit of 1 (Finding 1, low); the headline-shape and density-edge
evidence legs run only on rides with large odd values and pass a planted
constant 1/4, so they do not test the constant 1/2, which the proof
warrants (Finding 2, low); the Conventions sentence on certificate forms
overreaches for H_m <= 1 + log m, and "exact integer certificate" names a
display containing e^3 decided by a rational lower bound (Finding 3, low,
wording); the o(1) in the (iv) slope constant of the proof is not needed
(Finding 4, trivial). The grade's PASS is the tier-1 acceptance: this card
cites the grade (`grade.md`) and the report (`report.md`) and asserts no
tier of its own. It applies to the statement field with its Conventions and
Scope paragraphs, [_proof.md](_proof.md), `evidence/_index.md` and
`evidence/main.py` as they stood on 2026-09-18, which are the current
text: none of the findings' wording or harness suggestions is applied to
that text, and since that date this folder has changed only in this card's
tier line, `updated:` stamp and body (Standing and Roadmap), the `verify/`
row and `updated:` stamp in `evidence/_index.md`, the added `evidence/verify/`
record, and on 2026-10-07 the Adversarial standing paragraph's "exact integer
certificate" wording (Finding 3), corrected outside the reviewed text; when any
finding's repair is made, it is an edit to a reviewed byte
disclosed here. `depends_on` is empty and the proof consumes no ledger row
as a premise (L44, L29, L31 and L10 are terminology, a re-derived aside, a
derivation target and an informative pointer), so no premise's standing can
make this acceptance stale. An earlier fresh-context review described on
this card through 2026-09-18 -- re-deriving the five clauses, re-running
the evidence with two planted mutants caught, and pressing four attack legs
including a 2-adic germ-class realizer solver -- left no retained record
and conferred no tier; its structural findings are kept in the Adversarial
standing paragraph. No Lean declaration exists for this claim, so tier 2 is
not in question.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review/` --
  the subject revision and paths, the fresh-context reviewer's report with
  its restatement, ten attacks and verdict refutation-failed, the
  reviewer's programs and two planted controls with their transcripts, the
  grader's spot-check, and the grade PASS by a grader distinct from author
  and reviewer.
- [ ] The review's non-blocking suggestions, each an edit to a reviewed
  byte to be disclosed on the standing line when made: add "on windows
  with distinct odd values" to the last sentence of (v) (Finding 1); give
  the evidence an exact leg C(k)^6 <= LB(e^3) k over 1 <= k <= 10^4 so the
  headline constant has a failing input (Finding 2); narrow the
  Conventions sentence on certificate forms and the "exact integer
  certificate" wording in `evidence/_index.md` and `main.py` (Finding 3);
  drop the o(1) from the (iv) slope constant in `_proof.md` (Finding 4).
- [x] Machine evidence green in quick and full modes; the cap (ii) is
  tight (the orbit of 3 attains C(3) = 128/81 exactly), and the mirror
  boundary (v) stands in its corrected form.
- [x] The super-logarithmic strengthening the proof already buys is
  landed as [[theory/wall/drift/L111_superlog_crash_exclusion/_index|L111]].
- [ ]
  [[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
  (open): the threshold residual -- words at or beyond -1/(6 log 6) need input
  this floor does not have.
- [ ]
  [[research/wall/drift/quantified_drift_floor_l63/doors/value_floor_cap/_index|value_floor_cap]]
  (dormant): the conditional sharpening E_p <= (1/3) log(1 + k_p/V), waiting for
  a consumer whose margin needs it.

**Next:**

1. Attack the threshold residual with a genuinely different input -- a
   value floor, a window-discrepancy statement, or an upper bound on
   D_p, none of which this page owns.
2. Wake value_floor_cap the day a downstream argument (density-edge
   rate, crash-stratum constant, or an L259-style consumption ledger)
   fails at the unconditional constant but closes at the conditional
   one -- carrying its verification floor as a named hypothesis.

## Research

Approaches and exploratory work concerning L63 are collected in
[[research/wall/drift/quantified_drift_floor_l63/_index|its research collection]].
