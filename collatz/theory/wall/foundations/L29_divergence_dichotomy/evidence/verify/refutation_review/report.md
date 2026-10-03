---
name: theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/report
title: L29 (divergence dichotomy) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L29 as of 2026-09-18T02:57:59Z
  by a fresh-context session (Claude Fable 5.1): all four clauses
  re-derived, seven attack legs (pigeonhole and liminf, compactness and
  continuity, the derived-set identification of (iii), the (iv) chain by
  a distinct bridge route, statement edge cases, the author evidence
  rerun, eight planted controls) and two runnable legs; verdict
  refutation-failed with three presentational findings, none
  load-bearing.
tags: []
sources: []
created: 2026-09-18T04:15:00Z
updated: 2026-09-18T04:15:00Z
---

# L29 (divergence dichotomy) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context with no prior exposure to the claim; read only the frozen extraction, the
  shared `tools/` package and the two law pages named below; no messages received or
  sent; no delegation; no search of the repository tree.
- **Frozen subject:** the paths named below as of 2026-09-18T02:57:59Z (read
  in a read-only worktree that held the repository as it stood on that
  date).
- **Extraction folder read:** a frozen extraction folder in scratch outside the
  repository (not filed), containing exactly `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `standing_rows.md`. There is no
  `premises/` folder because `depends_on` is empty and the proof cites no corpus
  claim.
- **Repository-relative paths the extraction was taken from.** As the files name
  themselves (wiki names): `theory/wall/foundations/L29_divergence_dichotomy/_index`
  (statement field and conventions paragraphs, extracted into `statement.md`),
  `theory/wall/foundations/L29_divergence_dichotomy/_proof`,
  `theory/wall/foundations/L29_divergence_dichotomy/evidence` (`_index.md`,
  `main.py`), and the row of `collatz/standing.md`. With the mathematics root
  `collatz/` prefixed (`MATH_DIR` in `tools/constants.py`):
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/_index.md`,
  `.../_proof.md`, `.../evidence/_index.md`, `.../evidence/main.py`,
  `collatz/standing.md`.
- **Frozen subject unchanged:** the committed `_proof.md`,
  `evidence/_index.md` and `evidence/main.py` of 2026-09-18T02:57:59Z are
  byte-identical to the extraction copies (checked with `diff`, committed
  files only; the card `_index.md` was confirmed to exist at that revision
  but was not opened). The evidence folder as of 2026-09-18T02:57:59Z
  contains only `_index.md` and `main.py`; there is no `evidence/verify/`.
- **Exact claim scope and convention:** the statement field of L29 as quoted in
  `statement.md` — clauses (i) DICHOTOMY, (ii) WORKING OBJECT, (iii) INVARIANT
  CORE, (iv) DEGENERATE-POINT CRITERION — for the charter map
  `C(n) = n/2` (even), `3n+1` (odd) on `Z+` and on `Z_2` by the same residue-branch
  formula; `n_0` a positive integer; bounded/unbounded archimedean; closure,
  accumulation and limits 2-adic; `v_2` the 2-adic valuation; `Z+` the positive
  integers. Status `proved`, tier 0, `depends_on: []`.
- **Independent reasoning and code:** the mathematical re-derivations are in parts
  (c) and (d) and the attack log below. Reviewer code is under
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/`:
  `independent.py` (reviewer checks along routes distinct from the author's; own
  primitives, no `tools` import; exit 0 iff all pass) and `mutants.py` (planted-control
  attack on a copy of the author's `main.py`; writes `mutant_M1.py` .. `mutant_M8.py`).
  Rerun: `python3 independent.py` and, with `PYTHONPATH=<repository root>`,
  `python3 mutants.py`, both from the folder named above. Author evidence rerun:
  `cd <extraction>/evidence && PYTHONPATH=<worktree root> python3 main.py [--quick]`.
- **Read set:** the five extraction files; `wiki/verification.md` (whole page);
  `wiki/anatomy.md` section "Tiers" (read as of 2026-09-18T02:57:59Z via
  `git show`); `tools/__init__.py`, `tools/constants.py`,
  `tools/core/__init__.py`, `tools/core/maps.py`, `tools/core/dyadic.py`,
  `tools/core/harness.py` (the modules defining `collatz_c`, `c_step`, `v2`,
  `Checker`, `evidence_parser`). `wiki/verification.md`, `wiki/anatomy.md` and
  `tools/` are unchanged between the worktree's tree and the tree of
  2026-09-18T02:57:59Z, so the law pages and package I read are the frozen ones
  (the worktree held the repository as it stood on 2026-09-18T02:48:12Z, an
  ancestor of the subject's state).
- **Not read:** the claim card `_index.md`, any other card, any research page (the
  `lambda_meets_z_plus` door and the research collection linked from the conventions
  paragraphs), any `evidence/verify/` folder, any review or grade, `collatz/lemmas.md`,
  and any other part of the tree.

## Independence

Fresh context; not the author and no part of the author's loop. Allowed material was
the extraction, `tools/`, and the two law pages; that is exactly what was read. The
frozen subject stayed unchanged (see Subject). No communication of any kind occurred
during the review, and no search exposed excluded material: the only git operations
were `rev-parse`, `merge-base`, `diff --stat` on the law pages and `tools/`,
`cat-file`, `ls-tree` on the claim's evidence folder, and `show` on the three
extracted files and `wiki/anatomy.md`.

## (a) Restatement

Let `C: Z_2 -> Z_2` be `x -> x/2` on `2Z_2` and `x -> 3x+1` on `1 + 2Z_2` (both
branches affine on clopen classes, so `C` is continuous). Fix `n_0 in Z+` and
`n_k = C^k(n_0)`, all in `Z+`.

(i) The set `{n_k}` is bounded in the ordinary sense iff the sequence is eventually
periodic. It is unbounded iff `n_k -> +infinity`, and then no value occurs twice.
"Divergent" means unbounded.

(ii) If divergent: `K = cl_{Z_2}{n_k : k >= 0}` is compact, `C(K) ⊆ K`, `K ⊇ {n_k}`,
hence `K ∩ Z+` is an unbounded set of positive integers.

(iii) If divergent: `Λ = ∩_m cl{n_k : k >= m}` equals the derived set of `{n_k}` in
`Z_2`; `Λ` is nonempty and compact; `C(Λ) = Λ` with both inclusions; and
`K = {n_k} ∪ Λ`. The derived-set description fails for every eventually periodic orbit
(there `Λ` is the cycle and the finite value set has empty derived set).

(iv) For every positive orbit (with `Λ` as above): the four statements "`0 ∈ Λ`",
"`sup_k v_2(n_k) = ∞`", "`{v_2(3u+1) : u an odd orbit term}` is unbounded", and
"`-1/3` (the unique zero of `3x+1` in `Z_2`) is an accumulation point of the set of odd
orbit terms" are equivalent; when they hold, `-1/3 ∈ Λ`, and `C(-1/3) = 0`.

Reading fixed for the review: "accumulate 2-adically at `-1/3`" is read as "`-1/3` is
an accumulation point (equivalently, since `-1/3 ∉ Z`, a closure point) of the set of
odd orbit terms"; this is the reading the proof uses and the only one under which the
bridge sentence is literally the equivalence stated.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **absent** — every clause is pointwise for the
  given orbit; no density language anywhere.
- induction presupposing termination: **absent in the proof**. The evidence's
  "ascending induction: all reach 1" is a finite consistency check on `n_0 <= 10^5`
  and is not used by the proof; it is labeled as consistency only.
- probabilistic or averaging heuristics as proof: **absent**.
- circular use of an equivalent statement: **absent** — inputs are pigeonhole,
  compactness of `Z_2`, continuity of `C`, invertibility of 3 in `Z_2`.
- exceptional sets dropped from density arguments: **inapplicable** (no density).
- finite verification cited as more than base-case coverage: **absent** — the card's
  Standing text and the evidence index both say the unbounded horn has no
  computational shadow and (ii)-(iv) are warranted by the proof.
- convergence of a relaxed/averaged system for the actual objects: **absent**.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no axiom systems).
- Uniformity over an infinite family from finitely many instances: **absent** — the
  bridge `v_2(3u+1) >= j iff u ≡ -1/3 (mod 2^j)` is proved for all `j` by the unit
  argument; the exhaustive check to `j <= 18` is shadow only.
- Extremal claims audited in the claim's own units: **inapplicable** (no
  inf/sup/sharpness claim beyond `sup v_2 = ∞`, which is a membership statement and
  was re-derived).
- Consequence sentences are claim surfaces: **checked separately, all hold** —
  "so K meets Z+ in an unbounded set"; "Divergence is needed for the
  accumulation-point description" (true for every eventually periodic orbit: `Λ` is a
  nonempty cycle, the derived set is empty); "in that case -1/3 itself lies in Λ (and
  C(-1/3) = 0)".
- Carry hypotheses used by a quantified argument: **pass** — divergence is carried
  explicitly in (ii)/(iii); (iv) is correctly flagged as not needing it (see (c) for
  the one loosely justified index-escape step, which is closable without extra
  hypotheses).
- A composition inherits its unproved premises: **inapplicable** — no cited claims.
- Reproducibility notes are claims: **pass** — "exit 0 = green" reproduced (exit 0 in
  both modes, 7 checks each); "--quick ~0.1 s, full ~0.3 s" observed as 0.099 s and
  0.135 s (within the stated approximation).
- Verifier quotations are claims: **flagged, not load-bearing** — the Standing
  paragraph narrates a prior fresh-context review in quantitative detail while
  stating that no record is retained and that it confers no tier; those sentences
  cannot be checked against any frozen report (Finding 3).
- Verdict words spelled in full: **pass** — this report writes refutation-failed in
  full; the extraction carries no verdict words.
- Certified-bracket functions fail loudly: **pass** — `dips_below_start` returns
  `False` (a failure) on cap exhaustion; `orbit_bookkeeping_ok`'s step cap only limits
  coverage of a per-term check and cannot turn a failing term into a pass.
- A harness leg with no failing input is decoration: **pass, with one remark** —
  failing inputs exist for every leg and seven planted falsehoods were caught
  (attack A7); leg 6 (`{-1,-2}` cycle) has a failing input but tests nothing in the
  frozen statement field (Finding 2).
- A gate that reads caches instead of re-running: **pass** — `main.py` computes
  everything on each run; no cached summaries are read.

Collatz-specific:

- 2-adic conjugacy misuse (true-for-the-shift is not true-for-the-integers):
  **absent** — no shift-space fact is transferred. `K` and `Λ` are defined directly
  from the integer orbit inside `Z_2`, and the only 2-adic inputs are compactness of
  `Z_2` and continuity of the extended map, both of which I re-derived.

Neighboring disciplines: no statistical inference occurs; the evidence's stated
coverage matches what it computes (the unbounded horn is explicitly uncovered).

## (c) Weakest steps, re-derived

1. **(iii) derived set = omega-limit set under distinctness.** Let `O = {n_k}` with
   the `n_k` pairwise distinct. If `y ∈ Λ`, then for each `m` and `ε` some `k >= m` has
   `|n_k − y|_2 < ε`; choosing `k_1 < k_2 < ...` with `|n_{k_j} − y|_2 < 2^{−j}` gives
   `n_{k_j} -> y` along infinitely many distinct indices, hence infinitely many
   distinct values in every neighborhood of `y`, so `y ∈ O'`. Conversely if `y ∈ O'`,
   `Z_2` is T1, so every neighborhood of `y` contains infinitely many points of `O`,
   hence points `n_k` with arbitrarily large `k` (distinct values have distinct
   indices), so `y ∈ cl{n_k : k >= m}` for every `m`, i.e. `y ∈ Λ`. Distinctness is
   used in both directions, exactly where the proof says divergence enters. Then
   `K = cl O = O ∪ O' = O ∪ Λ`.

2. **(iii) reverse inclusion `Λ ⊆ C(Λ)`.** Take `y = lim n_{k_j}`, `k_j -> ∞`,
   `k_j >= 1`. The points `n_{k_j − 1}` lie in compact metrizable `Z_2`, so a
   subsequence converges to some `z`. Along it `k_j − 1 -> ∞`, so for each `m` all but
   finitely many of these points lie in `{n_k : k >= m}`; thus `z ∈ cl{n_k : k >= m}`
   for every `m`, i.e. `z ∈ Λ`. Continuity gives `C(z) = lim C(n_{k_j − 1}) =
   lim n_{k_j} = y`. Sound; it uses only compactness and continuity and would hold for
   any orbit.

3. **(iv) `-1/3 ∈ Λ` and the index-escape justification.** Suppose
   `v_2(3u+1)` is unbounded over odd orbit terms. For each `j` pick an odd term `u_j`
   with `v_2(3u_j+1) >= j`, i.e. `|u_j + 1/3|_2 <= 2^{−j}`. Since `-1/3 ∉ Z+`, a fixed
   positive integer `u` has `|u + 1/3|_2 = 2^{−v_2(3u+1)} > 0`, so it can serve only for
   finitely many `j`; hence `{u_j}` is an infinite set of orbit values. Infinitely many
   distinct values occupy infinitely many distinct indices, so a subsequence has
   indices `-> ∞`, giving `-1/3 ∈ Λ`. The proof instead invokes "(i)'s distinctness",
   which (i) states only for unbounded orbits, without first noting that the orbit is
   unbounded here (it is: infinitely many values means not eventually periodic, hence
   unbounded by (i)). The conclusion is correct; the justification is one sentence
   short (Finding 1). Also re-derived: the escape of indices in the first
   equivalence of (iv) (`max_{k <= K_0} v_2(n_k)` is finite for each `K_0`), the
   bookkeeping identity `sup_k v_2(n_k) = max(v_2(n_0), sup_u v_2(3u+1))` (the initial
   halving run of `n_0` has valuations `v_2(n_0), ..., 1`; every later even term is
   `(3u+1)/2^i` with `0 <= i < v_2(3u+1)` for its most recent odd predecessor `u`, and
   `3u+1` itself is on the orbit), and the bridge (`3` is a unit of `Z_2`, so
   `2^j | 3u+1 iff u ≡ −3^{−1} (mod 2^j)`, and `−3^{−1} mod 2^j` is the truncation of
   `-1/3`).

## (d) Strongest attack

The strongest attack was on clause (iv)'s header "any positive orbit; divergence not
needed here" combined with the proof's appeal to (i)'s distinctness in the last step.
If the equivalences or the "in that case -1/3 ∈ Λ" sentence silently required
divergence, an eventually periodic orbit would be a counterexample surface: there
`Λ` is a finite set of positive integers, so `0 ∉ Λ` and `-1/3 ∉ Λ`, and the statement
needs all four predicates false. I checked this directly: for an eventually periodic
positive orbit the value set is finite, so `sup v_2(n_k) < ∞`, `v_2(3u+1)` is bounded
over the finitely many odd terms, and no odd term is within `2^{−(M+1)}` of `-1/3`
where `M = max_k v_2(n_k)` (bridge), so all four predicates are false together and the
"in that case" sentence is vacuous; `independent.py` confirms this on every
`1 <= n_0 <= 300`. In the other case (some predicate true), the orbit has infinitely
many distinct odd values and is therefore not eventually periodic, hence divergent by
(i); so distinctness is available and the last step goes through — and it goes through
even without (i), as re-derived in (c)3. The attack therefore yields only a
presentational gap (Finding 1), not a defect in the statement or an unproved
load-bearing step.

Second strongest: the derived-set identification in (iii). I tried to separate `Λ`
from `O'` for a divergent orbit — an isolated point of `O` that is nevertheless an
omega-limit point, or an accumulation point of `O` reached only along bounded indices.
Both are impossible under pairwise distinctness (see (c)1), and the proof records
exactly this dependence. Since no divergent orbit is known, only eventually periodic
orbits (where the identification is correctly stated to fail) and general topology
were available as tests.

## Attacks run

- **A1 (i) pigeonhole and liminf.** Re-derived bounded iff eventually periodic;
  unbounded implies `liminf = ∞` (finite liminf `L` puts infinitely many terms in
  `{1, ..., L+1}`, a repeat, eventual periodicity, boundedness); distinctness. Checked
  boundary cases: `C` has no fixed point in `Z+` (`x/2 = x` forces `x = 0`, `3x+1 = x`
  forces `x = −1/2 ∉ Z_2`), verified for `n <= 10^6`; the trivial cycle is bounded and
  eventually periodic; an even start `n_0 = 2^a` is an initial halving run then the
  trivial cycle. Outcome: no defect.
- **A2 (ii) compactness and forward invariance.** `K` closed in compact `Z_2`;
  `C(cl O) ⊆ cl C(O) ⊆ cl O` by continuity and `C(O) ⊆ O`. Continuity of `C` re-derived
  (odd branch an isometry, even branch 2-Lipschitz: `|x/2 − y/2|_2 = 2|x − y|_2`) and
  audited exhaustively for `k <= 12`: `x ≡ y (mod 2^k)` implies `C(x) ≡ C(y)
  (mod 2^{k−1})`, the odd branch keeps the level, and the even branch loses exactly one
  level (sharpness witnessed at every `k`). Outcome: no defect.
- **A3 (iii) derived set, decomposition, nonemptiness, both inclusions.** Re-derived
  in (c)1–2; nonemptiness by the finite intersection property on a decreasing chain of
  nonempty closed sets (`n_m ∈ cl{n_k : k >= m}`). Checked `Λ = cycle` and
  `C(Λ) = Λ` on 360 eventually periodic 2-adic orbits (positive seeds to 300, negative
  seeds `−1 .. −60`, using the residue-branch formula on integers). Outcome: no defect.
- **A4 (iv) chain of equivalences.** Re-derived all four links and the escape of
  indices (see (c)3). Bridge re-verified by a route distinct from the author's
  modular inverse: `-1/3 = Σ_{k>=0} 4^k` in `Z_2`, truncations `Σ_{2k<j} 4^k mod 2^j`,
  exhaustive over all odd residues for `j <= 20`; uniqueness of the zero of `3x+1` mod
  `2^j` for `j <= 15`; `-1/3` odd and `C(-1/3) = 0`, `C(0) = 0` exactly in rationals.
  Bookkeeping re-verified as a global identity `max_k v_2(n_k) = max(v_2(n_0),
  max_u v_2(3u+1))` (different formulation from the author's per-term membership) on
  3006 orbits including `2^100 + 27` and `2^200 + 3`; a first run of my own check
  failed on seeds 1 and 2 because I had truncated the orbit at 1, dropping the term
  `4 = 3·1+1` — the proof's orbit is infinite and the identity holds once the trivial
  cycle is carried; the fix is recorded in `independent.py`. Realizability of every
  exact valuation `j <= 200` by a CRT-engineered odd `u` (distinct from the author's
  `m`-search). Outcome: no defect.
- **A5 statement edge cases and conventions.** Even/odd on `Z_2` means residue mod 2;
  `Z+ ⊂ Z ⊂ Z_2`; "bounded" archimedean vs. closures 2-adic are kept apart correctly
  in every clause; `(ii)`/`(iii)` restricted to divergent orbits though compactness and
  invariance hold generally (a weaker, still true, statement); `(iii)`'s "Divergence is
  needed" sentence is true for every eventually periodic orbit; the convention's
  reference to `collatz_c` fixes `C` on `Z+` only (the package raises on `n <= 0`) and
  the `Z_2` extension is fixed by the formula in the statement — consistent. Outcome:
  no defect.
- **A6 author evidence rerun.** From the extraction's `evidence/` with the worktree
  root on `PYTHONPATH`: `--quick` exit 0 (7 checks, 0.099 s); full exit 0 (7 checks,
  0.135 s). What it checks: the bounded-horn shadow (every `2 <= n_0 <= 10^5` dips
  below its start; trivial cycle closes), the exhaustive bridge to `j <= 18`
  (262143 cases), realizability to `j = 60`, the most-recent-odd bookkeeping on 2007
  orbits (89314 even terms), the funnel-point truncations to `N = 256`, and the
  `{−1, −2}` cycle. Could it pass while a clause is false? Yes for (i)'s unbounded
  horn and for (ii)/(iii), which it does not test and says so; for (iv) it tests the
  bridge and bookkeeping lemmas at finite levels, which are base-case shadows of
  theorems proved for all levels. The warrant for the claim is the proof, and the
  card and index say exactly that. Outcome: reproducible; honest about coverage.
- **A7 planted controls (copy of `main.py`, `--quick`).** Eight single-substitution
  mutants: M1 bridge target `+1/3` — caught (bridge check FAIL); M2 bookkeeping
  predecessor `3u − 1` — caught; M3 funnel truncations of `+1/3` — caught; M4
  realizability asserting valuation `j+1` — caught; M5 dichotomy shadow on the `3n−1`
  twin (`c_step(n, b=−1)`, whose cycle through 5 never dips below 5) — caught; M7
  bookkeeping excluding `i = 0` (planting the false strict inequality
  `v_2(m) < v_2(3u+1)`) — caught; M8 `-1/3` asserted even — caught. M6 (loosening the
  range to `i <= v_2(3u+1)`) passes, as expected for a weakening of a check rather
  than a planted falsehood; it is reported and not counted. Outcome: every planted
  falsehood was caught.

## Findings

1. **Low severity; not load-bearing.** Proof of (iv), last paragraph: the index-escape
   step for `-1/3 ∈ Λ` is justified "by (i)'s distinctness", but (i) asserts
   distinctness only for unbounded orbits and the proof has not, at that point, said the
   orbit is unbounded — while the clause header says divergence is not needed. The step
   is correct: either note that infinitely many distinct values means the orbit is not
   eventually periodic, hence unbounded by (i); or, more simply, that infinitely many
   distinct values occupy infinitely many distinct indices, which needs no appeal to
   (i) at all. A one-sentence repair; no change to the statement.
2. **Low severity; not load-bearing.** Evidence check 6 (the `{−1, −2}` cycle) tests
   nothing in the frozen statement field; its docstring says the point `−1` is "named
   on the claim page", which is outside the extraction. Relative to L29's statement it
   is decoration (it does have a failing input). Either the statement's convention
   should name what this leg covers, or the leg belongs with whatever page names `−1`.
3. **Low severity; not load-bearing.** The Standing paragraph narrates a prior
   fresh-context review in quantitative detail (four attack legs, 6012 orbits,
   `2^200 + 3`, `k = 60`, `k = 14`, "both evidence mutants caught") while stating that
   no record is retained and the review confers no tier. Under the verification page's
   "verifier quotations are claims" rule these sentences are unverifiable from the
   repository (the evidence folder as of 2026-09-18T02:57:59Z has no
   `verify/`). The tier-0 standing is correctly asserted regardless; the
   narrative should be trimmed to what a retained record supports, or a record
   retained.

No finding is load-bearing. No counterexample, unproved load-bearing step, or
checklist failure was found.

## (e) Dependencies

`depends_on: []`. The proof cites no corpus claim; its inputs are integer pigeonhole,
compactness of `Z_2`, continuity of `C` on `Z_2` (proved inline from the statement's
parenthetical and re-derived here), and invertibility of 3 in `Z_2`. `standing_rows.md`
as of 2026-09-18T02:57:59Z holds one row, the subject's own:
`| L29 | divergence dichotomy | wall | proved | 0 | |` — status proved, tier 0, no
`stale` mark. That is the subject's standing, not a load-bearing citation; part (e) is
satisfied vacuously. Dependency reading used: the frozen `standing_rows.md`; I could
not consult the live ledger under the read set, and since there are no dependencies
nothing turns on it.

## Verdict

**refutation-failed.** The statement of L29 as of 2026-09-18T02:57:59Z survives
the commissioned attacks; all four clauses were re-derived in the reviewer's own
words, the author evidence reproduces green in both modes with every planted
falsehood caught, and the only findings are presentational.

## Limitations

- The card `_index.md` was not opened, so I could not confirm that `statement.md`
  reproduces the statement field and conventions paragraphs byte-for-byte; I take the
  extraction as the frozen subject. The proof and evidence files were confirmed
  identical to the frozen revision via git objects.
- The unbounded horn of (i) and all of (ii)/(iii) have no computational shadow because
  no divergent orbit is known; those clauses were checked by re-derivation and, where
  possible, on eventually periodic orbits where the statement says what should fail.
- The `lambda_meets_z_plus` door and the research collection linked from the
  conventions paragraphs were not read (outside the read set); nothing in the statement
  depends on them.
- The prior review narrated in the Standing paragraph could not be checked (no
  retained record; Finding 3).
- Reviewer code lives in scratch under
  `collatz/theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/refutation_review/`;
  it is not a retained `evidence/verify/` leg. If this report is graded for tier 1,
  the integrator should retain `independent.py` and `mutants.py` with the report
  under the evidence contract.

## Independence facts

Fresh context; role and model only: fresh-context session, Claude Fable 5.1. Read only
the extraction folder, `tools/` (six modules), `wiki/verification.md` and the Tiers
section of `wiki/anatomy.md`. No messages sent or received during the review; no
delegation; no tree search; no card, research page, review, grade or `evidence/verify/`
folder opened. The extracted proof and evidence match the committed files of
2026-09-18T02:57:59Z.
