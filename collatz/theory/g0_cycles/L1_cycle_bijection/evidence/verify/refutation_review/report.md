---
name: theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/report
title: 'L1 (cycle bijection) — refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L1 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): fifteen attacks on the two
  constructions, the round trips, the trivial correspondence and both
  consequence sentences, with a set-level independent leg over 13 map
  families (79 C-cycles and 79 T-cycles) and six planted controls on the
  author evidence; four findings, none a counterexample or a defect in a
  load-bearing step; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# L1 (cycle bijection) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Role: independent
  reviewer under the Collatz corpus verification contract; not the author,
  not a collaborator, no prior contact with this claim.
- **Frozen subject:** the paths named below as of 2026-09-18 (a read-only
  worktree of the repository as it stood on that date, with a clean status
  at review time).
- **Extraction folder read:** the frozen extraction of L1 as of 2026-09-18
  (a scratch folder, not filed; the subject is the text of the paths below
  as it stood on 2026-09-18, not retained), containing exactly
  `statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `standing_rows.md`. No `premises/` folder was present,
  consistent with `depends_on: []`.
- **Repository-relative paths the extraction names** (the `collatz/` prefix
  is inferred from the standing row's relative link and the repository
  instructions; I did not open the tree to confirm it):
  - `statement.md`: the `statement:` field of the L1 card, which the standing
    row locates at `collatz/theory/g0_cycles/L1_cycle_bijection/_index.md`
    (status `proved`, tier 0, `depends_on: []`; no separate Conventions
    paragraph — the statement field carries its conventions).
  - `_proof.md`: front matter `name:
    theory/g0_cycles/L1_cycle_bijection/_proof`
    (`collatz/theory/g0_cycles/L1_cycle_bijection/_proof.md`).
  - `evidence/_index.md`: `name: theory/g0_cycles/L1_cycle_bijection/evidence`
    (`collatz/theory/g0_cycles/L1_cycle_bijection/evidence/_index.md`).
  - `evidence/main.py`:
    `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/main.py`.
  - `standing_rows.md`: the L1 row of `collatz/standing.md` as of 2026-09-18.
- **Exact claim scope and convention:** maps on the positive integers Z+;
  charter map C (x/2 even, 3x+1 odd) and shortcut map T (x/2 even,
  (3x+1)/2 odd); a cycle is a finite nonempty set on which the map restricts
  to a cyclic permutation; trivial cycles {1,4,2} (C) and {1,2} (T);
  Phi(Gamma_C) = Gamma_C \ D, D = {3u+1 : u in Gamma_C odd};
  Psi(Gamma_T) = Gamma_T ∪ E, E = {3u+1 : u in Gamma_T odd}. Asserted: Phi
  maps C-cycles to T-cycles, Psi maps T-cycles to C-cycles, mutually inverse
  bijections; corresponding cycles have exactly the same odd elements; a
  C-cycle of length p with w odd elements corresponds to a T-cycle of length
  p − w with the same w odd elements; trivial corresponds to trivial; and two
  consequence sentences (no nontrivial T-cycles on Z+ iff no nontrivial
  C-cycles on Z+; any lower bound on the number of odd elements of a
  nontrivial cycle transfers verbatim between conventions).
- **Law pages read:** `wiki/verification.md` (whole page) and the `## Tiers`
  section of `wiki/anatomy.md`, both in the worktree of the repository as it
  stood on 2026-09-18.
- **Shared package read (definitions the evidence imports):**
  `tools/__init__.py`, `tools/core/__init__.py`, `tools/core/maps.py`
  (`collatz_c`, `collatz_t`, `c_step`, `t_step`), `tools/core/harness.py`
  (`Checker`, `evidence_parser`). Located by a `grep` for those four
  definition names restricted to `tools/`.
- **Not read:** the L1 card file itself (Standing, Status, History, Roadmap,
  front-matter tier), any other card, any research page, any
  `evidence/verify/` folder, any review or grade, the Lean declaration named
  in the standing row (`Collatz.L1.claim`), and nothing else in the tree.
- **Reviewer code and rerun instructions:** all filed beside this report
  under
  `collatz/theory/g0_cycles/L1_cycle_bijection/evidence/verify/refutation_review/`
  (the reviewer's scratch `work/` folder at review time); with `W` that
  folder, from the repository root:
  - `independent_leg.py` — set-level reproduction leg (structurally different
    route; see Attack A12). Run: `python3 $W/independent_leg.py`; exit 0 =
    pass; about 34 s.
  - `plant_A_phi_half.py`, `plant_B_psi_before.py`, `plant_D_psi_every.py`,
    `plant_G_phi_evens.py`, `plant_H_len.py`, `plant_I_census.py` — six
    planted-defect copies of the author harness (Attack A13). Run each with
    `PYTHONPATH=. python3 $W/<file> --quick` (at review time, with the frozen
    worktree's root on `PYTHONPATH`); each must exit 1.
  - Author evidence rerun:
    `PYTHONPATH=. python3 collatz/theory/g0_cycles/L1_cycle_bijection/evidence/main.py --quick`
    (and without `--quick`); at review time run as `main.py` from the
    extraction's `evidence/` folder with the frozen worktree's root on
    `PYTHONPATH`.

## Independence

- Fresh context: this session was started for this assignment only; it holds
  no memory of authoring, discussing or building on L1.
- Material allowed: the extraction folder, `wiki/verification.md`,
  `wiki/anatomy.md` 'Tiers', and `tools/` in the read-only worktree. Material
  actually read: exactly the files listed in the Subject block. The only
  search executed was `grep -rn` for the four imported definition names
  inside `tools/`.
- Frozen subject unchanged: the worktree was the repository as it stood on
  2026-09-18 with a clean `git status`; the extraction files name the paths
  above and were the bytes read and run.
- No messages were received from or sent to any other agent or person during
  the review; no delegation; no subagents.
- No excluded content reached this context. Nothing in this report derives
  from anything outside the read set above.
- Nothing was created, edited or deleted in the read-only worktree or in the
  main checkout; the reviewer wrote only under a scratch folder outside the
  repository.

## (a) Restatement

Work on Z+ = {1, 2, 3, ...}. C(x) = x/2 for even x and 3x+1 for odd x;
T(x) = x/2 for even x and (3x+1)/2 for odd x. Call a finite nonempty set
S ⊂ Z+ an f-cycle when f maps S into S and f|S is a single cyclic permutation
of S (equivalently, S is the orbit of a periodic point). For a C-cycle Gamma_C
let D be the set of numbers 3u+1 over the odd u in Gamma_C and put
Phi(Gamma_C) = Gamma_C \ D. For a T-cycle Gamma_T let E be the set of numbers
3u+1 over the odd u in Gamma_T and put Psi(Gamma_T) = Gamma_T ∪ E. The claim:

1. For every C-cycle Gamma_C, Phi(Gamma_C) is a T-cycle.
2. For every T-cycle Gamma_T, Psi(Gamma_T) is a C-cycle.
3. Psi(Phi(Gamma_C)) = Gamma_C for every C-cycle and Phi(Psi(Gamma_T)) =
   Gamma_T for every T-cycle, so Phi and Psi are mutually inverse bijections
   between {C-cycles on Z+} and {T-cycles on Z+}.
4. Gamma_C and Phi(Gamma_C) have the same set of odd elements; if |Gamma_C| = p
   and Gamma_C has w odd elements then |Phi(Gamma_C)| = p − w with the same w
   odd elements.
5. Phi({1,4,2}) = {1,2} and Psi({1,2}) = {1,4,2}.
6. Consequence 1: (there is no T-cycle on Z+ other than {1,2}) iff (there is
   no C-cycle on Z+ other than {1,4,2}).
7. Consequence 2: any lower bound on the number of odd elements of a
   nontrivial cycle proved for one of C, T holds, with the same wording, for
   the other.

## Attacks run

Each attack is named, then its outcome.

- **A1 — Step (1), closure of Gamma' = Gamma_C \ D under T (re-derived).**
  D ⊂ Gamma_C because D = C(odd elements) and C(Gamma_C) = Gamma_C. For even
  x ∈ Gamma': T(x) = x/2 = C(x) ∈ Gamma_C; if x/2 ∈ D then x/2 = C(u) with u
  odd in Gamma_C, so x/2 has two C-preimages in Gamma_C (x even, u odd, hence
  distinct), contradicting injectivity of C|Gamma_C. For odd x ∈ Gamma':
  3x+1 = C(x) ∈ Gamma_C is even, T(x) = (3x+1)/2 = C(3x+1) ∈ Gamma_C; if
  T(x) ∈ D then T(x) = C(u) with u odd, giving two distinct C-preimages
  (3x+1 even, u odd). Holds. The "no two consecutive odd elements in a
  C-cycle" fact is exactly "C(odd) = 3x+1 is even", which the proof states in
  both the odd case and the walk. Outcome: no defect.
- **A2 — Step (1), single cycle of length p − w (re-derived).** With Gamma_C
  in C-order x_0, ..., x_{p−1}, x_j ∈ D iff its unique C-preimage x_{j−1} is
  odd. So the survivors are the x_j with x_{j−1} even. If x_j is even,
  T(x_j) = x_{j+1} and x_j even makes x_{j+1} a survivor; if x_j is odd,
  x_{j+1} = 3x_j+1 ∈ D is even, so x_{j+2} = T(x_j) is a survivor. Hence T
  sends each survivor to the next survivor in cyclic C-order; iterating from
  any survivor returns to it after exactly |survivors| steps. |D| = w since
  u ↦ 3u+1 is injective and D ⊂ Gamma_C, so |Gamma'| = p − w. Only even
  elements are removed. Outcome: no defect.
- **A3 — Nonemptiness of Gamma' / w ≥ 1.** If Gamma_C had no odd element, C
  halves every element and x_0 = C^p(x_0) = x_0/2^p forces p = 0 because
  x_0 ≠ 0. Holds on Z+ (and on Z \ {0}). Outcome: no defect; see Finding 4
  for the x_0 ≠ 0 remark.
- **A4 — Step (2), disjointness and the C-walk (re-derived).** If 3u+1 ∈
  Gamma_T for odd u ∈ Gamma_T then T(3u+1) = (3u+1)/2 = T(u) with u ≠ 3u+1
  (parity), contradicting injectivity of T|Gamma_T. |E| = w' by injectivity.
  The C-walk from y_0 in T-order: even y_i ↦ y_{i+1}; odd y_i ↦ 3y_i+1 ∈ E ↦
  (3y_i+1)/2 = y_{i+1}. All p' + w' elements are distinct (Gamma_T distinct,
  E distinct, E ∩ Gamma_T = ∅) and the walk visits each once before returning
  to y_0, so C|(Gamma_T ∪ E) is one cyclic permutation. Psi(Gamma_T) ⊂ Z+
  since 3u+1 > 0. Outcome: no defect.
- **A5 — Step (3), round trips on the nose.** Phi preserves the odd
  elements, so E' computed from Phi(Gamma_C) equals D; (Gamma_C \ D) ∪ D =
  Gamma_C because D ⊂ Gamma_C. Psi preserves the odd elements, so D' computed
  from Psi(Gamma_T) equals E; (Gamma_T ∪ E) \ E = Gamma_T because
  E ∩ Gamma_T = ∅. Both composites are literally the identity on the
  respective sets of cycles, so Phi and Psi are mutually inverse bijections.
  Outcome: no defect.
- **A6 — Step (4), trivial-cycle boundary case.** Phi({1,4,2}) = {1,4,2} \
  {4} = {1,2}; Psi({1,2}) = {1,2} ∪ {4} = {1,4,2}. By injectivity of Phi and
  Psi, no other C-cycle maps to {1,2} and no other T-cycle maps to {1,4,2}.
  Outcome: no defect.
- **A7 — Consequence sentence 1 audited alone.** From A5 and A6 the
  bijection restricts to a bijection between nontrivial C-cycles and
  nontrivial T-cycles on Z+, so one set is empty iff the other is. Outcome:
  no defect.
- **A8 — Consequence sentence 2 audited alone ("transfers verbatim").**
  For a bound of the form "every nontrivial cycle has at least N odd
  elements" with N a constant, or N depending only on data the bijection
  preserves (the odd elements themselves; the minimum element, which is odd
  in a positive C-cycle and so survives Phi), the transfer is immediate from
  identical odd-element sets. I then tried to break the word "verbatim" with
  a lower bound whose threshold references cycle length, which is
  convention-dependent (p vs p − w). On Z+: multiplying T(y)/y around a
  T-cycle gives 2^{p'} = ∏_{u odd}(3 + 1/u) ≤ 4^{w}, so every T-cycle has
  w ≥ p'/2, with equality only for {1,2}; every C-cycle has w ≤ p/2 since
  C(odd) is even. So the true T-statement "a nontrivial T-cycle has more than
  half its length odd" would, transferred word for word, be false for every
  nontrivial C-cycle — but only if one exists, so no witness can be exhibited
  in Z+. Outcome: a wording overreach under a literal reading, not a
  disproof; filed as Finding 1 (minor). The proof's Remark 1 already states
  that length-counted statements must name their map.
- **A9 — Statement edge cases and conventions.** One-element cycles are
  covered by the definition (a cyclic permutation of a singleton is a fixed
  point); none exist on Z+ for C or T (fixed points would be 0 or −1), and
  the argument does not need to exclude them. The set-based definition of
  cycle agrees with the orbit-of-a-periodic-point definition. Phi and Psi are
  well-defined set operations independent of any chosen order. The maps are
  declared on Z+ and both consequence sentences are read on Z+. Outcome: no
  defect.
- **A10 — Author evidence rerun.** `main.py --quick`: exit 0, "ALL CHECKS
  PASS (23 checks)", 0.16 s wall. `main.py` (full, R = 20000): exit 0, "ALL
  CHECKS PASS (23 checks)", 0.54 s wall. Python 3.13.12, `tools` supplied by
  the frozen worktree on `PYTHONPATH`. What it checks: fixtures ({1,2} and
  {1,4,2} via the tools maps; three negative T-cycles close with lengths 1, 3,
  11); Psi({1,2}) = {1,4,2} and Phi({1,4,2}) = {1,2}; the traversal-order
  bridge on four T-cycles (Psi gives a C-cycle in order with no repeats,
  length p + w, same odd set, Phi returns the original list); a T-side census
  over [−R, R] \ {0} equal to the four known T-cycles with the bridge on each;
  a C-side census equal to the four known C-cycles with Phi landing on a
  T-cycle for each and the census minima matching; a 3u − 1 mutation that
  must fail. Outcome: green; docstring matches behaviour.
- **A11 — Reproducibility notes as claims.** "Runtime: < 1 s" — confirmed
  (0.16 s / 0.54 s). "R = 2000 (--quick), 20000 (full)" — matches lines
  216–217. "Exit 0 iff all checks pass" — `Checker.finish` returns 0 iff at
  least one check ran and none failed. The sweep's 1000-step cap: I counted
  the starts in [−20000, 20000] \ {0} that fail to close within the cap under
  T and under C — zero in both (maximum steps to first repeat: 187 under T,
  297 under C), so the census is exhaustive over its range as stated. Outcome:
  no mismatch.
- **A12 — Independent reproduction leg, structurally different route**
  (`work/independent_leg.py`, exit 0). Route differences from the author's:
  (i) cycles are tested at set level (f maps S into S, injectively, and one
  orbit covers S), not as ordered traversal lists; (ii) Phi and Psi are
  computed exactly as the statement defines them (set difference / union),
  not by inserting after odd elements in traversal order; (iii) both censuses
  are discovered independently by sweeping and Phi, Psi are checked to map
  census onto census with both composites the identity; (iv) the proof uses
  only four facts — mu + b even for odd u, T(odd) = C(C(odd)) and T(even) =
  C(even), unique preimage inside a cycle, and (m − 1)u ≠ −b by parity — all
  of which hold for any odd m, b on Z \ {0}, so the same construction was
  stress-tested on 13 families (3x+1 on Z including the three negative
  cycles, 3x−1, 5x±1, 3x±5, 3x±7, 7x+1, 3x+11, 3x+13, 3x+17, 3x+19), 79
  C-cycles and 79 T-cycles in all, with cycle sizes up to 49 and many T-cycles
  containing consecutive odd elements (a shape the positive 3x+1 census, which
  is only {1,2}, cannot exercise). Every family passed all twelve per-family
  checks (set-level cyclicity of every census member; Phi(C-census) =
  T-census; Psi(T-census) = C-census; Psi∘Phi = id; Phi∘Psi = id; Phi(S) is a
  T-cycle; Psi(S) is a C-cycle; same odd elements and |Phi(S)| = p − w;
  D ⊂ S with |D| = w; E ∩ S = ∅ with |E| = w; no C-cycle has consecutive odd
  elements; every cycle has an odd element), plus: positive 3x+1 census is
  exactly the trivial pair; nontrivial ↔ nontrivial on the negative side; the
  minimum of every positive C-cycle in four families is odd and preserved by
  Phi. Why the suspected bug classes cannot hit both routes the same way: an
  order-dependent slip (wrong insertion position, wrong successor) is
  invisible to set-level operations, and a set-level slip (wrong D, wrong
  disjointness) is checked here against censuses the author's ordered
  construction never produced. Outcome: agreement; no defect.
- **A13 — Planted controls on the author harness** (six mutated copies, each
  exit 1): A — Phi drops only images of u ≡ 1 (mod 4): caught by the C-sweep
  legs on the negative cycles (passes on {1,4,2} alone). B — Psi inserts 3u+1
  before rather than after the odd element: caught by every bridge check with
  w ≥ 1 and p ≥ 2. D — Psi inserts after every element: caught by the
  trivial-correspondence and bridge checks. G — Phi removes all even elements:
  caught by the C-sweep legs (passes on {−1,−2} alone since {−1} is a
  T-fixed point). H — length assertion p + w + 1: caught by all eight bridge
  checks. I — census expectation with a fifth cycle: caught by the sweep leg.
  Outcome: the harness detects each planted wrong bridge.
- **A14 — Decorative-leg check.** From A13 every leg has a named failing
  input: fixtures (a changed tools map), trivial correspondence (plant D),
  bridge (plants B, D, H), T-census (plant I), C-census legs (plants A, G),
  census bijection (plants A, G); the mutation leg is the author's own
  meta-check. No leg is tautological. No cache is read; every check
  recomputes. Outcome: no defect.
- **A15 — Consecutive-odd search.** Across all 79 C-cycles in A12 no C-cycle
  has two consecutive odd elements (as the proof's parity fact demands), and
  the T-cycles contain 7 (3x+1 on Z), 4 (5x+1), 31 (3x+5), 37 (3x+13), ...
  consecutive-odd pairs, each handled correctly by Psi's one insertion per
  odd element. Outcome: no defect.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **inapplicable** — no density or
  almost-all statements; every assertion is for every cycle.
- induction that presupposes termination: **inapplicable** — no induction and
  no termination assumption; the argument is a finite walk around a given
  cycle.
- probabilistic or averaging heuristics presented as proofs:
  **inapplicable** — none present.
- circular use of a statement equivalent to the claim: **checked, absent** —
  the proof uses only the definition of a cycle (bijectivity of the
  restriction) and parity arithmetic.
- exceptional sets dropped from density arguments: **inapplicable**.
- finite verification cited as more than base-case coverage: **checked,
  absent** — the proof is a general argument; `main.py` explicitly disclaims
  ("exhaustion is data — reaching a cycle from every start is not this
  claim") and its census is not cited as the proof.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **inapplicable**.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** — no axiom
  systems or certificate classes.
- Uniformity over an infinite family asserted from finitely many instances:
  **checked, absent** — the per-cycle assertions are proved for every cycle
  by the argument; no constant is claimed uniform from instances.
- Extremal claims audited in the claim's own units: **inapplicable** — no
  sharpness or inf/sup sentence.
- Consequence sentences are claim surfaces: **checked** — sentence 1 holds
  (A7); sentence 2 holds under its natural reading and is overbroad under a
  literal reading that lets the bound's threshold reference cycle length
  (A8, Finding 1, minor).
- Carry hypotheses actually used by a quantified argument: **checked,
  present** — the only hypotheses used are finiteness, nonemptiness and
  cyclic-permutation of the restriction, all in the stated definition of a
  cycle; the nonemptiness step also uses x_0 ≠ 0, automatic on Z+.
- A composition inherits its unproved premises: **inapplicable** — no cited
  premise; `depends_on: []` and no claim is named in statement or proof.
- Reproducibility notes are claims: **checked, all match** (A10, A11).
- Verifier quotations are claims: **inapplicable to the reviewer** — the
  card's standing text is outside the subject; the evidence index in the
  extraction contains no verifier quotation.
- Verdict words spelled in full: **complied with** in this report; the
  subject carries no verdict words.
- Certified-bracket functions fail loudly: **inapplicable** — no numeric
  brackets; the sweep's step cap silently skips unclosed starts but does not
  certify them and, at both R values, skips none (A11).
- A harness leg with no failing input is decoration: **checked, absent**
  (A13, A14).
- A gate that reads caches instead of re-running is defective: **checked,
  absent** — `main.py` recomputes every check.
- Collatz-specific, 2-adic conjugacy misuse: **inapplicable** — no 2-adic
  or shift argument; the objects are the integer cycles themselves.

Neighbouring disciplines: no statistical inference is made (correlated
samples inapplicable); the evidence's coverage is stated as exactly what it
runs (fixtures plus censuses over [−R, R]) and matches (A10, A11).

## (c) Weakest steps, re-derived

1. **Closure of Gamma_C \ D under T (odd case).** Let x be odd in Gamma' and
   suppose T(x) = (3x+1)/2 lies in D, i.e. equals 3u+1 = C(u) for an odd u in
   Gamma_C. Also T(x) = C(3x+1) with 3x+1 = C(x) in Gamma_C even. Then the
   element T(x) of Gamma_C has two C-preimages in Gamma_C, one even (3x+1)
   and one odd (u), which are distinct by parity; this contradicts the
   injectivity of C on Gamma_C, which is part of "cyclic permutation". The
   even case is identical with x itself in the role of 3x+1. Nothing else is
   used; the step is sound.
2. **E ∩ Gamma_T = ∅ (Psi is a genuine enlargement).** If 3u+1 ∈ Gamma_T
   for odd u ∈ Gamma_T, then since 3u+1 is even, T(3u+1) = (3u+1)/2 = T(u).
   As 3u+1 is even and u odd they differ, so T fails to be injective on
   Gamma_T — contradiction. Consequently |Gamma_T ∪ E| = p' + w' and
   (Gamma_T ∪ E) \ E = Gamma_T exactly, which the round trip Phi∘Psi = id
   needs. Sound.
3. **The T-walk on the survivors is a single cycle of length p − w.** The
   characterization "x_j survives iff x_{j−1} is even" (via uniqueness of
   the C-preimage) makes "T-successor of a survivor = next survivor in
   cyclic C-order" precise; a cyclic order on a subset visited by "next
   element" is one cycle of the subset's size. |D| = w uses that u ↦ 3u+1 is
   injective and D ⊂ Gamma_C. Sound.

## (d) Strongest attack

The strongest attack was on the second consequence sentence, "any lower
bound on the number of odd elements of a nontrivial cycle transfers verbatim
between the two conventions" (A8). I looked for a lower bound on the odd
count that is a theorem for one map and false for the other. Because the
bijection preserves the odd set exactly, any bound whose threshold is a
constant, or depends only on the odd elements or on the (odd, preserved)
minimum element, transfers with no change — so the attack has to route
through cycle length, the one statistic the bijection changes. On Z+ the
product identity around a T-cycle gives 2^{p'} = ∏_{u odd}(3 + 1/u) ≤ 4^w,
hence w ≥ p'/2 for every T-cycle (strict for nontrivial ones), while every
C-cycle has w ≤ p/2 because C(odd) is even. The T-theorem "a nontrivial
T-cycle has more than half of its length odd", read word for word for C, is
false for every nontrivial C-cycle. The attack does not produce a
counterexample on Z+ because it needs a nontrivial cycle to exist; it shows
only that the sentence, under a reading in which "lower bound" may be a
length-relative threshold, asserts something not proved (and equivalent to
the open problem). Under the natural reading — a lower bound N on the count,
N not a function of the map-dependent length, which is what "the same odd
elements ... transfers verbatim" is saying and what the proof's Remark 1
explicitly delimits — the sentence is true and the attack fails. I therefore
record it as a wording finding, not a refutation. All attacks on the
load-bearing content (A1–A7, A9, A12, A13) failed to find any defect.

## Findings

1. **Consequence sentence 2 is overbroad under a literal reading.**
   Severity: minor. Load-bearing: no (the bijection, odd-set identity, length
   count, trivial correspondence and consequence sentence 1 are unaffected).
   "Any lower bound on the number of odd elements of a nontrivial cycle
   transfers verbatim" is true for bounds whose threshold does not depend on
   cycle length (constants; functions of the odd elements or of the minimum
   element). A bound whose threshold references cycle length does not
   transfer verbatim, because length is convention-dependent; witness
   analysis in (d): on Z+, w ≥ p'/2 holds for every T-cycle while w ≤ p/2
   holds for every C-cycle; on Z \ {0}, where the proof's Remark 2 says the
   construction works unchanged, "w ≥ 0.6 × length" holds for all three
   negative T-cycles (1/1, 2/3, 7/11) and fails for the negative C-cycle
   {−1, −2} (1/2). Remark 1 of the proof already states the caveat.
   Suggested repair (statement wording only): "any lower bound on the number
   of odd elements of a nontrivial cycle that does not refer to the cycle's
   length transfers verbatim", or "the odd-element count of a nontrivial
   cycle is the same in both conventions, so a lower bound on it proved for
   one map holds for the other".
2. **Evidence index description is a literal ellipsis.** Severity:
   informational. Load-bearing: no. `evidence/_index.md` lists
   `main.py: ...` with no description. This may be a generated placeholder
   filled by tooling; I cannot tell from the extraction.
3. **Falsifiability of the Phi-side legs rests on the negative cycles.**
   Severity: informational. Load-bearing: no. Plant A passed on {1,4,2} and
   plant G passed on {−1,−2}; each was caught only by the other census
   members. The harness as a whole catches every plant, but a future
   restriction of the sweeps to Z+ would leave the C-sweep legs with a single
   (trivial) cycle and much weaker discrimination. The C-side leg also checks
   Psi∘Phi = id only through census-minimum equality plus the T-side round
   trips (sufficient, because disjoint cycles are identified by their
   minimum), not elementwise.
4. **Remark 2's "nothing above uses positivity" needs x_0 ≠ 0.** Severity:
   informational. Load-bearing: no (outside the statement's domain Z+). The
   nonemptiness argument "x_0 = x_0/2^p forces p = 0" uses x_0 ≠ 0; on
   Z \ {0}, where the remark applies, that holds. (For {0}, an all-even
   C-cycle, Phi({0}) = {0} is still a T-cycle, so only the argument, not the
   conclusion, would need adjusting.)

No finding is a real defect in the frozen statement or in a load-bearing
step of the proof.

## (e) Dependencies and dependency standing

- Premises cited by the statement or proof: **none.** `depends_on: []`; the
  statement and `_proof.md` name no other claim; the proof's only input is
  the definition of a cycle. No `premises/` folder was supplied, consistent
  with this.
- `standing_rows.md` as of 2026-09-18 contains only the subject's own row:
  `L1 | cycle bijection | g0_cycles | proved | 0 | Collatz.L1.claim`. The
  subject's own tier is outside the reviewer's judgment; the Lean name was
  not examined (outside the read set).
- Dependency reading used: frozen ledger as of 2026-09-18; with no
  premises there is nothing whose live standing could differ. Nothing
  pending.

## Verdict

**refutation-failed.** The frozen statement of L1 as of 2026-09-18 survived
every attack on its load-bearing content: closure of Gamma_C \ D under T
(A1), the single-cycle and p − w count (A2, A3), disjointness and the C-walk
for Psi (A4), both round trips on the nose (A5), the trivial-cycle boundary
(A6), consequence sentence 1 (A7), the statement's conventions and edge cases
(A9), the author evidence rerun and its reproducibility notes (A10, A11), a
structurally different set-level reproduction leg across 13 map families
(A12), and six planted controls (A13). The one surviving finding (Finding 1)
is a wording overreach in consequence sentence 2 under a literal reading that
the proof's own Remark 1 already delimits; it is not a disproof and not a
defect in a load-bearing step.

## Limitations

- No nontrivial cycle on Z+ is known, so on the statement's own domain the
  bijection can only be instantiated on the trivial pair; the claim rests on
  the general argument, which I re-derived, and on stress tests over Z \ {0}
  and generalized (m, b) families whose cycles satisfy exactly the four facts
  the proof uses.
- I did not read the L1 card, the Lean declaration `Collatz.L1.claim`, any
  other card, research page, review or grade. Whether the card's standing
  text or the Lean statement match the reviewed statement is outside this
  report.
- The `collatz/` prefix on the repository-relative paths is inferred from
  the standing row's relative link and the repository instructions, not
  confirmed by opening the tree.
- The author evidence was run with the frozen worktree's `tools/` on
  `PYTHONPATH` as commissioned, not through the repository's own virtual
  environment.
- Finding 1 is a judgment about wording; the grader decides whether the
  literal reading is the operative one. Under the reading I consider natural
  the sentence is correct.
- The `...` in `evidence/_index.md` (Finding 2) may be filled by wiki
  tooling; I could not determine this from the extraction.

## Independence facts

- Fresh context: a new session created for this assignment; no authorship,
  collaboration or prior contact with L1 or its evidence.
- Read set: the extraction folder (5 files), `wiki/verification.md`,
  `wiki/anatomy.md` 'Tiers', and `tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/maps.py`, `tools/core/harness.py` in
  the read-only worktree of the repository as it stood on 2026-09-18.
  Nothing else was opened; the only search was a `grep` for four definition
  names inside `tools/`.
- No messages sent or received; no delegation; no subagents.
- Frozen subject unchanged: the worktree was the repository as it stood on
  2026-09-18, clean status; the extraction bytes were the bytes read and
  executed.
- No excluded content reached this context.
- Reviewer: fresh-context session, Claude Fable 5.1.
