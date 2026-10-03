---
name: theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review/report
title: L25 whole-claim review (refutation charge)
desc: |
  Refutation-charge whole-claim review of L25 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the step-fusing identities,
  both strong inductions and the micro-claim v(n) <= k re-derived, the
  corollary's two L24 instantiations attacked, a counterexample search to
  10^6 by a structurally different route and six planted controls against
  the author evidence; verdict refutation-failed, six findings, none
  load-bearing, part (e) under both readings of L24.
tags: []
sources: []
created: 2026-09-18T05:00:00Z
updated: 2026-09-18T05:00:00Z
---

# L25 whole-claim review (refutation charge)

***

Verdict: **refutation-failed** (the claimed proof of the whole statement field
survived the commissioned attacks). Part (e) has two readings; see (e).

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; no authorship or collaboration on L25 or L24; no messages received
  during the review; no delegation; read set as listed below and nothing else.
- Frozen subject: the paths named below as of 2026-09-18 (read in a read-only
  worktree of the repository as it stood on that date).
- Extraction folder read: a frozen extraction folder in scratch outside the
  repository (not filed), containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L24_statement.md`,
  `standing_rows.md`.
- Repository-relative paths the extraction was taken from, as the files name
  them (front-matter `name:` under `collatz/`, evidence paths beside the proof):
  - claim statement field: the `statement:` field of
    `collatz/theory/spine_potential/L25_reaching_one_equivalence/_index.md`
    (extracted as `statement.md`; the card's own Standing/Status/History text
    and front-matter tier were not supplied and were not read);
  - proof: `collatz/theory/spine_potential/L25_reaching_one_equivalence/_proof.md`;
  - evidence: `collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/_index.md`
    and `.../evidence/main.py`;
  - premise statement field: the `statement:` field of
    `collatz/theory/spine_potential/L24_windowed_descent_schema/_index.md`
    (extracted as `premises/L24_statement.md`);
  - standing rows: the L24 and L25 rows of `collatz/standing.md` as of
    2026-09-18 (extracted as `standing_rows.md`).
- Frozen subject unchanged: the blob ids of `_proof.md`, `evidence/_index.md`
  and `evidence/main.py` in the tree as it stood on 2026-09-18 equal
  `git hash-object` of the extraction copies (MATCH for all three; only blob
  ids were compared, no worktree content of the claim was opened).
  `statement.md` and `standing_rows.md` are synthesized cuts and cannot be
  blob-compared; they are taken as supplied.
- Exact claim scope and convention: the whole statement field of L25 (the
  three-way equivalence for every integer n >= 1 and the certificate-transfer
  corollary), with C, T, Syr, v and odd(n) as defined in that field (restated
  in (a)).
- Law pages read: `wiki/verification.md` (whole page) and `wiki/anatomy.md`
  section `## Tiers` (lines 280-322) in a read-only worktree of that
  revision.
- Not read: the L25 card file, the L24 card file or proof, any other card,
  research page, `evidence/verify/` folder, review, grade, the live ledger
  `collatz/lemmas.md`/`collatz/standing.md`, and `tools/` (the evidence imports
  only `sys`, so no `tools/` definition was needed). No tree search was run;
  the only worktree commands were `git rev-parse HEAD`, `git status`,
  `git ls-tree` on the named paths, and `sed`/`cat`/`grep -n '^##'` on the two
  law pages.
- Reviewer code and rerun instructions (written in scratch at review time and
  filed beside this report under
  `collatz/theory/spine_potential/L25_reaching_one_equivalence/evidence/verify/refutation_review/`,
  from which the lines below run):
  - `independent_leg.py` (standard library only):
    `python3 independent_leg.py 1000000` -> exit 0, `independent leg: PASS for
    n <= 1000000`, 35.8 s. Log: `independent_leg_1e6.log`.
  - `planted_controls.py`: `python3 planted_controls.py <extraction>/evidence/main.py`
    -> six mutation controls, outcomes in `planted_controls.log`.
  - Author evidence rerun line, verbatim from the assignment (from the
    extraction's `evidence/`):
    `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py`
    -> exit 0 (full, BOUND = 200000, 3.4 s); with `--quick` -> exit 0
    (BOUND = 20000, 0.36 s). Python 3.13.12.

## Independence

- Separation from authorship: the reviewer is a fresh-context session given
  only this assignment; it did not write, edit or discuss L25, L24, their
  proofs or evidence before or during the review.
- Allowed material: the extraction folder, `wiki/verification.md`,
  `wiki/anatomy.md` 'Tiers', and `tools/` (not needed, not opened).
  Actually read: the six extraction files and the two law pages as stated
  above.
- Frozen subject stayed unchanged: the commit resolves; the three committed
  files in the extraction match the commit's blobs (see Subject). The
  extraction was not edited; a `__pycache__` directory that my import-based
  planted-control driver created inside the extraction's `evidence/` was
  removed afterwards; `_index.md` and `main.py` there are untouched.
- Excluded communication or search exposure: none. No messages were received;
  no search over the tree was run; no `evidence/verify/`, review, grade, card
  or research page was opened.
- Assignment content received beyond the extraction: the task text named the
  attack surfaces and the evidence rerun line and said that L24 "is reviewed in
  the same wave" with a pending grade. No mathematical content about L24's
  proof or its review was received.

## Attacks run (name -> outcome)

1. Re-derivation of the step-fusing identities (T = C on evens, T = C.C on
   odds, T^i(n) = (3n+1)/2^i for 1 <= i <= v(n) with the parity pattern,
   Syr = T^v, odd = T^{v2}) by hand -> all hold; see (c).
2. Attack on the two strong inductions ((i)=>(ii), (ii)=>(iii)): checked that
   the induction variable k is the step count supplied by the hypothesis, that
   every appeal to the hypothesis is at a strictly smaller k with a start in
   Z_{>=1}, and that no termination is presupposed -> no defect; see (b)
   'induction that presupposes termination' and (c).
3. Attack on the micro-claim v(n) <= k (odd n, T^k(n) = 1, k >= 1): re-derived
   (if 1 <= k < v then T^k(n) = (3n+1)/2^k, and this equals 1 only if
   3n+1 = 2^k, forcing v = k); checked its boundary is sharp by computation
   (control E: at i = v the value is 1 for n = 1; control F: for n = 5 with
   n = 1 excluded, so the restriction i < v is exactly what is needed);
   checked the guard at n = 1: k = 0 fails (v(1) = 2 > 0), every k >= 1 with
   T^k(1) = 1 is even and >= 2 = v(1) -> no defect. Noted that either guard
   (n != 1 or k >= 1) alone suffices; see Finding 3.
4. Attack on the odd(n) normalization for even n: odd(n/2) = odd(n) since
   v2(n/2) = v2(n) - 1; checked computationally for all even n <= 10^6 ->
   holds.
5. Attack on Syr invariance in the corollary: Syr(n) = (3n+1)/2^{v2(3n+1)} is
   odd and >= 1 for every odd n >= 1 (3n+1 >= 4 is even, and the full 2-part is
   removed), Syr(1) = 1; so odd Z_{>=1} is a Syr-invariant set containing
   t = 1, and T is a self-map of Z_{>=1} (n/2 >= 1 for even n >= 2,
   (3n+1)/2 >= 2 for odd n) -> L24's typing hypotheses F : S -> S, t in S are
   met for both instances; see Finding 4 on the parenthetical.
6. Attack on the corollary's quantifier: L24's conclusion is 'for every n in S
   there is k >= 0 with F^k(n) = t'. For S = Z_{>=1} this is (ii) for every
   n >= 1; for S = odd Z_{>=1} it is (iii) for every n >= 1 because odd(n) is
   in S. The equivalence then gives (i) for every n >= 1, which is exactly
   'every C-orbit on Z_{>=1} reaches 1' (k >= 0, including the start) -> no
   quantifier gap; the corollary uses only L24's conclusion and typing, not
   more than its statement states.
7. Reading robustness: 'orbit contains 1' with k >= 0 vs. k >= 1 changes
   nothing: for n != 1 the readings agree, and at n = 1 all three orbits
   contain 1 after a positive number of steps as well (C: 1,4,2,1; T: 1,2,1;
   Syr: 1,1) -> the equivalence is true under both readings.
8. Counterexample search by a structurally different route
   (`independent_leg.py`, bound 10^6, bit-trick valuations, explicit orbit
   lists): T-orbit subset of C-orbit; Syr-orbit(odd n) subset of T-orbit; the
   explicit index map T^j(n) = C^{i_j}(n) with i_{j+1} = i_j + 1 or + 2 by
   parity; step-count arithmetic kT = v2(n) + sum of v over the Syr-orbit
   before 1 and kC = kT + #(odd T-terms before 1); v(n) <= kT(n) for odd n;
   odd(T(n)) = odd(n) on evens; Syr-orbit stays in odd Z_{>=1}; UNKNOWN
   horizon exhaustion fails loudly -> PASS, 0 UNKNOWN, exit 0.
9. Evidence audit: rerun of the verbatim line in both modes (exit 0; runtimes
   3.4 s / 0.36 s match the docstring's ~4 s / ~0.4 s); reading of what each
   leg checks; planted controls A-F (Finding 2 and (b) 'harness leg with no
   failing input').
10. Checklist pass over all canonical modes and named patterns -> see (b).

## (a) Restatement

Let C(n) = n/2 for even n and 3n+1 for odd n; T(n) = n/2 for even n and
(3n+1)/2 for odd n. For odd n let v(n) = v2(3n+1) (the exact power of 2
dividing 3n+1) and Syr(n) = (3n+1)/2^{v(n)}, an odd positive integer. For
n >= 1 let odd(n) = n/2^{v2(n)}, the odd part. An F-orbit of n is
{F^k(n) : k >= 0}, including n itself.

Claim: for every integer n >= 1, the following three statements are
equivalent: (i) some C^k(n) equals 1; (ii) some T^k(n) equals 1; (iii) some
Syr^k(odd(n)) equals 1 (k >= 0 in each).

Corollary (certificate transfer): suppose a triple (W, Phi, m) satisfies the
hypothesis of L24 with (S, F, t) = (Z_{>=1}, T, 1), or with
(S, F, t) = (odd Z_{>=1}, Syr, 1), that is: (W, <) is a well-founded strict
partial order, Phi : S \ {1} -> W, m : S \ {1} -> Z_{>=1}, and for every
n in S \ {1} either 1 is among F(n), ..., F^{m(n)}(n), or F^{m(n)}(n) != 1 and
Phi(F^{m(n)}(n)) < Phi(n). Then for every n >= 1 some C^k(n) equals 1. The
corollary is conditional; its antecedent (existence of such a certificate) is
assumed, not asserted.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": absent. Every quantifier is
  pointwise ('for every integer n >= 1'); no density language appears.
- induction that presupposes termination: absent. Both strong inductions are
  on the finite k supplied by the hypothesis (C^k(n) = 1, resp. T^k(n) = 1);
  each inductive appeal is at k-1, k-2 or k-v with v >= 1, all >= 0 and
  strictly less than k, and the start stays in Z_{>=1}. The two inclusion
  directions are plain inductions on the step index j and assume nothing about
  reaching 1.
- probabilistic or averaging heuristics presented as proofs: absent.
- circular use of a statement equivalent to the claim: absent. The
  equivalences are proved from the map definitions; the corollary cites L24,
  an abstract schema not equivalent to L25.
- exceptional sets dropped from density arguments: inapplicable (no density
  argument).
- finite verification cited as more than base-case coverage: absent. The
  proof is complete without the evidence; `_proof.md` Remark 2 and
  `evidence/_index.md` present `main.py` as a check 'to its bound' with
  'honest horizons'. The finite range plays no role in the argument.
- convergence of a relaxed or averaged system standing in for the actual
  objects: absent. All objects are the integer maps C, T, Syr on Z_{>=1}.
- (Collatz-specific) 2-adic conjugacy misuse: inapplicable; no shift or 2-adic
  extension appears.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class classification is made; the corollary transports a
  certificate's *conclusion*, via a proved equivalence, not a class label).
- Uniformity over an infinite family from finitely many instances:
  inapplicable (no constants or bounds are claimed).
- Extremal claims audited in the claim's own units: inapplicable (no
  sharpness or inf/sup sentence).
- Consequence sentences are claim surfaces: applied. The corollary was
  attacked separately (attacks 5, 6). It is correctly stated as a conditional
  and correctly derived from L24's conclusion plus (ii)=>(i) and
  (iii)=>(ii)=>(i). The phrase 'the charter conjecture' appears only in
  `_proof.md`, not in the statement field.
- Carry hypotheses actually used by a quantified argument: satisfied. The
  corollary states its hypothesis ('satisfies the hypothesis of L24 for ...')
  and the instance triples; nothing else is used.
- A composition inherits its unproved premises: applied. The corollary
  inherits L24 as a premise; L24 stands at tier 0 in the frozen rows. This
  is reported under (e), not as a proof defect: the corollary's derivation
  from L24's statement is complete.
- Reproducibility notes are claims: checked. `_index.md` says 'Run
  `python3 main.py` (or `--quick`); exit 0 = green' and the docstring gives
  bounds 200000 / 20000 and runtimes ~4 s / ~0.4 s. Rerun verbatim: exit 0 in
  both modes; bounds printed as stated; runtimes 3.4 s / 0.36 s. No mismatch.
- Verifier quotations are claims: outside the reviewer's subject (the card's
  standing text was not supplied); the evidence index carries no
  review-recounting sentence. Left to the grader.
- Verdict words spelled in full: this report writes refutation-failed in
  full.
- Certified-bracket functions fail loudly: inapplicable to numerics; the
  analogous horizon cap in `reaches_one` returns None (UNKNOWN) on exhaustion
  and `check_agreement` fails on any None (confirmed by control C; control D
  shows a dishonest cap would pass, so the honesty is load-bearing for that
  leg).
- A harness leg with no failing input is decoration: partially applies to
  `check_agreement`. Failing inputs exist under a false model of the maps
  (control C: the 3n-1 system yields 3361 UNKNOWNs at bound 5000) and would
  exist if any n <= BOUND failed to reach 1 under one map. But under the
  correct maps the leg cannot fail at any bound within the verified Collatz
  range, and it never tests the *equivalence* structure (inclusions, step
  fusion along orbits). It is supporting, not load-bearing; the proof does
  not rest on it. Finding 2.
- A gate that reads caches instead of re-running is defective: absent.
  `main.py` recomputes everything from n = 1 each run; no cached summary is
  parsed.

Neighboring disciplines: no statistical inference occurs; the evidence
coverage matches its stated scope (identities and micro-claim exhaustively to
BOUND, reach-1 witness to BOUND within horizon 5000), and the proof's coverage
(all n >= 1) rests on the argument alone.

## (c) Weakest steps, re-derived

1. **Micro-claim in (ii)=>(iii)** (odd n, T^k(n) = 1, k >= 1; show
   v := v2(3n+1) <= k). Suppose v > k. Then 1 <= k <= v-1. By the fusing
   identity, T^k(n) = (3n+1)/2^k (the first step is the odd rule; each of the
   next k-1 steps halves an even number since (3n+1)/2^i is even for i < v).
   If (3n+1)/2^k = 1 then 3n+1 = 2^k, so v2(3n+1) = k, i.e. v = k,
   contradicting v > k. Hence T^k(n) != 1, contradicting the hypothesis. So
   v <= k. The hypothesis k >= 1 is used exactly to place k inside [1, v-1];
   for odd n != 1 it is automatic (T^0(n) = n != 1), and at n = 1 it is what
   excludes the false instance k = 0 (v(1) = 2). Then Syr(n) = T^v(n),
   T^{k-v}(Syr(n)) = T^k(n) = 1, and k - v in [0, k-1], so the induction
   hypothesis applies to the odd start Syr(n) >= 1, whose odd part is itself.
   The proof's text matches this derivation.

2. **The odd case of (i)=>(ii)** (odd n != 1 with C^k(n) = 1, k >= 1; show
   k >= 2 and C^{k-2}(T(n)) = 1). n odd and n != 1 gives n >= 3, so
   C(n) = 3n+1 >= 10, so k = 1 is impossible; hence k >= 2. T(n) = (3n+1)/2 =
   C(C(n)) because C(n) is even. Then C^{k-2}(T(n)) = C^{k-2}(C^2(n)) =
   C^k(n) = 1, and k-2 >= 0 is strictly below k. The even case uses
   T(n) = C(n) and k-1. The base k = 0 gives n = 1 = T^0(n). Correct.

3. **The corollary's two instantiations of L24.** (Z_{>=1}, T, 1): T maps
   Z_{>=1} to itself (n/2 >= 1 for even n >= 2; (3n+1)/2 >= 2 for odd n >= 1)
   and 1 is in Z_{>=1}; L24's conclusion is 'for every n >= 1 some
   T^k(n) = 1', i.e. (ii) for all n, hence (i) for all n by (ii)=>(i).
   (odd Z_{>=1}, Syr, 1): Syr maps odd positive integers to odd positive
   integers (the full 2-part of 3n+1 >= 4 is divided out) and Syr(1) = 1, so 1
   is in the set and the set is invariant; L24's conclusion is 'for every odd
   m >= 1 some Syr^k(m) = 1'; for arbitrary n >= 1 apply it to m = odd(n) to
   get (iii), hence (ii) then (i). Only L24's conclusion and its typing
   requirements are used. Correct.

## (d) Strongest attack

The strongest attack aimed at the one non-trivial step, the micro-claim
v(n) <= k, through two routes: (1) finding an odd n and a step count k >= 1
with T^k(n) = 1 and k < v(n), which would make the reduction 'T^{k-v}(Syr(n))
= 1' meaningless (negative exponent) and break the induction; (2) probing the
boundary to see whether the proof's inequality was off by one. Route (1):
the fusing identity forces T^k(n) = (3n+1)/2^k for k in [1, v-1], and that
value is 1 only when 3n+1 is the power 2^k, which pins v to k; no
counterexample can exist, and the independent leg found none for odd
n <= 10^6 (it compared v(n) with the *minimal* T step count, a different
observable from the author's direct arithmetic check). Route (2): the
boundary is sharp exactly at i = v, where (3n+1)/2^v = 1 for n = 1, 5, 21, ...
(controls E and F); the proof restricts to i < v, so the sharp boundary is
respected. The attack failed because the identity T^i(n) = (3n+1)/2^i on
1 <= i <= v is exact and the 2-adic valuation argument leaves no room: the
value 1 has valuation 0 and can only appear when the full 2-part is
exhausted.

A secondary attack tried to open a gap between L24's conclusion and the
corollary's quantifier (some reading of 'every C-orbit on Z_{>=1}' stronger
than 'for every n >= 1 the C-orbit of n contains 1', or a start-inclusion
mismatch k >= 0 vs. k >= 1). Both readings coincide here (attack 7), and
L24's 'k >= 0' matches the statement's 'contains 1'. The attack failed.

## (e) Dependencies

Premises consumed by the frozen proof, from `standing_rows.md` as of 2026-09-18:

| id | standing (frozen rows) | consumed by | load-bearing? |
|---|---|---|---|
| L24 | status proved, tier 0, no stale mark shown in the row | corollary (certificate transfer) only | yes, for the corollary; no, for the three equivalences (proved on the page from the map definitions) |

`depends_on` is `['L24']`, and the proof cites no other claim. The three
equivalences cite nothing.

- **Current ledger reading (L24 at tier 0):** the three equivalences pass (e)
  (no premise). The corollary rests on a tier-0 load-bearing citation, which
  fails (e) under the contract ('A tier-0 load-bearing citation fails the
  audit'). The corollary's *derivation* from L24's statement is complete and
  uses nothing beyond L24's statement; its antecedent is an explicit
  hypothesis and is assumed, not certified.
- **Prospective reading (L24's pending grade accepted, tier >= 1, no stale
  mark):** the whole statement field passes (e).

The reviewer could not read the live ledger at filing (outside the read
set); the reading above is the frozen rows plus the assignment's statement
that L24 is under review in the same wave. The grader should apply the
reading warranted at integration.

## Findings

1. **No mathematical defect found** in the statement field or in the proof of
   the three equivalences and the corollary. Severity: none. Load-bearing:
   n/a.
2. **The reach-1 witness leg (`check_agreement`) does not test the
   equivalence.** It verifies that each of C, T and Syr(odd(n)) reaches 1 for
   n <= BOUND within horizon 5000. Under the correct maps it has no failing
   input at any bound inside the verified Collatz range; it would fail only
   under a wrong implementation of a map or a false model (control C), and
   its teeth are exactly the honest UNKNOWN verdict (control D). It never
   checks the inclusions T-orbit(n) within C-orbit(n), Syr-orbit(odd n)
   within T-orbit(n), or the step-count relations that the proof actually
   asserts. Severity: minor. Load-bearing: no (the proof is complete without
   the evidence; `check_fusing` and `check_microclaim` do test the proof's
   identities exhaustively to BOUND). Suggested strengthening, if the author
   wishes: add the orbit-inclusion and step-count checks of
   `independent_leg.py`, filed beside this report.
3. **Remark 2's guard phrasing is looser than needed.** It states the
   micro-claim for 'odd n != 1 with T^k(n) = 1 and k >= 1' and says 'the guard
   is needed: at n = 1, k = 0 the claim fails'. Either condition alone excludes
   that instance (for odd n != 1, T^0(n) = n != 1 makes k >= 1 automatic; for
   k >= 1 the argument works at n = 1 too, where T^k(1) = 1 forces k even
   >= 2 = v(1)). The proof body itself handles n = 1 first and then uses only
   k >= 1, which is correct. Severity: cosmetic. Load-bearing: no.
4. **The corollary's parenthetical 'noting Syr(1) = 1 keeps the space
   invariant' under-justifies the invariance.** odd Z_{>=1} is Syr-invariant
   because Syr(n) is odd and >= 1 for every odd n >= 1 by construction;
   Syr(1) = 1 is true and shows t = 1 lies in the space and is fixed, but is
   not what makes the space invariant. The typing hypotheses of L24 are met
   either way. Severity: cosmetic. Load-bearing: no.
5. **`evidence/_index.md` carries a placeholder description**: the line
   `[[...evidence/main.py|main.py]]: ...` ends in a literal ellipsis instead
   of a description. Severity: cosmetic (documentation). Load-bearing: no.
   Not verified whether the corpus tooling fills or lints such lines (outside
   the read set).
6. **Dependency standing.** L24 is tier 0 in the frozen rows and is
   load-bearing for the corollary. Severity: contract (e) under the current
   reading; resolved under the prospective reading. Load-bearing: yes, for
   the corollary only. See (e).

## Verdict

**refutation-failed.** No counterexample, no unproved load-bearing step, and
no checklist failure was found in the frozen statement field or its proof.
The corollary's validity as a *derivation* is complete; its standing under
part (e) depends on L24's reading as recorded above.

## Limitations

- Read set was the extraction, `wiki/verification.md` and the 'Tiers'
  section of `wiki/anatomy.md`; `tools/` was not opened because `main.py`
  imports only `sys`. The evidence-contract section of `wiki/anatomy.md`
  (`## Evidence`), which the verification page references for coverage
  matching, was outside the commissioned read set and was not read; coverage
  was judged from the verification page's text alone.
- The live ledger at filing was not read; (e) uses the frozen
  `standing_rows.md` as of 2026-09-18 and the assignment's note that L24's
  grade is pending. Whether L24's row carries a `standing: stale` mark in the
  full ledger is not visible in the supplied row (the row shows status
  `proved`, tier `0`).
- `statement.md` and `standing_rows.md` are synthesized cuts; their fidelity
  to the card and to `collatz/standing.md` as of 2026-09-18 is taken on the
  assignment's word (the three committed files were blob-matched).
- L24's own truth was not audited (outside subject); a one-line sanity
  reading of its statement (well-founded induction on Phi over windows) raised
  no concern, but this is not a review of L24.
- Computation covers n <= 10^6 (reviewer) and n <= 2*10^5 (author). The
  claim's coverage of all n >= 1 rests on the proof, not on these runs.
- At review time the reviewer code lived in scratch, not under
  `evidence/verify/`; it is filed beside this report in the folder the
  Subject block names. The independent leg is standard library only and
  reruns as documented above.

## Independence facts (summary)

Fresh context; role and model only (fresh-context session, Claude Fable 5.1);
read only the extraction, the two law pages named above, and no `tools/`
content (not needed); no messages received; no delegation; no tree search;
the frozen subject of 2026-09-18 resolved and its three committed files match
the extraction; the extraction was left as supplied (a transient
`__pycache__` created by my import-based control driver was removed).
