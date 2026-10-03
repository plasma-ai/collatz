---
name: theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/report
title: 'L14 (odd children rotation): refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L14 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): ten attacks on clauses
  (0)-(4), the u = 1 convention and the depth-D rigidity clause (R), with
  an independent leg (forward orbits, cycle tracing, the valuation
  identity, direct C-inversion trees with minimality witnesses at every
  D = 1..9), a cross-check of the author's shape routine and twelve
  planted controls; four findings, none load-bearing; verdict
  refutation-failed.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L14 (odd children rotation): refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; commissioned assignment only; no messages received or sent during the
  review; no delegation; read set limited to the frozen extraction, the shared
  `tools/` package and the two law pages named below.
- **Frozen subject:** the paths named below as of 2026-09-18 (committed
  2026-09-18T14:25:53Z; read in a read-only checkout of the repository as
  it stood on that date, whose working tree was clean and untouched).
- **Extraction folder read:** a frozen extraction folder in scratch, not
  filed (the subject is the paths below as they stood on 2026-09-18),
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L12_statement.md`, `premises/L13_statement.md`,
  `standing_rows.md`.
- **Repository-relative paths the extraction was taken from, as the files name
  them** (wiki root `collatz/`):
  - `statement.md` = the `statement:` field of the L14 claim card; the file names
    itself only "L14 statement field (frozen on 2026-09-18)". By the sibling
    files' `name:` fields the card is
    `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/_index.md`
    (inferred, not opened). The appended paragraph "Definition discipline (the
    u = 1 exception)" is the card's convention on clause (1) at u = 1.
  - `_proof.md` = `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/_proof.md`
    (its `name:` field: `theory/g2_divergence/c1/L14_odd_children_rotation/_proof`).
  - `evidence/_index.md`, `evidence/main.py` =
    `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence/{_index.md,main.py}`.
  - `premises/L12_statement.md`, `premises/L13_statement.md` = the `statement:`
    fields of `collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`
    and `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`
    (paths as `standing_rows.md` links them).
  - `standing_rows.md` = the L12 and L13 rows of `collatz/standing.md` as of 2026-09-18.
- **Also read (allowed law and shared code, in the read-only checkout of the
  repository as it stood on 2026-09-18):** `wiki/verification.md` (whole page),
  `wiki/anatomy.md` section "Tiers" (plus its heading list to locate the
  section), `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`), `tools/core/dyadic.py`
  (`vp`), and a directory listing of `tools/` and `tools/core/`.
- **Not read:** the L14 card file itself (Standing, Status, History, Roadmap,
  front-matter tier), any other card, any research page, any `evidence/verify/`
  folder, any review or grade, L36 (mentioned in the convention paragraph as a
  downstream consumer), the live `collatz/lemmas.md` or `collatz/standing.md`.
  No tree search was run.
- **Exact claim scope and convention:** see (a) below. Map: C only.
- **Reviewer code and rerun:** independent legs filed in this folder,
  `collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence/verify/refutation_review/`
  (at review time a scratch `work/` folder outside the repository):
  `independent_leg.py` (run `python3 independent_leg.py`, exit 0, ~1 s),
  `crosscheck_author_shape.py` (run with `PYTHONDONTWRITEBYTECODE=1
  python3 crosscheck_author_shape.py`, exit 0; at review time it imported the
  extraction's `main.py` and the frozen checkout's `tools`, and as filed it
  locates the repository's `evidence/main.py`, `tools` and
  `independent_leg.py` from its own path), and `mutants/` (twelve planted
  variants of the author program with their `.out` transcripts). Author
  evidence rerun line, run verbatim at review time from the extraction's
  `evidence/` folder with `PYTHONPATH` set to the frozen checkout; from the
  repository root:
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/g2_divergence/c1/L14_odd_children_rotation/evidence/main.py --quick`
  and the same without `--quick`.

## Independence

Separated from authorship by construction: a fresh-context session given only
the commissioning assignment. Allowed material: the extraction folder,
`tools/`, `wiki/verification.md`, `wiki/anatomy.md` Tiers. Actually read: all of
the extraction; the tools files, law pages and listings named above; nothing
else. The frozen subject stayed unchanged: the commit resolves, the checkout
HEAD is that commit, its working tree was clean before and after the review,
and nothing under the checkout or the extraction was created, edited or deleted
(the evidence rerun used `PYTHONDONTWRITEBYTECODE=1`; the extraction's
`evidence/` still holds exactly `_index.md` and `main.py`). No excluded
communication occurred. The only text received beyond the frozen bytes is the
commissioning assignment, which lists attack surfaces, names the premises and
states the expected rerun outcome ("exit 0, 15 checks"); I derived the consumed
rows from the frozen bytes myself (below) and every attack here was run
regardless of that list. No delegation.

## (a) Restatement

C is the map on the positive integers with C(n) = n/2 for even n and
C(n) = 3n + 1 for odd n. For odd u >= 1, an odd child of u is an odd positive
integer v with 3v + 1 = 2^k u for some k >= 1; equivalently, applying C to v
gives 3v + 1 and then halving repeatedly passes only through even numbers
before landing on the odd number u. Claims, for every odd u >= 1:

- (0) If 3 divides u, u has no odd child.
- (1) If u == 1 (mod 3), the set of odd children of u is exactly
  {v_t = (2^{2t+2} u - 1)/3 : t = 0, 1, 2, ...}; if u == 2 (mod 3), exactly
  {v_t = (2^{2t+1} u - 1)/3 : t >= 0}. The exponents k that occur are exactly
  the k >= 1 with 2^k u == 1 (mod 3). Convention at u = 1: v_0 = 1 = u is an odd
  child of 1 by this definition (the 3-cycle 1 -> 4 -> 2 -> 1 read as a
  self-loop); the tree children of 1 are the t >= 1 values 5, 21, 85, .... For
  u != 1 the odd children are the odd-vertex children in the pruned (Syracuse)
  backward tree.
- (2) v_{t+1} = 4 v_t + 1 =: sigma(v_t) for all t >= 0; the child list is the
  forward sigma-orbit of v_0.
- (3) For every h >= 1, sigma acts on Z/3^h as one cycle of length 3^h.
- (4) For every h >= 1 and every t >= 0, the residues of v_t, ..., v_{t+3^h-1}
  mod 3^h are a complete residue system (each class exactly once); this holds
  for every u and every t with no dependence on either.
- (R) For every D >= 1 and every m >= 1, the shape of the depth-D backward
  C-tree of m (the tree of typed path words of length <= D, edge E: x -> 2x,
  edge O: x -> (x-1)/3 present exactly when (x-1)/3 is an odd positive integer
  with C((x-1)/3) = x) depends only on m mod 2*3^{J(D)}, J(D) = 1 + floor((D-1)/2).
  Only sufficiency is claimed for all D. Minimality within the moduli 2*3^j is
  not claimed in general; the statement says it is machine-witnessed for D <= 6.
- Not claimed: anything about the 3n - 1 cousin (the proof carries it as a
  remark only).

## Dependency rows consumed, derived from the frozen bytes

- `_proof.md` cites exactly one ledger row: L12, in (R) (O-edge admissible iff
  x == 4 (mod 6); an O-edge lands on an odd node; odd nodes never branch).
  These are L12's main sentence and consequence (A). L12 (B) is not used.
  Clauses (0)-(4) cite nothing and are proved from the defining equation.
- `statement.md` declares `depends_on: ['L12', 'L13']`. No statement sentence
  and no proof step consumes L13; only L13 (c) and (a) are thematically
  adjacent. L13 is an over-declaration, not a defect.
- The convention paragraph names L36 as a downstream consumer of the u = 1
  convention. L36 is not a premise; not an (e) citation.
- No undeclared consumed row.

## Attacks run

1. **Evidence rerun (verbatim line).** `--quick`: 15 checks, `ALL CHECKS PASS`,
   exit 0, 0.16 s wall. Full: 15 checks, `ALL CHECKS PASS`, exit 0, 0.24 s.
   Python 3.13.12; the only import outside the standard library is
   `from tools import Checker, evidence_parser, vp` from the checkout of the
   repository as it stood on 2026-09-18. Legs and bounds match the program's
   docstring and `_index.md` (u <= 999/4999, N <= 729/6561, D <= 5/8, h <= 7,
   orders h <= 12, equidistribution h <= 4, witnesses D = 2..6). Outcome:
   reproducibility notes hold.
2. **(a) u = 1 and the definition.** 3*1 + 1 = 4 = 2^2 * 1, so v = 1 is an odd
   child of 1 under the equation form; the orbit gloss agrees (1 -> 4 -> 2 -> 1
   passes only through evens). In general: from odd v the orbit is 3v + 1
   (even) followed by halvings, and the first odd number reached is the odd
   part of 3v + 1; "reaches u through even numbers only" therefore says
   exactly 3v + 1 = 2^k u with k = v_2(3v+1) >= 1. The two forms are
   equivalent. v = u forces u(2^k - 3) = 1, i.e. u = 1, k = 2, so the self-loop
   is the only case where a child equals its parent (independent leg A4, A5;
   forward-orbit route, v <= 10^6). Outcome: survives; the convention is
   consistent with clause (1).
3. **(b) parameterization arithmetic.** Re-derived: 2^k u even and == 1 (mod 3)
   gives 2^k u == 4 (mod 6), so 2^k u - 1 == 3 (mod 6) = 3 * odd, and
   2^k u - 1 >= 1 gives v >= 1. 2 == -1 (mod 3) gives 2^k u == (-1)^k u; for
   u == 1 the admissible k are the even k (k_0 = 2), for u == 2 the odd k
   (k_0 = 1), for 3 | u none. Listing k_0, k_0 + 2, ... gives v_t. Independent
   leg A (forward orbits of all odd v <= 10^6 bucketed by parent) matches the
   closed form truncated at 10^6 for every odd u <= 10^6, A2 confirms no parent
   is a 3-multiple, A7 confirms the exponent set is eps, eps + 2, ... on
   sampled u. Direct check: no admissible k <= 20, u < 5000 gives an even v.
   Outcome: survives.
4. **(c) valuation identity and single cycle.** Re-derived: S_N = sum 4^i == N
   (mod 3) gives the base; for N = 3M, Q_M = 4^{2M} + 4^M + 1 with 4^M mod 9 in
   {1, 4, 7} gives Q_M in {3, 21, 57} == 3 (mod 9), so v_3(Q_M) = 1; induction
   on v_3(N) closes. Order: sigma^N(x) = 4^N x + (4^N - 1)/3; sigma^N(0) == 0
   (mod 3^h) iff v_3(4^N - 1) >= h + 1 iff 3^h | N; conversely 3^h | N gives
   4^N == 1 (mod 3^{h+1}), hence 4^N x == x (mod 3^h) and (4^N - 1)/3 == 0
   (mod 3^h). A permutation whose order is 3^h and whose cycle lengths all
   divide 3^h has lcm of cycle lengths 3^h, so some cycle has length 3^h and
   is the whole set. Independent legs: B1 explicit cycle tracing for h <= 12
   (author: h <= 7); B2 pow-based order test for h <= 19; B3/B4 the mod-9 case
   analysis and v_3(Q_M) = 1 for M <= 300; C1 the identity for N <= 200000 by
   modular exponentiation (structurally different from the author's
   big-integer `vp`). Outcome: survives.
5. **(d) equidistribution.** Reduction mod 3^h commutes with the integer
   polynomial sigma, so the window's residues are 3^h consecutive states of a
   single 3^h-cycle; nothing about u or t enters beyond v_t being some
   residue. Leg D1: 200 seeded random (u < 10^6, t <= 5000, h <= 6) windows are
   complete residue systems. Outcome: survives.
6. **(e) rigidity bookkeeping.** Re-derived the invariant (i)-(iii) and the
   bound: an admissible word of length <= D - 1 with even endpoint is empty or
   ends in E (an O-edge lands on the odd node (x-1)/3 = 2j + 1 for x = 6j + 4),
   and no two O's are adjacent (an odd node fails x == 4 (mod 6)), so its O's
   sit non-adjacently among its first |w| - 1 edges: b(w) <= ceil((|w|-1)/2)
   <= ceil((D-2)/2) = floor((D-1)/2) = J - 1 (checked for D even and odd
   separately), so e(w) >= 1 and (iii) at modulus 2*3^{e(w)} with e(w) >= 1
   decides the mod-6 test. An E-step preserves the exponent (difference
   doubles: 2*3^e s -> 4*3^e s, still divisible by 2*3^e); an O-step divides
   the difference by 3, dropping one level. When e(wO) = 0, (iii) is vacuous
   and only parity is carried, and such a node is never tested (it lies at
   depth >= D - 1 with odd endpoint or at depth D). Hand tables for D = 1..4
   (leg F, printed in `independent_leg.py` output) confirm mod 6, 6, 18, 18
   respectively; at the jumps D = 2 -> 3 and 4 -> 5 the new O-tests are at
   words OEO (m == 16 mod 18) and OEOE (m == 25 mod 27 with parity, i.e. mod
   54), consistent with J(3) = 2, J(5) = 3. Counterexample search: leg E1
   builds the tree by inverting C directly (candidates 2x and (x-1)/3 accepted
   only when C(candidate) = x), never by the mod-6 rule, and finds shape(m, D)
   to be a function of m mod 2*3^{J(D)} for every m <= 30 * 2*3^J and D <= 9;
   `crosscheck_author_shape.py` adds 20000 random m < 10^12 with D <= 10 and
   confirms the author's `tree_shape` equals the direct-inversion shape as a
   word set for m <= 3000, D <= 8. Outcome: no m == m' (mod 2*3^{J(D)}) with
   different shapes found; the proof survives.
7. **(f) minimality caveat.** The author's witness leg uses
   `coarse = 2 * 3 ** (j_exponent(depth) - 1)` and finds a pair for each
   D = 2..6 (re-confirmed by calling the author's functions). The statement
   claims nothing at D >= 7 (the proof's remark about D = 7, 8 is explicitly
   not a claim). Independent leg E2 finds witnesses at the coarser modulus for
   every D = 1..9: (2,4), (2,4), (10,16), (2,8), (34,52), (8,26), (106,160),
   (26,80), (322,484). Leg E3 shows the factor 2 is needed for every D <= 9.
   Outcome: the mathematics of the caveat holds for D <= 6 (indeed D <= 9), but
   the author program does not witness D = 1 -- see Finding 1.
8. **(g) evidence teeth (planted controls).** Twelve variants of `main.py` in
   `work/mutants/`, each run with `--quick`:
   - M1 child formula shifted (drops v_0): exit 1 (formula, self-loop, cousin
     formula legs fail).
   - M2 eps parity swapped: exit 1 (formula, rotation, self-loop, cousin legs).
   - M4 cycle multiplier 4 -> 2: exit 1 (both cycle legs).
   - M5 J(D) one level too coarse: exit 1 (sufficiency leg fails; the witness
     leg then raises `TypeError` on a fractional modulus, still nonzero exit).
   - M6 J(D) one level too fine: exit 1 (only the witness leg fails, showing
     that leg has teeth of its own).
   - M7 O-test residue 4 -> 2: exit 1 (sufficiency leg).
   - M8 valuation identity off by one: exit 1.
   - M9 rotation check constant 4 -> 3: exit 1.
   - M10 equidistribution window 2*3^h (a false statement): exit 1.
   - M11 conjugation sign: exit 1.
   - M3 cycle multiplier 4 -> 10: exit 0. Not a valid negative control: x ->
     10x + 1 is also a single 3^h-cycle (10 == 1 mod 3 with unit constant), so
     the checker is right to pass it.
   - M12 brute force accepting even v: exit 0. Expected: no admissible k ever
     yields an even v, which is the proof's oddness claim confirmed from the
     other side.
   The brute-force k bound: for k_max = 20 the admissible k are exactly eps,
   eps + 2, ..., <= 20 and the count formula `(k_max - eps)//2 + 1` matches
   (both parities give 10), so the comparison is exact over its range. Every
   leg has an input that makes it fail; none reads a cache. Outcome: the
   harness could not pass while clauses (0)-(4) or the tested finite parts of
   (R) were false in the ways planted.
9. **(h) cousin mirror.** The remark is not a statement clause; no step of
   (0)-(4) or (R) refers to it. Its own arithmetic (eps_- = 1 resp. 2,
   w_{t+1} = 4 w_t - 1, sigma_-(-z) = -sigma(z) exactly) checks out but carries
   no weight. Outcome: no substitution for a main step.
10. **Premise use vs. premise statement.** The proof uses from L12 exactly:
    preimages of x are {2x}, plus (x-1)/3 iff x == 4 (mod 6), the latter odd
    and positive; odd nodes never branch. All are in L12's frozen statement.
    Leg E4/E5 confirm the rule against direct inversion for x < 10^5. L13 is
    not used. Outcome: no over-consumption.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present; every clause is exact and
  proved for all u, t, h, D, m.
- induction presupposing termination: not present; the inductions are on
  |w| <= D and on v_3(N), both finite.
- probabilistic or averaging heuristics as proofs: not applicable; none used.
- circular use of a statement equivalent to the claim: not present; (0)-(4)
  rest on the defining equation, (R) on L12 and the invariant.
- exceptional sets dropped: not present; the u = 1 self-loop is stated in the
  convention and handled by the evidence.
- finite verification cited as more than base-case coverage: sufficiency in (R)
  is proved for all D and the finite legs are stated as evidence; minimality
  is explicitly limited to machine-witnessed small D. One coverage inaccuracy
  at D = 1 (Finding 1), not an overreach of mathematical scope.
- relaxed or averaged system standing in for the objects: not applicable.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: not
  present; (4)'s "uniformly in u and t" is proved for all u, t from (3); (R)'s
  modulus is proved for all D by the bookkeeping, not sampled.
- Extremal claims in the claim's own units: the minimality sentence is
  checked in its own coordinates (moduli 2*3^j, typed word sets), by the
  author for D = 2..6 and by this review for D = 1..9.
- Consequence sentences are claim surfaces: each parenthetical checked
  separately (admissible-k sentence; "child list is the sigma-orbit";
  "zero-error ... uniformly"; "Sufficiency is proved; minimality ...
  machine-witnessed for D <= 6"). All hold except the D = 1 coverage word in
  the last (Finding 1).
- Carry hypotheses actually used: not applicable; no boundedness or
  realizability hypothesis is needed.
- A composition inherits its unproved premises: the one consumed premise, L12,
  stands proved at tier 1 in the frozen standing rows; nothing consumed from
  it exceeds its statement.
- Reproducibility notes are claims: rerun verbatim in both modes; 15 checks,
  exit 0, timings and bounds as documented. Holds.
- Verifier quotations are claims: outside the reviewer's subject (card
  standing text excluded); for the grader.
- Verdict words spelled in full: this report writes refutation-failed in full.
- Certified-bracket functions fail loudly: not applicable (exact integer
  arithmetic, no caps except explicit finite bounds).
- A harness leg with no failing input is decoration: every leg was shown to
  fail on a planted input (attack 8).
- A gate that reads caches: not applicable; `main.py` recomputes every check.
- Collatz-specific 2-adic conjugacy misuse: not applicable; all statements are
  about integers and exact residues mod 3^h, with no shift-space transport.

The two neighboring disciplines: no statistical inference is made (correlated
samples not applicable); each computational leg's coverage matches its label
(bounds are printed in each check name and confirmed against the code).

## (c) Weakest steps, re-derived

1. **The O-count bound in (R).** Let w be admissible over m, |w| <= D - 1,
   x_w even. If w is nonempty its last edge is E, because an O-edge from
   x = 6j + 4 lands on 2j + 1, odd. Any O in w is followed (if anything) by E,
   because its endpoint is odd and odd nodes have only the E-preimage 2x
   (L12 (A); directly, an odd x is not 4 mod 6). So the O positions are
   pairwise non-adjacent inside the first |w| - 1 positions, and at most
   ceil((|w| - 1)/2) of them fit. With |w| <= D - 1 this is at most
   ceil((D - 2)/2); for D = 2a it is a - 1 = floor((2a - 1)/2), for D = 2a + 1
   it is a = floor(2a/2). Both equal J(D) - 1. Hence e(w) = J - b(w) >= 1 and
   x_w == x'_w (mod 6) is available for the test. The bound is attained (OEOE
   at D = 5), so the modulus cannot be lowered by this argument, matching the
   witnesses.
2. **The "if" direction of the order argument in (3).** If 3^h | N then
   v_3(N) >= h so v_3(4^N - 1) >= h + 1, i.e. 3^{h+1} | 4^N - 1. Then
   4^N x - x = (4^N - 1) x is divisible by 3^{h+1}, and (4^N - 1)/3 is
   divisible by 3^h. So sigma^N(x) - x == 0 (mod 3^h) for all x. Together with
   the "only if" direction from x = 0 the order is exactly 3^h; the lcm of
   the cycle lengths (all powers of 3 dividing 3^h) is their maximum, so a
   3^h-cycle exists and exhausts Z/3^h.
3. **Oddness of every parameterized child in (1).** With 2^k u == 1 (mod 3)
   and 2^k u even, the Chinese remainder theorem gives 2^k u == 4 (mod 6), so
   2^k u - 1 == 3 (mod 6), which is 3 times a number == 1 (mod 2). Hence
   v = (2^k u - 1)/3 is odd; and it is >= 1 since 2^k u - 1 >= 1 and v is an
   integer. So no admissible k is lost to a parity or positivity condition,
   which is why the child set is exactly the arithmetic progression of k.

## (d) Strongest attack

The strongest attack was on (R): try to build m == m' (mod 2*3^{J(D)}) with
different depth-D shapes, by an implementation that shares nothing with the
author's beyond the definition of C. `independent_leg.py` inverts C directly
(accepting a candidate preimage only if C maps it back), collects typed path
words, and compares every m <= 30 * 2*3^J with its class representative for
D <= 9, then 20000 random m < 10^12 for D <= 10. No pair was found. The attack
failed because the proof's invariant is tight in exactly the way the search
probes: the O-count bound is attained (b = J - 1 at even-endpoint words of
length D - 1) and the one remaining level 2*3^1 = 6 is precisely what the
O-test needs; the witness pairs at 2*3^{J-1} for every D = 1..9 show no slack
exists to exploit on the other side. The mutant M5 (J one level too coarse)
fails the author's own sufficiency leg, confirming the evidence would have
caught a wrong J.

## Findings

1. **Coverage word at D = 1 in the minimality sentence.** Severity: minor.
   Load-bearing: no. The statement says minimality in the 2*3^j scale "is
   machine-witnessed for D <= 6", but the frozen `main.py` witness loop is
   `for depth in range(2, 7)` and `_index.md` and the proof's caveat both say
   D = 2..6; the author program produces no D = 1 witness. The mathematical
   fact is true and trivial (m = 2 and m = 4 agree mod 2*3^0 = 2 and have
   depth-1 shapes {E} and {E, O}); this review's leg E2 witnesses D = 1
   through D = 9. Repair is one token either way: extend the loop to
   `range(1, 7)` or write "2 <= D <= 6" in the statement. I do not treat this
   as refuting the mathematical statement; I record it because
   harness-coverage sentences are auditable claims.
2. **L13 over-declared.** Severity: informational. Load-bearing: no. No
   statement sentence or proof step consumes L13; `depends_on` could drop it
   or the card could say why it is listed. Not a defect under the contract.
3. **"Rooted tree" at m in {1, 2, 4} is the unfolding.** Severity:
   informational. Load-bearing: no. For m = 4 the value 4 recurs along
   4 -> 1 -> 2 -> 4 in the backward direction, so the "tree" as a set of
   integers has a cycle; the proof and evidence define the shape as the set of
   typed path words, which is a tree for every m and makes (R) well-defined.
   The statement's wording is compatible with that reading.
4. **Author witness leg fails noisily under a wrong J.** Severity:
   informational. Load-bearing: no. With J(D) lowered by one, D = 1 gives a
   fractional coarse modulus and the leg raises `TypeError` rather than
   printing FAIL; the exit code is still nonzero. Only reachable by mutation.

No finding is load-bearing; none is a mathematical error, counterexample, or
unproved load-bearing step.

## (e) Dependencies

Dependency reading used: the frozen `standing_rows.md` as of 2026-09-18.

- **L12** (preimage characterization): status proved, tier 1, no stale mark in
  the frozen row. Consumed by (R) only (main sentence and consequence (A)).
  Load-bearing for (R); passes (e) at the frozen reading.
- **L13** (ancestry graph structure): status proved, tier 1, no stale mark.
  Declared, not consumed by any statement or proof sentence; not an (e)
  citation on the proof's validity.
- No batch-internal citations. No tier-0 load-bearing citation. The live
  ledger at verdict filing was outside my read set; the grader must confirm
  L12's row carries no `stale` mark at filing.

## Verdict

**refutation-failed.** Clauses (0), (1), (2), (3), (4) and (R) survive
re-derivation and counterexample search; the convention at u = 1 is consistent
with the definition; the single consumed premise is used within its statement
and stands at tier 1 in the frozen rows; the evidence reruns green in both
modes and every leg fails on a planted input. The one surviving discrepancy
(Finding 1) is a coverage word about the author program at D = 1, whose
mathematical content is true and independently witnessed here.

## Limitations

- The card's statement field path is inferred from sibling `name:` fields;
  `statement.md` names only "L14 statement field".
- The phrase "pruned (Syracuse) backward tree" in the convention paragraph is
  not defined in the extraction; I read it as the tree of odd v with
  odd part of 3v + 1 equal to u, under which the sentence is correct (v = u
  only at u = 1).
- L36, named in the convention paragraph as a consumer, was not read; nothing
  in the subject depends on it.
- L12 is taken at its recorded tier-1 standing; its proof was not reviewed
  here. The live standing at filing was not in my read set.
- All computational attacks are finite: D <= 9 exhaustive over 30 periods,
  D <= 10 random to 10^12, h <= 12 (cycles) and h <= 19 (orders), N <= 200000,
  v <= 10^6 (forward parameterization). The general clauses rest on the
  re-derived proofs, not on these ranges.
- The reviewer's independent code was written in a scratch folder outside
  the repository; filing it under the claim's `evidence/verify/` is the
  integrator's step, not mine.

## Independence facts

Fresh context; commissioned assignment only. Read only the extraction folder,
`tools/` (the harness and dyadic modules and package listings), and the law
pages `wiki/verification.md` and `wiki/anatomy.md` Tiers in the read-only
checkout of the repository as it stood on 2026-09-18. No messages received or
sent; no delegation; no tree search; no card, research page,
`evidence/verify/`, review or grade opened. Nothing under the checkout or
extraction was modified. Reviewer: fresh-context session, Claude Fable 5.1.
