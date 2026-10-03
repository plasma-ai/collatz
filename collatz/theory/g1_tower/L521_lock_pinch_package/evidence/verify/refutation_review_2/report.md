---
name: theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/report
title: 'Review report: L521 (the lock pinch package)'
desc: |
  Refutation-charge whole-claim review of L521 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): eleven attacks
  on the LOCK, the IDENTITY, clauses (a)-(e), [d1], [d2], the necessity
  witness and the map bracket, with two independent programs (10,300
  random windows in exact arithmetic; an exhaustive exponent-swap search
  over 4,498,500 funded pairs) and nine planted controls; ten findings,
  none load-bearing; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# Review report: L521 (the lock pinch package)

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Refutation-charge
  whole-claim review under the Collatz corpus verification contract.
- Frozen subject: the paths named below as of 2026-09-18 (the
  read-only worktree held the repository as it stood on that date;
  working tree clean).
- Extraction folder read: a frozen extraction folder in scratch outside
  the repository, not filed (the subject is the text of the paths below
  as it stood on 2026-09-18), containing `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L29_statement.md`,
  `premises/L63_statement.md`, `standing_rows.md`.
- Repository-relative paths the extraction was taken from, as the files
  name them:
  - `collatz/theory/g1_tower/L521_lock_pinch_package/_index.md`
    (front-matter `statement:` field only; `depends_on: [L29, L63]`; the
    extraction records no Conventions or Scope paragraph in the card
    body; the statement carries its own conventions, "NOT claimed" block
    and map bracket).
  - `collatz/theory/g1_tower/L521_lock_pinch_package/_proof.md` (whole
    file; page name `theory/g1_tower/L521_lock_pinch_package/_proof`).
  - `collatz/theory/g1_tower/L521_lock_pinch_package/evidence/_index.md`
    (standard extraction cut) and `.../evidence/main.py` (whole file).
  - Premise statement fields:
    `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`
    and `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`,
    with their rows of `collatz/standing.md` as of 2026-09-18.
- Law pages read in the read-only worktree of the repository as
  it stood on 2026-09-18: `wiki/verification.md`
  (whole page) and the `## Tiers` section of `wiki/anatomy.md`.
- Shared package read: `tools/core/harness.py` (the `Checker` and
  `evidence_parser` the evidence imports) and the `tools/__init__.py`
  import lines and directory listing, to confirm what `from tools import
  Checker, evidence_parser` resolves to.
- Not read: the claim's card file beyond its statement field, any other
  card, any research page, any `evidence/verify/` folder, any review or
  grade, and no search of the tree. The assignment note was received as
  the task text.
- Exact claim scope and convention: as restated in (a) below; q = 3,
  T(x) = (3x+1)/2 on odd x and x/2 on even x, v(x) = v_2(x+1),
  L3 = log2 3, windows [s, s+N] along T-orbits of positive integers,
  O = number of odd steps in [s, s+N), eta~_N = sum over the window's
  odd steps of log2(1 + 1/(3 x_j)), C_s = log2 x_s + 1 - v(x_s),
  D3(x) = max_k (3 v(T^k x) - 2k), pd iff D3 = 3v,
  Phi_pd(x) = x^24 2^{15 v(x)}.
- Reviewer code and rerun instructions: all reviewer code is filed in
  this folder,
  `collatz/theory/g1_tower/L521_lock_pinch_package/evidence/verify/refutation_review_2/`
  (at review time it sat in a scratch `work/` folder outside the
  repository).
  - `attacks.py`: `python3 attacks.py` (no dependencies; exact integer
    arithmetic in every verdict path; seeded random windows; exit 0 =
    no reviewer check failed). Runs in under a second.
  - `swap_search.py`: `python3 swap_search.py` (exhaustive search of the
    exponent-swap readings on funded pairs s, k < 3000).
  - `planted_*.py`: copies of the frozen `evidence/main.py` with one
    planted defect each; run as the evidence is run (below). Filed as
    unified diffs against the frozen `evidence/main.py`
    (`planted/<name>.patch`, each beside its quick-mode output
    `planted/<name>.out`); `planted_base` is the unmodified copy and
    has no diff.
- Author evidence rerun line (from the repository root; at review time
  run from the extraction's `evidence/` copy with `PYTHONPATH` at the
  read-only worktree):
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/g1_tower/L521_lock_pinch_package/evidence/main.py --quick`
  and the same without `--quick`. Interpreter python3 3.13.12 with typer
  0.27.0 importable (an undeclared transitive dependency of `tools`).

## Independence

- Fresh context: this session received only its assignment text, the
  extraction folder, the two law pages and the shared package. No
  messages were received or sent; no delegation; no other sessions.
- Allowed material actually read: the seven extraction files,
  `wiki/verification.md`, `wiki/anatomy.md` 'Tiers',
  `tools/core/harness.py`, `tools/__init__.py` import lines.
- The frozen subject stayed unchanged: the worktree held the repository
  as it stood on 2026-09-18 with a clean status, and the extraction
  files carry that revision's identity in their headers. The extraction,
  not the worktree's claim folder, was the subject read.
- No excluded communication or search exposure occurred. The only
  commands run outside the extraction were `git rev-parse HEAD` and
  `git status` in the worktree, an `ls`/`grep` inside `tools/` for the
  two imported names, and the evidence reruns with `PYTHONPATH` set to
  the worktree.
- Nothing was written under the worktree or the repository; all writes
  are in the reviewer's scratch folder outside the repository.

## (a) Restatement

Setting: T-orbits of positive integers, q = 3. Two exact primitives.
LOCK: for every positive integer x, 2^{v(x)} | x + 1, hence
2^{v(x)} <= x + 1, with equality iff x = 2^{v(x)} - 1. IDENTITY: for
every window [s, s+N], x_{s+N} 2^N prod_{odd j}(3 x_j) = x_s 3^O
prod_{odd j}(3 x_j + 1), an equality of positive integers (products over
the odd steps j in [s, s+N)).

(a) For every positive orbit and every window: if every odd point of the
window is >= B then B^O 2^N <= x_s (3B+1)^O, equivalently (N >= 1)
O/N >= delta*_B (1 - log2 x_s / N) with delta*_B = 1/log2((3B+1)/B);
delta*_B < 1/L3 strictly for every B; eps_B = 1/L3 - delta*_B > 0 and
eps_B -> 0 as B -> infinity.

(b) On an unbounded (= divergent, L29(i)) T-orbit of positive integers,
for every rational eps > 0 and every fixed anchor index s, the set of
N >= 1 with O/N <= 1/L3 - eps (windows [s, s+N] from that one s) is
finite; every such N satisfies N <= (log2 x_s + eta~_N)/(eps L3), and
eta~_N = O(log N) on divergent orbits (L63(ii)), which makes the bound
finite. A second route: for eps > eps_B, from an anchor placed after the
last odd orbit point below B (finitely many by divergence),
N <= log2 x_s / (1 - (1/L3 - eps) log2((3B+1)/B)), with x_s the value at
that anchor. Moving-start windows are not covered. Necessity: on an
orbit that reaches the trivial cycle 1 -> 2 -> 1 (odd density -> 1/2),
for every eps < 1/L3 - 1/2 the dip set is cofinite; witness
x_s = 2^20 - 1, whose window [0, 250] is an eps = 1/10 dip and whose odd
points include 1.

(c) Corollary of (b): no divergent orbit has, from a fixed anchor, an
infinite inventory of eps-deficit windows for any eps > 0; hence
liminf_N O/N >= 1/L3 from every anchor on a divergent orbit ("the
surviving face is DEEP-TOP").

(d) For a window [s, s+N] with Phi_pd(x_{s+N}) >= Phi_pd(x_s)
("Phi-funded"; the statement also says "pd-endpoint"), as integers
x_{s+N}^24 (x_{s+N}+1)^15 >= x_s^24 2^{15 v(x_s)}; hence
log2(x_{s+N}+1) >= (8/13) R_M(x_s), R_M(x) = log2 x + (5/8) v(x); and
log2 x_{s+N} - log2 x_s >= -(5/13) C_s with C_s >= 0, a bound independent
of N. [d1] If s* is a pd time with Phi_pd minimal among the orbit's pd
times, every pd time k > s* gives a funded window [s*, k], so the floor
holds at every such k. [d2] A funded window from any start s with
O/N <= 1/L3 - eps has N <= ((5/13) C_s + eta~_N)/(eps L3); read as a
price, C_s >= (13/5)(eps L3 N - eta~_N); reaching depth v at a point x
requires x >= 2^v - 1.

(e) For every window, as integers,
2^{v(x_{s+N}) + N} prod(3 x_j) <= 2 x_s 3^O prod(3 x_j + 1); in logs
Delta v <= C_s + (L3 - 1) N + eta~_N, and at O = delta N,
Delta v <= C_s + (delta L3 - 1) N + eta~_N. L3 - 1 < 2/3 (3^3 < 2^5).
Glosses: the depth-growth rate is <= L3 - 1 + o(1); this is a second
bound beside the pd-anchored cap 3 Delta v <= 2N, weaker at short N and
"strictly tighter at scale"; linear depth growth at rate rho forces
sustained density >= (1 + rho)/L3.

Not claimed: anything about DEEP-TOP beyond (e)'s prices, the
moving-window tower (only fenced by [d2]), bounded-depth faces, cycles;
q = 3 throughout, with LOCK/IDENTITY/(a)/(e) transporting to 5x+1 with
5-constants and the Phi leg not transporting. Map bracket: T, v, D3
(maximum attained), pd, Phi_pd as above.

## Attacks run

1. **LP0 certificates recomputed exactly, with what each certifies**
   (`attacks.py` A0). 3^3 < 2^5 gives L3 - 1 < 2/3: correct.
   10^4 < 3^4 2^7 gives delta*_3 > 4/7: correct. 372^24 < 2^39 123^24:
   true, and since 372/123 = 124/41 it is equivalent to
   log2(124/41) < 39/24 = 13/8, i.e. delta*_41 > 8/13 (an upper bound on
   log2(124/41)). It does not certify the labelled fact
   delta*_41 < 1/L3, which is 124 > 123; no inequality of the shape
   372^24 < 2^m 123^24 can (checked for m in 30..59). Outcome: label
   defect in the evidence (Finding 1); the claim's delta*_B < 1/L3 is
   proved in the proof from (3B+1)/B > 3 and needs no certificate.
2. **LOCK, C_s >= 0 and the equality cases** (A1), x in 1..2^17 exactly:
   LOCK holds; the equality set is exactly {2^t - 1}; C_s = 0 iff
   x_s = 1. Outcome: survives.
3. **IDENTITY, (a) and (e) on 10,300 random windows** (A2): random starts
   up to 2^40 plus 1, 2, 4, 8, 3, 5, 6, 7, 16, 2^30 - 1, 2^30, 2^30 + 1;
   random s and N including N = 0, 1, 2, 3 and windows through the
   trivial cycle; even starts; (a) tested at B = the true minimum odd
   point and at smaller admissible B; (e) tested as the integer display
   and the log form. Outcome: no violation. Control: B = minimum + 2
   breaks (a) on 158 of 200 windows, so the hypothesis is load-bearing.
4. **(d) on random funded windows** (A3): 7,142 funded windows (9,338
   unfunded skipped): the 39-pinch holds; the drop bound checked exactly
   as b^13 2^5 >= a^8 2^{5 v(a)} (equivalent to
   log2 b - log2 a >= -(5/13) C_s) holds; minimum slack 0.000000 attained
   at funded windows with a = b. Sharpness probe from deep starts
   a = 2^t - 1: the smallest funded endpoint climbs (Delta > 0); the drop
   side is not binding there. Outcome: survives.
5. **D3 attainment and the pd machinery by a structurally different
   route** (A4): forward search with a certified stop (the envelope
   3 bit_length(T^k x + 1) - 2k bounds every later term because
   T^k x + 1 <= (3/2)^k (x + 1) and 3 L3 - 5 < 0) against the author's
   backward bracket pass, re-implemented: agreement on 1,972 orbit
   points; D3(1) = 3 = 3v(1) (1 is pd), D3(2) = 1 != 0 (2 is not pd);
   from 200 random pd anchors, 3 Delta v <= 2N for N < 300 (the pd
   definition unpacked). Outcome: the map bracket's "attained" and the
   evidence's `d3_profile` certification survive.
6. **Necessity witness** (A5): from 2^20 - 1, the window [0, 250] has
   O = 128, O/N = 0.512 <= 1/L3 - 1/10 = 0.5309, exact certificate
   3^{10 O + N} <= 2^{10 N} rederived, minimum odd point 1 (first reached
   at index 117); density at N = 20000 is 0.50015; the first 20 prefixes
   have density 1, so only the full 250-prefix is a dip, as claimed.
   Outcome: survives.
7. **(e)'s asymptotic glosses on the trivial cycle and a one-step
   window** (A6): from x_s = 1 with N = 4000, (e)'s right side divided by
   N is 0.7925 > 2/3 (eta~_N/N -> log2(4/3)/2 = 0.2075), so the bound is
   not tighter than 2N/3 at scale on a bounded orbit; x_s = 2, N = 1
   gives Delta v = 1 at density 0, so the forcing sentence fails
   per-window and is true only in its asymptotic ("sustained") reading.
   Outcome: Findings 3 and 4 (glosses), displays unaffected.
8. **L63(ii) transfer check** (A7): on repeat-free windows of 300
   orbits, prod(1 + 1/(3 x_j)) <= prod_{i<=O}(1 + 1/(3(2i-1))) exactly
   (rationals) and eta~_N <= (1/2 + (1/6) ln O)/ln 2. Consistency check
   only; L63(ii) is taken at its standing.
9. **Evidence rerun, both modes**: quick mode exit 0, `ALL CHECKS PASS (9
   checks)`, 5.8 s; full mode exit 0, 9 checks, 5.7 s, LP5 counts
   17362/45514/6458, LP3 20325, LP6 30000, LP7 420 reproduced. The
   docstring's "~5 s in both modes" and the index's frozen counts hold.
10. **Planted controls on a copy of the evidence** (`planted_*.py`,
    quick mode): dropping the +1 in the IDENTITY's odd factor fails LP2
    and LP6; dropping LP6's factor 2 fails LP6; asserting the witness at
    eps = 1/2 fails LP4; B = minimum + 2 fails LP3; LP7 with 3-constants
    fails LP7; removing LP5's funding filter fails LP5 (the pinch is
    false on unfunded pairs: 8,571 violations among s, k < 300). The
    docstring's named LP5 failing input, "swapping the 39-pinch exponents
    (24, 15) -> (15, 24)", fails LP5 only when applied to the right-hand
    side alone; applied to the left-hand side, or to both sides, LP5
    still passes (both-sides swap: 0 failures on 4,498,500 funded pairs
    s, k < 3000; right-hand-side swap: 11 failures, all s = k = 2^t - 1).
    Outcome: Finding 2.
11. **Reading attacks on the statement**: quantifier ranges, N = 0 and
    O = 0 windows, even x_s, x_s = 1, the pd-endpoint hypothesis, the
    Route 2 anchor, the eps range of the necessity sentence, the
    undefined tower vocabulary in (c), the C-to-T transfer of L29(i) and
    L63(ii). Outcome: Findings 5 to 9, none load-bearing.

## Findings

1. **LP0's third certificate is mislabelled** (evidence/main.py lines
   12-14 and 190-196; evidence-only). `372^24 < 2^39 123^24` certifies
   delta*_41 > 8/13, not "delta*_41 < 1/L3". The labelled fact is the
   trivial 124 > 123 and is proved in the proof for every B. Severity:
   minor. Load-bearing: no (the statement never cites this certificate).
2. **The evidence docstring's failing input for LP5 is ambiguous and, in
   two of its three readings, is not a failing input** (main.py lines
   56-57). Swapping (24, 15) -> (15, 24) on the checked inequality's left
   side or on both sides leaves LP5 passing; only the right-side swap
   fails. A clean failing input exists (drop the funding filter), so the
   leg is not decoration, but the reproducibility note as written is
   inexact. Severity: minor. Load-bearing: no.
3. **(e)'s asymptotic glosses carry an unstated hypothesis.** "rate
   <= L3 - 1 + o(1)", "strictly tighter at scale" and the forcing
   sentence's o(1) all need (C_s + eta~_N)/N -> 0, i.e. eta~_N = o(N).
   That holds on divergent orbits by L63(ii) (and linear depth growth
   itself forces divergence via v(x) <= log2(x+1) and L29(i)), but the
   proof of (e) never says so. On bounded orbits eta~_N is linear in N:
   from x_s = 1 the (e) bound at scale is 0.7925 N against the pd cap
   0.667 N, so "strictly tighter at scale" is false there as a comparison
   of bounds (depth is bounded there, so nothing is lost). The integer
   and log displays are unconditional and correct. Severity: minor
   (gloss precision and a one-line gap in the proof). Load-bearing: no.
4. **The forcing sentence is true only in its "sustained" (asymptotic)
   reading.** Per window it fails: x_s = 2, N = 1 gives Delta v = 1
   (rho = 1) at density 0 < (1 + rho)/L3 = 1.26; the display holds with
   equality via C_s = 2. The statement's word "sustained" carries the
   correct reading; budget phrasing would state exactly what is proved.
   Severity: minor. Load-bearing: no.
5. **[d2]'s gloss "linear in the START'S log-value" describes only the
   C_s term.** The eta~_N term is not controlled by the start; on the
   trivial cycle from x_s = 1 (C_s = 0), every even N is a funded
   eps-dip for eps < 1/L3 - 1/2, and the bound is carried entirely by
   eta~_N. On divergent orbits eta~_N = O(log N) and the gloss is
   accurate. The display is correct. Severity: minor. Load-bearing: no.
6. **Route 2's display in the statement writes x_s for the re-anchored
   start.** "past the last odd point < B ... N <= (log2 x_s)/(...)" is
   correct only with x_s the value at the shifted anchor; the proof makes
   this explicit and transfers back to the original anchor by an eps
   shift, correctly. Severity: minor (wording). Load-bearing: no.
7. **(c) uses undefined vocabulary** ("linear-rate tower",
   "density-deficient anchored subsequences", "DEEP-TOP"). Its auditable
   content is (b) plus liminf_N O/N >= 1/L3 from every anchor on a
   divergent orbit, both of which follow. Severity: minor
   (presentation). Load-bearing: no.
8. **The "pd-endpoint" hypothesis in (d) is unused.** The 39-pinch, the
   R_M floor and the drop bound follow from funding and the LOCK alone;
   [d2] correctly drops it. The stated claim is weaker than what is
   proved, not wrong. Severity: note. Load-bearing: no.
9. **LP5's anchored leg is not literally [d1].** It anchors at the pd
   time of minimal Phi_pd within the capped window (first 1,201 points),
   not among the orbit's pd times, and its `phi_pd_ge` check is
   tautological by construction (minimality). The floor check that
   follows is a valid instance of the same argument. The proof's Route 1
   parenthetical ("the odd points are eventually large") also names a
   weaker mechanism than the cited packing bound. Severity: note.
   Load-bearing: no.
10. **Evidence coverage of (b) and (c).** No divergent orbit is
    available to sample; LP4 certifies only the exact dip arithmetic,
    the necessity witness and a fence consistent with (a). (b)'s
    finiteness rests on the proof (L29(i), L63(ii)), not on the
    evidence, and the evidence says so. Severity: note (disclosed).
    Load-bearing: no.

No finding is a counterexample to any display or a gap in a load-bearing
step.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. (b)'s finiteness is
  proved for every N beyond an explicit bound; (a), (d), (e) are proved
  for every window. Pass.
- Induction presupposing termination: no induction used. Inapplicable.
- Probabilistic or averaging heuristics as proofs: none; every display is
  exact arithmetic. The o(1) glosses in (e) are asymptotic and are
  justified by L63(ii) on divergent orbits (Finding 3). Pass.
- Circular use of a statement equivalent to the claim: none. L29(i) and
  L63(ii) are independent facts about C-orbits. Pass.
- Exceptional sets dropped from density arguments: Route 2 drops the
  finitely many small odd points explicitly and transfers back with an
  eps shift that I re-derived. Pass.
- Finite verification cited as more than base coverage: the batteries
  are exercised as checks of proved displays, not as proofs; frozen
  counts are data. Pass.
- Convergence of a relaxed or averaged system: none. Inapplicable.

Named patterns:

- Model-class transport instead of entailment: inapplicable.
- Uniformity over an infinite family asserted from finitely many
  instances: (d)'s "uniformly in N" is algebraic, with a constant
  depending on s only; (e)'s certificate is one integer inequality.
  Pass.
- Extremal claims audited in the claim's own units: LOCK equality set
  {2^t - 1} checked exactly; delta*_B < 1/L3 strict from 3B+1 > 3B; the
  "strictly tighter at scale" comparison checked in rate units and found
  to need eta~_N = o(N) (Finding 3). Pass with a minor finding.
- Consequence sentences are claim surfaces: each audited separately;
  (c)'s liminf holds; (e)'s glosses and [d2]'s gloss are asymptotically
  true and per-window false where noted (Findings 3, 4, 5). No
  consequence sentence is false in the reading the statement's own
  qualifiers ("sustained", "at scale", "on divergent orbits") give it.
  Pass with minor findings.
- Carry hypotheses actually used: (e)'s o(1) uses divergence implicitly
  (Finding 3); [d1] is vacuous on an orbit with no pd time, which is
  harmless. Pass with a minor finding.
- A composition inherits its unproved premises: both consumed premises
  stand proved at tier 1 (section (e) below); the proof uses no more than
  L29(i) and L63(ii) state, after an elementary C-to-T transfer I checked
  (T-orbit values are a subsequence of C-orbit values; the window's odd
  T-steps are exactly the odd C-steps of the first N + O C-steps from
  x_s). Pass.
- Reproducibility notes are claims: rerun line reproduced in both modes
  with the stated exit code, check count, runtime and frozen counts; the
  LP5 failing-input sentence is inexact (Finding 2). Pass with a minor
  finding.
- Verifier quotations are claims: outside the reviewer's subject (the
  card's standing text was not read). Inapplicable here.
- Verdict words spelled in full: this report writes refutation-failed
  and refuted-as-stated in full.
- Certified-bracket functions fail loudly: `d3_profile` brackets D3
  between a proven upper seed and a lower seed and certifies only where
  they agree (a prefix, since agreement propagates backward);
  `pd_times` extends the tail until the needed range is certified and
  never returns an uncertified value (it would loop rather than lie).
  Cross-checked against my forward route. `is_dip` is an exact integer
  certificate. Pass.
- A harness leg with no failing input is decoration: LP2, LP3, LP4, LP6,
  LP7 fail on the planted inputs; LP5 fails when the funding filter is
  removed (its docstring input is only partly a failing input, Finding
  2); LP5's anchored funding check is tautological (Finding 9); LP0 is a
  certificate check by nature. Pass with minor findings.
- A gate that reads caches instead of re-running: no caches; every leg
  recomputes from the map. Pass.
- 2-adic conjugacy misuse (Collatz-specific): inapplicable; only integer
  orbits are used, and only L29(i)'s positive-integer dichotomy is
  consumed.

The two neighbouring disciplines: no statistical inference is made; each
computational leg's coverage matches its label (batteries are labelled as
convergent prefixes and engineered members, fence-loud).

## (c) Weakest steps, re-derived

1. **(b) Route 1's use of L63(ii).** A dip has O L3 <= N - eps L3 N; the
   IDENTITY with x_{s+N} >= 1 gives O L3 >= N - log2 x_s - eta~_N; so
   eps L3 N <= log2 x_s + eta~_N. For the C-orbit started at n_0 = x_s,
   the first p = N + O C-steps contain exactly the odd T-steps of
   [s, s+N) as their odd steps (each odd T-step is an odd C-step followed
   by a halving; each even T-step is one halving), so k_p = O and
   E_p = eta~_N ln 2. On a divergent T-orbit the C-orbit from x_s is
   unbounded, hence (L29(i)) all its values are distinct, so L63(ii)
   applies: eta~_N <= (1/2 + (1/6) ln O)/ln 2 <= (1/2 + (1/6) ln N)/ln 2
   for O >= 1, and eta~_N = 0 for O = 0. Then eps L3 N <= log2 x_s +
   (1/2 + (1/6) ln N)/ln 2 bounds N. Holds.
2. **(b) Route 2's transfer back to the original anchor.** With m the
   shift, a dip from s of length m + N' has O <= (1/L3 - eps)(m + N'),
   and its tail from s' has O' <= O, so O'/N' <= (1/L3 - eps)(1 + m/N')
   <= 1/L3 - eps' once N' >= (1/L3 - eps) m/(eps - eps'), where
   eps_B < eps' < eps; (a) at eps' from s' bounds N', and dips shorter
   than m plus that threshold are finitely many. Holds.
3. **(d)'s drop bound.** Funding in logs: 24 Delta + 15 Delta v >= 0.
   LOCK at the endpoint: v_k <= log2 x_k + 1, so Delta v <= Delta + C_s.
   Hence 24 Delta >= -15 Delta v >= -15 Delta - 15 C_s, so
   39 Delta >= -15 C_s and Delta >= -(5/13) C_s with no case split
   needed. Checked exactly as b^13 2^5 >= a^8 2^{5 v(a)} on 7,142 funded
   windows, with slack 0 at a = b. Holds.

## (d) Strongest attack

The strongest attack was on the two primitives' composition in (e) and
(d) over adversarial windows: even starts, N = 0 and N = 1, windows
crossing into and around the trivial cycle where v jumps (v(2) = 0,
v(1) = 1) and C_s is smallest (C_1 = 0), starts of the form 2^t - 1 where
the LOCK is tight and the drop bound -(5/13) C_s is near -0.385, and
funded pairs chosen to make the 39-pinch as tight as possible. The
integer displays never failed on 10,300 random windows and 7,142 funded
windows, the drop bound's slack reached exactly 0 only at a = b, and the
exponent-swap search over 4.5 million funded pairs showed the right-side
swap failing exactly at s = k = 2^t - 1, confirming the pinch is tight
there and correct. The attack failed because the displays are one-line
consequences of an exact telescoping identity and an exact divisibility
bound, both re-derived above; there is no step at which a quantifier, an
exceptional set or an averaging could hide.

## (e) Dependencies

Dependency standing read from `standing_rows.md` as of 2026-09-18:

- L29 (divergence dichotomy): wall, proved, tier 1, no stale mark.
  Consumed clause: L29(i) only (positive-integer dichotomy; unbounded
  implies n_k -> infinity with pairwise distinct values). Load-bearing
  for (b) Route 2 directly and for (b) Route 1 through L63(ii)'s
  distinctness hypothesis; implicitly for (e)'s asymptotic glosses.
- L63 (quantified drift floor): wall, proved, tier 1, no stale mark.
  Consumed clause: L63(ii) only (packing cap E_p <= 1/2 + (1/6) log k_p
  under pairwise distinct odd-step values). Load-bearing for (b) Route 1
  and for the finiteness reading of the explicit bound; implicitly for
  (e)'s o(1).

The proof cites no claim outside `depends_on`. The proof uses nothing
beyond the cited clauses' statements plus the elementary C-to-T transfer
checked in (c)1. Clauses (a), (d) and (e)'s displays are premise-free.
Both premises stand at tier 1 in the frozen rows; the live-ledger check
at verdict filing is outside my read set (Limitations).

## Verdict

**refutation-failed.** No real defect survives: every display in (a),
(b), (d), (e) and the map bracket is re-derived and holds; the consumed
premises are used within their statements and stand proved at tier 1;
the evidence reruns green in both modes with its frozen counts and fails
on planted defects. The findings are one mislabelled evidence
certificate, one inexact failing-input note, and several asymptotic
glosses whose unstated hypothesis (eta~_N = o(N), granted on divergent
orbits by L63(ii)) the proof should name; none is load-bearing and none
refutes a stated display or a stated consequence in the reading the
statement's own qualifiers give it.

## Limitations

- The live `collatz/standing.md` at verdict filing was not read (outside
  the commissioned read set); dependency standing is reported from the
  frozen rows as of 2026-09-18. The grader should confirm L29 and L63
  still stand at tier 1 without a stale mark.
- L29(i) and L63(ii) are taken at their tier-1 standing; I checked only
  their applicability and the C-to-T transfer, plus a consistency check
  of the packing bound on repeat-free windows.
- (b) and (c) cannot be exercised computationally on a divergent orbit;
  their verification here is by re-derivation only.
- The undefined tower vocabulary in (c) ("linear-rate tower", "DEEP-TOP")
  was audited through its auditable content ((b) plus the liminf); if a
  card-level definition elsewhere gives it more content, that content
  was not in the extraction and was not reviewed.
- The card body's Conventions and Scope paragraphs are recorded as absent
  by the extraction; I relied on the statement field's own conventions
  and map bracket.
- `typer` is an undeclared transitive dependency of `tools`; the rerun
  needs it importable (it was, version 0.27.0).

## Independence facts

Fresh context; reviewer identified by role and model only ("fresh-context
session, Claude Fable 5.1"); read only the extraction folder, the two law
pages and the shared package's `tools/core/harness.py` and
`tools/__init__.py`; no messages received or sent; no delegation; no
search of the tree; nothing written outside the reviewer's scratch
folder; the frozen revision of 2026-09-18 was the revision of the
read-only worktree used for `tools/` and the law pages.
