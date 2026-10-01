---
name: theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_715492558/report
title: 'Review report: L111 (super-logarithmic crash exclusion)'
desc: |
  Refutation-charge whole-claim review of L111 at 715492558 (the statement
  as repaired) by a fresh-context session (Claude Fable 5.1): fifteen
  attacks with exact-arithmetic checks -- both floor branches by a
  different chain, a counterexample search over every n_0 <= 20000, the
  liminf and its pivot, threshold words for the fence, the evidence rerun
  and seven planted controls; eight findings, none load-bearing; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-09-19T01:35:00Z
updated: 2026-09-19T01:35:00Z
---

# Review report: L111 (super-logarithmic crash exclusion)

***

Verdict: **refutation-failed**.

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Refutation-charge
  whole-claim review under the Collatz verification contract
  (`wiki/verification.md`, `wiki/anatomy.md` 'Tiers').
- Frozen subject revision: `715492558` (full id
  `7154925586b017329fe7fa3012c1be9f63845c3d`; the object resolves as a commit in
  a read-only worktree of that revision, whose checked-out HEAD is that
  commit).
- Extraction folder read (the subject, byte for byte): a frozen extraction
  folder in scratch, not filed, holding these files
  - `statement.md` (61 lines, 3056 bytes): the `statement:` field of
    `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_index.md` with
    `depends_on: ['L63']`, plus the card body's **Conventions.** and **Fence.**
    paragraphs (the latter serving as the Scope paragraph).
  - `_proof.md` (89 lines, 3341 bytes):
    `collatz/theory/wall/drift/L111_superlog_crash_exclusion/_proof.md`, whole
    file (front matter names it
    `theory/wall/drift/L111_superlog_crash_exclusion/_proof`).
  - `evidence/_index.md` (38 lines, 1697 bytes):
    `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/_index.md`
    with the standard extraction cut.
  - `evidence/main.py` (119 lines, 4586 bytes):
    `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py`,
    whole file.
  - `premises/L63_statement.md` (42 lines, 2492 bytes): the `statement:` field
    of `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md`
    (status proved, tier 1).
  - `standing_rows.md` (3 lines, 155 bytes): the `collatz/standing.md` row of
    L63 at 715492558.
- Also read, in the read-only worktree at 715492558: `wiki/verification.md`
  (whole), `wiki/anatomy.md` section 'Tiers' (lines 280-322), and the shared
  package `tools/` (`__init__.py`, `constants.py`, `typing.py`, `README.md`,
  `core/__init__.py`, `core/harness.py`, `core/maps.py`, `core/orbits.py`,
  `core/words.py`, `core/exactlog.py`, `cli/__init__.py`, `cli/main.py` head).
  `tools/core/harness.py` supplies the two names the evidence imports
  (`Checker`, `evidence_parser`); `tools/core/maps.py` fixes the charter map.
- Assignment note read: the computed task text, including the L29 statement
  field it supplied MARKED UNDECLARED.
- Not read: the L111 card file (`_index.md` beyond the extracted fields), any
  other card, any research page, any `evidence/verify/` folder, any review or
  grade, the live ledger or `collatz/standing.md`, and nothing under the
  main checkout. No tree search was run.
- Exact claim scope and convention: C is the charter map (n/2 on even n,
  3n + 1 on odd n; `tools.core.maps.collatz_c`). C-side counts throughout:
  for a prefix of p steps, k_p odd steps, e_p even steps, alpha = log 2/log 6,
  D_p = k_p - alpha p; for a word w, D_p(w) uses k_p = number of ones among the
  first p symbols. The constant 1/(6 log 6) is exact. The machine evidence
  consumes only certified rational forms.
- Reviewer code and rerun instructions (exact arithmetic where the check is
  load-bearing; floats only for commentary and the fence illustrations, which
  are analytic; written at review time in a scratch `work/` folder and filed
  in this record folder,
  `collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_715492558/`,
  with the path maintenance the record page discloses):
  - `attack_display.py` (`python3 attack_display.py`, ~5 s, exit 0):
    structurally different reproduction of display (i) and a counterexample
    search; output in `attack_display.out`.
  - `attack_fence.py` (`python3 attack_fence.py`, ~17 s, exit 0): threshold-word
    constructions for clause (iv) and the Fence, germ realizability; output in
    `attack_fence.out`.
  - `planted_controls.sh` (`sh planted_controls.sh`): seven mutations of the
    author's `main.py`, each run with `PYTHONPATH` set to the repository root
    (at review time the read-only worktree at 715492558); outputs under
    `planted/` (filed as unified diffs against the frozen `main.py`, each
    beside its recorded output) and `planted_controls.out`.
  - Author evidence rerun line, from the repository root (at review time run
    from the extraction copy, byte-identical to the committed file at
    715492558, with `PYTHONPATH` set to the read-only worktree):
    `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/wall/drift/L111_superlog_crash_exclusion/evidence/main.py --quick`
    (drop `--quick` for full mode). Interpreter: python3 3.13.12, typer 0.27.0.

## (a) Restatement

Let C be the charter map on positive integers. For a positive C-orbit
(n_j)_{j>=0} and a cut p, k_p is the number of odd n_j with j < p, e_p the
number of even ones, D_p = k_p - (log 2/log 6) p. A 0/1 word w has the
word-intrinsic D_p(w) with k_p = ones among its first p symbols. Suppose the
orbit is divergent (unbounded; equivalently, for positive integer orbits, never
repeats a value, equivalently is not eventually periodic).

- (i) For every integer p >= 1: D_p >= -(ln n_0 + 1/2 + (1/6) ln p)/ln 6.
- (ii) liminf_{p->inf} D_p/ln p >= -1/(6 ln 6). Hence a golden-mean word w
  (no two consecutive ones) with liminf_{p->inf} D_p(w)/ln p < -1/(6 ln 6) is
  the parity itinerary of no divergent positive orbit.
- (iii) In particular a word with D_p(w)/ln p -> -inf is the itinerary of no
  divergent positive orbit; instances named: D_p ~ -c p (linear; L63(iv)'s
  exclusion), -p/ln p, -p^eps (eps > 0), -(ln p)^2.
- (iv) Scope. Only distinctness of the orbit's values is used, so (i)-(iii)
  hold verbatim for every non-eventually-periodic positive orbit. Fence: if a
  word satisfies D_p(w) >= -(1/(6 ln 6)) ln p - K for all p >= 1 and some
  constant K (this includes words with liminf D_p(w)/ln p exactly
  -1/(6 ln 6) that stay within a bounded offset), then it is not excluded by
  this argument: for every n_0 with (ln n_0 + 1/2)/ln 6 >= K, D_p(w) satisfies
  the inequality (i) at every p >= 1. No realizability is claimed for words at
  or above the threshold.
- Fence paragraph (Scope): the floor (i) permits the exact profile
  D_p = -(ln n_0 + 1/2 + (1/6) ln p)/ln 6 for every n_0; (ii) cannot be
  sharpened to equality by this argument; a threshold word with unbounded
  offset below the line is not covered by the non-exclusion, and at least one
  such word is excluded by (i) for every n_0; nothing is said about window
  discrepancy or upper bounds on D_p.

"log" is read as the natural logarithm; see Finding 4 for why this is the only
reading consistent with the evidence and L63's constants, and why the displays
stay true under other standard bases.

## Attacks run

Each attack is named with its outcome. All computations are in
`work/attack_display.py`, `work/attack_fence.py`, `work/planted_controls.sh`.

1. **Re-derivation of the L63 display and of (i), both branches.** From
   n_p = n_0 3^{k_p} 2^{-e_p} P_p (each even step halves, each odd step
   multiplies by 3(1 + 1/(3 n_j))) and n_p >= 1: ln M_p = D_p ln 6 =
   k_p ln 3 - e_p ln 2 >= -ln n_0 - E_p. With E_p <= 1/2 + (1/6) ln k_p for
   k_p >= 1 (L63(ii)) and k_p <= p, ln monotone: -(1/6) ln k_p >= -(1/6) ln p,
   so the L63 bound is at least the (i) bound and D_p >= both. For k_p = 0,
   E_p = 0 and -(ln n_0)/ln 6 >= -(ln n_0 + 1/2 + (1/6) ln p)/ln 6 because
   1/2 + (1/6) ln p >= 1/2 > 0 for p >= 1 (ln 1 = 0 at p = 1). Outcome: (i)
   holds; direction of the insertion is correct (inserting a larger log inside a
   negated term lowers the bound).
2. **Independent confirmation of the L63 packing cap (sanity, not needed for
   the verdict).** The k_p distinct odd positive integers make P_p at most
   C(k) = prod_{i<=k} (1 + 1/(3(2i-1))) since 1 + 1/(3n) decreases in n;
   sum_{i<=k} 1/(2i-1) <= 1 + (1/2) ln(2k-1), so ln C(k) <= 1/3 + (1/6) ln 2 +
   (1/6) ln k < 0.45 + (1/6) ln k. Exact check: C(k)^6 <= 20 k for all
   k <= 3000 (Fractions), C(3000)^6/3000 ~ 5.03 (against 20 < e^3). Outcome:
   the cap the proof rearranges is true with margin.
3. **Structurally different reproduction of (i) on data (Route B).** Instead
   of the author's single big-integer comparison, the chain (a) exact identity
   n_p == n_0 3^k 2^{-e} P_p with P_p an exact Fraction, (b) P_p <= C(k)
   exactly whenever the odd values so far are distinct, (c) C(k)^6 <= 20 k
   exactly, (d) then the author's certified form as the chain's consequence.
   Run on the author's rides (27, 703, 64, 871, 63728127) and on
   9780657630 (1132 steps), 1, 3, 7, 2^20. Outcome: no failure at any cut. A
   bug in one big-integer comparison cannot hide in (a)-(c), which never form
   that product.
4. **Counterexample search for (i) with the distinctness boundary.** For every
   n_0 <= 20000, every cut until the first repeated value (1,834,637
   distinct-value cuts) was checked against the certified form; then the ride
   was continued past the repeat until the form failed. Outcome: (i) held at
   every distinct-value cut; the form FAILED on every one of the 20,000 orbits
   once values repeated (in the cycle 1,4,2 the discrepancy decays linearly,
   -0.054 p, which (i) forbids). The tightest distinct-value cut is
   (n_0, p, k, e) = (3, 7, 2, 5) with LHS/RHS = 50.5. So the distinctness
   hypothesis is load-bearing and the display is falsifiable on real orbit
   data, but the rides' slack is large (see Finding 6).
5. **Clause (ii), liminf step and division.** ln p > 0 for p >= 2;
   D_p/ln p >= -1/(6 ln 6) - (ln n_0 + 1/2)/(ln 6 ln p) and the second term
   -> 0, so liminf >= -1/(6 ln 6) (a_p >= b_p with b_p -> b gives
   liminf a_p >= b). Outcome: correct; p = 1 is irrelevant to a liminf.
6. **Clause (ii), exclusion by rational pivot.** L = liminf D_p(w)/ln p <
   -1/(6 ln 6). A rational c with L < c < -1/(6 ln 6) exists (the rationals
   are dense; for L = -inf any rational below the threshold serves). liminf < c
   gives infinitely many p with D_p(w)/ln p < c, hence D_p(w) < c ln p at those
   p (ln p > 0 for p >= 2). With D_p = D_p(w) along a realizing orbit and (i):
   -(ln n_0 + 1/2)/ln 6 - (1/(6 ln 6)) ln p <= D_p(w) < c ln p, so
   (c + 1/(6 ln 6)) ln p > -(ln n_0 + 1/2)/ln 6, with c + 1/(6 ln 6) < 0; the
   left side -> -inf along those p. Contradiction. The proof writes >= where
   > holds; harmless. The direct route (the realizing orbit's liminf would be
   L < -1/(6 ln 6), contradicting (ii)'s first clause) also works; the pivot
   is not needed but is correct. Outcome: correct. liminf, not limsup, is the
   right quantifier (exclusion needs only infinitely many violating p).
7. **Identification D_p = D_p(w) and the golden-mean class.** A C-itinerary
   symbol at position j is the parity of n_j; ones are odd steps, so
   k_p(orbit) = ones among the first p symbols. Every C-itinerary of a positive
   integer is golden-mean (3n + 1 is even, so 1 is always followed by 0);
   conversely every finite golden-mean word is the itinerary prefix of a
   positive integer (parse "10" -> odd shortcut step, "0" -> even shortcut
   step, trailing "1" -> odd shortcut step, and pick the residue class mod 2^m
   with that shortcut parity word; verified by enumeration for all golden-mean
   words of length <= 12 and for the 40-symbol prefixes of both constructed
   words below). Outcome: the golden-mean restriction is the natural class and
   is not needed for validity: the argument uses nothing about w beyond its
   ones-count, so (iii)'s "every word" is true (vacuously for non-golden-mean
   words, which are itineraries of no C-orbit at all).
8. **Clause (iii), the "in particular" and the examples.** Ratio -> -inf
   implies liminf = -inf < -1/(6 ln 6). Each named profile's ratio to ln p:
   -c p/ln p (c > 0), -p/(ln p)^2, -p^eps/ln p (eps > 0), -ln p, all -> -inf.
   Outcome: correct. Observation (Finding 2): D_p >= -alpha p for every word,
   so profiles -c p with c > alpha ~ 0.387 and -p^eps with eps >= 1 are not
   word profiles; those instances are vacuous.
9. **Clause (iv), extension.** A repeated value n_i = n_j (i < j) makes the
   orbit periodic from i on; so non-eventually-periodic implies pairwise
   distinct values, in particular distinct odd-step values at every p, which
   is L63(ii)'s stated hypothesis for the cap, hence for L63(iv)'s display.
   Divergence (unboundedness) is used nowhere else in the chain. Outcome:
   sound. Observation (Finding 5): for positive integer orbits, bounded implies
   finitely many values implies a repeat, so non-eventually-periodic <=>
   unbounded <=> n_k -> inf (a finite liminf would hit some value infinitely
   often). The "extension" is a restatement of the same class, true but not an
   enlargement. L29 is cited as terrain only; the step consumes nothing from
   it beyond this elementary fact.
10. **Clause (iv), fence arithmetic.** If D_p(w) >= -T ln p - K for all
    p >= 1 (T = 1/(6 ln 6)) and (ln n_0 + 1/2)/ln 6 >= K, then the right side
    of (i), -T ln p - (ln n_0 + 1/2)/ln 6, is <= -T ln p - K <= D_p(w). Holds
    also for K <= 0 (every n_0 qualifies). Outcome: correct. "is NOT excluded"
    is pinned by its colon clause to (i)-satisfaction for all large n_0, that
    is, non-exclusion by this argument; not a realizability claim (the
    statement disclaims realizability). A bounded-offset word has liminf
    >= -T, so (ii) does not touch it; the parenthetical about liminf exactly
    -T is consistent (the intersection of the two conditions is nonempty:
    the word w_bdd below).
11. **Fence paragraph's positive assertion: an unbounded-offset threshold
    word excluded by (i) for every n_0.** Constructed w_thr by a golden-mean
    greedy tracking k_p ~ alpha p - T ln p - sqrt(ln p): it is golden-mean
    (checked to p = 2*10^6), its offset below the line grows (1.65, 2.26,
    3.21, 3.67, 4.21, 4.52 at p = 10, 10^2, ..., 10^6, tracking sqrt(ln p)
    plus a lag < 1), and D_p/ln p -> -T since sqrt(ln p)/ln p -> 0. For any
    fixed n_0, (i) demands offset <= (ln n_0 + 1/2)/ln 6, a constant, which
    the offset eventually exceeds. So (i) excludes w_thr for every n_0; the
    exclusion is analytic and not visible numerically for large n_0 (for
    n_0 = 10^6 the constant is 7.98 and the first failing p is about
    e^64). Its every finite prefix is realized (40-symbol prefix by
    n_0 = 131235904). Outcome: the existence assertion holds; the specific
    witness "named in Standing" is outside the subject (Limitation 2).
12. **Fence: a bounded-offset word really is spared, and the n_0 condition is
    real.** Constructed w_bdd tracking k_p ~ alpha p - T ln p: golden-mean,
    max offset K = 1.000 over p <= 2*10^6, liminf ratio -> -T. The fence
    condition gives n_0 >= 3.64. Check: (i) fails for n_0 = 1 (p = 1), 2
    (p = 2), 3 (p = 8) and holds at every p <= 2*10^6 for n_0 = 5, 8, 20,
    100. Outcome: matches the statement exactly, including its boundary.
13. **Evidence rerun.** `--quick`: exit 0, `ALL CHECKS PASS (12 checks)`;
    full: exit 0, `ALL CHECKS PASS (18 checks)`; both about 0.1 s. What it
    checks: (leg 2) 20 < (sum_{i<=12} 1/i!)^3 exactly, a strict lower bound of
    e^3 since every omitted term is positive; (leg 1) the certified sufficient
    form 3^{6k} * 20 * p * n_0^6 >= 2^{6e} at every cut p >= 1 with k >= 1 of
    the rides, and n_0 >= 2^e at k = 0 cuts (64's six pure-halving cuts,
    tight at p = 6 where n_6 = 1); the rides stop exactly at the total stopping
    time so all odd values are distinct (checked by a leg that fails on a
    longer ride); (leg 3) k_p <= p at every cut; (leg 4) two manufactured
    tuples violating each branch of the form. Derivation of the certified form:
    (i) <=> k ln 3 - e ln 2 >= -ln n_0 - 1/2 - (1/6) ln p <=>
    6k ln 3 - 6e ln 2 + 6 ln n_0 + 3 + ln p >= 0 <=>
    3^{6k} e^3 p n_0^6 >= 2^{6e}; since 20 < e^3 the integer form implies it
    (sufficient direction, correct). k = 0 branch: D_p >= -ln n_0/ln 6 <=>
    2^{-e} >= 1/n_0 <=> n_0 >= 2^e, which is exactly n_p >= 1. Outcome: the
    program checks what the index says; C-side ride confirmed (even: n//2,
    odd: 3n + 1, matching `collatz_c`).
14. **Planted controls (could the evidence pass while the display is wrong?).**
    Seven mutations of `main.py`, each run in full mode: P1 LB = 21 (> e^3):
    caught by the certificate leg. P2 drop n_0^6: caught on 27, 703, 871. P3
    bare floor 3^k n_0 >= 2^e (no e^3, no p): caught on 27, 703, 871 (so the
    E_p budget is really spent by these orbits). P4 ride 27 for 400 steps
    (past the stopping time): caught by both the distinctness leg and the
    floor leg. P5 shortcut map in `ride()`: caught by the distinctness legs.
    P6 p on the wrong side: caught on 27, 703, 871. P7 assertion k_p <= p - 1:
    caught, but this is the only way to make leg 3 fail (Finding 1). Outcome:
    every structural corruption is detected; the constants 1/2 and 1/6 are not
    tightly tested by this data (Finding 6), which is expected since they are
    L63's.
15. **Whole-statement consistency and edge cases.** p = 1 in both branches
    (ln 1 = 0; k_1 = 1 gives D_1 = 1 - alpha > 0 >= the bound); n_0 = 1
    (ln 1 = 0, bound -(1/2 + (1/6) ln p)/ln 6); base of log (Finding 4);
    "every word" vs golden-mean (Attack 7); "cannot be sharpened to equality by
    this argument" (Finding 3); "stays within a bounded offset" vs its one-sided
    formula (Finding 7). Outcome: no false sentence found.

## Findings

Numbered; severity low/medium/high; load-bearing means the finding, if
sustained, would defeat a step the verdict rests on. No finding is load-bearing.

1. **Evidence leg 3 ("insertion step k_p <= p at every cut") has no failing
   input from its own data generator.** Severity: low. Load-bearing: no.
   `ride()` counts k as a subset of the p steps, so k <= p is a tautology of
   the generator; the leg can fail only if its assertion is edited (planted
   control P7). Under the checklist item "a harness leg with no failing input
   is decoration" this leg is decoration. The mathematical fact is trivially
   true and the proof does not rely on the leg, so the verdict is unaffected.
2. **Vacuous instances among (iii)'s named examples.** Severity: low.
   Load-bearing: no. Since k_p >= 0, every word has D_p >= -alpha p
   (alpha ~ 0.387). Hence "D_p ~ -c p" is a word profile only for
   0 < c <= alpha (the sign c > 0 is implicit in "decays"), and "-p^eps for any
   eps > 0" is a word profile only for eps < 1. The exclusion sentence stays
   true (vacuously) for the other parameters; the list is "e.g." and asserts no
   existence. A tighter phrasing would say 0 < c <= alpha and 0 < eps < 1.
3. **"(ii) cannot be sharpened to equality by this argument" is ambiguous.**
   Severity: low. Load-bearing: no. It can be read as "the argument cannot
   show the liminf attains -1/(6 ln 6)" or as "the argument cannot exclude
   equality (no strict inequality)". Both are true statements about the
   argument: (i) permits the exact threshold profile, so nothing here excludes
   liminf = -T, and nothing here shows attainment. It is a claim about the
   argument's reach, not about orbits, and no false reading was found.
4. **The logarithm base is unspecified in the statement.** Severity: low.
   Load-bearing: no. The constants 1/2 and 1/6 come from L63's cap, whose
   proof is in natural logarithms, and the evidence's certificate is e^3;
   natural log is the reading the frozen subject supports. Under base b the
   display (i) reads D_p >= -(ln n_0 + (ln b)/2 + (1/6) ln p)/ln 6, which is
   true whenever (ln b)/2 >= max_k (ln C(k) - (1/6) ln k) = ln(4/3) ~ 0.288,
   i.e. b >= 1.78, so bases 2, e and 10 all give true (i); the threshold
   inequality (ii) is base-independent. So no reading in common use makes a
   sentence false; still, the statement should say natural log or point to
   where L63 fixes it.
5. **(iv)'s "extension" is a restatement, not an enlargement.** Severity:
   low. Load-bearing: no. For positive integer orbits, non-eventually-periodic
   <=> no repeated value <=> unbounded <=> n_k -> inf (Attack 9). The sentence
   "(i)-(iii) hold verbatim for any non-eventually-periodic positive orbit" is
   therefore true and its mechanism description ("divergence enters only
   through distinct values") is accurate, but the scope clause adds no orbits.
6. **The rides cannot discriminate the constants 1/2 and 1/6.** Severity:
   low. Load-bearing: no. The tightest distinct-value cut over all
   n_0 <= 20000 has LHS/RHS = 50.5 (n_0 = 3, p = 7); the author's rides are
   similar. The data legs therefore certify (i) at the tested cuts and detect
   structural corruptions (Attack 14) but would also pass with a constant
   ~50 times smaller. This is inherent for a claim proved from L63 (whose page
   owns the constants) and is disclosed by the evidence index's framing
   ("the L63 display this page rearranges carries its own machine evidence").
7. **"stays within a bounded offset of the threshold line" versus the
   governing one-sided formula.** Severity: low. Load-bearing: no. The
   formula D_p(w) >= -(1/(6 ln 6)) ln p - K also admits words far above the
   line (e.g. D_p = +p/10); the sentence's non-exclusion conclusion is true for
   them too, and the realizability disclaimer covers "words above the
   threshold". The disclaimer should be read to include the bounded-offset
   threshold words themselves, whose non-exclusion rests solely on
   (i)-satisfaction.
8. **Undeclared Python dependency of the evidence.** Severity: low.
   Load-bearing: no. `from tools import ...` executes `tools/__init__.py`,
   which imports `tools.cli` and hence `typer`; the evidence page does not
   name it. The rerun succeeded with typer 0.27.0 present.

No defect in a load-bearing step, no counterexample, and no unproved
load-bearing inference was found.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every quantifier in (i)-(iv) is
  exact (every p >= 1; every divergent orbit; infinitely many p in the liminf
  argument).
- induction presupposing termination: not applicable (no induction).
- probabilistic or averaging heuristics presented as proofs: not present.
- circular use of a statement equivalent to the claim: not present. L111 is a
  weakening and rearrangement of L63(iv); L63 is not equivalent to L111 and
  is not cited circularly.
- exceptional sets dropped from density arguments: not applicable (no density
  argument; the liminf handles all p).
- finite verification cited as more than base-case coverage: not present. The
  proof cites no computation; the evidence's rides are consistency checks and
  the index says so.
- convergence of a relaxed or averaged system standing in for the actual
  objects: not present.
- 2-adic conjugacy misuse (Collatz-specific): not present. Every statement is
  about integer orbits and the words they realize; the word-level claims are
  exclusions of integer realizability, not shift-space facts transported.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: not
  present. The constants 1/2, 1/6, 1/(6 ln 6) are uniform in n_0 and p by
  L63's statement; (i)'s dependence on n_0 is explicit; the fence's K is per
  word and the n_0 threshold depends on K, stated.
- Extremal claims audited in the claim's own units: no sharpness or
  attainment claim is made about the true infimum; "permits the profile
  itself" is (i) with equality, checked; "out of reach" is about the argument.
- Consequence sentences are claim surfaces: "consequently" (ii), "in
  particular" (iii), "so (i)-(iii) hold verbatim" (iv), "is NOT excluded: for
  every n_0 ..." (iv), and the Fence's "one such word is excluded by (i) for
  every n_0" were each attacked separately (Attacks 6-12); all hold.
- Carry hypotheses actually used by a quantified argument: the distinctness
  hypothesis is carried through "divergent" and L63(ii)'s wording; Attack 4
  shows it is load-bearing (the display fails on every orbit once a value
  repeats).
- A composition inherits its unproved premises: the consumed clauses
  L63(i), (ii), (iv) are all asserted in L63's statement at tier 1; nothing
  owed is consumed. L29 is terrain only.
- Reproducibility notes are claims: "12 checks" (quick), "~0.1 s", exit 0
  reproduced; full mode 18 checks reproduced.
- Verifier quotations are claims: outside the reviewer's subject (card standing
  text not read); noted for the grader.
- Verdict words spelled in full: this report writes refutation-failed in full.
- Certified-bracket functions fail loudly: the e^3 certificate is an exact
  rational partial sum with no cap; no bracketing routine is used.
- A harness leg with no failing input is decoration: Finding 1 (leg 3). Legs 1
  and 2 have named failing inputs (the teeth probes; planted controls P1-P6);
  the distinctness leg fails on a longer ride (P4).
- A gate that reads caches instead of re-running: not present; `main.py`
  recomputes everything on each run.

Neighboring disciplines: no statistical inference is made (correlated-sample
discipline not applicable); the evidence's coverage matches its index
(display (i) on data, certificate, insertion, teeth; (ii)-(iv) named as
calculus and unchecked), so the evidence-contract matching is satisfied.

## (c) Weakest steps, re-derived

1. **The insertion k_p <= p inside a negated logarithm** (proof (i)). For
   k_p >= 1, ln k_p <= ln p, so 1/2 + (1/6) ln k_p <= 1/2 + (1/6) ln p, so
   -(ln n_0 + 1/2 + (1/6) ln k_p)/ln 6 >= -(ln n_0 + 1/2 + (1/6) ln p)/ln 6,
   and D_p is at least the former by L63(iv). For k_p = 0, L63(i) with the
   empty product gives D_p >= -(ln n_0)/ln 6 >= the (i) bound since
   1/2 + (1/6) ln p > 0 for p >= 1. Correct in both branches.
2. **From liminf < c to infinitely many violating p, and the sign of
   c + 1/(6 ln 6)** (proof (ii)). If only finitely many p had
   D_p(w)/ln p < c, the liminf would be >= c > L, contradiction; so infinitely
   many p have D_p(w) < c ln p (ln p > 0 for p >= 2). Combining with (i) at
   those p gives (c + 1/(6 ln 6)) ln p > -(ln n_0 + 1/2)/ln 6, whose left side
   -> -inf since c < -1/(6 ln 6). Correct; the constant on the right is
   independent of p because n_0 is fixed by the realizing orbit.
3. **Distinctness suffices for the whole chain** (proof (iv)). L63(ii) states
   its cap under pairwise distinct odd-step values among the first p steps and
   says this holds at every p when the orbit repeats no value; a
   non-eventually-periodic orbit repeats no value (a repeat forces
   periodicity). (i) uses only this display; (ii)-(iii) use only (i) and
   calculus. Correct; L29 is not consumed.

## (d) Strongest attack

The strongest attack was Attack 4 combined with Attack 3: an exhaustive search
for a violation of display (i) over every positive n_0 <= 20000 at every cut up
to the first repeated value (1.83 million cuts), checked by the author's
certified integer form and, on the long rides, by a structurally different
exact-rational chain (identity, packing cap, C(k)^6 <= 20 k). If (i) were
false for some prefix with distinct odd values, this search or the chain would
have found it, since (i) is a per-window statement (L63's cap is per window)
and does not depend on the orbit's eventual behavior. It failed to refute:
every distinct-value cut satisfied (i) with slack at least 50.5, and every
orbit violated (i) once a value repeated, which is exactly the boundary the
hypothesis draws. The complementary attack on the fence (Attacks 11-12)
constructed both kinds of threshold word and found the statement's boundary
(K = 1.000, n_0 >= 3.64: fails for n_0 = 3, holds for n_0 = 5) exactly where
the statement puts it. The mathematical reason the attacks fail is that every
sentence of L111 is a monotone weakening of the tier-1 L63 display followed by
one-line real analysis; there is no new inequality to break.

## (e) Dependencies

- **L63** (quantified drift floor). Cited in the proof's preamble and sections
  (i) and (iv); declared in `depends_on`. Clauses consumed: L63(i) (the exact
  identity and floor D_p >= -(ln n_0 + E_p)/ln 6, used for the k_p = 0
  branch), L63(ii) (the packing cap E_p <= 1/2 + (1/6) ln k_p under distinct
  odd-step values, and its sentence that this holds when the orbit repeats no
  value), L63(iv) (the crash-stratum squeeze display, rearranged by (i); its
  linear-decay exclusion is named in (iii) as an instance). Not consumed:
  L63(iii), L63(v). The proof uses no more than L63's statement states.
  Standing read (frozen row in `standing_rows.md` at 715492558):
  `| L63 | quantified drift floor | wall | proved | 1 |  |`, i.e. status
  proved, tier 1, no `standing: stale` mark. This satisfies (e) at the frozen
  revision. The live ledger was outside my read set (Limitation 1).
- **L29** (value-repeat dichotomy). Mentioned in proof (iv) as "terrain,
  consumed inside L63(ii)"; not in `depends_on`; supplied by the assignment
  MARKED UNDECLARED. My determination: not consumed. The step needs only that
  a non-eventually-periodic positive orbit repeats no value, which is
  immediate (a repeated value makes the orbit periodic from its first
  occurrence), and L63's own statement already carries "as holds at every p
  when the orbit repeats no value, in particular when it is divergent". No
  (e) citation arises; no assignment defect.
- No other claim is cited in the statement, proof or evidence.

## Dependency standing (summary)

| Premise | Status | Tier | Standing mark | Source |
| --- | --- | --- | --- | --- |
| L63 | proved | 1 | none | `standing_rows.md` at 715492558 |

## Verdict

**refutation-failed.** The frozen statement of L111 at 715492558, its proof,
and its evidence survived the attacks above. Every load-bearing step is a
correct monotone weakening of the tier-1 L63 display or one-line real analysis;
the counterexample search, the structurally different reproduction, the
threshold-word constructions and the planted controls found no defect. The
eight findings are low-severity and none is load-bearing; Findings 2, 4 and 7
are phrasing observations the author may wish to tighten, and Finding 1 is a
decorative evidence leg.

## Limitations

1. Dependency standing was read from the frozen `standing_rows.md` at
   715492558, not from the live ledger, which was outside my read set. The
   grader should confirm L63 still stands at tier 1 with no stale mark at
   filing.
2. The Fence paragraph's parenthetical "(the witness named in Standing)" points
   to card text outside the frozen subject. I did not read it; I verified the
   existence assertion independently with my own construction w_thr (Attack
   11). Whether the card's named witness is a valid one is not assessed here.
3. "Golden-mean word" and "itinerary" are not defined in the extraction; I
   used the standard meanings (no two consecutive ones; the parity sequence
   with 1 = odd). The validity of (ii)-(iii) does not depend on the
   golden-mean restriction (Attack 7), so no conclusion rests on this reading.
4. The logarithm base is not fixed by the extraction; I read natural log
   (Finding 4) and checked that the other standard bases do not make any
   sentence false.
5. The fence illustrations in `attack_fence.py` use floating point; they are
   commentary on analytic facts (offset -> inf beats any fixed constant), not
   certified checks. All load-bearing computations (`attack_display.py`, the
   planted controls, the evidence rerun) are exact integer/Fraction arithmetic.
6. The exhaustive search covers n_0 <= 20000 and every cut to the first
   repeat; it is finite evidence against a per-window display, not a proof.
   The proof of (i) is the analytic chain re-derived in Attack 1.
7. Whether a divergent positive orbit exists is open; (i)-(ii)'s first clauses
   are statements about a possibly empty class, and the exclusion sentences are
   true regardless. This is the nature of the claim, not a defect.

## Independence

- Fresh-context session; the reviewer did not author, collaborate on, or
  previously build on L111, L63 or any related page, and received no material
  beyond the assignment.
- Material allowed and actually read: the extraction folder listed in the
  subject block (six files, all read whole), `wiki/verification.md` (whole),
  `wiki/anatomy.md` lines 280-322 ('Tiers'), and the `tools/` package files
  listed above, all in the read-only worktree at 715492558. The assignment
  note, including the L29 statement it supplied as undeclared, was read as
  part of the task text.
- Not read: the L111 card beyond the extracted fields, any other card, research
  page, `evidence/verify/` folder, review or grade; no tree search was run; the
  main checkout was not opened.
- Frozen subject unchanged: the worktree's HEAD is
  `7154925586b017329fe7fa3012c1be9f63845c3d`, the commit resolves
  (`git cat-file -t` = commit), and the extraction's files name the paths
  listed in the subject block. The extraction was read, not the worktree's
  claim folder.
- No messages were received or sent during the review; no delegation to other
  agents or sessions; no excluded communication or search exposure occurred.
- Nothing was written outside the review's scratch folder (this report and
  `work/`, since filed in this record folder). The extraction, the worktree
  and the main checkout were not modified.
