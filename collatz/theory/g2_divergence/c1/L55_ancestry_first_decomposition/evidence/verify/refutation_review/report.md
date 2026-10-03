---
name: theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/report
title: 'L55 ancestry first decomposition: refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L55 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the five clauses, the meta
  clause and the 3n - 1 mirror restated and re-derived, ten independent
  legs (membership by Brent cycle detection, the counting identity at every
  x in [1, 5000], the backward tree tested forward, the residual set
  equality) and seven planted controls on the author evidence; verdict
  refutation-failed, four findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# L55 ancestry first decomposition: refutation-charge whole-claim review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; the assignment text was the only input; no messages, no delegation,
  no reading outside the commissioned set (details under Independence).
- Frozen subject: the paths named below as of 2026-09-18 (read in the
  read-only worktree, which held the repository as it stood on that date and
  whose `tools/` has no diff against it).
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L12_statement.md`, `premises/L13_statement.md`,
  `standing_rows.md`.
- Repository-relative paths the extraction was taken from, as the files name
  them (wiki root `collatz/`):
  `theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index.md`
  (statement field, Conventions paragraph and the "Honesty: what this claim
  does not say" paragraph only),
  `theory/g2_divergence/c1/L55_ancestry_first_decomposition/_proof.md`,
  `theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/_index.md`
  (one paragraph about `verify/` removed),
  `theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/main.py`;
  premise statement fields of
  `theory/g2_divergence/c1/L12_preimage_characterization/_index.md` and
  `theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`; the two
  premise rows of `collatz/standing.md`.
- Law pages read in a read-only worktree of the repository as it stood
  on 2026-09-18: `wiki/verification.md` (whole page), `wiki/anatomy.md`
  lines 275-330 (the Tiers section with a few lines either side).
- Shared package read (the evidence imports it): `tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/dyadic.py` (`odd_part`, `v2`),
  `tools/core/harness.py` (`Checker`, `evidence_parser`). Module names were
  listed with `ls tools` and `ls tools/core`; no other module was opened.
- Not read: the L55 card outside the extracted paragraphs (Standing, Status,
  History, Roadmap, front-matter tier), any other card, any research page, any
  `evidence/verify/` folder, any review or grade, the ledger, and no tree
  search was run.
- Claim scope and convention: as restated in (a) below; the convention names
  the charter map C in-statement, takes the backward tree and preimage
  structure from L12/L13, uses the ray partition of Z+ over odd parts, and
  computes floor(log_2 -) exactly via bit lengths. The appended scope paragraph
  disclaims any density statement.
- Reviewer code and rerun instructions: `attacks.py` in this folder
  (`collatz/theory/g2_divergence/c1/L55_ancestry_first_decomposition/evidence/verify/refutation_review/`;
  `python3 attacks.py 5000` runs every leg including the quadratic ones,
  1.7 s; `python3 attacks.py 60000 fast` runs the linear legs at 60000, 31 s;
  exit 0 = no refutation) and `planted_controls.sh` beside it (writes seven
  mutated copies of the author's `main.py` under `mut/` beside it and runs
  each in `--quick` mode; every mutant must exit nonzero). Logs:
  `attacks_5000.log`, `attacks_60000_fast.log`, `planted_controls.log`, in
  the same folder. The reviewer code imports nothing from `tools/` (its own
  `v2` and odd part) and uses no third-party packages. Python 3.13.12.

## Independence

- Separation from authorship: this session did not write any part of L55, its
  proof, or its evidence, and had no prior contact with the corpus.
- Allowed and actually read: exactly the extraction folder, the two law pages
  named above, and the four `tools/` files named above. Two git plumbing calls
  were made in the worktree to confirm the frozen revision
  (`git cat-file -t`, `git log -1 --format='%H %s'`, and `git diff --stat`
  of `tools/` against the frozen tree); `git log -1` printed the
  commit's subject line ("File seven accepted reviews and repair L330's
  statement display"), which does not concern L55 and carried no mathematical
  content. The reviewer's starting context also listed five recent commit
  subjects; none concern L55.
- Frozen subject unchanged: the commit resolves; the extraction's file names
  and page names match the paths above; `tools/` at HEAD equals `tools/` as
  of 2026-09-18.
- No excluded communication or search exposure occurred. No message was
  received from any agent after the assignment. No delegation.

## Evidence rerun

Rerun line, verbatim as commissioned, from the extraction's `evidence/`
folder with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH=<worktree>` (the
read-only worktree of the repository as it stood on 2026-09-18; from a
clone, the repository root):

- `python3 main.py --quick`: exit 0, `ALL CHECKS PASS (14 checks)`, 0.21 s
  wall (range 4000). The index says ~0.15 s; consistent within machine
  variation.
- `python3 main.py`: exit 0, `ALL CHECKS PASS (14 checks)`, 3.16 s wall
  (range 200000). The index says ~3.5 s; consistent.

What the program checks (read from the code, not the docstring): for each of
the two maps (C with sign +1 and branch class 4; Cm with sign -1 and branch
class 2) it builds a membership table by forward orbit iteration with a
per-orbit `seen` set, a shortcut through already-decided values, and a
100000-step cap that raises `RuntimeError` on exhaustion; then eight checks per
map: (b) the odd-preimage formula `y = (x - sign)/3` yields an odd positive
integer iff `x % 6 == branch_class`, and `step(y) == x` when it does, for every
x in range; (a) `anc[n] == anc[odd_part(n)]` for every n in range; (c) the
ray-sum identity at five x values (`LIMIT//8, LIMIT//3, LIMIT//2, LIMIT-1,
LIMIT`) with the floor-log as `bit_length() - 1`; (d) for every 3-multiple n
in range, `n >> i` is divisible by 3 for `i <= v2(n)`, the landing
`3*odd_part(n) + sign` lies in the stated unit class, and the walk from the
landing to 1 or to a revisit never meets a 3-multiple; (d) pointwise unit
closure `step(u) % 3 != 0` for every unit u in range; (e)
`anc[n] == member(3*odd_part(n) + sign)` for every 3-multiple n in range, the
landing membership decided by bounded iteration with table shortcut. Then two
cousin-only checks: 5 and 17 lie on Cm-cycles avoiding 1, and the cousin
nonmember count in range is positive. Total 14 checks.

## (a) Restatement

Let C(n) = n/2 for even n and 3n + 1 for odd n on Z+ = {1, 2, ...}. Anc(1) is
the set of n whose C-orbit reaches 1 after k >= 0 steps (so 1 in Anc(1)).
oddpart(n) = n / 2^{v_2(n)}. R(m) = {2^k m : k >= 0}. Units = {n : 3 does not
divide n}.

(a) For every n in Z+, n in Anc(1) iff oddpart(n) in Anc(1). Hence Anc(1) is
the disjoint union, over its odd members m, of the entire rays R(m).

(b) For every x in Z+, x has an odd C-preimage iff x == 4 (mod 6); such x
are == 1 (mod 3). Hence every node with two C-preimages is a unit, and for
every m with 3 | m the set of all C-ancestors of m (including m) is exactly
R(m).

(c) For every integer x >= 1,
#{n <= x : 3 | n, n in Anc(1)} = sum over odd m <= x with 3 | m and m in
Anc(1) of (floor(log_2(floor(x/m))) + 1), as an equality of integers.

(d) For every n with 3 | n and a = v_2(n): C^i(n) == 0 (mod 3) for
0 <= i <= a; C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3); and C^i(n) is a unit
for every i >= a + 1. Equivalently, {i >= 0 : 3 | C^i(n)} = {0, ..., a}.

(e) For every n with 3 | n: n in Anc(1) iff 3 oddpart(n) + 1 in Anc(1).
Hence Anc(1) = Z+ iff Units is a subset of Anc(1). The residual Z+ \ Anc(1),
if nonempty, is the disjoint union of the entire rays R(m) over odd m not in
Anc(1), and its 3-multiple part is the set of 3-multiples n whose landing unit
3 oddpart(n) + 1 lies in its unit part.

Meta-clause: each clause is an identity or an equivalence with nothing
discarded. Mirror clause: with Cm(n) = n/2 (even), 3n - 1 (odd), every clause
holds with Anc_Cm(1) in place of Anc(1), 3 oddpart(n) - 1 == 2 (mod 3) as the
landing unit, == 2 (mod 6) as the odd-preimage criterion, and units Cm-closed.
The scope paragraph asserts no density statement.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. No clause is a density or
  almost-all statement; the scope paragraph disclaims density explicitly.
- Induction that presupposes termination: not present. The (b) induction runs
  on backward depth k and never assumes an orbit terminates; the (d) induction
  runs forward from step a + 1 and needs only unit closure.
- Probabilistic or averaging heuristics as proof: not present.
- Circular use of a statement equivalent to the claim: not present. The
  equivalence in (e) is a conclusion, not a premise; (c) is derived from (a),
  whose proof is direct. (My observation that (c)-at-every-x is logically
  equivalent to (a)-on-3-multiples, below, is a consistency check, not a
  circularity in the proof.)
- Exceptional sets dropped: not present. Every clause was checked to be an
  exact identity or biconditional (attacks A1-A9).
- Finite verification cited as more than base-case coverage: not present. The
  proof is complete for all n and x; the evidence is described as a machine
  check and the proof does not lean on it. The sentence "the machine check
  computes it via bit lengths, exactly" in the proof of (c) is illustrative.
- Convergence of a relaxed or averaged system: inapplicable.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom or
  certificate classes).
- Uniformity over an infinite family from finitely many instances:
  inapplicable; there are no constants or bounds, only exact identities proved
  for every n and x.
- Extremal claims in the claim's own units: inapplicable; no extremum,
  sharpness or attainment sentence.
- Consequence sentences are claim surfaces: each was attacked on its own.
  (a) "consequently Anc(1) is the disjoint union of the full rays": ray
  homogeneity tested to 60000 on both maps (A1). (b) "hence == 1 (mod 3): every
  backward-branching node is a unit": brute-force preimage sets to x = 2500
  (A3). (b) "above any m with 3 | m the backward tree is exactly the ray":
  forward ancestry test for every 3-multiple m <= 60000 (A4). (e) "hence
  Anc(1) = Z+ iff Units subset-of Anc(1)": both truth values compared on
  [1, X] on both maps (both true on C, both false on Cm) (A9). (e) "whose
  3-multiple part is determined by its unit part": made precise and tested on
  the cousin (A8). All hold.
- Carry hypotheses actually used: no hidden hypothesis. The one-step
  equivalence in (e) handles m = 1 explicitly (C(1) = 4 reaches 1; Cm(1) = 2
  reaches 1). The backward-tree identity in (b) implicitly needs 3-multiples to
  be non-periodic, which (d) supplies and A5 confirms.
- A composition inherits its unproved premises: not present. L12 and L13 stand
  at tier 1 and are re-derived inline in any case (see (e) below).
- Reproducibility notes are claims: the rerun line was run verbatim in both
  modes; exit codes, check counts and timings match the index and docstring.
  One harness-coverage sentence in the docstring does not match the code
  (Finding 1).
- Verifier quotations are claims: outside the reviewer's subject (the card's
  standing text was not read); left to the grader.
- Verdict words spelled in full: this report writes refutation-failed in full.
- Certified-bracket functions fail loudly: `membership_table` and `member`
  raise on cap exhaustion; planted control M7 (cap 20) confirmed a
  `RuntimeError` and exit 1 rather than a classification. `is_cm_cycle` has no
  cap; it can only hang, never return a wrong verdict, and it terminates on its
  two fixed inputs (Finding 3, cosmetic).
- A harness leg with no failing input is decoration: each leg was given a
  failing input by mutation (M1-M6). The (a), (c) and (e) legs on the charter
  map cannot fail within the checked range because every n there is a member;
  they gain teeth only on the cousin leg, which is why the mixedness leg
  exists; M3 and M6 showed that removing the cousin's nonmembers fails the
  run (Finding 2, observation).
- A gate that reads caches instead of re-running: not present; `main.py`
  recomputes everything from scratch on every run.

Collatz-specific:

- 2-adic conjugacy misuse: inapplicable; every object is an integer orbit or
  integer count, no shift or 2-adic model appears.

## (c) Weakest steps re-derived

1. The per-ray count in (c). Fix odd m <= x. The elements of R(m) in [1, x]
   are 2^k m with 2^k <= x/m. Because 2^k is an integer, 2^k <= x/m iff
   2^k <= F where F = floor(x/m) >= 1. The set {k >= 0 : 2^k <= F} is
   {0, 1, ..., L} with L = floor(log_2 F), since 2^L <= F < 2^{L+1}; it has
   L + 1 elements, and F.bit_length() = L + 1 for F >= 1. For m > x the
   intersection is empty and the sum correctly omits m. The 3-multiples in
   Anc(1) are exactly the union of the rays over odd 3-multiple members
   (3 | 2^k m iff 3 | m because gcd(3, 2^k) = 1, and (a) gives membership), the
   rays are disjoint by uniqueness of odd parts, so both sides count one finite
   set. Confirmed at every x in [1, 5000] on both maps by explicit ray
   enumeration (A6) and at every power-of-two crossing to 60000 (A7).
   Independent structural check: incrementing x by 1 changes the right side by
   [3 | x and oddpart(x) in Anc(1)] (a new term 2^k m = x appears iff x is a
   3-multiple whose odd part is a member) and the left side by
   [3 | x and x in Anc(1)]; so (c) at every x is exactly (a) restricted to
   3-multiples, in counting form. This is consistent with the meta-clause and
   with the statement's own gloss "both sides count the same disjoint rays".
2. The one-step equivalence in (e) and the residual description. For any n,
   the orbit of n passes through C(n), so C(n) in Anc(1) implies n in Anc(1);
   conversely if C^k(n) = 1 with k >= 1 then C^{k-1}(C(n)) = 1, and if k = 0
   then n = 1 and C(1) = 4 in Anc(1) (mirror: Cm(1) = 2 in Anc_Cm(1)). With
   (a): for 3 | n, n in Anc(1) iff oddpart(n) in Anc(1) iff 3 oddpart(n) + 1 in
   Anc(1), and 3 oddpart(n) + 1 == 1 (mod 3) is a unit. Residual: let U be the
   units in Z+ \ Anc(1) and T the 3-multiples there. Then n in T iff 3 | n and
   3 oddpart(n) + 1 not in Anc(1) iff 3 | n and 3 oddpart(n) + 1 in U (it is a
   unit, so "not in Anc(1)" and "in U" coincide). Ray by ray: for odd m with
   3 | m, R(m) is inside the residual iff 3m + 1 in U; m -> 3m + 1 is a
   function, so the assignment is well defined. Confirmed on the cousin at
   60000: |U| = 26802, |T| = 13487, and T equals the predicted set (A8).
3. The "never returns" half of (d). Even unit u: if 3 | u/2 then 3 | u, so
   u/2 is a unit. Odd unit u: 3u + 1 == 1 (mod 3) (mirror: 3u - 1 == 2
   (mod 3)) regardless of u. So units are closed under one step, hence under
   all steps, and C^{a+1}(n) = 3 oddpart(n) + 1 is a unit because 3 | oddpart(n)
   (3 is odd). For 0 <= i <= a, C^i(n) = n / 2^i is divisible by 3 for the same
   reason, and the i = a case is oddpart(n) itself, odd, so step a + 1 applies
   the odd branch. Confirmed as the set identity {i : 3 | C^i(n)} = [0, a] for
   every 3-multiple n <= 60000 on both maps (A5), including a = 0.

## (d) Strongest attack

The strongest attack was the every-x test of the counting identity (c) on the
cousin map, where membership is genuinely mixed (3361 of 5000 and 40289 of
60000 nonmembers, including odd 3-multiples such as 9 and 21), using a route
disjoint from the author's on every primitive: membership by Brent cycle
detection per orbit with no memo table, the right side by explicit
enumeration of 2^k m <= x with no floor-log, and x running over every integer
in [1, 5000] rather than five samples, so that every crossing of floor(x/m)
past a power of two is hit; then, at 60000, a targeted pass over exactly the
crossing points x = 2^j m and 2^j m - 1 for every odd 3-multiple member m.
It failed to refute: the two sides agree at every x. The difference argument
in (c)1 explains why it must: the identity's increments are exactly (a) on
3-multiples, and (a) was tested ray by ray to 60000.

The second-strongest attack was the forward test of the backward-tree identity
in (b): for every 3-multiple m <= 60000 on both maps, the set of n <= 60000
whose orbit passes through m was computed by following each orbit once, and
compared with {2^k m <= 60000}; the two sets are equal for every m, and no
3-multiple is periodic. Brute-force preimage enumeration for x <= 2500
(all y <= 2x with step(y) = x) reproduced L12's set {2x} plus (x - 1)/3 iff
x == 4 (mod 6) exactly, and the mirror set {2x} plus (x + 1)/3 iff x == 2
(mod 6). These attacks could not have succeeded against a correct claim, and
the claim is correct; the value of running them is that they used none of the
author's code paths.

## (e) Dependencies

Dependency standing read from `standing_rows.md` as of 2026-09-18:

- L12 preimage characterization: status proved, tier 1, no stale mark.
- L13 ancestry graph structure: status proved, tier 1, no stale mark.

Both satisfy the tier >= 1 requirement. Neither is load-bearing: the proof
re-derives the preimage facts inline ("Preimage facts") and the backward-tree
ray identity inline (in (b)), and every re-derivation is complete on its own.
I checked the inline re-derivation against L12's frozen statement: L12 gives
the preimage set {2m}, plus (m - 1)/3 iff m == 4 (mod 6), with (m - 1)/3 odd,
positive and distinct from 2m; the proof's "2x always, plus the odd y =
(x - 1)/3 exactly when x == 4 (mod 6)" agrees, and the distinctness (odd
versus even) is implicit and correct. L13 (c) states the same ray identity
above a 3-multiple and the same count with floor(log_2(x/m)) + 1 for
x >= m, which equals floor(log_2(floor(x/m))) + 1 because 2^k <= x/m iff
2^k <= floor(x/m). The proof uses less than the premises state: L12 (B) and
L13 (a), (b), (d) are unused. No undeclared proof-cited row: the proof cites
only L12 and L13, both in `depends_on`. Dependency reading used: the frozen
standing rows; the live ledger was outside my read set, so the grader should
confirm the two rows are unchanged at filing (Limitation 1).

## Attacks run

Reviewer legs (`attacks.py`, all survived; log files named above):

- A1 (a) ray homogeneity: for every odd m <= X, all 2^k m <= X share m's
  membership; both maps, X = 60000. Survived.
- A2 (a)/(e) edges: 1 and every power of two <= X are members of Anc(1) and
  Anc_Cm(1); the one-step equivalence "n in Anc iff step(n) in Anc" for every
  n <= X including n = 1 (C(1) = 4, Cm(1) = 2), with step(n) decided by a fresh
  orbit; both maps, X = 60000. Survived.
- A3 (b) brute-force preimage sets {y <= 2x : step(y) = x} versus L12's set
  and the mod-6 criteria; branching nodes are units of the stated class; the
  odd preimage is odd and positive; both maps, x <= 2500. Survived.
- A4 (b) forward ancestry: ancestors <= X of every 3-multiple m <= X are
  exactly {2^k m <= X}; both maps, X = 60000. Survived.
- A5 (b)/(d) no 3-multiple <= 60000 is periodic; the set {i : 3 | C^i(n)}
  equals [0, v_2(n)] and C^{v_2(n)+1}(n) = 3 oddpart(n) +- 1 in the stated
  class for every 3-multiple n <= 60000; a = 0 case singled out; pointwise unit
  closure; both maps. Survived.
- A6 (c) the identity at every integer x in [1, 5000] with the right side by
  explicit ray enumeration; both maps. Survived (hand-checked instances on the
  cousin: x = 3, 8, 9, 12, 23, 24 give 1, 2, 2, 3, 4, 5 on both sides; at
  x = 23 the terms are m = 3 -> 3 and m = 15 -> 1 while 9 and 21 are
  nonmembers and contribute nothing).
- A7 (c) the identity at every power-of-two crossing x = 2^j m and 2^j m - 1
  for every odd 3-multiple member m <= 60000, bit-length form; both maps.
  Survived.
- A8 (e) unit reduction with landing membership by a fresh orbit; the residual
  is a union of full rays within [1, X]; its 3-multiple part equals
  {3 | n : 3 oddpart(n) +- 1 not in Anc}; both maps, X = 60000 (cousin:
  |U| = 26802, |T| = 13487). Survived.
- A9 (e) the equivalence's two sides have the same truth value on [1, X]: both
  true on C, both false on Cm. Survived.
- A10 mirror cycles recomputed and hand-verified: 5 -> 14 -> 7 -> 20 -> 10 -> 5
  and 17 -> 50 -> 25 -> 74 -> 37 -> 110 -> 55 -> 164 -> 82 -> 41 -> 122 -> 61
  -> 182 -> 91 -> 272 -> 136 -> 68 -> 34 -> 17 (18 steps); neither contains 1
  or a 3-multiple; {1, 2, 4} contains no 3-multiple. Survived.

Planted controls on the author's program (`planted_controls.sh`, all mutants
exit 1 as required):

- M1 charter branch class 4 -> 2: `[C] (b)` fails.
- M2 ray sum without the + 1: `(c)` fails on both maps.
- M3 cycle-detected orbits classified as members (line 77 `False` -> `True`):
  the cousin mixedness leg fails with 0 nonmembers.
- M4 landing with the wrong sign: `(d)` fails on both maps.
- M5 the (a) leg compared against a wrong odd number: `[Cm] (a)` fails (the
  charter leg cannot fail in range; see Finding 2).
- M6 cousin map replaced by 3n + 1: `[Cm] (b)`, the cycle leg and the
  mixedness leg fail.
- M7 step cap 20: `RuntimeError: orbit of 27 unresolved after 20 steps`,
  exit 1; no classification.

Reading attacks on the statement and proof (no code): each clause and each
consequence sentence was re-derived (section (c) above); the mirror section was
checked line by line (criterion y = (x + 1)/3 odd positive iff x == 2 (mod 6);
Cm-closure of units; landing class 2 (mod 3); (c) and (e) as conditional
identities that hold although Anc_Cm(1) is proper); the Conventions paragraph
and the scope paragraph were checked for overreach (none found).

## Findings

1. Evidence docstring overstates one sub-check. Severity: minor. Load-bearing:
   no. The docstring's item 5 says the program also checks that "on the
   checked ranges Units-membership and full membership agree with the
   equivalence's two sides". No such check exists: the eight `checker.check`
   calls per map are (b), (a), (c), (d) exit, (d) closure and (e) unit
   reduction, plus the two cousin-only checks. The evidence index does not
   make this claim (it lists "the unit reduction" only). The equivalence is a
   one-line consequence and my A9 confirms it on both maps, so the mathematics
   is unaffected; the docstring line should be removed or the check added.
2. Charter-map legs (a), (c), (e) cannot fail within the checked range.
   Severity: observation. Load-bearing: no. Because every n <= 200000 is in
   Anc(1), these legs are tautological on the charter map; their teeth come
   from the cousin leg, where the program checks that nonmembers exist. The
   design is sound and disclosed in the docstring ("genuinely MIXED
   membership"), and M3/M6 show the mixedness leg catches the failure mode. I
   record it so the grader does not read the 14 checks as 14 independent
   tests of the charter map.
3. `is_cm_cycle` has no step cap. Severity: cosmetic. Load-bearing: no. It is
   called on the two fixed inputs 5 and 17 and terminates; a divergent input
   would hang rather than misclassify, so the "fail loudly" rule is not
   violated in effect.
4. The word "verbatim" in the mirror clause. Severity: wording. Load-bearing:
   no. The five clauses hold for Cm after the substitutions the parenthetical
   itself names (landing unit 3 oddpart(n) - 1 == 2 (mod 3), criterion == 2
   (mod 6)); "hence == 1 (mod 3)" in (b) becomes "hence == 2 (mod 3)". Every
   substitution is stated, so a reader can reconstruct the mirror statement
   exactly; no mathematical content is wrong.

No finding is load-bearing. No error, counterexample, unproved load-bearing
step or checklist failure was found.

## Verdict

refutation-failed. The frozen statement of L55 as of 2026-09-18, including
its Conventions paragraph, its scope paragraph and the 3n - 1 mirror
clause, survives every attack above; the proof in `_proof.md` is complete
and self-contained; the evidence reruns green in both modes and has teeth
under mutation.

## Limitations

1. Dependency standing was read from the frozen `standing_rows.md`, not the
   live ledger, which was outside my read set. The grader should confirm the
   L12 and L13 rows (proved, tier 1) at filing.
2. The card path of L55 is inferred from the proof page's back-link
   (`theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index`) and the
   corpus layout stated in the repository instructions; `statement.md` does
   not name it.
3. The finite legs (author's to 200000; mine to 60000 and, for the quadratic
   legs, 5000 and 2500) are corroboration only. The verdict rests on the
   re-derived proof, which covers every n and x.
4. I did not read `evidence/verify/` or any earlier review, so I cannot say
   whether my attack routes are disjoint from a prior cycle's; this report is
   a first-cycle report as commissioned.
5. The grader's checks that lie outside the reviewer's subject (card standing
   text, verifier quotations, front-matter tier) were not performed here.

## Independence facts

- Fresh context: this session started with the assignment text and nothing
  else.
- Read set: only the extraction folder, `wiki/verification.md`,
  `wiki/anatomy.md` (Tiers section) and the four named `tools/` files, all in
  the read-only worktree of the repository as it stood on 2026-09-18. No
  card, research page, `verify/` folder, review or grade was opened; no tree
  search was run.
- No messages were received from or sent to any agent during the review; no
  work was delegated.
- Nothing under the worktree or the repository was created, edited or
  deleted; all reviewer output was written to the review's scratch folder,
  whose files are filed in this folder.
- Reviewer: fresh-context session, Claude Fable 5.1.
