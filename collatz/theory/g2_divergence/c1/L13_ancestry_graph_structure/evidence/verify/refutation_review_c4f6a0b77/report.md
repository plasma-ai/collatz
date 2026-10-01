---
name: theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review_c4f6a0b77/report
title: L13 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L13 at revision c4f6a0b77 by a
  fresh-context session (Claude Fable 5.1): fourteen attacks on the cycle
  uniqueness, the tree decomposition and attachment at 4 via 8, the ray
  equality and count identity above 3-multiples and the orbit of 3, with a
  forward-orbit leg structurally different from the author's backward BFS
  and five planted controls on the author evidence; verdict
  refutation-failed, six findings, none a defect of the statement or its
  proof.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-09-18T13:40:00Z
---

# L13 whole-claim refutation-charge review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1.
- **Charge:** refutation. Whole-claim review of L13 (ancestry graph
  structure): the statement field, the proof, and the author evidence.
- **Frozen subject revision:** `c4f6a0b77`
  (`c4f6a0b771395d71e2b878808c0170387a44842f`). A read-only worktree of
  that revision resolves `HEAD` to this commit with a clean working tree;
  the extraction says it was cut at this revision.
- **Extraction folder read:** a frozen extraction folder in scratch, not
  filed, containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L12_statement.md`,
  `standing_rows.md`.
- **Repository-relative paths the extraction names** (wiki names under the
  `collatz/` root, as `_proof.md`, `evidence/_index.md` and
  `standing_rows.md` write them):
  - statement field of the card
    `theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`
    (status `proved`, tier 0, `depends_on: ['L12']`; conventions carried in
    the statement field; no separate Conventions paragraph was found by
    heading);
  - proof `theory/g2_divergence/c1/L13_ancestry_graph_structure/_proof.md`;
  - evidence `theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/_index.md`
    and `.../evidence/main.py`;
  - premise statement field of
    `theory/g2_divergence/c1/L12_preimage_characterization/_index.md`;
  - the L12 and L13 rows of `collatz/standing.md`.
- **Exact claim scope and convention:** the whole statement field of L13,
  clauses (a)-(d), under the map convention `[map: C]` with
  C(n) = n/2 (n even), 3n+1 (n odd) on Z_{>=1}, and
  Anc(1) = { n : C^k(n) = 1 for some k >= 0 }. The proof's "Cousin mirror"
  paragraph is not part of the statement field and is not part of the
  verdict; it was checked and is reported under Attack 13.
- **Read set (everything opened):** the six extraction files above;
  `tools/__init__.py`, `tools/core/maps.py`, `tools/core/orbits.py`,
  `tools/core/harness.py` (the modules that define `Checker`, `c_step`,
  `evidence_parser`, `orbit_until`, which `main.py` imports); the whole of
  `wiki/verification.md`; the heading list of `wiki/anatomy.md` and its
  `## Tiers` section only. A file listing of `tools/` (names only) was
  taken to locate those four modules.
- **Not read:** the L13 card `_index.md` itself, any other card, any
  research page, any `evidence/verify/` folder, any review or grade, the
  live `collatz/lemmas.md`, any other `tools/` module. No search of the
  tree was run.
- **Independent reasoning and code:** the mathematical re-derivations are in
  parts (c) and (d) below. Reviewer code and control mutations are filed in
  this folder,
  `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review_c4f6a0b77/`:
  `independent.py` (standard library only; rerun `python3 independent.py`
  from this folder, exit 0 = all reviewer attacks pass, ~3 s),
  `ctrl1_count.py`, `ctrl2_residue.py`, `ctrl3_pred.py`, `ctrl4_map.py`,
  `ctrl4b_map_capped.py` (planted-control copies of the author's `main.py`;
  rerun each with
  `PYTHONPATH=<repository root> python3 <file> --quick`). They were written
  in a review scratch folder (its `work/` sub-folder, whose files sit flat
  here); `independent.py` is the leg preserved under the claim's
  `evidence/verify/`.

## (a) Restatement

Let C be the charter map on the positive integers and Anc(1) the set of
positive integers whose forward C-orbit reaches 1 after zero or more steps.

- (a) Exactly one C-periodic orbit meets Anc(1), namely the cycle
  1 -> 4 -> 2 -> 1, and its least period is 3.
- (b) C restricted to Anc(1) is a surjection of Anc(1) onto itself. The
  functional graph (vertices Anc(1), one out-edge n -> C(n)) is the 3-cycle
  on {1, 2, 4} with pairwise disjoint trees hanging off cycle nodes. The
  only cycle node that has a preimage outside the cycle is 4, and that
  preimage is 8. Hence Anc(1) is the union of {1, 2, 4} and Tree(8), where
  Tree(8) is the set of n whose C-orbit (including n itself) contains 8.
- (c) For every positive multiple m of 3, the set of C-ancestors of m (all n
  with C^k(n) = m for some k >= 0, including m) is exactly
  { 2^k m : k >= 0 }; and for every real x >= m, the number of ancestors of
  m that are <= x is floor(log_2(x/m)) + 1, with log_2 the floor logarithm
  (so the outer floor is redundant but harmless).
- (d) 3 is in Anc(1).

Convention: `[map: C]`, the charter map, not the Terras or Syracuse map.
Ancestry is reflexive (k >= 0), which is fixed by the Anc(1) definition and
by the "+1" in the count; see Finding 5.

## Attacks run

1. **(a) uniqueness re-derived.** A periodic orbit P meeting Anc(1) at x is
   the forward orbit of x; since C^k(x) = 1 for some k, 1 lies in P; the
   forward orbit of 1 is {1, 4, 2}; so P = {1, 4, 2}. Exact period 3 since
   C(1) = 4 and C^2(1) = 2 are not 1. Outcome: holds. (Note the argument
   uses only the definition of Anc(1) and determinism of forward orbits; it
   does not need a cycle census.)
2. **(b) invariance and "onto".** C(n) in Anc(1) for n in Anc(1) (drop one
   step; for n = 1, C(1) = 4 reaches 1). Surjectivity: for n in Anc(1), 2n
   is even, C(2n) = n, and 2n reaches 1 through n. Outcome: holds; the
   argument comes from the definition of Anc(1), not from any folklore
   about functional graphs.
3. **(b) tree decomposition in the infinite functional graph.** I checked
   the caution the proof raises. In a functional graph every undirected
   cycle is a directed cycle (each of its k edges is the unique out-edge of
   a distinct one of its k vertices, otherwise some vertex has out-degree
   2). So by (a) the only cycle in the graph on Anc(1) is {1, 2, 4}. For a
   cycle node c let T_c be the set of n whose orbit first meets the cycle
   at c; every n in Anc(1) belongs to exactly one T_c because it reaches 1
   in finitely many steps and therefore reaches the cycle in finitely many
   steps. Each T_c is connected (all its nodes have a finite path to c) and
   acyclic (no undirected cycle other than the 3-cycle exists), so it is a
   tree, possibly infinite, rooted at c; distinct T_c are disjoint by the
   first-hit definition. A Z-chain cannot occur because every node has a
   finite path to the cycle. Outcome: holds.
4. **Attachment analysis at 1, 2, 4.** By the L12 formula: pred(1) = {2}
   (1 is 1 mod 6), pred(2) = {4} (2 mod 6), pred(4) = {8, 1} (4 mod 6, odd
   preimage (4-1)/3 = 1, a cycle node). So T_1 = {1}, T_2 = {2},
   T_4 = {4} u Tree(8) and Anc(1) = {1, 2, 4} u Tree(8); Tree(8) is inside
   Anc(1) because 8 -> 4 -> 2 -> 1, and disjoint from the cycle because the
   orbit of 1 is {1, 4, 2}. Independent brute force (`independent.py` A2):
   for every n <= 10^5 outside {1, 2, 4}, the (predecessor, first cycle
   node) pair at cycle entry is (8, 4) and 8 lies on the orbit. Outcome:
   holds.
5. **(c) ray equality, residue argument.** L12 gives an odd preimage only at
   nodes that are 4 mod 6, hence 1 mod 3. If 3 | m then every 2^k m is
   0 mod 3, so no ray node has an odd preimage and its only preimage is
   2^{k+1} m. Induction on backward depth d: the depth-0 ancestor is m; a
   depth-d ancestor is a preimage of a depth-(d-1) ancestor, which lies on
   the ray by induction, so it is the next ray element. Conversely each
   2^k m reaches m by k halvings. Outcome: holds. The induction is on the
   finite backward depth of a given ancestor, not on termination of
   anything, so it does not presuppose the conclusion.
6. **(c) forward-route reproduction leg (structurally different from the
   author's backward BFS).** `independent.py` A3 computes, for each multiple
   of 3 up to 300 and each n <= 20000, whether the actual forward C-orbit of
   n passes through m (paths are allowed to exceed 20000; no ceiling
   truncation, no use of the L12 formula), and compares the ancestor set
   with the doubling ray. Outcome: equal in every case. This route cannot
   share a bug with the author's leg: the author's leg computes preimages
   from the L12 closed form and never applies the map; mine applies the map
   and never uses the closed form.
7. **(c) count identity at the boundaries.** At x = 2^k m the count is k+1
   and floor(log_2(2^k)) + 1 = k+1. At x = 2^k m - 1 (or any real just below
   2^k m) the count is k and floor(log_2(x/m)) = k-1, giving k. At x = m the
   count is 1. `independent.py` A3 probes x = 2^k m, 2^k m +- 1 and random
   real x in [m, 2^K m] for every m tested, and A5 checks that
   floor(log_2(floor(x/m))) = floor(log_2(x/m)) for integers x >= m (the
   author's program uses the integer-division form). Outcome: holds.
8. **(d) direct computation.** 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1.
   Outcome: holds.
9. **Cycle census (not needed by the proof, run as a sanity attack on (a)).**
   `independent.py` A1: the only cycle reached from any n <= 10^5 is
   {1, 2, 4}. Outcome: consistent.
10. **Premise L12: statement re-derived and consumption bounded.** L12's
    first sentence re-derived by hand (even preimage 2m always; odd preimage
    n = (m-1)/3 needs m = 1 mod 3 and (m-1)/3 odd, i.e. m = 4 mod 6, and
    then n >= 1 since m >= 4) and by brute force for m <= 30000
    (`independent.py` A4). The L13 proof uses only that first sentence and
    its immediate consequence "odd preimage only when m = 4 mod 6"; it does
    not use L12's parts (A) or (B). L12's statement field mentions nothing
    about Anc(1), cycles, trees or L13; it is a closed-form preimage
    characterization, so L12 consumes nothing from L13 at the statement
    level (its proof and `depends_on` were not in my read set; see
    Limitations). Outcome: L12 is used within its statement.
11. **Evidence rerun.** `cd <extraction>/evidence && PYTHONPATH=<worktree>
    python3 main.py --quick`: exit 0, `ALL CHECKS PASS (12 checks)`.
    Without `--quick`: exit 0, 12 checks, wall time 0.14 s on this machine.
    The program checks: (a) the 3-cycle and exact period; (b) the three
    preimage sets from the L12 closed form and a sweep that every n <= 2000
    (200 quick) reaching 1 outside {1, 2, 4} passes through 8 (cap
    exhaustion counted as failure); (c) for each multiple of 3 below 1000
    (100 quick), the backward BFS on the L12 closed form cut at 10^6 (10^4
    quick) equals the doubling ray, and the count of ray elements <= x
    equals floor(log_2(x//m)) + 1 at x in {m, 2m, 3m+1, X/2, X}; (d) the
    orbit of 3 verbatim; and the cousin blocks (same ray checks under 3n-1;
    the 3n-1 cycles through 1, 5, 17 with exact periods 2, 5, 18). The
    imports are `Checker`, `c_step`, `evidence_parser`, `orbit_until` from
    `tools`; `c_step` is the generalized charter step with a positivity
    check, `orbit_until` returns `None` at cap exhaustion. Outcome: green;
    the checks match the evidence index's description.
12. **Planted controls (could the harness pass while the claim is false?).**
    - `ctrl1_count.py`: count formula changed to `+ 2`. Both count legs
      FAIL, exit 1.
    - `ctrl2_residue.py`: branching residue changed to 0 mod 6. The pred
      leg and both ray legs FAIL, exit 1.
    - `ctrl3_pred.py`: expected pred(2) changed to {1, 4}. The pred leg
      FAILS, exit 1.
    - `ctrl4_map.py`: `c_step` monkey-patched to 3n+3 on the odd branch.
      The program HANGS in `check_membership_of_three` (the
      `while orbit_of_3[-1] != 1` loop has no cap; under 3n+3, 3 -> 12 ->
      6 -> 3 cycles forever). Located by a faulthandler traceback after
      15 s. See Finding 1.
    - `ctrl4b_map_capped.py`: the same with a 1000-step cap on that loop.
      Six legs FAIL, exit 1: (a) cycle, (b) sweep, (d) orbit of 3, and the
      three cousin cycles. The four (c) legs still pass, because they
      derive preimages from the L12 closed form and never call the map. See
      Finding 2.
    Outcome: every leg has a failing input except that a false (d) produces
    a hang rather than a FAIL.
13. **Cousin mirror paragraph (outside the statement; checked for
    accuracy).** Odd preimage under 3n-1 needs (m+1)/3 odd, i.e. m = 2 mod
    6, hence 2 mod 3; the ray argument transfers. The three 3n-1 cycles and
    their periods (2, 5, 18) check by hand; the 18-cycle through 17 has the
    seven odd values listed. Outcome: accurate; not part of the verdict.
14. **Statement edge cases.** x real versus integer (both fine); x = m; the
    redundant outer floor; m = 3 (ray 3, 6, 12, ...; pred(3) = {6} since 3
    is odd and 3 mod 6); m not in Anc(1) (clause (c) does not need m in
    Anc(1)); "disjoint trees" with two of the three trees trivial. Outcome:
    no defect; two clarity notes (Findings 5 and 6).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every quantifier is exact
  and proved for all m, x, n. Pass.
- induction that presupposes termination: not present. The only induction
  ((c)) is on the finite backward depth of a given ancestor; the finiteness
  used in (b) is the definition of Anc(1), not an assumed termination of
  arbitrary orbits. Pass.
- probabilistic or averaging heuristics as proofs: not present. Pass.
- circular use of a statement equivalent to the claim: not present. The
  proof uses L12 (preimage formula) and the definition of Anc(1). Pass.
- exceptional sets dropped from density arguments: inapplicable (no
  density argument). Pass.
- finite verification cited as more than base-case coverage: not present.
  The evidence is described as corroboration; the proof carries the
  infinite case; the sweep to 2000 is not cited as proof of anything. Pass.
- convergence of a relaxed or averaged system standing in for the actual
  objects: inapplicable. Pass.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class classification). Pass.
- Uniformity over an infinite family from finitely many instances: not
  present; the constants in (c) are explicit in m and proved for every m.
  Pass.
- Extremal claims audited in the claim's own units: the count identity is
  an exact equality, checked in its own units (exact integer counts against
  the exact floor-log) in Attack 7. Pass.
- Consequence sentences are claim surfaces: the "so Anc(1) = {1,2,4} u
  Tree(8)" consequence in (b) and the "every C-ancestor of m is 2^k m"
  consequence in (c) were attacked separately (Attacks 4, 5, 6). Pass.
- Carry hypotheses actually used: the only hypotheses are 3 | m and x >= m,
  both stated. Pass.
- A composition inherits its unproved premises: the single premise L12 is
  consumed within its statement and stands at tier 1. Pass.
- Reproducibility notes are claims: the rerun line runs verbatim and
  reports 12/12 checks in both modes; the harness-coverage sentences in
  `evidence/_index.md` match the code. The stated full runtime "~2 s" was
  0.14 s here; an over-estimate, not a coverage mismatch (Finding 4). Pass.
- Verifier quotations are claims: outside the reviewer's subject (card
  standing text excluded); nothing in the extraction quotes a verifier.
  Inapplicable.
- Verdict words spelled in full: this report writes refutation-failed in
  full. Pass.
- Certified-bracket functions fail loudly: the (d) leg iterates without a
  cap and hangs on a false input instead of failing (Finding 1). The sweep
  leg is capped and treats exhaustion as failure. Finding filed; not
  load-bearing, since the mathematics of (d) is a 7-step computation.
- A harness leg with no failing input is decoration: every leg has a
  failing input (Attack 12), with the (d) hang caveat above. Pass with
  Finding 1.
- A gate that reads caches: the program recomputes everything on each run;
  no cached bytes are read. Pass.

Collatz-specific:

- 2-adic conjugacy misuse: inapplicable; no 2-adic or shift-space argument
  is used, all objects are integer orbits. Pass.

Neighboring disciplines: no statistical inference is made (correlated
samples inapplicable). Coverage matching: the proof covers the infinite
statement; the evidence is finite corroboration and is presented as such
(Findings 2 and 3 describe exactly what the (c) legs cover).

## (c) Weakest steps, re-derived

1. **(b), trees in an infinite functional graph.** The step "every non-cycle
   node has a finite path to the cycle, so the components off the cycle are
   trees" needs two facts I supplied in Attack 3: undirected cycles in a
   functional graph are directed cycles (so acyclicity off {1,2,4} follows
   from (a)), and the first-hit partition into T_1, T_2, T_4 is a partition
   of Anc(1) because reaching 1 in finitely many steps means reaching the
   cycle in finitely many steps. The proof states the second and leaves the
   first implicit; it is elementary and true, so the gap is expository, not
   a defect.
2. **(c), the backward induction.** The claim "every ancestor of m lies on
   the ray" is an induction on the depth of the ancestor: depth 0 is m; a
   depth-d ancestor is a preimage of a depth-(d-1) ancestor 2^k m, which by
   L12 has the single preimage 2^{k+1} m because 2^k m is 0 mod 3 and so
   not 4 mod 6. Every ancestor has a finite depth by definition (C^k(n) = m
   for some finite k). Sound.
3. **(a), uniqueness.** "A point lies on only one periodic orbit" is just
   that a periodic orbit is the forward orbit of any of its points and
   forward orbits are determined. The proof's phrase "P is the orbit of 1"
   is the whole argument. Sound.

## (d) Strongest attack

The strongest attack was on (c) by a structurally different route: compute
the ancestors of every 3-multiple m <= 300 among n <= 20000 by running the
actual forward map on n (paths free to exceed the bound), never using the
L12 closed form, and compare with the doubling ray and the count identity at
every 2^k m, 2^k m +- 1 and random real x (Attacks 6-7). The author's
backward BFS on the closed form could not detect a wrong closed form (as
`ctrl4b` shows, a wrong map leaves the (c) legs green), so this was the
route most likely to expose a residue-argument error or an off-by-one in
the count. It found none: the forward ancestor sets equal the rays in all
100 cases and the count identity holds at every probe, and the hand
re-derivation (Attack 5) shows why: a ray node is 0 mod 3, an odd preimage
requires 1 mod 3.

The second-strongest attack was on (b)'s decomposition in an infinite
functional graph (the proof itself flags the false folklore). It failed
because the definition of Anc(1) supplies the finite path to the cycle for
every node and (a) supplies acyclicity off the cycle; the missing lemma
(undirected cycles are directed) is elementary.

## Findings

1. **Severity low; not load-bearing.** `evidence/main.py`,
   `check_membership_of_three`: the loop `while orbit_of_3[-1] != 1:` has
   no step cap. If clause (d) were false the program would hang instead of
   reporting FAIL and exiting 1 (witness: `work/ctrl4_map.py` with the odd
   branch planted as 3n+3 hangs at that line; faulthandler traceback after
   15 s). The checklist's fail-loudly rule asks for a cap with exhaustion
   reported as failure, e.g. via `orbit_until(3, lambda v: v == 1,
   step=c_step, max_steps=...)` as the sweep leg already does. The
   mathematics of (d) is unaffected (a 7-step computation).
2. **Informational; not load-bearing.** The four (c) legs (both maps)
   compute preimages from the L12 closed form and never apply the map, so
   they verify a consequence of the premise's formula, not the map itself;
   a wrong map passes them (`work/ctrl4b_map_capped.py`). This is
   acceptable because L12 is a tier-1 premise, but the evidence index's
   phrase "backward BFS" should be read as "BFS on the L12 formula". The
   reviewer's forward-route leg (`work/independent.py` A3) covers the gap.
3. **Informational; not load-bearing.** In `check_ray_equality` the count
   leg counts the constructed `ray`, not the BFS `tree`, so it tests the
   arithmetic identity conditional on the ray leg passing (both are
   asserted, so the pair is sound). Also, the BFS cut at the ceiling X
   explores only nodes <= X, so what it certifies is "no ray node <= X has
   an odd preimage", which is the finite instance of the proof's key lemma
   rather than "no ancestor <= X lies off the ray" (an ancestor whose path
   exceeds X would not be seen). For this claim the two coincide by the
   proof, and the forward leg confirms it.
4. **Trivial; not load-bearing.** The docstring and evidence index state the
   full run takes "~2 s"; it took 0.14 s here (12 checks, exit 0). An
   over-estimate, not a coverage mismatch.
5. **Clarity; not load-bearing.** The statement does not define
   "C-ancestor" or "passes through". Both must be read reflexively (k >= 0:
   m is its own ancestor, 8 is in Tree(8)); the statement's own Anc(1)
   definition (k >= 0) and the "+1" in the count fix this reading, and the
   corpus `tools` convention agrees ("an orbit includes its start"). Under
   a strict reading the count would be floor(log_2(x/m)) and 8 would be
   missing from Tree(8), so the statement is correct exactly under the
   reflexive convention it implies. Spelling it out would remove the
   ambiguity.
6. **Clarity; not load-bearing.** "disjoint trees attached to it" (plural)
   describes a graph with exactly one nontrivial tree (rooted at 4 through
   8) and two trivial ones (the cycle nodes 1 and 2 alone). True as a
   degenerate case; the sentence that follows makes the structure exact.

No finding is a mathematical defect in the statement or the proof.

## (e) Dependencies

- **L12** (preimage characterization), cited at five sites in the proof (the
  opening convention paragraph, (b) surjectivity, (b) attachment analysis,
  (c) odd-preimage residue, and the cousin paragraph): `standing_rows.md`
  at c4f6a0b77 reads `proved`, tier **1**, with an empty trailing column
  (no `standing: stale` mark visible in the supplied row). The proof uses
  only L12's first sentence (the preimage set formula) and nothing beyond
  what that sentence states. L12's statement field is a self-contained
  closed form and mentions nothing from L13.
- No other claim is cited in the statement, proof or evidence; the
  `depends_on` list `['L12']` matches the citations found in the frozen
  bytes.
- Dependency reading used: the frozen standing rows at c4f6a0b77. The live
  ledger at verdict filing was outside my read set (Limitation 1); the
  grader should confirm L12's live standing is still tier >= 1 and not
  stale before applying this verdict.

## Verdict

**refutation-failed.** The statement field of L13 at c4f6a0b77, clauses
(a)-(d) under the `[map: C]` convention, survives every attack above. The
proof is complete at every load-bearing step; its single premise L12 is
used within its statement and stands at tier 1 in the frozen rows. The
author evidence reruns green (exit 0, 12 checks, quick and full) and every
leg has a failing input, with one evidence-hygiene finding (Finding 1: a
false (d) would hang rather than fail) that does not touch the mathematics.

## Limitations

1. I could not read the live `collatz/lemmas.md` or `collatz/standing.md`
   at verdict filing (outside the read set). The dependency reading is the
   frozen `standing_rows.md` at c4f6a0b77.
2. I saw only L12's statement field, not its proof or `depends_on`; "L12
   consumes nothing from L13" is verified at the statement level only.
3. The card's conventions paragraph was reported by the extraction as
   "(none found by heading)"; I relied on the conventions carried inside
   the statement field.
4. The repository-relative paths are given as the extraction files name
   them (wiki names under the `collatz/` root); I did not search the tree
   to confirm the on-disk paths.
5. Brute-force ranges are finite (cycles from n <= 10^5; forward ancestors
   for m <= 300, n <= 20000; L12 formula for m <= 30000). The infinite
   statement rests on the hand re-derivations in (c) and Attacks 1-8.
6. The runtime figure in Finding 4 is from one machine.

## Independence

- Fresh-context session; role and model only: reviewer, Claude Fable 5.1.
  Not the author of L13 or L12 and no prior context on either.
- Allowed material: the extraction folder, `tools/` in the read-only
  worktree, and the two law pages. Actually read: the six extraction files;
  `tools/__init__.py`, `tools/core/maps.py`, `tools/core/orbits.py`,
  `tools/core/harness.py`; all of `wiki/verification.md`; the heading list
  and `## Tiers` section of `wiki/anatomy.md`. Nothing else was opened; no
  tree search was run (one `find tools -type f` name listing to locate the
  imported modules, plus `git rev-parse HEAD` and `git status` to confirm
  the frozen revision).
- The frozen subject stayed unchanged: the worktree's `HEAD` is
  `c4f6a0b771395d71e2b878808c0170387a44842f` with a clean status, and the
  extraction files are the bytes reviewed.
- No messages were received from any agent or person during the review;
  no work was delegated; no excluded content reached this context.
- Writes were confined to the review scratch folder. Nothing under the
  review worktree or the main checkout was created, edited or deleted.
