---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/report
title: L9 (bad set structure) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L9 at revision a9fa24a6a by a
  fresh-context session (Claude Fable 5.1): thirteen attacks -- parts (0)
  to (d) re-derived clause by clause, the map bridge computed on 307
  fixed-step prefixes not cut at 1 (300 seeded above 2^68), the (d)
  union identity on the inhabited 3n-1 cousin, the author evidence rerun
  and ten planted mutants -- with the runnable attack.py; verdict
  refutation-failed, four precision findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T04:30:00Z
updated: 2026-09-18T04:30:00Z
---

# L9 (bad set structure) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Role: independent
  reviewer under the verification contract; not the author, not a
  collaborator, no prior context on L9.
- **Charge:** refutation of the whole claim (statement and proof), tier-1
  contract.
- **Frozen subject revision:** `a9fa24a6a` (full
  `a9fa24a6a4db77c155acdac8bdca4b0df2d4e4dc`), read-only checkout in a
  worktree of that revision. `git rev-parse HEAD` returned that hash before
  and after the review; `git status --short` was empty both times (no tracked
  file changed).
- **Claim scope and convention:** the whole `statement:` field of
  `collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md` — parts
  (0), (a), (b), (c), (d) and the consequence sentence of (0) — with the
  in-statement convention `[map: C, with the T and Syr bridges of part (0)
  in-statement]`, orbits including their start (k >= 0), `sigma_M(n)` the
  least k >= 1 with `M^k(n) < n`, and the floor `V = 2^68` entering as a
  literature hypothesis (Barina 2020). The ledger row `| L9 |` in
  `collatz/lemmas.md` at a9fa24a6a carries the same statement text verbatim.
- **Paths read (repository-relative, at a9fa24a6a):**
  - `wiki/verification.md` (whole page)
  - `wiki/anatomy.md` (section `## Tiers`, lines 280–322)
  - `collatz/theory/g2_divergence/b1/L9_bad_set_structure/_index.md` (whole
    file — see Independence for the sections this exposed beyond the allowed
    statement and Conventions)
  - `collatz/theory/g2_divergence/b1/L9_bad_set_structure/_proof.md` (whole)
  - `collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/_index.md`
    (whole)
  - `collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`
    (whole)
  - `tools/core/harness.py` lines 1–120 (`Checker`, `evidence_parser`),
    `tools/core/maps.py` lines 25–110 (`collatz_c`, `collatz_t`, `syracuse`,
    `c_step`), `tools/core/orbits.py` lines 50–100 (`orbit_until`) — the
    helpers `main.py` imports
  - `collatz/standing.md` (header and the `| L9 |` row)
  - `collatz/lemmas.md` (the `| L9 |` row only)
  - `collatz/library/barina_2020_convergence_verification/_index.md` lines
    1–60 (the one literature premise the proof cites; front matter, source
    block, and the "Historical result and reading status" paragraph)
- **Not read:** research pages, roadmaps, any other claim's card or
  `evidence/verify/`, any review or grade, the Barina PDF and its
  `historical_verification_scope` page, `wiki/anatomy.md` outside `## Tiers`,
  the rest of `tools/`. No `evidence/verify/` folder exists under the L9 card
  (the `evidence/` folder holds only `_index.md` and `main.py`).
- **Independent reasoning and code:** the mathematical re-derivations are in
  parts (c) and (d) below. Computational attacks live in scratch
  (`collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_a9fa24a6a/attack.py`,
  the mutants tabulated in the Appendix); their full content is reproduced in
  the Appendix so the report is self-contained. Rerun: with the frozen
  checkout on `PYTHONPATH`,
  `python collatz/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py
  [--quick]`; the appendix scripts need only a Python 3 interpreter.

## Independence

- Fresh context: this session received only the assignment text. No message
  was sent or received besides it; no delegation to any other agent or
  session.
- Material actually read is the list above. Two deviations from the
  commissioned read set, disclosed:
  1. **Inadvertent exposure of the card's excluded prose.** I printed the
     whole `_index.md`, which contains, beyond the statement and Conventions,
     the Significance, Honesty, How to verify, Area frame, Standing and Roadmap
     sections. The Standing section summarizes a prior, unretained review in a
     few lines (its attack list and two "evidence-precision findings",
     described as repaired). I did not act on that summary: my evidence
     findings below (F3, F4) were derived from the current code and
     demonstrated by mutants; where they may overlap with what that summary
     names, I say so. No mathematical content beyond the statement and proof
     reached me from those sections. The grader decides whether this exposure
     is disqualifying.
  2. **Library card.** I read the front matter and result paragraph of the
     Barina 2020 library card because the proof consumes it as its only
     external premise. The assignment allowed "cards of the premises the proof
     cites"; I read it as covering this source card.
- Searches: `grep` for the `| L9 |` rows and for the definitions of the seven
  imported `tools` helpers (restricted to `tools/`). No broad tree search.
- Side effects on the read-only checkout: none to tracked files. Running the
  evidence with the frozen `tools/` on `PYTHONPATH` wrote git-ignored
  `__pycache__/` directories under `tools/` (`.gitignore:26`); I did not
  delete them, per the no-edit instruction.
- The frozen subject stayed unchanged: the commit resolves and the paths above
  are what was read.

## (a) Restatement

Let `C(n) = n/2` (n even) or `3n+1` (n odd); `T(n) = n/2` (n even) or
`(3n+1)/2` (n odd); `Syr(n)` = odd part of `3n+1` for odd n. Orbits include
their start. `B` is the set of positive integers whose C-orbit never visits 1.
`V = 2^68`, taken as a hypothesis from the literature: every positive
`n <= V` reaches 1 under C. `sigma_M(n)` is the least `k >= 1` with
`M^k(n) < n`, infinity if none, for `M` in {C, T}. The claim asserts:

- **(0)** For every positive n: (i) every T-orbit value of n is a C-orbit
  value of n, and every C-orbit value of n is a T-orbit value or is `3m+1`
  where m is odd, a T-orbit value, and the immediately preceding C-orbit
  value; (ii) 1 is a C-orbit value iff it is a T-orbit value; (iii) for every
  `x >= 1`, some C-orbit value is `<= x` iff some T-orbit value is `<= x`.
  Consequence: B is the same set under C- and T-orbit definitions, and, on
  odd n, under the Syr-orbit definition.
- **(a)** For `n in B`, every C-orbit value of n is in B; `C(B) ⊆ B`; for
  `n > 1`, `n in B` iff `C(n) in B`.
- **(b)** For `n in B` and every `k >= 0`, `C^k(n) > V`; so `min B > V`.
- **(c)** `B = B_div ⊔ B_cyc` with `B_div` = elements of B whose C-orbit
  values are pairwise distinct (equivalently, whose orbit is unbounded) and
  `B_cyc = B \ B_div`; each `B_cyc` orbit is eventually periodic, its eventual
  cycle avoids 1, lies entirely above V and entirely inside B; each `B_div`
  orbit satisfies `C^k(n) -> infinity`.
- **(d)** Every B-orbit attains a minimum `m`; `m in B`, `m > V`,
  `C^k(m) >= m` for all `k >= 0`, `sigma_C(m) = sigma_T(m) = infinity`. With
  `S_V = {m > V : sigma_T(m) = infinity}` and `PredTree(m)` = positive
  integers whose C-orbit visits m: `S_V ⊆ B`, `B ≠ ∅ iff S_V ≠ ∅`, and
  `B = ⋃_{m in S_V} PredTree(m)`.

Status on the card: `proved`, `tier: 0`, `depends_on: []`, no Lean pin.

## Attacks run

| # | Attack | Outcome |
| --- | --- | --- |
| A1 | Re-derive (0)(i)–(iii) and the Syr consequence, hunting for a C-value that is neither a T-value nor an intermediate, and for a dip that one orbit makes and the other misses | Failed to refute. Intermediates `3m+1` are even and exceed m; a C-dip at an intermediate implies a T-dip at its odd predecessor m (< 3m+1). Syr-values are exactly the odd T-values because the T-steps after an odd step divide `3m+1` by 2 until odd. |
| A2 | Re-derive (a) with n = 1, 2, 4 and the "for n > 1" boundary | Failed to refute; the equivalence even holds at n = 1 (1 ∉ B, C(1) = 4 ∉ B), so the restriction is a harmless weakening. |
| A3 | (b): does the floor hypothesis match its source, and is it used as more than base-case coverage? Read the Barina library card's statement | The proof uses the floor once, as base-case coverage. The source card reports the source's literal statement as strict (`< 2^68`) with descent semantics, while L9 attributes the inclusive reach-1 form to it. The gap closes by two elementary steps not written on the page (Finding F1). |
| A4 | (b) boundary case `B = ∅`: is `min B > V` well-formed? | `min ∅` is undefined without a convention (Finding F2, cosmetic). |
| A5 | (c): search for an orbit that is neither pairwise distinct nor eventually periodic; for a `B_cyc` cycle touching 1 or dipping to `<= V`; for a bounded `B_div` orbit | Failed to refute: determinism gives the dichotomy; (a) and (b) place the cycle in B above V; pairwise-distinct positive integers visit `{1..M}` at most M times. |
| A6 | (d): try to build `m in S_V \ B`, or `n in PredTree(m) \ B` for `m in S_V` (an orbit visiting 1 before reaching m), or an orbit minimum with finite `sigma_T` | Failed to refute: `m > 1` makes a visit to 1 a strict T-dip; the orbit of 1 is `{1,4,2}` so a pre-m visit to 1 forces `m <= 4 <= V`; T-values are C-values `>= m` by (0)(i). |
| A7 | Independent computation (Appendix, `attack.py`, exit 0): (0)(i)/(iii) via set containment, intermediate identification and dip agreement for 20+ bounds x on 307 seeds (300 random in [2^68, 2^90], plus 2^68−1, 2^68, 2^68+1, 2^71, 3, 7, 27) over 400 T-steps, prefixes not cut at 1; Syr-prefix = odd T-values on 200 random odd seeds in [2^68, 2^80] and all odd n <= 5000 | All pass. Primitive differs from the author's (no interleaving construction). |
| A8 | Independent computation on the inhabited 3n−1 cousin, N = 30000: `S = {m>1 : sigma_T'(m) = ∞} ⊆ bad`; every bad orbit minimum lies in S; `bad ∩ [1,N] = ⋃_{m∈S} PredTree(m) ∩ [1,N]` computed by forward hitting; `sigma_C' = ∞ iff sigma_T' = ∞` for all `2 <= m <= N`; forward closure; floor analog (`n <= 4` reach 1, `min bad = 5`, cycle members > 4 and bad) | All pass. This exercises the (d) equivalence and union identity in a setting where B's analog is inhabited, which the author evidence does not check in this form. |
| A9 | Inclusive endpoint: compute the C-orbit of `2^68` | `C^68(2^68) = 1`; the inclusive form of the floor follows from the strict one. |
| A10 | Author evidence rerun verbatim, both modes | `main.py --quick`: exit 0, 10/10 checks, 0.23 s. `main.py`: exit 0, 10/10 checks, 1.70 s. Matches the "exit 0 = green; ~0.2 s / ~1.5 s" reproducibility note. |
| A11 | Planted controls: ten mutants of `main.py` run from scratch (Appendix) | Caught (exit 1): M1 wrong interleave parity; M2 prefix without intermediates; M4 structure leg with m := start value; M9 Syr list shifted; M10 horizon 10. Not caught (exit 0, 10/10): M3 (interleave conjunct removed and C corrupted to 5n+1 inside `prefix_dip_bridge` — minima conjunct alone passes); M5–M8 (each of the four structure-leg sub-checks deleted — output unchanged). Findings F3, F4. |
| A12 | Could `main.py` pass while a clause is false? | Yes for (b): it checks only `n <= 20000`; a failure of the literature floor anywhere in `(20000, 2^68]` would leave it green. That is what the statement declares (literature input, not re-run). For (0), (a), (c), (d), which are theorems for every deterministic map, no input can falsify them, so the evidence can only illustrate them; see F4. |
| A13 | Consumed-row derivation from the frozen bytes | The statement and proof cite no `L<n>` row. L25 is named in Conventions as a cross-filing only, with the proof explicitly self-contained; Terras 1976 / Everett 1977 appear only in Remark 1 as context. The assignment's empty consumed-row list matches. |

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** Every step is pointwise.
  Density statements appear only in Remark 1 as context and are not used.
- Induction that presupposes termination: **not present.** No induction on
  orbits; (c) and (d) argue from determinism and well-ordering.
- Probabilistic or averaging heuristics presented as proofs: **not present.**
- Circular use of a statement equivalent to the claim: **not present.** Part
  (0) is proved directly from the map definitions; (a)–(d) use only (0), (a),
  (b) in acyclic order.
- Exceptional sets dropped from density arguments: **not applicable** (no
  density argument).
- Finite verification cited as more than base-case coverage: **not present.**
  The floor is used exactly once, in (b), to exclude orbit values `<= V`;
  the statement declares it a literature input. See F1 for the attribution
  precision.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** All objects are integer orbits under C, T, Syr.

Named patterns:

- Model-class transport instead of entailment: **not applicable** (no
  axiom-system or certificate-class extension).
- Uniformity over an infinite family asserted from finitely many instances:
  **not present.** No constant is claimed uniform; the evidence ranges are
  described as consistency, not coverage.
- Extremal claims audited in the claim's own units: **checked.** `min B > V`
  and the orbit minimum m are audited as integers, the claim's own units; the
  cousin computation (A8) verified minima and `S` directly. `min B > V` is
  only ill-formed at `B = ∅` (F2).
- Consequence sentences are claim surfaces: **checked separately.** "B is the
  same set under C- or T-orbits, and for odd n also by Syr-orbits" (A1, A7);
  "in particular min B > V" (A4); "equivalently, unbounded" in (c) (A5); "B
  nonempty iff S_V nonempty" and the union identity (A6, A8). All survive.
- Carry hypotheses actually used by a quantified argument: **checked.** The
  only hypothesis is the floor, carried in the statement. No boundedness or
  realizability hypothesis is used or needed.
- A composition inherits its unproved premises: **checked; one precision
  finding.** The consumed clause "every n <= 2^68 reaches 1 under C" is
  stronger, literally, than the source statement the library card records
  (strict endpoint; descent semantics). The two bridging steps are elementary
  (F1); the statement exposes the clause as a literature hypothesis.
- Reproducibility notes are claims: **checked and confirmed.** Exit 0, 10
  checks, runtimes 0.23 s / 1.70 s against the note's "~0.2 s / ~1.5 s".
- Verifier quotations are claims: **not audited within the read set.** The
  Standing prose was excluded from my assignment (inadvertent exposure
  disclosed above). On the allowed surface, the card asserts `tier: 0` and
  no `evidence/verify/` exists, so no tier-bearing verifier ruling is quoted
  on the statement.
- Verdict words spelled in full: **complied with** in this report;
  the card's statement surface carries no verdict word.
- Certified-bracket functions fail loudly: **checked.** `orbit_until` returns
  `None` on cap exhaustion and `main.py` treats `None` as failure (M10 caught
  it, exit 1). No bracket or enclosure routine is used.
- A harness leg with no failing input is decoration: **finding F3, F4.** The
  minima conjunct of the (0)(iii) leg and all four sub-checks of the
  structure leg have no failing input (mutants M3, M5–M8 pass unchanged).
  Low severity: the claim rests on the proof, and the legs that do have teeth
  (interleave identity, Syr identity, floor consistency, inhabited cousin)
  are the ones the proof's non-trivial content corresponds to.
- A gate that reads caches instead of re-running is defective: **not
  present.** `main.py` recomputes everything on each run and reads no files.

Collatz-specific:

- 2-adic conjugacy misuse: **not present.** No shift-space or 2-adic
  argument; every statement is about integer orbits.

Neighboring disciplines: no statistical inference occurs (correlated-samples
discipline not applicable). Coverage matching under the evidence contract:
the evidence index states its ranges as consistency and its cousin legs as
demonstrations on an inhabited analog; F4 records where its wording overstates
what a leg can detect.

## (c) Weakest steps, re-derived

1. **(0)(iii), the dip bridge, in the direction C ⇒ T.** Suppose some
   C-orbit value `v <= x`. By (0)(i) either v is a T-orbit value, done, or
   `v = 3m+1` with m odd, a T-orbit value, and m the C-value immediately
   before v. Then `m < 3m+1 = v <= x`, so the T-orbit dips `<= x` at m. The
   converse direction is containment. Note the dip may occur at index 0
   (m = n itself when n is odd); since orbits include their start this is
   allowed, and even under a k >= 1 reading `T(n) = (3n+1)/2 < 3n+1 <= x`
   supplies a k >= 1 witness. Sound either way.
2. **(d), S_V ⊆ B and the PredTree converse.** Let `m in S_V`; then `m > V
   >= 4 > 1`. If m ∉ B, the C-orbit of m visits 1, so by (0)(ii) the T-orbit
   does, at some index k >= 1 (index 0 has value m ≠ 1), giving
   `T^k(m) = 1 < m` and `sigma_T(m) <= k < infinity` — contradiction. For the
   converse of the union identity: if `C^j(n) = m in S_V` and `C^i(n) = 1`
   for some i, then i ≠ j (m ≠ 1); i > j puts 1 in the orbit of m ∈ B,
   impossible; i < j gives `m = C^{j-i}(1) in {1, 4, 2}`, so `m <= 4 <= V`,
   contradicting `m > V`. Hence `n in B`. Sound.
3. **(b), consumption of the floor.** Given the hypothesis "every n <= V
   reaches 1 under C", if `C^k(n) = m <= V` for some `n in B`, the orbit of m
   visits 1 and is a tail of the orbit of n, so n ∉ B. Sound as an
   implication. The weak point is not the logic but the hypothesis's
   attribution: per the library card, the source's literal statement is that
   all positive starts **below** 2^68 descend below themselves. The consumed
   clause follows by (i) strong induction over the finite range `n < 2^68`
   (base n = 1; a start that descends to a smaller verified start reaches 1)
   — which is not "induction presupposing termination" because it runs over
   an explicitly verified finite range — and (ii) `2^68` itself reaching 1 in
   68 halvings (A9). Neither step is written in the proof (F1).

## (d) Strongest attack

The strongest attack aimed at (d)'s union identity, the only clause with real
composition: build `n in PredTree(m)` for some `m in S_V` whose orbit
nevertheless visits 1, or build `m` with `sigma_T(m) = infinity`, `m > V`,
whose C-orbit visits 1 (so that `S_V ⊄ B`). Both routes are closed by the
same two facts: the only orbit through 1 is the 3-cycle `{1, 4, 2}`, all of
whose values are `<= 4 <= V`, and a visit to 1 by an orbit starting above 1
is a strict dip. I searched for a loophole in the map bridge that these facts
lean on — a T-dip that the C-orbit could miss or a C-dip at an intermediate
with no T-dip — and found none (the intermediate `3m+1` is preceded by the
smaller odd T-value m). The cousin computation (A8) exercised the identity in
an inhabited setting with a route (forward hitting per root, set-based cycle
detection) different from the author's, and it held on all 30000 starts. The
attack failed because every step is a direct consequence of determinism, the
positivity of the integers, and the two facts above.

## (e) Dependencies

Consumed ledger rows, derived from the frozen statement and proof bytes:
**none.** `depends_on: []`. The statement cites no `L<n>`. The proof cites no
`L<n>`. Standing at a9fa24a6a (`collatz/standing.md`, live at verdict
filing; the checkout is the live head):

| citation | role | standing read | (e) status |
| --- | --- | --- | --- |
| L9 itself | subject | `proved`, tier 0, no Lean | n/a (subject) |
| L25 (Conventions paragraph) | cross-filing of the reach-1 equivalence; the card states the proof is self-contained and records no dependency; the proof does not use it | not consumed | not an (e) citation |
| Barina 2020 (library card) | literature hypothesis for (b), declared in the statement | source card, no tier (library, not a claim) | explicit hypothesis, assumed not certified; the statement and the card expose it; F1 records the attribution precision |
| Terras 1976 / Everett 1977 | context in Remark 1 only | not consumed | not an (e) citation |

No tier-0 load-bearing citation exists. No pending dependency; no `stale`
mark applies.

## Findings

1. **F1 — Floor attribution is literally stronger than the recorded source
   statement.** Severity: low. Load-bearing: no. The statement and proof
   attribute "every n <= 2^68 reaches 1 under C" to Barina 2020; the corpus's
   own library card records the source's statement as verification for all
   starts strictly below 2^68 with descent-below-start semantics. The
   consumed clause follows by two elementary steps (finite-range strong
   induction from descent to reaching 1; `2^68` reaches 1 in 68 halvings),
   neither written on the page. The mathematics of (b) is unaffected; the
   "composition inherits its premises" and source-fidelity items ask for the
   bridge to be stated. Repair: one sentence in the proof preamble or the
   card noting the strict endpoint and descent semantics and the two steps.
   I did not read the source PDF; this rests on the library card's summary.
2. **F2 — `min B > V` at `B = ∅`.** Severity: cosmetic. Load-bearing: no.
   The clause "in particular min B > V" presupposes B nonempty or a
   convention `min ∅ = +infinity`; the statement declares neither. The
   preceding clause "for every n in B ... C^k(n) > V" already states the
   intended content unconditionally.
3. **F3 — The minima conjunct of the (0)(iii) evidence leg has no failing
   input.** Severity: low. Load-bearing: no. In `prefix_dip_bridge`,
   `min(expected) == min(t_values)` compares a list built from `t_values` by
   inserting values `3m+1 > m` with `t_values` itself; it cannot be false for
   any input and never consults the C-orbit. The leg's teeth are entirely the
   interleave equality `c_values[:len(expected)] == expected` (mutant M2
   caught; mutant M3 — that conjunct removed and C corrupted to 5n+1 — passes
   10/10, exit 0). The check label "running minima agree between aligned C-
   and T-prefixes" describes a comparison the code does not make against C.
   Repair: compare `min(c_values[:len(expected)])` with `min(t_values)`.
   (The exposed Standing summary mentions an earlier "tautological cut-at-1
   minima comparison" as repaired; this finding is about the current
   prefix-form code and was derived from it directly.)
4. **F4 — The cousin structure leg's four sub-checks and the closure leg
   have no failing input.** Severity: low. Load-bearing: no. Given `bad` is
   computed by `resolve_orbit` (which returns `'one'` before testing repeats),
   `1 in cycle` can never hold; cycle members and the orbit minimum are
   tails of a cycling orbit, so they are always in `bad`; and
   `any(v < m for v in tail_from_min)` is false by definition of
   `m = min(values)`. Deleting each sub-check (M5–M8) leaves all 10 checks
   passing; M4 shows the dip sub-check fires only when m is not the minimum,
   i.e. it tests the harness's own `min`. Likewise `flag(n) == flag(C(n))`
   holds for any deterministic map. This is inherent — (a), (c), (d) are
   theorems for every deterministic map, as the card itself says — so the
   legs are demonstrations, not tests; the evidence wording "sigma infinite,
   exact: verified on the full eventual cycle" and "the PredTree membership
   reading of (d)" overstates their detection power. The legs with genuine
   failing inputs are the interleave identity (M1), the Syr identity (M9),
   the prefix interleave (M2), the floor consistency and inhabitation checks
   (M10). No repair is required for the claim; an honest label would say
   "demonstrated on the inhabited cousin".

No finding is a defect in the statement or in a load-bearing step of the
proof.

## Verdict

**refutation-failed.** The statement is correct as written, with the floor
`V = 2^68` standing as the declared literature hypothesis; every load-bearing
step of `_proof.md` re-derives; independent computations on 3n+1 above 2^68
and on the inhabited 3n−1 cousin found no counterexample to any clause;
the author evidence reruns green in both modes. The four findings are
precision items (source attribution, an empty-set convention, and two
evidence-description overstatements), none load-bearing.

## Limitations

- I did not read Barina's PDF or the `historical_verification_scope` page;
  F1 and the reading of the floor rest on the library card's front matter and
  result paragraph. The floor itself is not re-run here or anywhere in the
  corpus, by declared policy.
- Computational attacks are finite: 3n+1 prefixes of 400 T-steps on 307
  seeds; the cousin identity on `[1, 30000]`. They are counterexample
  searches supporting a proof that is complete on its own; they do not
  certify the universal clauses.
- The structural checks (A8) run on the 3n−1 cousin because B is not known to
  be inhabited for 3n+1; they test the determinism-generic parts (a), (c),
  (d), not (b).
- My scratch scripts are reproduced in the Appendix but not retained under
  `evidence/verify/`; since the claim is a pure proof, the contract's
  recomputation requirement does not apply to them.
- The exposure disclosed under Independence (whole-card read) is a deviation
  from the commissioned read set that the grader must weigh.

## Independence facts

Fresh context; role-only identification (fresh-context session, Claude Fable
5.1); read only the set listed above, with the two disclosed deviations; no
messages sent or received other than the assignment; no delegation; no edits,
creations or deletions under the frozen checkout or the main repository other
than git-ignored bytecode caches produced by running the evidence; the frozen
commit a9fa24a6a resolves and its paths are what was read; the review's only
output is this report under scratch.

## Appendix — reviewer code (exact text run)

### attack.py (exit 0)

```python
"""Reviewer's independent attacks on L9 (own implementations, no tools import)."""
import random, sys

def C(n, b=1):  return n // 2 if n % 2 == 0 else 3 * n + b
def T(n, b=1):  return n // 2 if n % 2 == 0 else (3 * n + b) // 2
def Syr(n):
    v = 3 * n + 1
    while v % 2 == 0: v //= 2
    return v

def prefix(n, f, k):
    out = [n]
    for _ in range(k): out.append(f(out[-1]))
    return out

fails = []
def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok: fails.append(name)

# --- A
rng = random.Random(20260917)
K = 400
seeds = [rng.randrange(2**68, 2**90) for _ in range(300)] + [2**68 - 1, 2**68, 2**68 + 1, 2**71, 3, 7, 27]
okA = True
for n in seeds:
    t = prefix(n, T, K)
    odd_count = sum(1 for v in t[:-1] if v % 2 == 1)
    c = prefix(n, C, K + odd_count)          # aligned: ends at t[-1]
    if c[-1] != t[-1]: okA = False; break
    tset, cset = set(t), set(c)
    if not tset <= cset: okA = False; break
    for i, v in enumerate(c):
        if v in tset: continue
        if i == 0 or c[i-1] % 2 == 0 or c[i-1] not in tset or v != 3 * c[i-1] + 1:
            okA = False; break
    if not okA: break
    for x in sorted(set([min(t), min(t) - 1, min(c), n, n - 1, n + 1, max(t), max(c) // 2] + [rng.randrange(1, max(c)) for _ in range(20)])):
        if (min(c) <= x) != (min(t) <= x): okA = False; break
    if not okA: break
check(f'A (0)(i)/(iii): containment, intermediate identification, dip agreement on {len(seeds)} seeds x {K} T-steps', okA)

# --- B
okB = True
for n in [rng.randrange(2**68, 2**80) | 1 for _ in range(200)] + list(range(1, 5001, 2)):
    s = prefix(n, Syr, 60)
    t = prefix(n, T, 6000)
    odd_t = [v for v in t if v % 2 == 1]
    if odd_t[:len(s)] != s: okB = False; break
check('B Syr bridge: Syr-prefix = odd T-values in order (odd seeds, prefixes not cut at 1)', okB)

# --- C cousin 3n-1
N = 30000
Cc = lambda n: C(n, -1); Tc = lambda n: T(n, -1)
def classify(n, f):
    seen, vals, v = set(), [n], n
    while True:
        if v == 1: return 'one', vals
        if v in seen: return 'cycle', vals
        seen.add(v); v = f(v); vals.append(v)
def sigma_inf(m, f):
    seen, v = set(), m
    while True:
        v = f(v)
        if v < m: return False
        if v in seen: return True
        seen.add(v)
res = {n: classify(n, Cc) for n in range(1, N + 1)}
bad = {n for n, (k, _) in res.items() if k == 'cycle'}
S = {m for m in range(2, N + 1) if sigma_inf(m, Tc)}
check('C1 cousin: S = {m>1: sigma_T\'(m)=inf} subset of bad', S <= bad)
mins = {min(vals) for n, (k, vals) in res.items() if k == 'cycle'}
check('C2 cousin: every bad orbit minimum lies in S', mins <= S)
def passes_through(n, m, f):
    seen, v = set(), n
    while True:
        if v == m: return True
        if v == 1 or v in seen: return False
        seen.add(v); v = f(v)
union = {n for n in range(1, N + 1) if any(passes_through(n, m, Cc) for m in S if m <= max(res[n][1]))}
check('C3 cousin: bad ∩ [1,N] = ∪_{m in S} PredTree(m) ∩ [1,N]', union == bad)
check('C4 cousin: sigma_C\'(m)=inf iff sigma_T\'(m)=inf for all 2<=m<=N', all(sigma_inf(m, Cc) == sigma_inf(m, Tc) for m in range(2, N + 1)))
check('C5 cousin: forward closure n in bad iff C\'(n) in bad (n>1, C\'(n)<=N)', all((n in bad) == (Cc(n) in bad) for n in range(2, N + 1) if Cc(n) <= N))
check('C6 cousin floor analog: n<=4 reach 1, min bad = 5, all cycle members > 4 and bad', all(res[n][0] == 'one' for n in (1, 2, 3, 4)) and min(bad) == 5 and all(v > 4 and (v > N or v in bad) for n in bad for v in res[n][1][res[n][1].index(res[n][1][-1]):-1]))
check('C7 cousin: bad set inhabited and both flags present', 5 in bad and 17 in bad and 1 not in bad)

# --- D
v, k = 2**68, 0
while v != 1: v = C(v); k += 1
check(f'D endpoint: C^{k}(2^68) = 1 (inclusive endpoint follows trivially from the strict one)', k == 68)

print('ALL OK' if not fails else f'FAILURES: {fails}')
sys.exit(0 if not fails else 1)
```

Output: all ten checks `[ok]`, `ALL OK`, exit 0.

### Mutants of `evidence/main.py` (single-string replacements; run with `--quick`, frozen `tools/` on `PYTHONPATH`)

| mutant | replacement | exit |
| --- | --- | --- |
| M1 | `if m % 2 == 1 and i + 1 < len(t_values):` → `if m % 2 == 0 and ...` | 1 (leg (0)(i)/(ii) fails) |
| M2 | in `prefix_dip_bridge`: `if m % 2 == 1:` → `if False:` | 1 (leg (0)(iii) fails) |
| M3 | `return (c_values[:len(expected)] == expected and min(expected) == min(t_values))` → `return min(expected) == min(t_values)`, and `w = collatz_c(w)` → `w = (5 * w + 1) if w % 2 else w // 2` | 0 (10/10 pass) |
| M4 | `m = min(values)` → `m = values[0]` | 1 (structure leg fails) |
| M5 | `if any(v < m for v in tail_from_min):` → `if False:` | 0 (10/10 pass) |
| M6 | `if 1 in cycle:` → `if False:` | 0 (10/10 pass) |
| M7 | `if not all(v in bad for v in cycle if v <= bound):` → `if False:` | 0 (10/10 pass) |
| M8 | `if not (m in bad or m in cycle):` → `if False:` | 0 (10/10 pass) |
| M9 | `odd_t = [v for v in t_values if v % 2 == 1]` → `... [1:] + [1]` | 1 (Syr leg fails) |
| M10 | `horizon = 10 ** 6` → `horizon = 10` | 1 (six legs fail on exhaustion) |

Author evidence, unmodified: `main.py --quick` exit 0 (10 checks, 0.23 s);
`main.py` exit 0 (10 checks, 1.70 s).
