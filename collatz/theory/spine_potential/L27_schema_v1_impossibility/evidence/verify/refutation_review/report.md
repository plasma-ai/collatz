---
name: theory/spine_potential/L27_schema_v1_impossibility/evidence/verify/refutation_review/report
title: "L27 (schema v1 impossibility) -- refutation-charge whole-claim review"
desc: |
  Refutation-charge whole-claim review of L27 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): thirteen attacks including
  re-derivation of (D2)/(D3) and the part (ii) forcing chain, an
  exhaustive pointwise check of (i) at six rational alphas and five
  gauges, random-partition and avoidance certificate searches, the
  alpha = 1 reading of L26's (C4), the evidence rerun and seven planted
  controls; five findings, none load-bearing; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L27 (schema v1 impossibility) -- refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: no
  authorship of or prior contact with L27, L26, L25 or L28; given only this
  assignment; no messages received; no delegation.
- **Frozen subject:** the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date, working
  tree clean).
- **Extraction folder:** the frozen extraction of L27 as of 2026-09-18
  (a scratch folder outside the repository, not filed).
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves; the card path is inferred from the proof page's parent
  link and the standing-table link convention):
  - `statement.md` -- the `statement:` field of
    `collatz/theory/spine_potential/L27_schema_v1_impossibility/_index.md`
    (with `depends_on: ['L26']`) plus the card's appended scope paragraph
    "What is killed, exactly"; the card has no Conventions paragraph.
  - `_proof.md` --
    `collatz/theory/spine_potential/L27_schema_v1_impossibility/_proof.md`
  - `evidence/_index.md`, `evidence/main.py` --
    `collatz/theory/spine_potential/L27_schema_v1_impossibility/evidence/{_index.md,main.py}`
  - `premises/L26_statement.md` -- statement field of
    `collatz/theory/spine_potential/L26_schema_v1_reduction/_index.md`
    (declared premise)
  - `premises/L25_statement.md`, `premises/L28_statement.md` -- statement
    fields of `collatz/theory/spine_potential/L25_reaching_one_equivalence/_index.md`
    and `collatz/theory/spine_potential/L28_excursion_obstruction_105/_index.md`
    (undeclared proof-cited rows, supplied by the preparer)
  - `standing_rows.md` -- rows of `collatz/standing.md` as of 2026-09-18
    for L26, L25, L28.
- **Read set (everything read, nothing else):** the eight extraction files
  above; `wiki/verification.md` (whole page) and the `## Tiers` section of
  `wiki/anatomy.md` in the worktree; `tools/__init__.py`,
  `tools/core/__init__.py`, `tools/core/harness.py`, `tools/core/maps.py`,
  `tools/core/dyadic.py` in the worktree (the modules `main.py` imports:
  `Checker`, `evidence_parser`, `syr_step`, `v2`).
- **Not read:** the L27 card file itself, any other card, any research page,
  any `evidence/verify/` folder, any review or grade, L26's proof page (so the
  exact wording of (B1)/(B2) is unknown to me), the rest of `wiki/anatomy.md`,
  the live ledger. No tree search was run; the only worktree commands were
  `git rev-parse HEAD`, `git status --short`, and `cat`/`sed`/`awk` on the
  named files.
- **Claim scope and convention:** map Syr(n) = (3n+1)/2^{v2(3n+1)} on odd n;
  v(n) = v2(3n+1); t(n) = trailing-ones count of odd n. Potential family
  Phi(n) = n^alpha gamma(n mod 2^tau) with alpha > 0, tau >= 0, gamma a table
  of positive rationals on odd residues mod 2^tau (constantly 1 at tau = 0),
  margin 0 < q < 1. Part (i) is pointwise for every real alpha > 0; part (ii)
  is emptiness of L26's schema-v1 certificate class (conditions (C1)-(C4)),
  whose potential form is alpha = 1. The appended scope paragraph names what is
  and is not killed.
- **Independent reasoning and code:** this report (sections (c), (d)) and
  `attacks.py` beside this report (independent attacks, no `tools` import)
  and `planted_controls.py` beside this report (planted controls on copies
  of the author evidence; the mutated copies are filed under `controls/`
  beside this report as unified diffs against the frozen file). Rerun:
  `python3 attacks.py` (exit 0 = no refutation found, ~5 s);
  `python3 planted_controls.py` (prints a per-control summary).
- **Author evidence rerun line (verbatim):**
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` the read-only worktree of the revision)
  -- exit 0, `ALL CHECKS PASS (13 checks)`, 0.22 s wall. Without `--quick`:
  exit 0, 13 checks, 3.9 s wall (3.72 s user; the docstring's "~3.6 s" is
  consistent). Python 3.13.12. Dependencies: the shared `tools` package as
  of 2026-09-18 and the standard library `fractions`; no third-party
  packages.

## Independence

Fresh context: I was separated from authorship by receiving only the frozen
extraction, the two law pages and the `tools/` modules the evidence imports.
I read exactly the read set above and nothing else. The frozen subject stayed
unchanged: the worktree was the repository as it stood on 2026-09-18, with a
clean status, and the extraction files are what I read. No excluded
communication reached me. One automated harness notification arrived (a
background-task exit notice about my own killed control process); it carried
no mathematical content. No search exposure: no `grep`/`find` was run outside
the extraction folder. No delegation to other agents.

## (a) Restatement

Let t(n) be the number of trailing 1-bits of odd n. Fix any exponent
alpha > 0 (real), any depth tau >= 0, any positive rational table gamma on the
odd residues mod 2^tau (the constant 1 when tau = 0), and put
Phi(n) = n^alpha gamma(n mod 2^tau).

(i) For every window length L >= 1 and every odd n with
t(n) >= L + max(tau, 1), the L-fold Syracuse iterate strictly increases Phi:
Phi(Syr^L(n)) > Phi(n). Moreover, for every d >= 1 and every bound N, there is
such an n > N with n = -1 mod 2^d.

(ii) For alpha = 1 (the only potential form L26's schema admits), there is no
schema-v1 certificate in the sense of L26's (C1)-(C4): no finite list of
odd residue classes (r_c mod 2^{d_c}) partitioning the odd integers, with
per-class window lengths L_c >= 1, class-determined first-L_c block valuations
of total s_c <= d_c - 1, depths d_c >= tau and d_c - s_c >= tau, and positive
leading coefficients K_c = q g_start 2^{s_c} - 3^{L_c} g_end -- for any
0 < q < 1 and any gamma of any depth tau. Since L26's certificate also needs
(C5), a fortiori no schema-v1 certificate exists.

Scope paragraph: killed are all "size times bounded-depth 2-adic local
correction" potentials under every finite adaptive-class, per-class-window
certificate; not killed are gauges pricing unbounded statistics (e.g.
theta^{t(n)}), lexicographic potentials beyond discretized size,
non-size-anchored potentials, and history-dependent window selection.

## Attacks run and outcomes

Each attack is named with its outcome. "Failed" means the attack did not
refute the claim.

1. **(D2) boundary re-derivation and exhaustive check** (m = 2 and m = 1).
   Re-derived: n = 2^m - 1 + 2^{m+1}u gives 3n+1 = 2(3 2^{m-1} - 1 + 3 2^m u),
   second factor odd iff m >= 2; Syr(n) = (2^{m-1} - 1) + 2^m(1 + 3u), so bits
   0..m-2 are ones and bit m-1 is zero: t(Syr(n)) = m - 1 exactly. Checked
   exhaustively for odd n < 2^18 with a different trailing-ones primitive
   (t(n) = v2(n+1)) and the m = 2 family n = 3 mod 8 separately; for m = 1
   confirmed v >= 2 and that the drop conclusion fails (t cannot fall below
   1), so the hypothesis m >= 2 is exactly what is needed. **Failed.**
2. **(D3) indexing of rho_L.** Re-derived the affine form:
   Syr^L(n) = (3^L n + rho_L)/2^{s_L}, rho_L = sum_{i=1}^L 3^{L-i} 2^{s_{i-1}}
   (checked at L = 2: rho_2 = 3 + 2^{v_1}). With all v_i = 1, s_{i-1} = i - 1
   and rho_L = 3^L - 2^L. Verified by direct integer arithmetic, not by the
   recursion: 2^L Syr^L(n) - 3^L n = 3^L - 2^L on 40 members for each
   L <= 12; and that block d of the class -1 mod 2^d is NOT class-determined
   (members disagree), so the maximal determined window is exactly d - 1.
   **Failed.**
3. **(i) threshold and exhaustive pointwise check.** For every odd n < 2^16,
   tau <= 5, L <= 8 with t(n) >= L + max(tau, 1) (95,880 triples): both
   endpoints are -1 mod 2^tau, Syr^L(n) > n, and Phi(Syr^L(n)) > Phi(n) by
   exact cross-multiplication for six rational alphas (1/7, 1/2, 1, 101/100,
   5/3, 3) and five gauges (flat, 10^9 bribe at -1 mod 2^tau, 10^-9 anti-bribe
   at -1 mod 2^tau, two random). **Failed.** Informational: one below the
   threshold (t(n) = L + tau - 1, tau = 3) a bribed gauge does make Phi drop,
   so the hypothesis is necessary and the max(tau, 1) is exactly where the
   proof needs it (tau = 0 and tau = 1 need L <= m - 1 for (D3)).
4. **Inhabitation clause.** For tau <= 4, L <= 5, d <= 24 (including d far
   above L + tau) constructed n > 2^40 in -1 mod 2^d with t(n) >= L + max(tau,1)
   and verified the L blocks are all ones and Syr^L(n) > n. **Failed.**
5. **Real alpha.** Read every step of (i): alpha enters only as the exponent
   on the ratio Syr^L(n)/n after the gauge factors cancel exactly; the
   cancellation and the ratio bound are alpha-free; x^alpha > 1 for real
   x > 1, alpha > 0. The remark's extension is correct; the machine checks are
   rational instances as the page says. **Failed.**
6. **(ii) forced class and loopholes.** Re-derived: (C1) forces a holder
   (r, d) of n0 = 2^{d*+1} - 1 with r = -1 mod 2^d; (C2) forces the window to
   be all ones with s = L <= d - 1 (block d is undetermined, so L >= d fails
   (C2)); (C3) gives d - L >= tau so both gauge residues are -1 mod 2^tau;
   K = gamma(-1)(q 2^L - 3^L) < 0. Depth-1: every block valuation is >= 1, so
   L >= 1 forces s >= 1 > 0 = d - 1 and (C2) fails; a depth-1 class covers all
   odd integers so it is the lone class. tau > d* is excluded by (C3). The
   endpoint residue is odd, so gamma is defined there. **Failed.**
7. **Random-partition certificate search (structurally different from the
   author's greedy refinement).** 400 random refinement-tree partitions of the
   odd integers (depths up to 11, verified to be partitions), random
   tau <= min depth, random and biased gauges, random q (a quarter with
   q = 0.999999): in every trial the holder of 2^{d*+1} - 1 has residue
   -1 mod 2^d, every admissible K on it is negative with g_start = g_end and
   equals gamma(-1)(q 2^L - 3^L) exactly, and no partition certifies all of
   its classes. **Failed.**
8. **Avoidance search.** An attacker who splits only the all-ones holder
   (pushing the residue -1 one bit deeper each round, 14 rounds, tau <= 3,
   four gauge biases): the new holder is again -1 mod 2^{d+1} and never
   certified. **Failed** (as the proof predicts: completeness makes avoidance
   impossible).
9. **Gauge biased at -1 mod 2^tau, both directions.** tau <= 6, bribes 10^9
   and 10^-9 at the all-ones residue, three margins up to 1 - 10^-9: the
   admissible-length count is min(d - 1, d - tau) as (C2)/(C3) predict, and
   K = gamma(-1)(q 2^L - 3^L) < 0 at every admissible L. **Failed.**
10. **L27's reading of L26's (C4) ("alpha = 1 member").** On good classes with
    K > 0 (300 random classes), verified that L26's threshold
    N_c = max(1, ceil(rho_c g_end / K_c)) is exactly the least n in the class
    with Phi(Syr^L(n)) <= q Phi(n) for Phi = n gamma(n mod 2^tau), member by
    member, and that rho_c is class-constant. So the schema's potential is the
    alpha = 1 member, and (C1)-(C4) emptiness implies (C1)-(C5) emptiness.
    **Failed.**
11. **Mirror and search-redirect legs.** Read against the statement: neither
    leg is a statement clause and no step of (i) or (ii) cites them; they
    support scope remarks only. The mirror computation (Syr_{3n-1}: 5 -> 7 -> 5
    with t-differences +-1, forcing theta > 7/5 and theta < 7/5) is correct
    but bears no load. **Failed** (nothing substituted).
12. **L28 citation.** The proof page cites L28 (tier 0; L28 lists L27 as a
    premise) only in the scope remark that history-dependent window selection
    survives. Confirmed no step of (i) or (ii) leans on it. Independently
    checked the cited arithmetic: 105 -> 79 -> 119 -> 179 -> 269 -> 101 with
    valuations (2, 1, 1, 1, 3), 269 > 210, 101 < 105. **Failed.**
13. **Author evidence rerun and teeth.** Both modes exit 0 with 13 checks (leg
    count matches the assignment). Legs 1-7 each have a concrete failing input.
    Planted controls on copies of `main.py`: C1 (drop planted as m - 2) ->
    leg 2 FAILS; C2 (rho planted as 3^L - 2^L + 1) -> leg 3 FAILS; C3 (threshold
    planted one lower) -> leg 4 FAILS (the endpoint gauge no longer cancels);
    C4 (K sign flipped) -> legs 5, 6 and the mutation half FAIL; C6 (endpoint
    residue propagated as 3r - 1) -> crash with `KeyError: 0` in
    `gauge_value` (an even residue reached; loud, exit 1); C7 (end residue
    shifted before the gauge lookup) -> leg 4 FAILS; C5 (window guard weakened
    to v > d) -> the mutated `determined_window` never terminates (loud
    failure; the unmodified program terminates). C0 (unmodified copy from my
    work folder) passes. Could the harness pass while the claim is false? The
    proof is symbolic and the harness samples; a false (D1)-(D3) would be
    caught exhaustively below 2^20, and a false (ii) would need a certificate
    whose existence the proof excludes for every partition; the harness's
    search legs illustrate rather than prove. **Failed.**

## Findings

Severity scale: blocking (defeats a statement clause or a load-bearing step),
major (a real gap needing repair before the claim can stand), minor (does not
affect the truth or the proof).

1. **Minor, not load-bearing.** The proof page's part (ii) parenthetical says
   "the straddle remark of L28 shows it genuinely survives", citing a tier-0
   claim whose own `depends_on` lists L27. This sentence is a non-kill
   disclaimer (what the theorem does not claim), not a step of the proof; the
   statement field only says history-dependent selection is NOT killed. The
   arithmetic behind the remark checks independently (Attack 12). No
   circularity enters any load-bearing step.
2. **Minor, not load-bearing.** L25 is cited for conventions only
   ("Conventions as in L25 and L26") and is not in `depends_on`. Terminology
   use is not an (e) citation under the contract; recorded for the grader.
3. **Minor, not load-bearing (phrasing).** The scope paragraph's first
   sentence says "all weightings n^alpha" are killed "under every finite
   adaptive-class certificate". No certificate notion for alpha != 1 is
   defined in the frozen subject; the paragraph's next sentence correctly
   qualifies that (i) is pointwise for every alpha and (ii) is emptiness at
   alpha = 1. Read with that qualifier the sentence is supported: for any
   per-class eventual-decrease obligation whose start and end gauges cancel on
   the all-ones class (which any (C3)-like depth condition forces), (i)
   supplies members beyond every threshold that violate it. The statement
   field's (i)/(ii) are precise; only the summary sentence is loose.
4. **Minor, evidence index.** `evidence/_index.md` describes `main.py` with the
   literal placeholder "...". Cosmetic.
5. **Observation, not a defect.** The author's `determined_window` relies on
   its `v >= d` guard for termination; weakening it (control C5) loops forever.
   The unmodified program terminates in both modes.

No blocking or major finding.

## (b) Checklist verdicts

- "almost all" quietly upgraded to "all": **pass** -- (i) is for every n under
  an explicit hypothesis; (ii) is universal over certificates with an explicit
  uniform witness family.
- induction that presupposes termination: **pass** -- no orbit convergence or
  divergence is assumed anywhere.
- probabilistic or averaging heuristics: **pass** -- none used.
- circular use of a statement equivalent to the claim: **pass** -- L28 (which
  depends on L27) is cited only in a scope remark (Finding 1); no load-bearing
  step uses it.
- exceptional sets dropped from density arguments: **not applicable** -- no
  density argument.
- finite verification cited as more than base-case coverage: **pass** -- the
  evidence is a cross-check; every step of the proof is symbolic in d, L, tau.
- convergence of a relaxed/averaged system: **not applicable**.
- Model-class transport instead of entailment: **not applicable** -- no
  axiom-system classification; the certificate class is attacked through its
  actual models (the all-ones classes).
- Uniformity over an infinite family from finitely many instances: **pass** --
  rho_L = 3^L - 2^L and (3/2)^L are derived for every L; no constant depends
  silently on a family parameter.
- Extremal claims audited in the claim's own units: **pass** -- the "exactly"
  claims (t(Syr(n)) = m - 1; maximal window exactly d - 1 blocks) were checked
  as exact equalities and as non-determinedness of block d.
- Consequence sentences are claim surfaces: **pass** -- the inhabitation
  sentence attacked separately (Attack 4); the scope paragraph's kill sentence
  examined (Finding 3, minor).
- Carry hypotheses actually used: **pass** -- t(n) >= L + max(tau, 1) and
  (C1)-(C3) are stated and each is used where needed.
- A composition inherits its unproved premises: **pass** -- (B1)/(B2) are
  consumed from L26 (tier 1); I re-derived them independently (Attack 2, 7).
- Reproducibility notes are claims: **pass** -- rerun line verbatim, exit 0,
  13 checks, timings consistent.
- Verifier quotations are claims: **not applicable** -- the card's standing text
  is outside my subject.
- Verdict words spelled in full: **pass** -- see Verdict.
- Certified-bracket functions fail loudly: **not applicable** -- no numeric
  brackets.
- A harness leg with no failing input is decoration: **pass** -- planted
  controls made every touched leg fail (Attack 13).
- A gate that reads caches instead of re-running: **pass** -- `main.py`
  recomputes everything; no cached files.
- 2-adic conjugacy misuse (Collatz-specific): **pass** -- the "2-adic reading"
  bullet is descriptive; every proof step is an integer congruence on actual
  integers.

## (c) Weakest steps, re-derived

1. **(D2), the exact drop.** For t(n) = m >= 2 write n = 2^m - 1 + 2^{m+1}u.
   Then 3n + 1 = 2(3 2^{m-1} - 1 + 3 2^m u); since m >= 2, 3 2^{m-1} is even,
   the bracket is odd, so v(n) = 1 and
   Syr(n) = 3 2^{m-1} - 1 + 3 2^m u = (2^{m-1} - 1) + 2^m(1 + 3u). The first
   summand has ones in bits 0..m-2 and a zero in bit m-1; the second touches
   only bits >= m. Hence t(Syr(n)) = m - 1 exactly. Iterating while t >= 2
   gives m - 1 consecutive valuation-1 blocks and t(Syr^i(n)) = m - i for
   i <= m - 1.
2. **(ii), the forced class.** Let d* be the maximum depth of a finite class
   list satisfying (C1)-(C3). n0 = 2^{d*+1} - 1 is odd, so some class
   (r, d, L) contains it; n0 = -1 mod 2^{d*+1} and d <= d* give r = -1 mod 2^d.
   Every member has t >= d, so by (D2) the first d - 1 valuations are 1, and
   block d is not class-determined (members n = 2^d - 1 + 2^d k have
   Syr^{d-1}(n) = 1 mod 2 with varying v2(3x + 1)); (C2) therefore forces
   1 <= L <= d - 1 and s = L. (C3) gives d - L >= tau; the start residue is
   -1 mod 2^d hence -1 mod 2^tau, and the endpoint has t = t(n) - L >= d - L
   >= tau, hence is -1 mod 2^tau. So g_start = g_end = gamma(-1 mod 2^tau) and
   K = gamma(-1)(q 2^L - 3^L) < 0 because q < 1 < (3/2)^L. (C4) fails. If
   d* = 1 the lone class (1, 1) has no determined block and (C2) fails since
   L >= 1 forces s >= 1 > 0.
3. **(i), the threshold.** m = t(n) >= L + max(tau, 1) gives L <= m - 1, so
   (D3) applies: all L valuations are 1, 2^L Syr^L(n) = 3^L n + 3^L - 2^L, and
   Syr^L(n)/n > (3/2)^L > 1. It also gives t(Syr^L(n)) = m - L >= tau, so for
   tau >= 1 both n and Syr^L(n) are -1 mod 2^tau and the gauge factors are
   equal (for tau = 0 the gauge is 1). Then
   Phi(Syr^L(n))/Phi(n) = (Syr^L(n)/n)^alpha > 1 for every real alpha > 0.
   Without the threshold the endpoint can leave -1 mod 2^tau and a gauge bribed
   there defeats the increase (Attack 3, informational), so the hypothesis is
   not decorative.

## (d) Strongest attack

The strongest attack was to construct a schema-v1 certificate that evades the
all-ones family: 400 random partitions of the odd integers into residue
classes (random refinement trees, depth up to 11), plus an adaptive
"avoidance" strategy that splits only the class holding the deepest all-ones
integer, with gauges bribed by 10^9 and 10^-9 at the all-ones residue, random
gauges, and margins up to 1 - 10^-6. It failed for the reason the proof gives
and for no other: (C1) completeness forces every partition to hold
2^{d*+1} - 1 in a class whose residue is -1 mod 2^d; on that class (C2) forces
an all-ones window with s = L, (C3) forces both gauge lookups onto the same
residue -1 mod 2^tau, and the coefficient collapses to
gamma(-1)(q 2^L - 3^L), which is negative for every gamma, q < 1 and L >= 1.
The gauge cancels exactly, so no bias helps, and splitting the holder only
moves the same obstruction one bit deeper. The mechanism was verified in
exact rational arithmetic with primitives different from the author's
(t = v2(n+1), direct integer verification of the affine form, random rather
than greedy partition generation).

## (e) Dependencies -- standing read from `standing_rows.md` as of 2026-09-18

| Row | Standing as of 2026-09-18 | Role in L27 | Load-bearing? |
| --- | --- | --- | --- |
| L26 (schema v1 reduction) | proved, tier 1, `Collatz.L26.claim` | definitions (C1)-(C4) consumed by (ii); block algebra (B1)/(B2) from its proof page used in (D3) and (ii); (C5) and L26's conclusion not consumed | yes, for (ii); satisfies (e) at tier 1 |
| L25 (reaching one equivalence) | proved, tier 1, `Collatz.L25.claim` | conventions C, T, Syr, v(n) only; undeclared | no (terminology) |
| L28 (excursion obstruction 105) | proved, tier 0, no Lean | scope remark in (ii) only ("history-dependent selection survives"); undeclared; L28 lists L27 as a premise | no; verified no step leans on it |

The proof uses of L26 no more than its statement's (C1)-(C4) plus the
elementary block algebra, which I re-derived (Attack 2). The (C4) coefficient
matches Phi = n gamma exactly (Attack 10). I could not read the live ledger at
verdict filing (outside the commissioned read set); this table is the frozen
reading. Prospective reading if L26's standing is unchanged: (e) satisfied.
If L26's standing has changed, the grader applies the live reading.

## Verdict

**refutation-failed.** No real defect survives: every load-bearing step of
(i) and (ii) re-derives, the statement's edge cases (tau = 0, tau = 1,
L = m - 1, depth-1 classes, tau > d*, d larger than L + tau in the
inhabitation clause) hold, the author evidence reruns green in both modes with
teeth demonstrated by planted controls, and the cited premise L26 stands at
tier 1 in the frozen standing rows. The findings are minor and none is
load-bearing.

## Limitations

- L26's proof page (the exact text of (B1)/(B2)) is not in the extraction; I
  re-derived the block algebra independently and checked it numerically, but
  did not compare wording.
- The live claim ledger at verdict filing is outside my read set; dependency
  standing is reported from the frozen `standing_rows.md` as of 2026-09-18
  with a prospective reading.
- Part (i) for irrational alpha is verified by reasoning (x^alpha > 1 for real
  x > 1, alpha > 0), not by machine; all machine checks are rational, as the
  proof page states.
- My random-partition and avoidance searches are finite (depth <= 11, 400
  trials, 14 rounds); they exhibit the mechanism on samples, and the symbolic
  argument, not the search, covers all partitions.
- The card path `collatz/theory/spine_potential/L27_schema_v1_impossibility/_index.md`
  is inferred from the proof page's parent wiki-link and the standing-table
  link convention, not read.
- I did not plant controls on legs 8-9 (mirror, redirect) because they are not
  statement clauses; they carry their own mutation halves.

## Independence facts

Fresh context; role and model only (fresh-context session, Claude Fable 5.1).
Allowed and actually read: the extraction folder (eight files), the shared
`tools/` modules the evidence imports (five files), `wiki/verification.md`
and the Tiers section of `wiki/anatomy.md`, all as of 2026-09-18 in the
read-only worktree. Not read: the card, other cards, research pages,
`evidence/verify/`, reviews, grades, L26's proof page, the live ledger. No
messages from any party; one content-free automated notice about my own
background process. No delegation. No search outside the extraction folder.
All writing confined to a scratch folder outside the repository.
