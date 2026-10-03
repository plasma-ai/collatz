---
name: theory/spine_potential/L24_windowed_descent_schema/evidence/verify/refutation_review/report
title: L24 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L24 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): every proof step re-derived
  with an independent well-founded-induction proof, twelve attacks
  including hand counterexample searches, a soundness and coverage audit
  of the author's finite-model search, a structurally distinct
  independent search leg and six planted controls; four findings, none
  load-bearing; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L24 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; no authorship or collaboration on L24; read only the frozen
  extraction, the shared package `tools/` and the two law pages named below;
  no messages received or sent; no delegation.
- **Frozen subject:** the paths named below as of 2026-09-18, read in a
  read-only worktree of the repository as it stood on that date (clean
  tree) at the time of reading; its paths are what was read.
- **Extraction folder (read):** the frozen extraction of L24 as of
  2026-09-18, containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `standing_rows.md`. No
  `premises/` folder was present (consistent with `depends_on: []`).
- **Repository-relative paths the extraction names (all under `collatz/`):**
  - `theory/spine_potential/L24_windowed_descent_schema/_index.md`, statement
    field only (`statement.md` is that field: `status: proved  tier: 0
    depends_on: []`, the `## statement` text, `[map: abstract]` tag; the
    extraction records "(none found by heading; the statement field carries
    its conventions)").
  - `theory/spine_potential/L24_windowed_descent_schema/_proof.md`
    (front-matter `name` names this path; `updated: 2026-07-24T21:55:27Z`).
  - `theory/spine_potential/L24_windowed_descent_schema/evidence/_index.md`
    and `.../evidence/main.py` (249 lines).
  - `standing.md`, the L24 row: `proved | 0 | Collatz.L24.claim`.
- **Exact claim scope and convention:** the whole statement field as filed:
  abstract descent schema, set S, map F : S -> S, target t in S, well-founded
  strict partial order (W, <), Phi : S \ {t} -> W, m : S \ {t} -> Z_{>=1};
  hypothesis (a) or (b) at every n in S \ {t}; conclusion every n in S reaches
  t. Convention tag `[map: abstract]` (no Collatz map is involved). No
  Conventions or Scope paragraph exists beyond the statement field.
- **Also read in the worktree (allowed material):** `wiki/verification.md`
  (whole), `wiki/anatomy.md` section `## Tiers` only (extracted by `awk`),
  `tools/__init__.py`, `tools/core/__init__.py`, `tools/cli/__init__.py`,
  `tools/core/harness.py` (whole: `Checker`, `evidence_parser`),
  `tools/core/maps.py` lines 1-60 and `c_step` (lines 84-100),
  `tools/core/orbits.py` lines 80-140 (`hitting_time`), and a `grep` of the
  third-party import lines of `tools/cli/*.py`. Non-mathematical operational
  reads: `git rev-parse HEAD`, `git status --short`, and a `grep` of
  `pyproject.toml` for the dependency names `plasma-wiki` and `typer` (to
  choose an interpreter). I disclose the `pyproject.toml` grep as a read
  outside the strict read set; it exposed only dependency names, nothing about
  L24 or any claim.
- **Not read:** the L24 card body (`_index.md` beyond the statement field),
  any other card, any research page, any `evidence/verify/` folder, any
  review or grade, any Lean file (the standing row's `Collatz.L24.claim` was
  not examined), and no tree search was performed.
- **Reviewer code and rerun:** independent leg at `independent_search.py`
  beside this report (standard library only; run
  `python3 independent_search.py`; exit 0 = all pass; 6.7 s).
  Planted-control copies of the author's harness, whose diffs against the
  frozen file are filed under `planted/` beside this report:
  `plant_P1_vacuous_conclusion.py`, `plant_P2_no_asymmetry.py`,
  `plant_P3_ascent.py`, `plant_P3b_ascent_both_sites.py`,
  `plant_P4_short_cap.py`, `plant_P5_no_descent.py` (each a one- or two-line
  `sed` mutation of `evidence/main.py`; run with the author rerun line's
  environment). The owner's no-prompt rule confined my writes to a scratch
  folder outside the repository, so this code is not yet in the durable home
  (`evidence/verify/`); the integrator must copy it there if it is to be
  retained. The verification of L24 itself is purely mathematical (the proof
  below); the computational legs are supplementary.

## Author evidence rerun (reproducibility notes are claims)

Rerun verbatim from the extraction with the frozen worktree's `tools/` on the
path, interpreter the pyenv-managed `python3` (Python 3.13.12; has `typer`
and the `wiki` module that `plasma-wiki` provides; `tools` resolved to the
review worktree's `tools/__init__.py`, verified by printing
`tools.__file__`). The repository `.venv` was not used.

- `--quick`: 7 checks, `ALL CHECKS PASS (7 checks)`, exit 0, 0.23 s wall.
- full (default): 11 checks, `ALL CHECKS PASS (11 checks)`, exit 0, 3.98 s
  wall. Matches the docstring's "~0.2 s (--quick), ~4 s (default)".
- Transcript lines match the docstring's stated ranges: posets=19 on w=3,
  relations=25 acyclic on w=3, N=2,3,4 with M<=3, N=5 chain with M<=2,
  weakenings at N=3,4, mutations A (N=3) and B (N=4), converse witness on
  {1..1000} under C.

## Attacks run

1. **Re-derivation of every proof step** (minimal-counterexample argument),
   plus an independent direct proof by well-founded induction on Phi.
   Outcome: every step holds; the direct proof reaches the same conclusion
   without contradiction and without choice beyond the definition of
   well-foundedness. No defect.
2. **Definedness of Phi in (b)** (Phi is only defined on S \ {t}). Outcome:
   (b) requires `F^{m(n)}(n) != t` before evaluating Phi there, and inside the
   proof n' = F^{m(n)}(n) is shown != t before Phi(n') is used. Intermediate
   iterates equal to t are irrelevant to (b) (they make (a) true). No defect.
3. **Well-founded partial (not total) order suffices?** Outcome: the proof
   uses only "every nonempty subset of W has a <-minimal element" (an element
   with nothing of the subset strictly below it). Minimality, not leastness;
   incomparability only makes (b) harder to satisfy. Transitivity is never
   used (Remark 1 correct). No defect.
4. **Case n = t.** Outcome: conclusion allows k = 0 and F^0(t) = t; proof
   excludes t from S_bad on exactly this ground. No defect.
5. **S nonempty / m bounded needed?** Outcome: t in S forces S nonempty
   anyway; conclusion is vacuous otherwise. m(n) enters only as the single
   iterate F^{m(n)}(n); no bound is used. No defect.
6. **Hidden assumptions on F (injectivity, finiteness, t fixed).** Outcome:
   only that F^j : S -> S is defined for all j >= 0 and F^{a+b} = F^b o F^a
   (the tail argument). Neither injectivity, finiteness, nor F(t) = t is used;
   the system S = {t, a}, F(t) = a, F(a) = a shows the hypothesis correctly
   fails when an orbit leaves t forever (Phi(a) < Phi(a) is impossible by
   irreflexivity, which well-foundedness implies). No defect.
7. **Counterexample construction attempts** (hand): (i) cycles a -> b -> a
   with m = 1 need Phi(b) < Phi(a) < Phi(b), an infinite descending chain;
   (ii) m(a) = 2 on the same cycle needs Phi(a) < Phi(a); (iii) longer cycles
   and mixed windows always produce an infinite <-descending sequence of
   window endpoints inside S_bad; (iv) infinite S = N u {t}, F(n) = n + 1
   needs Phi strictly descending along an infinite sequence; (v) W with
   incomparable elements only defeats (b). All blocked by well-foundedness.
   No counterexample.
8. **Author finite-model search: soundness of each function.** Checked
   `strict_partial_orders` (asymmetry + transitivity filters; count 19
   correct), `acyclic_relations` (forward-reachability cycle test; count 25
   correct), `hypothesis_holds` (breaks on hit before indexing Phi at 0;
   endpoint check only reached with x != 0), `conclusion_holds` (N checks of
   F^0..F^{N-1} suffice by pigeonhole; the `else` branch is sound either way),
   `search` (enumerates all F, all Phi, all m; filters to conclusion-false F,
   which is the only place a refutation can live), `check_mutations` (both
   mutations genuinely non-well-founded / non-strict). Outcome: sound; ranges
   as documented.
9. **Coverage argument for the author's ranges.** For |S| <= 4 the non-target
   part has <= 3 states, so Phi's image has <= 3 points and every induced
   order is a restriction of one of the 19 posets on 3 labeled points; every
   distinct window endpoint and every (a)-hit occurs within 3 steps. Hence the
   N <= 4, w = 3, M <= 3 search is complete for all abstract systems with
   |S| <= 4 up to relabeling, not merely a sample. N = 5 is sampled (chain
   order, M <= 2). Outcome: base-case coverage is exact up to |S| = 4; the
   docstring claims only "small counterexamples". No overclaim.
10. **Independent finite-model leg on a structurally different route**
    (`independent_search.py`): reverse-BFS reachability instead of
    forward iteration with a step cap; per-state existential choice of m(n)
    (counts (F, <, Phi) triples admitting some m) instead of enumerating
    m-tuples; posets generated as deduplicated transitive closures of acyclic
    relations, acyclicity by Kahn's in-degree peeling; target t enumerated
    over all of S instead of fixed at 0. Ranges beyond the author's: N <= 4
    with all t, 19 posets, M <= 4; N = 4 with all 219 posets on 4 points,
    M <= 3; N = 5 with t in {0, 4}, 19 posets, M <= 4; Remark-1 acyclic
    variant N = 3, 4, M <= 4. Sanity mutations: non-strict (2610 bad at
    N = 3), cyclic W (48 bad at N = 4). Outcome: 0 counterexamples in every
    L24 leg; sanity mutations fail as they must; counts 19/25/219 agree with
    the author's generator. Exit 0.
11. **Planted controls on a copy of the author's harness** (quick mode unless
    stated):
    - P1 `conclusion_holds` returns True always (search examines nothing):
      schema legs pass vacuously, mutation legs A and B FAIL, exit 1. The
      mutation legs guard against a vacuous search.
    - P2 asymmetry filter removed (admits a<b<a): finite-model N=3 leg FAILS
      (288 found), anywhere leg FAILS (648), exit 1. Detected.
    - P3 sign of (b) flipped at the endpoint site only: anywhere-in-window
      leg FAILS (1296) because the intermediate check still used descent, a
      mixed criterion that is not well-founded; exit 1. This is an artifact
      of the partial mutation, superseded by P3b.
    - P3b sign of (b) flipped consistently at both sites (ascent): ALL 11
      checks PASS, exit 0 (full mode). See Finding 1.
    - P4 conclusion step cap shortened to N-2 (stopping-rule bug): four legs
      FAIL (342 / 6804 / 8964 / 6804 found), exit 1. Detected.
    - P5 descent requirement removed at the endpoint: four legs FAIL
      (342 / 27702 / 36450 / 27702), exit 1. Detected.
12. **Proof-page remarks as auditable sentences.** Remark 1 (bare
    well-founded relation suffices): correct, the argument never composes two
    <-facts. Remark 2 (no termination presupposed): correct, the minimal
    element is taken in W, not along an orbit. Remark 3 (converse with W = N,
    Phi = steps-to-target, m = 1): correct. Remark 4 (descent anywhere in the
    window suffices, with F^i(n) != t for 1 <= i <= j): correct; the tail
    argument runs from j; the `!= t` requirement on intermediates is stronger
    than needed but harmless. The sentence "machine-checked in
    evidence/main.py ... finds no small counterexample to either variant" is
    true of `check_weakenings`. No defect.

## (a) Restatement

Fix any set S, any self-map F of S, any point t of S, any set W with a strict
partial order < in which every nonempty subset has a minimal element, any
function Phi from the non-target points of S into W, and any function m from
the non-target points of S to the positive integers. Assume that at every
non-target point n, either the target appears somewhere among the first m(n)
forward iterates F(n), ..., F^{m(n)}(n), or else the m(n)-th iterate is not the
target and its Phi-value lies strictly below Phi(n). Then every point of S,
the target included (with zero steps), has some forward iterate equal to t.
Convention: abstract (`[map: abstract]`); no Collatz map is involved; nothing
is assumed about F beyond being a self-map, nothing about S beyond containing
t, nothing about m beyond positivity, and nothing about W beyond
well-founded strict partial order.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** The claim quantifies
  over every n in S \ {t} in the hypothesis and every n in S in the
  conclusion; the proof treats every element of S_bad.
- induction that presupposes termination: **not present.** The minimal
  element is chosen in W by well-foundedness; no orbit is assumed to
  terminate (attack 1; Remark 2 verified).
- probabilistic or averaging heuristics as proofs: **inapplicable / not
  present.** No density, measure or average appears.
- circular use of a statement equivalent to the claim: **not present.**
  The proof uses only the hypothesis and the definition of well-foundedness;
  no cited claim.
- exceptional sets dropped from density arguments: **inapplicable.**
- finite verification cited as more than base-case coverage: **not
  present.** The evidence docstring says "small counterexamples"; the proof,
  not the search, is the warrant (attack 9).
- convergence of a relaxed/averaged system for the actual objects:
  **inapplicable.**

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no
  axiom-system or certificate-class extension is classified).
- Uniformity over an infinite family from finitely many instances:
  **not present.** No constant is claimed; the finite search is explicitly
  base-case.
- Extremal claims audited in the claim's own units: **inapplicable** (no
  extremal sentence).
- Consequence sentences are claim surfaces: **checked, pass.** The statement
  field carries no "hence" sentence. The proof page's four Remarks were
  attacked separately (attack 12) and hold.
- Carry hypotheses actually used by a quantified argument: **pass.** The
  argument uses exactly the stated hypotheses; it uses less (no transitivity)
  and Remark 1 discloses that; no hidden boundedness of m or finiteness of S
  is consumed (attacks 5, 6).
- A composition inherits its unproved premises: **inapplicable / pass.** No
  component is cited; `depends_on: []` matches the frozen bytes (grep found
  only `L24`).
- Reproducibility notes are claims: **pass.** Rerun line executed verbatim in
  both modes; exit 0; check counts (7 / 11), ranges and timings match.
- Verifier quotations are claims: **outside the reviewer's subject** (the
  card's standing text is excluded); the grader or integrator performs this
  check.
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **inapplicable** to the abstract
  legs; in the converse leg `hitting_time` returns `None` at the cap and the
  program treats `None` as failure (lines 208-213, 224-225). Pass.
- A harness leg with no failing input is decoration: **one instance, low
  severity (Finding 2):** the "potential drops" half of the converse-witness
  leg cannot fail once every start has a finite hitting time, since
  steps(C(n)) = steps(n) - 1 by definition. The other legs each have a
  failing input, demonstrated by P1-P5 and the author's mutations A/B.
- A gate that reads caches instead of re-running: **not present.** `main.py`
  recomputes every search on each run; nothing is read from disk.

Collatz-specific item:

- 2-adic conjugacy misuse: **inapplicable.** The claim is abstract; the only
  Collatz content is the non-vacuity witness on {1..1000} under C, which uses
  integer orbits directly.

Neighboring disciplines: no statistical inference is made (correlated samples
inapplicable); the proof covers the whole statement and the computation covers
exactly the finite ranges it names (coverage matched).

## (c) Weakest steps, re-derived

1. **From well-foundedness to a minimal element of Phi(S_bad).** S_bad is
   nonempty by assumption and avoids t, so Phi(S_bad) is a nonempty subset of
   W. "Well-founded" means every nonempty subset has an element w with no
   element of the subset strictly below it (the definition; under the
   no-infinite-descending-chain phrasing this is equivalent in ZFC via
   dependent choice, and Lean's `WellFounded.has_min` gives it directly).
   Picking one n with Phi(n) = w is one existential instantiation. Holds.
2. **The tail step: n' = F^{m(n)}(n) lies in S_bad.** If F^j(n') = t then
   F^{m(n)+j}(n) = F^j(F^{m(n)}(n)) = t, so n would reach t, contradicting
   n in S_bad. Uses only iterate composition. Holds for every m(n) >= 1 with
   no bound.
3. **Contradiction with minimality.** (a) fails at n because no iterate of n
   is t, so (b) holds: n' != t (so Phi(n') is defined) and Phi(n') < w. Since
   n' in S_bad, Phi(n') in Phi(S_bad) lies strictly below w, contradicting
   step 1. No transitivity or totality of < is used, only the meaning of
   "minimal". Holds.

Independent direct route: for w in W let P(w) be "every n in S \ {t} with
Phi(n) = w reaches t". Well-founded induction: assume P(w') for all w' < w
and let Phi(n) = w. If (a), n reaches t within m(n) steps. If (b), n' =
F^{m(n)}(n) != t has Phi(n') < w, so by P(Phi(n')) some F^j(n') = t and
F^{m(n)+j}(n) = t. Hence P(w) for all w, so every non-target point reaches
t, and t reaches itself at k = 0. Same conclusion, no contradiction needed.

## (d) Strongest attack

The strongest attack on the mathematics was the search for a system in which
descent holds at every window endpoint yet some orbit never reaches t: cycles
with windows of varying lengths, rho-shaped orbits, infinite forward chains,
and orders with incomparable elements. Every such system yields, along the
endpoints n, F^{m(n)}(n), F^{m(n)+m(F^{m(n)}(n))}(n), ... (all in S_bad), an
infinite strictly <-descending sequence of Phi-values, which well-foundedness
forbids even without transitivity. It failed because the hypothesis is
imposed at every non-target point, so the endpoint sequence never leaves
S_bad and never stops descending. Exhaustive finite search (author, N <= 4
complete up to relabeling; reviewer, additionally all 219 posets on 4 points
and N = 5 with M <= 4 and two targets) found no counterexample.

The strongest attack on the evidence was P3b: flipping (b) to ascent
consistently leaves all 11 author checks green, although the ascent statement
is false (S = N u {t}, F(n) = n + 1, Phi(n) = n in W = N, m = 1: ascent holds
at every n, no orbit reaches t). It succeeded against the harness's
discriminating power, not against the claim: on a finite carrier every strict
partial order is well-founded in both directions, so no finite-model search
can separate descent from ascent. It exhibits a limit of finite verification,
which the evidence never claims to exceed.

## Findings

1. **Finite-model legs cannot distinguish the filed claim from its false
   ascent-mutation.** Severity: low. Load-bearing: no. Witness: P3b
   (`planted/P3b_ascent_both_sites.patch`, two-line sign flip of (b) at
   `main.py` lines 106 and 114) passes all 11 checks with exit 0, while the
   ascent statement fails on S = N u {t}, F(n) = n + 1, Phi(n) = n, m = 1.
   Cause: finiteness of W makes both directions well-founded. The evidence's
   own docstring limits its claim to "small counterexamples", so this is a
   coverage limit to record, not an overclaim. The warrant for L24 is the
   proof, which does distinguish the directions (well-foundedness of < is
   used, not of >).
2. **The converse-witness "potential drops" check is tautological.**
   Severity: low. Load-bearing: no. `main.py` lines 215-230 verify
   steps(C(n)) < steps(n) for n in {2..1000}, which holds by the definition
   of steps-to-target whenever both are finite; the only failing input is a
   start that does not reach 1 within 100000 C-steps, and that is caught by
   the earlier lines 208-213. The leg documents non-vacuity of the schema
   (the converse of Remark 3) rather than testing L24; the docstring
   describes it as exactly that ("converse witness (non-vacuity)").
3. **Remark 4 states a slightly stronger side condition than the argument
   needs** (`F^i(n) != t for 1 <= i <= j` where only `F^j(n) != t` is needed
   for Phi to be defined; intermediates equal to t make (a) true anyway).
   Severity: informational. Load-bearing: no. The remark is a correct
   weakening of (b); it is just not the weakest one.
4. **Author-evidence dependency on the `tools` CLI import chain.** Severity:
   informational. Load-bearing: no. `main.py` needs only `Checker`,
   `collatz_c`, `evidence_parser`, `hitting_time`, but `tools/__init__.py`
   imports the CLI, so the interpreter must have `typer` and `plasma-wiki`
   (module `wiki`) installed to run four pure-Python helpers. The rerun
   succeeded with the pyenv `python3`; the Homebrew and system interpreters
   lack `typer`. This is a packaging observation for the integrator, outside
   the mathematics.

No finding is load-bearing. No defect in the statement or the proof was found.

## (e) Dependencies and dependency standing

- `depends_on: []` in the statement field. The frozen statement, proof,
  evidence index and evidence program mention no claim ID other than `L24`
  (grep over all extraction files). The proof cites no lemma, theorem or
  external result; it consumes only the definition of a well-founded relation.
- Consumed ledger rows: **none.** Part (e) is satisfied vacuously; no tier-0
  citation exists to fail it.
- `standing_rows.md` as of 2026-09-18 carries the single row
  `L24 | windowed descent schema | spine_potential | proved | 0 |
  Collatz.L24.claim`. L24's own tier (0, author-recorded) is the subject of
  this review, not a premise. No `standing: stale` mark appears in the row.
- Dependency reading used: the frozen standing rows as of 2026-09-18; since
  there are no premises, no live-ledger change could alter this reading.

## Verdict

**refutation-failed.** The statement is true as filed and the supplied proof
is complete: the minimal-counterexample argument over the well-founded order
is valid, uses no more than the stated hypotheses (and strictly less: no
transitivity, no totality, no bound on m, no finiteness or injectivity of F),
handles n = t by k = 0, evaluates Phi only where (b) guarantees it is defined,
and survives the hand and machine counterexample searches above. The author
evidence reruns green in both modes from committed bytes. The findings concern
the discriminating power of the supplementary finite-model evidence and are
not load-bearing.

## Limitations

- Purely mathematical warrant: the verification of L24 rests on re-derivation
  of the proof; the finite-model searches (author's and mine) are base-case
  coverage and cannot certify the infinite case (Finding 1 makes this
  concrete).
- My independent code lives in a scratch folder outside the repository under
  the no-prompt rule; it is not yet in a durable `evidence/verify/` home. The
  integrator must copy it there for the record to satisfy the durable-code
  requirement, should the computational leg be retained.
- The standing row lists a Lean declaration name `Collatz.L24.claim`; the
  Lean file is outside my read set and I did not examine it. Nothing in this
  report concerns Lean fidelity.
- The evidence rerun used the pyenv `python3` (3.13.12) with the worktree's
  `tools/` on `PYTHONPATH`; I did not test other interpreter versions.
- I could not confirm from the extraction alone the repository-relative path
  of the card file; I inferred `collatz/theory/spine_potential/
  L24_windowed_descent_schema/_index.md` from the `_proof.md` and
  `evidence/_index.md` front-matter names and the `standing.md` row link.
- One read outside the strict read set occurred: a `grep` of `pyproject.toml`
  for two dependency names, to select an interpreter. It exposed no
  mathematical or claim-related content. Disclosed for the grader's
  materiality ruling; my own assessment is immaterial.

## Independence

- Fresh-context session; role and model only: fresh-context session, Claude
  Fable 5.1.
- Not the author of L24, not a collaborator on it, and this context had not
  previously built on it.
- Material allowed and actually read: the frozen extraction folder (all five
  files), `wiki/verification.md`, the `## Tiers` section of `wiki/anatomy.md`,
  and the `tools/` package files listed in the subject block, all in the
  read-only worktree of the repository as it stood on 2026-09-18; plus the
  operational reads disclosed above.
- Material not read: listed under "Not read" in the subject block; no tree
  search, no card body, no other card, no research page, no `evidence/verify/`,
  no review or grade.
- The frozen subject stayed unchanged: the worktree was the repository as it
  stood on 2026-09-18 with a clean status; the extraction files are what was
  read and what the evidence rerun executed.
- No messages received from or sent to any agent; no delegation; no
  subagents. No excluded communication reached this context.
- Nothing was written under the review worktree or the main checkout; all
  writes are under a scratch folder outside the repository.
