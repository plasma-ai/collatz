---
name: theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review_c4f6a0b77/grade
title: Grade of the L13 refutation-charge review
desc: |
  Grade of the L13 refutation-charge whole-claim review at subject revision
  c4f6a0b77 by a separately spawned fresh-context session (Claude Fable 5.1):
  contract and independence checks (exposures ruled immaterial, an
  attack-route overlap ruled no exposure), hand re-derivations of (a)-(d), a
  third route on the scanned preimage relation, reruns of the author evidence,
  the reviewer's leg and the five plants; grade PASS, verdict
  refutation-failed confirmed, tier 1 accepted with conditions.
tags: []
sources: []
created: 2026-09-18T13:40:00Z
updated: 2026-09-18T13:40:00Z
---

# Grade of the L13 refutation-charge review

***

- **Grader:** separately spawned fresh-context session, Claude Fable 5.1.
  Distinct from the author of L13 and L12 and from the reviewer; given only
  this grading assignment.
- **Report graded:** `report.md` in this folder
  (`collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/refutation_review_c4f6a0b77/report.md`;
  reviewer: fresh-context session, Claude Fable 5.1; charge: refutation;
  verdict **refutation-failed**).
- **Subject:** L13 (ancestry graph structure) frozen at revision
  `c4f6a0b77` (`c4f6a0b771395d71e2b878808c0170387a44842f`), read from a
  read-only worktree of that revision, whose `HEAD` resolves to that commit
  with a clean tree. Repository-relative paths (on disk, under the
  `collatz/` wiki root):
  - `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/_index.md`
    (statement field only, clauses (a)-(d), convention `[map: C]`);
  - `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/_proof.md`;
  - `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/_index.md`;
  - `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/main.py`;
  - premise statement field of
    `collatz/theory/g2_divergence/c1/L12_preimage_characterization/_index.md`;
  - the L12 and L13 rows of `collatz/standing.md` and `collatz/lemmas.md`.
- **Grade: PASS.**
- **Tier asserted: 1.** This is a refutation-charge whole-claim review with
  verdict refutation-failed and grade PASS, so under `wiki/verification.md`
  ("Independence and the assignment", "Grading and claim standing") and
  `wiki/anatomy.md` "Tiers", this PASS is the tier-1 acceptance of L13 at
  `c4f6a0b77`. The card records tier 1 citing this grade and asserts none
  of its own. No tier 2 is in question: L13 has no Lean declaration.

## 1. Contract check

Every required part is present and identifiable; nothing is void.

- **Subject block** (report lines 3-58): reviewer role and model; frozen
  revision as short and full hash with the resolution check; extraction
  folder and its exact contents; repository-relative paths (given as wiki
  names under the `collatz/` root, which resolve on disk with the
  `collatz/` prefix; I resolved every one); exact claim scope and
  convention, with the proof's cousin paragraph explicitly placed outside
  the verdict; read set and not-read list; location of independent code
  with rerun instructions and timing.
- **Attacks** (14, lines 84-204): each with an outcome.
- **(a) Restatement** (lines 60-82): preserves every quantifier and scope
  condition. I re-mapped it clause by clause against the statement field:
  (a) unique periodic orbit meeting Anc(1), exact period 3; (b) onto,
  3-cycle plus disjoint trees, unique attachment at 4 via 8,
  Anc(1) = {1,2,4} u Tree(8) with Tree(8) defined by the orbit passing
  through 8; (c) hypothesis 3 | m, m in Z_{>=1}, conclusion "every
  C-ancestor of m is 2^k m, k >= 0" and the count identity for every real
  x >= m with the integer floor-log; (d) 3 in Anc(1); convention
  `[map: C]`, Anc(1) reflexive (k >= 0). Faithful.
- **(b) Checklist verdicts** (lines 206-271): an explicit verdict on all
  seven canonical failure modes, all twelve named patterns, the
  Collatz-specific 2-adic item, and the two neighboring disciplines.
  Inapplicable modes are marked as such, not skipped.
- **(c) Weakest steps** (lines 273-293): three, re-derived in the
  reviewer's words.
- **(d) Strongest attack** (lines 295-314): named, with why it failed.
- **Numbered findings** (lines 316-360): six, each with severity and
  load-bearing status; none a mathematical defect.
- **(e) Dependencies** (lines 362-378): L12 as the single consumed row,
  its five citation sites, the frozen reading (proved, tier 1, no stale
  mark), the scope of consumption (first sentence only), and an explicit
  request that the grader confirm the live reading.
- **Verdict** (lines 380-388): refutation-failed, spelled in full.
- **Limitations** (lines 390-406): six, concrete.
- **Independence** (lines 408-428): role and model; allowed versus read;
  frozen subject unchanged; no messages, no delegation; writes confined.

## 2. Independence check

- **Read set.** The report discloses everything opened: the six extraction
  files, `tools/__init__.py`, `tools/core/maps.py`, `tools/core/orbits.py`,
  `tools/core/harness.py`, all of `wiki/verification.md`, the heading list
  and `## Tiers` of `wiki/anatomy.md`. The four `tools` modules are the
  ones `main.py` imports (`Checker`, `c_step`, `evidence_parser`,
  `orbit_until`); I confirmed each definition lives where the report says.
  `tools/` and the two law pages are allowed material.
- **Disclosed exposures.** A `find tools -type f` name listing,
  `git rev-parse HEAD`, and `git status`. These carry no mathematical
  content and nothing about L13; immaterial by the content test.
- **Content test.** I read the excluded L13 card body (Significance,
  Sign-blindness, How to verify, Standing, Roadmap) and the L12 card body,
  which the reviewer could not. Nothing in the report could only have come
  from them: every fact the report states about L13's status, tier,
  `depends_on`, the missing Conventions paragraph, and L12's tier traces to
  `statement.md`, `premises/L12_statement.md` or `standing_rows.md` in the
  extraction; the report never mentions L14, L36, the card's Significance
  text, or the unretained earlier review the card's Standing paragraph
  describes. The reviewer's attack routes (forward-orbit ancestor test,
  entry-through-8 sweep, count probes at exact powers, hand check of the
  cousin 17-cycle) overlap in kind with what that Standing paragraph says
  an earlier review did. I considered whether this indicates exposure and
  rule that it does not: these are the natural attacks on this statement
  (the forward scan is the obvious structurally different route to a
  backward BFS; power-of-two boundaries are the obvious count edge cases),
  the reviewer's ranges and parameters differ (n <= 10^5 and m <= 300,
  n <= 20000 versus the card's "to 10^6"), and no phrase is shared.
- **No delegation, nothing received.** Stated; no contrary evidence.
- **Subject unchanged.** I diffed the extraction's `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` against the worktree at
  `c4f6a0b77`: byte-identical. `statement.md` carries the card's statement
  field verbatim and the two standing rows match `collatz/standing.md`.

## 3. Mathematical check (not taken on trust)

**Re-derivations.**

- (c), the load-bearing step. L12's first sentence: pred(x) = {2x} unless
  x == 4 (mod 6), where (x-1)/3 is also a preimage. 4 (mod 6) implies
  1 (mod 3). If 3 | m then every 2^k m is 0 (mod 3), so each ray node has
  the single preimage 2^{k+1} m. Induction on d in C^d(n) = m (d = 0 gives
  n = m; for d >= 1, C(n) is a depth-(d-1) ancestor, hence 2^k m by
  induction, so n = 2^{k+1} m). Conversely 2^k m reaches m by k halvings.
  Count: k >= 0 with 2^k m <= x is k <= log_2(x/m), so
  floor(log_2(x/m)) + 1 values; for real x >= m, with q = x/m and
  k = floor(log_2 q), 2^k <= floor(q) <= q < 2^{k+1}, so the integer
  floor-log of floor(x/m) equals floor(log_2(x/m)), which is the form
  `main.py` computes (`x // m`). The reviewer's Attack 5 and Weakest step 2
  say the same and are correct.
- (b), the decomposition. The reviewer's supplied lemma (an undirected
  cycle in an out-degree-1 graph is a directed cycle) is correct: the k
  edges of a simple undirected k-cycle are out-edges of k distinct cycle
  vertices, so the orientation is consistent around the cycle. With (a),
  the only cycle on Anc(1) is {1,2,4}; the first-hit sets T_1, T_2, T_4
  partition Anc(1) because every element reaches 1, hence the cycle, in
  finitely many steps; each T_c u {c} is connected and acyclic, a rooted
  tree. Attachment by L12: pred(1) = {2}, pred(2) = {4},
  pred(4) = {8, 1}; only 8 is off the cycle, so T_1 = {1}, T_2 = {2},
  T_4 = {4} u Tree(8). The proof states the finite-path fact and leaves
  the undirected-cycle lemma implicit; the reviewer correctly classes this
  as expository, not a defect.
- (a) and (d): checked as the report states; both are immediate.

**Reruns and third route.**

- Author evidence at `c4f6a0b77`,
  `PYTHONPATH=<worktree> python3 main.py --quick` and without the flag:
  exit 0, `ALL CHECKS PASS (12 checks)` both; the full run took 0.15 s
  (the docstring's "~2 s" is an over-estimate, as Finding 4 says).
- Reviewer's leg `work/independent.py`: exit 0, all of A1-A5 pass,
  3.1 s.
- Planted controls: `ctrl1_count`, `ctrl2_residue`, `ctrl3_pred`,
  `ctrl4b_map_capped` each exit 1 with exactly the failing legs the report
  lists (I diffed each against `main.py`; each is a one-site plant as
  described). `ctrl4_map` was killed by an 8 s alarm without exiting,
  confirming the hang of Finding 1 (`while orbit_of_3[-1] != 1` has no
  cap).
- Grader's own route, structurally different from both the author's
  (backward BFS on the L12 closed form) and the reviewer's (forward-orbit
  membership): rebuild pred(v) for v <= X = 200000 by scanning the map C
  itself over n <= 2X, then BFS backward from every 3-multiple m <= 600 on
  that scanned relation restricted to nodes <= X, and compare with the
  ray; exact-rational count probes (`fractions.Fraction`) at every 2^k m,
  2^k m -+ 1/7 and a 38-point grid on [m, X], compared with the bit-length
  floor-log form and with the real-log form; pred(1), pred(2), pred(4)
  from the scanned relation; memoised entry analysis for every n <= 200000
  (reaches 1; orbit contains 8 unless n in {1,2,4}; the (predecessor,
  first cycle node) pair at entry is always (8, 4)); the orbit of 3. All
  pass, exit 0, 1.7 s. The script is appended verbatim below so the record
  is self-contained; a copy is filed beside this grade as
  `grader_route.py`.
  (A first run reported a spurious G1 mismatch because my BFS was not yet
  restricted to nodes <= X and so found the single ray element just above
  X, e.g. 3 * 2^17 = 393216 for m = 3; no non-ray ancestor and no missing
  ray node appeared even then. The restriction was the fix.)

**Dependency reading at grading.** The main checkout is at `c4f6a0b77`, the
frozen revision. Its `collatz/standing.md` and `collatz/lemmas.md` read L12
`proved`, tier 1, empty standing column; the L12 card carries no
`standing: stale` mark and its tier-1 record is retained at
`collatz/theory/g2_divergence/c1/L12_preimage_characterization/evidence/verify/refutation_review_01e88d5a0/`
(report, grade, grader check, legs, plants). The reviewer's (e) reading
stands. The L13 proof consumes only L12's first sentence, and L12 consumes
nothing (its `depends_on` is empty and its standing says the proof cites
no claim), so there is no cycle.

**Observation, not a condition.** The proof's cousin-mirror paragraph cites
"L12's cousin mirror", which is in L12's card body, not its statement
field. The paragraph is outside L13's statement and not load-bearing for
(a)-(d); the reviewer re-derived it independently (Attack 13) and it is
correct.

## 4. Findings review

The six findings are accurate and correctly classed: none touches the
statement or the proof. Finding 1 (uncapped loop in
`check_membership_of_three`) is genuine evidence hygiene, confirmed by my
rerun; it does not affect the verdict because the mathematics of (d) is a
seven-step computation and the leg does report FAIL on a wrong orbit that
terminates. Findings 2 and 3 correctly describe what the (c) legs certify
(the closed-form consequence, with the forward leg covering the gap).
Findings 5 and 6 are clarity notes on the statement's reflexive reading and
the degenerate "trees" wording; both readings are fixed by the statement's
own text, as the reviewer says.

## 5. Conditions

1. The acceptance applies to the statement field, `_proof.md`,
   `evidence/_index.md` and `evidence/main.py` of L13 as they stand at
   `c4f6a0b77`. The card records tier 1 by citing this grade and the report
   and asserts no tier of its own; the standing line names the reviewer and
   grader by role and model only.
2. At filing, L12 must still read tier >= 1 with no `standing: stale` mark
   in the live ledger. It does at `c4f6a0b77`; if the ledger moves before
   filing, the integrator re-reads the row and does not rely on this
   paragraph.
3. The retained record under
   `collatz/theory/g2_divergence/c1/L13_ancestry_graph_structure/evidence/verify/`
   preserves `report.md`, this `grade.md`, the reviewer's
   `independent.py` and the five planted controls (with their recorded
   outputs), and may preserve the grader's route below. Filed copies name
   paths relative to the record and drop the session-specific scratch
   prefixes.
4. Finding 1 is non-blocking. Capping the (d) loop is an edit to a
   reviewed byte; if made, it is disclosed on the standing line and in
   `evidence/_index.md`, and the statement and proof stay unchanged.
5. No Lean gate condition applies: this is a tier-1 acceptance, not a
   tier-2 fidelity audit.

## Grader's route (verbatim)

```python
"""Grader's third route for L13 (standard library only).

G1. Rebuild pred(m) for m <= X by scanning the map C on n <= 2X (no
    closed form), then BFS backward from every 3-multiple m <= M on the
    recomputed relation, restricted to nodes <= X.  Compare with the ray.
    Differs from the author (BFS on the L12 closed form) and from the
    reviewer (forward-orbit membership test).
G2. Exact-rational count identity: for each m and for x = p/q rational
    in [m, X] (all k-boundaries 2^k m, 2^k m -+ 1/7, and a grid), count
    ray nodes <= x and compare with floor(log2(floor(x/m))) + 1 computed
    by bit_length, and separately with the real-log formula.
G3. pred(1), pred(2), pred(4) from the recomputed relation.
G4. Entry analysis to N with memoised forward orbits: every n <= N
    outside {1,2,4} reaches 1 and its orbit contains 8, and the node
    before the first cycle hit is always 8 (hit at 4).
"""
from fractions import Fraction
import math
import sys


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def main():
    ok = True
    X, M = 200000, 600
    pred = {}
    for n in range(1, 2 * X + 1):
        v = C(n)
        if v <= X:
            pred.setdefault(v, set()).add(n)
    # G3
    g3 = pred[1] == {2} and pred[2] == {4} and pred[4] == {1, 8}
    print('G3 pred(1),pred(2),pred(4) from scanned relation:', pred[1], pred[2], pred[4], g3)
    ok &= g3
    # G1
    g1 = True
    for m in range(3, M + 1, 3):
        seen, frontier = {m}, [m]
        while frontier:
            frontier = [p for v in frontier for p in pred.get(v, ()) if p <= X and p not in seen]
            seen.update(frontier)
        ray = set()
        v = m
        while v <= X:
            ray.add(v)
            v *= 2
        if seen != ray:
            g1 = False
            print('G1 FAIL m=', m, sorted(seen - ray)[:5], sorted(ray - seen)[:5])
    print('G1 scanned-relation backward BFS == ray for 3|m<=', M, 'X=', X, ':', g1)
    ok &= g1
    # G2
    g2 = True
    for m in range(3, M + 1, 3):
        ray = []
        v = m
        while v <= X:
            ray.append(v)
            v *= 2
        probes = []
        for r in ray:
            probes += [Fraction(r), Fraction(r) - Fraction(1, 7), Fraction(r) + Fraction(1, 7)]
        probes += [Fraction(m) + Fraction(i * (X - m), 37) for i in range(38)]
        for x in probes:
            if x < m or x > X:
                continue
            cnt = sum(1 for r in ray if r <= x)
            exact = (math.floor(x / m)).bit_length() - 1 + 1
            real = math.floor(math.log2(float(x) / m)) + 1
            if cnt != exact or cnt != real:
                g2 = False
                print('G2 FAIL m=', m, 'x=', x, cnt, exact, real)
    print('G2 exact-rational count identity at boundaries and grid:', g2)
    ok &= g2
    # G4
    N = 200000
    reach = {1: True}
    def reaches_one(n):
        path = []
        v = n
        while v not in reach:
            path.append(v)
            v = C(v)
            if len(path) > 10 ** 6:
                return False
        for p in path:
            reach[p] = reach[v]
        return reach[v]
    g4 = True
    entry = set()
    for n in range(1, N + 1):
        if not reaches_one(n):
            g4 = False
            print('G4 FAIL nonconvergent', n)
            break
        if n in (1, 2, 4):
            continue
        prev, v, hit8 = None, n, False
        while v not in (1, 2, 4):
            hit8 |= v == 8
            prev, v = v, C(v)
        entry.add((prev, v))
        if not hit8:
            g4 = False
            print('G4 FAIL misses 8:', n)
    g4 &= entry == {(8, 4)}
    print('G4 every n<=', N, 'outside cycle reaches 1 via 8; entry pairs', entry, ':', g4)
    ok &= g4
    # G5 (d)
    o = [3]
    while o[-1] != 1 and len(o) < 100:
        o.append(C(o[-1]))
    g5 = o == [3, 10, 5, 16, 8, 4, 2, 1]
    print('G5 orbit of 3:', o, g5)
    ok &= g5
    print('GRADER ROUTE', 'ALL PASS' if ok else 'SOME FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
```

Recorded output: `G3 ... True`, `G1 ... True`, `G2 ... True`,
`G4 ... {(8, 4)} : True`, `G5 orbit of 3: [3, 10, 5, 16, 8, 4, 2, 1] True`,
`GRADER ROUTE ALL PASS`, exit 0.
