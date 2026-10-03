---
name: theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/report
title: 'Review report: L33 (T-minus cycle-exclusion kill), refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L33 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): Lemma M's level maps, both
  injectivity cases, the word-count induction and the strong all-depths Ax3
  re-derived and checked by direct integer iteration on 28 (Nd) tables, the
  T_minus cycles by exact arithmetic, (c) as an entailment, fourteen
  attacks, four planted controls; verdict refutation-failed, five findings,
  none load-bearing, one a false sentence in scope text.
tags: []
sources: []
created: 2026-09-18T13:38:46Z
updated: 2026-09-18T13:38:46Z
---

# Review report: L33 (T-minus cycle-exclusion kill), refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1.
- **Charge:** refutation-charge whole-claim review of L33 under the
  verification contract (`wiki/verification.md`) and the tier law
  (`wiki/anatomy.md`, Tiers).
- **Frozen subject:** the paths named below as of 2026-09-18 (the
  read-only review worktree held the repository as it stood on that date,
  clean).
- **Extraction folder read:** a frozen extraction folder in scratch (not
  filed; the subject is the paths below as they stood on 2026-09-18), whose
  files name these repository-relative paths as of 2026-09-18:
  - `statement.md`: the `statement:` field of
    `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_index.md`
    (status proved, tier 0, depends_on [L32]) plus, appended by the preparer,
    the card's `**Honesty and scope.**` paragraph (a scope paragraph, byte
    identical to the card per `PREPARER_NOTE.md`).
  - `_proof.md`:
    `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/_proof.md`.
  - `evidence/_index.md`, `evidence/main.py`:
    `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/`.
  - `premises/L32_statement.md`: the statement field of L32
    (`collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md`),
    status proved, tier 1.
  - `standing_rows.md`: the `collatz/standing.md` rows of L32 and L33.
  - `PREPARER_NOTE.md`.
- **Law pages and shared code read in the worktree:** `wiki/verification.md`
  (whole page), `wiki/anatomy.md` sections Evidence and Tiers,
  `tools/__init__.py`, `tools/core/harness.py` (the `Checker` and
  `evidence_parser` the evidence imports).
- **Not read:** the L33 card file itself (Standing, Status, History, Roadmap),
  any other card, any research page, any `evidence/verify/` folder, any review
  or grade, the L32 proof. No tree search was run.
- **Exact claim scope and convention:** the whole statement field of L33:
  the Level-M class (mixed-offset systems T_b, j >= 1, odd offsets b on the odd
  residues mod 2^j, (WD), and (Nd) for j >= 2; s = id, pi(n) = n mod 2);
  clause (a) Lemma M with constants C0 = 1, C1 = (1 + max|b|)/2,
  C2 = 2^j + 1 and the all-depths strong Ax3; clause (b) T_minus membership,
  the three disjoint cycles, and the infinite non-reaching-1 set; clause (c)
  the no-entailment consequence and its "in particular" sentence about
  L32(i)-(ii); the bracketed map convention; the scope paragraph.
- **Reviewer code and rerun:** independent checks at
  `independent_checks.py` in this folder (in the reviewer's scratch `work/`
  folder at review time; from the repository root,
  `python3 collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/verify/refutation_review/independent_checks.py`;
  standard library only; exact integer arithmetic; seeded). It exits 1 by
  design because its last check is a deliberate test of the scope
  paragraph's sentence, which fails (Finding 1); every other check passes.
  The four planted-control mutants of the author evidence are
  `plant1_cycle.py`, `plant2_nd.py`, `plant3_offset.py`, `plant4_level.py`
  beside it (run from the repository root with
  `PYTHONPATH=. python3 <file> --quick`).
- **Author evidence rerun:**
  `cd <extraction>/evidence && PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` the read-only review worktree of the repository as it stood
  on 2026-09-18; from the repository root the same program is
  `collatz/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill/evidence/main.py`)
  exit 0, 18 checks pass; without `--quick` exit 0, 18 checks pass. `main.py`
  imports only `sys` and `tools` (`Checker`, `evidence_parser`); its imports
  name no claim.

## Independence

Fresh context: this session received only the commissioning task text, the
extraction folder, the two law pages, and `tools/`. No messages were exchanged
with any other agent or person; nothing was delegated. The reviewer is not the
author and had not seen L33, L32, or any Collatz-corpus research before this
assignment. The frozen subject stayed unchanged: the worktree held the
repository as it stood on 2026-09-18 with a clean status, and the extraction
files are the only claim material read. No excluded communication or search
exposure occurred. The preparer's note discloses that the scope paragraph was
appended to `statement.md`; that is allowed material under the extraction
rule.

## (a) Restatement

Fix j >= 1 and an odd-integer-valued function b on the 2^(j-1) odd residues
mod 2^j. Define T_b on the positive integers by halving even n and sending odd
n to (3n + b(n mod 2^j))/2. Require (WD): every value is a positive integer.
For j >= 2 also require (Nd): the map sending each odd class r mod 2^(j+1) to
(3r + b(r mod 2^j))/2 mod 2^j is injective (hence a bijection onto Z/2^j,
both sides having 2^j elements). Level M is the class of all such T_b with
size map s = identity and parity map pi(n) = n mod 2.

(a) Every Level-M system, with those s and pi and constants C0 = 1,
C1 = (1 + max_r |b(r)|)/2, C2 = 2^j + 1, satisfies L32's three axioms, and
Ax3 holds in the stronger form |count(w, N) - N/2^k| <= 2^j + 1 for every
depth k, every word w of length k, and every N, with no restriction
k <= (1/2) log2 N and no N^(1/2) factor.

(b) T_minus (j = 1, b(1) = -1) is in Level M. In Z_{>=1} it has the three
pairwise disjoint cycles {1}, {5, 7, 10} and
{17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}, and its non-reaching-1 set
B(T_minus) (points no iterate of which equals 1) is infinite, containing
every 5 * 2^m with m >= 0.

(c) Let Q be any statement true in every member of class A. Restricted to
class-A members whose point set is a subset of Z_{>=1} containing 1, Q does
not entail "the non-reaching-1 set is empty" and does not entail "the system
has a unique cycle"; T_minus is a single counter-model for both, since Q holds
there while B(T_minus) is infinite and three disjoint cycles exist. In
particular the statistics L32(i)-(ii), which hold at T_minus, cannot by
themselves exclude nontrivial cycles for the genuine map T (j = 1, b = +1).

Convention: Level-M systems are in shortcut normalization; T and T_minus are
members. The scope paragraph adds that (c) speaks only to proofs from the
axioms, that 5n+1 is not in class A, that the cycle component of B is the
witness here, and a consistency remark on stopping times (see Finding 1).

## Attacks run

Each attack is named with its outcome. Re-derivations are in my own words;
computations are on my own route (direct integer iteration of T_b, never the
author's residue level maps, except where the level maps are themselves the
object under test).

1. **Step 1 exactness.** Re-derived T_b(n) mod 2^m = tau_m(n mod 2^(m+1)) for
   m >= j: the even branch is exact halving; on the odd branch n mod 2^(m+1)
   fixes n mod 2^j (m + 1 > j) and so the offset, and 3n + b is fixed mod
   2^(m+1), so its half is fixed mod 2^m. Holds. Consequence: V_k(n) depends
   only on n mod 2^(k+j) (each of the k parity reads happens at modulus at
   least 2^j >= 2). Holds.
2. **Step 2, second injectivity case (the commissioned surface).** Two odd
   classes r, r' mod 2^(m+1) with equal tau_m-images mod 2^m and r != r' mod
   2^j. Reducing both images mod 2^j (legal, m >= j) gives equal residues
   (3r + b)/2 = (3r' + b')/2 mod 2^j. I checked the step the proof compresses:
   the image of r under tau_m reduced mod 2^j equals the (Nd)-image of
   r mod 2^(j+1), because 3r + b(r mod 2^j) is fixed mod 2^(j+1) by
   r mod 2^(j+1). So (Nd) gives r = r' mod 2^(j+1), hence mod 2^j,
   contradiction. Holds. The first case (same offset) is 3(r - r') = 0 mod
   2^(m+1) with 3 odd. Holds. At j = 1 the second case cannot arise (all odd
   residues agree mod 2), so the proof's remark that (Nd) is automatic at
   j = 1 is correct and not even needed. Brute force: odd branch of tau_m
   injective for m in [j, j+4] on 28 (Nd) tables (j = 1..5, including 24
   randomly constructed ones); on 12 random tables failing (Nd) the odd branch
   of tau_j is not injective. All as predicted.
3. **Step 3 word-count induction, uniformly in k and j.** Re-derived: the
   pull-back of the 2^j classes with V_k = w under the parity-w0 bijection
   tau_(k+j) gives exactly 2^j classes, for every k, with no constant growing
   in k. Holds. Independent route: direct iteration over one full period
   [1, 2^(k+j)] for all 28 (Nd) tables and k up to 9 - j; every word has
   exactly 2^j realizers. Control: without (Nd) uniformity breaks by k <= 4 on
   all 12 non-(Nd) tables.
4. **Ax1 at every N >= 1 with s = id.** count(N) = #{n >= 1 : n <= N} = N
   exactly, so the error is 0 <= 1 * N^(1/2) for every N >= 1. C0 = 1 >= 1.
   Holds (this needs the point set to be Z_{>=1}; see Finding 2).
5. **C1 against Ax2's exact form.** Even: |n/2 - n/2| = 0. Odd:
   |(3n + b)/2 - 3n/2| = |b|/2 <= max|b|/2 < (1 + max|b|)/2 = C1, and
   C1 >= 1 because b is odd so max|b| >= 1. Holds; checked numerically for
   n < 5000 on all tables.
6. **Ax3 strong form, N not a multiple of 2^(k+j).** Re-derived:
   count(w, N) is a sum over the 2^j realizing residue classes of a count in
   {floor(N/M), ceil(N/M)}, M = 2^(k+j), so the error is strictly less than
   2^j (the proof's "<= 2^j" and the official 2^j + 1 are both valid). Checked
   by direct iteration on 14 values of N per (k, j), including
   2^(k+j) - 1, 2^(k+j) + 1, 3 * 2^(k+j) + 5, 4097, on all 28 tables: the
   worst observed |count - N/2^k| / 2^j stayed below 1. L32's Ax3 (N >= 4,
   k <= (1/2) log2 N, C2 N^(1/2) error) follows from the strong form since
   2^j + 1 <= (2^j + 1) N^(1/2). Holds.
7. **Class-A tuple requirements.** X = Z_{>=1} countably infinite; T_b : X -> X
   by (WD); s : X -> Z_{>=1}; pi : X -> {0,1}; C0, C1, C2 >= 1. Holds.
8. **(b) by exact arithmetic.** 1 -> 1; 5 -> 7 -> 10 -> 5; the 11-cycle
   through 17 with minimal period 11 (17 does not recur earlier); pairwise
   disjointness; (WD) for T_minus ((3n - 1)/2 >= 1 for odd n >= 1, equality
   at n = 1); 5 * 2^m halves m times to 5 and locks into {5, 7, 10}, never 1,
   checked for m <= 299 and proved for all m by the halving argument. Holds.
9. **(c) as an entailment over a model class.** Q is true at T_minus because
   T_minus is in class A ((a) + (b)) and Q is true in every member. The two
   target sentences are false at T_minus by (b). So neither "Q entails B = {}"
   nor "Q entails unique cycle" holds over the stated subclass, semantically;
   by soundness, no derivation exists either. I tried to construct a Q that
   escapes (e.g. a Q mentioning T_minus by name, or a conditional Q): any Q
   true in every member is true at T_minus, so no Q escapes. Holds.
10. **"In particular" sentence.** It applies (c) to Q = L32(i) and (ii). This
    needs L32's conclusion as a theorem (that (i)-(ii) hold in every class-A
    member), which is exactly what L32 asserts at tier 1. The sentence's
    "cannot exclude nontrivial cycles for the genuine map" is to be read
    "from the statistics alone"; the scope paragraph says so explicitly. Holds
    with that reading.
11. **Statement edge cases and conventions.** (i) The point set: the statement
    writes T_b : N -> N without fixing N; (WD) and Ax1 force N = Z_{>=1}
    (Finding 2). (ii) (Nd) at j = 1: not imposed, not needed. (iii) k = 0 in
    the strong Ax3: count(empty, N) = N, error 0. (iv) "unique cycle": a fixed
    point is a 1-cycle; T_minus has at least three cycles, so uniqueness fails
    under any reading. (v) The phrase "B(T_minus) is infinite with three
    disjoint cycles" (Finding 3). (vi) The bracketed convention: T (b = +1)
    satisfies (WD) since (3n + 1)/2 >= 2 for odd n >= 1. Holds.
12. **Scope paragraph, consistency remark.** Computed sigma(x) = min{k >= 1 :
    T^k x < x} on every element of the three cycles under T_minus:
    sigma(1) = sigma(5) = sigma(17) = infinity (a cycle's minimum never drops
    below itself); every other cycle element has finite sigma
    (sigma(7) = 2, sigma(10) = 1, sigma(25) = 10, ..., sigma(34) = 1). The
    sentence "nontrivial cycles live inside the finite-stopping-time set" is
    therefore false as written (Finding 1).
13. **Dependency classification and direction.** From L32's frozen statement:
    the definitions of (2,3) parity system, Ax1-Ax3, count, V_k, class A and
    sigma are elementary and well-defined without L32's theorem; they are
    definitional material for (a). L32's conclusions (i)-(ii) are load-bearing
    only for the "in particular" sentence of (c). L32's statement mentions no
    Level-M system, no T_minus and no L33; its map convention says it asserts
    nothing about the charter map. L32 consumes nothing from L33; no
    circularity.
14. **Evidence program.** Reran quick and full (exit 0, 18 checks each).
    Per-leg failing inputs: leg 1 fails on a non-(Nd) table (shown by
    plant 2); leg 2 fails if the degenerate table were replaced by an (Nd)
    table; leg 3 fails on a wrong cycle list or wrong offset (plants 1, 3);
    leg 4 fails on a non-uniform count or a wrong level modulus (plant 4);
    leg 5 fails if T_minus(10) != 5. Four planted controls, each a one-token
    mutation of a copy of `main.py`: (1) 34 -> 35 in the 11-cycle list, exit 1,
    1 failure; (2) J3 table b(5) = 7 -> 1 (breaks (Nd)), exit 1, 2 failures;
    (3) T_minus offset -1 -> -3, exit 1, 3 failures; (4) realizer modulus
    2^(k+j) -> 2^(k+j-1), exit 1, 2 failures. The unmodified copy exits 0. The
    harness cannot pass with a false witness in (b) or a false uniform count
    at the tested depths. Weakness noted in Finding 4.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. (a) is an exact identity plus
  an exact counting bound; (b) and (c) are exact. Pass.
- induction presupposing termination: not present. The Step 3 induction is on
  k with a finite base and a bijection step; no orbit termination is assumed.
  Pass.
- probabilistic or averaging heuristics as proofs: not present. Pass.
- circular use of a statement equivalent to the claim: not present. L32 is
  used as definitions for (a) and as a tier-1 theorem for one sentence of
  (c); L32 consumes nothing from L33. Pass.
- exceptional sets dropped from density arguments: no density argument in the
  proof. The scope paragraph's consistency remark does drop the cycle minima
  from "the finite-stopping-time set" (Finding 1); this is outside the proof
  and not load-bearing. Pass on the claim; fail on the scope sentence.
- finite verification cited as more than base-case coverage: not present. The
  evidence index says `main.py` proves nothing and certifies finite instances;
  the general case is the proof. Pass.
- convergence of a relaxed or averaged system standing in for the actual
  objects: not present. Pass.

Named patterns:

- Model-class transport instead of entailment: (c) is an entailment argument
  settled by an explicit counter-model in the class; that is the correct use.
  Pass.
- Uniformity over an infinite family asserted from finitely many instances:
  the constants are stated with their dependence on j and max|b|; the
  all-depths bound is proved for every k, not sampled. Pass.
- Extremal claims audited in the claim's own units: no sharpness or inf/sup
  claim is made (the proof notes 2^j + 1 is deliberately generous, which I
  confirmed: the true error is < 2^j). Not applicable.
- Consequence sentences are claim surfaces: (c) and its "in particular"
  sentence were attacked separately (attacks 9, 10). Pass.
- Carry hypotheses actually used by a quantified argument: (WD) and (Nd) are
  stated and used exactly where needed; (Nd)'s necessity is illustrated by the
  degenerate control. Pass.
- A composition inherits its unproved premises: the only external premise is
  L32 at tier 1. Pass.
- Reproducibility notes are claims: the docstring's "Exit 0 iff all checks
  pass" and runtime notes were rerun verbatim; both modes exit 0 in well under
  a second. Pass.
- Verifier quotations are claims: outside the reviewer's subject (card
  standing text not read). Not applicable to this report.
- Verdict words spelled in full: done throughout this report. Pass.
- Certified-bracket functions fail loudly: no numeric brackets; exact integer
  arithmetic only. Not applicable.
- A harness leg with no failing input is decoration: every leg has a failing
  input (attack 14); leg 4's range choice makes its rounding term identically
  zero (Finding 4), but the leg still fails on a non-uniform count. Pass with
  a note.
- A gate that reads caches instead of re-running is defective: `main.py`
  recomputes everything on each run and reads no files. Pass.
- 2-adic conjugacy misuse (Collatz-specific): the residue level maps are tied
  to the integer map by the exact identity of Step 1 for every positive
  integer, so nothing true only for the shift is transported to the integers.
  Pass.

Neighboring disciplines: no statistical inference is made (correlated samples
not applicable); the evidence's coverage matches its stated finite scope and
the proof carries the general case (evidence contract respected).

## (c) Weakest steps, re-derived

1. **Step 2, second case.** Suppose odd r, r' mod 2^(m+1), m >= j, with
   (3r + b_r)/2 = (3r' + b_r')/2 mod 2^m and r != r' mod 2^j. Write
   rho = r mod 2^(j+1), rho' = r' mod 2^(j+1), both odd. Since
   3r + b_r = 3rho + b_rho mod 2^(j+1) (same offset because r = rho mod 2^j),
   (3r + b_r)/2 = (3rho + b_rho)/2 mod 2^j, and likewise for r'. The
   hypothesis reduced mod 2^j (allowed because m >= j) says the (Nd)-images of
   rho and rho' agree, so rho = rho' mod 2^(j+1), so r = r' mod 2^j. This
   contradicts the case assumption. Sound.
2. **Ax3 strong form at arbitrary N.** With M = 2^(k+j) and R_w the 2^j
   realizing classes, count(w, N) = sum_{r in R_w} #{1 <= n <= N : n = r mod
   M}, each summand in {floor(N/M), ceil(N/M)} = N/M + eps_r with
   |eps_r| < 1, so |count(w, N) - 2^j N/M| < 2^j; and 2^j N/M = N/2^k. The
   identity count(w, N) = that sum needs V_k(n) = V_k(n mod M), which is
   Step 1 iterated with every intermediate modulus at least 2^j. Sound.
3. **(c) as logic.** "Q entails P over subclass S" means every member of S
   satisfying Q satisfies P. T_minus is in S (point set Z_{>=1}, contains 1),
   satisfies Q (Q holds in all of class A, T_minus is in class A by (a)+(b)),
   and fails both P's by (b). So the entailment fails for every such Q. Sound.

## (d) Strongest attack

The strongest attack was on Step 2's second case: the proof reduces an
equality of tau_m-images mod 2^m to mod 2^j and then invokes (Nd), which is a
statement about residues mod 2^(j+1). The possible gap is whether the
tau_m-image of r, reduced mod 2^j, is literally the (Nd)-image of r mod
2^(j+1) (the proof asserts it in one clause). It is: r and r mod 2^(j+1) agree
mod 2^(j+1), hence share the offset (which depends on r mod 2^j) and give
3r + b congruent mod 2^(j+1), so their halves agree mod 2^j. With that clause
verified the case closes, and brute force on 28 (Nd) tables and 12 non-(Nd)
controls agrees. The attack failed.

The second strongest attack was on the scope paragraph and the proof's
consistency remark, and it succeeded against that sentence (Finding 1), but
the sentence is not part of the numbered assertion and the proof explicitly
marks the remark as not needed.

## (e) Dependencies

Read from `standing_rows.md` as of 2026-09-18 (the frozen ledger; I could
not read the live ledger at filing, see Limitations):

| claim | status | tier | standing mark | role in L33 |
|---|---|---|---|---|
| L32 | proved | 1 | none | definitional for (a): (2,3) parity system, Ax1-Ax3, count, V_k, class A, sigma (all well-defined without L32's theorem); load-bearing for the "in particular" sentence of (c): (i)-(ii) as theorems holding at T_minus |

The proof uses nothing from L32 beyond its statement field: the axioms as
written (I checked the constants against Ax1, Ax2, Ax3 in L32's exact form)
and the conclusion "(i)-(ii) from Ax1-Ax3 alone". L32 stands at tier 1 with no
stale mark in the frozen rows, so the one load-bearing citation satisfies (e)
under the frozen reading. No other claim is named in the statement or proof.
L32 does not consume L33.

## Findings

1. **Severity: medium. Load-bearing: no.** The scope paragraph in the
   statement field ("L32 applies to T_minus, whose nontrivial cycles live
   inside the finite-stopping-time set (sigma(10) = 1 -- one step from 10
   dips to 5)") and the proof's consistency remark ("The nontrivial cycles
   live inside the finite-stopping-time set (e.g. sigma(10) = 1 ...)") assert a
   false sentence. With L32's sigma(x) = min{k >= 1 : s(T^k x) < s(x)} and
   s = id, the minimum of every cycle has sigma = infinity: sigma(5) =
   infinity (the orbit of 5 is {5, 7, 10, 5, ...}, never below 5), sigma(17) =
   infinity, and sigma(1) = infinity. The other cycle elements do have finite
   sigma (sigma(7) = 2, sigma(10) = 1, sigma(25) = 10, sigma(37) = 8,
   sigma(55) = 2, sigma(82) = 1, sigma(41) = 5, sigma(61) = 4, sigma(91) = 2,
   sigma(136) = 1, sigma(68) = 1, sigma(34) = 1). Correct sentence: every cycle
   element except the cycle minimum has finite stopping time; the minima form
   a finite set, so consistency with L32(i) (density 1) is unaffected; the
   infinite family {5 * 2^m : m >= 1} does lie in the finite-stopping-time set
   (sigma = 1). The evidence's leg 5 checks only the true example
   sigma(10) = 1 and so does not exercise the general sentence. The sentence
   is marked "not needed for the proof" and clauses (a)-(c) do not use it, so
   this does not refute the statement; it is a false sentence in retained
   statement-adjacent text that should be corrected in place.
2. **Severity: low. Load-bearing: no.** The statement writes T_b : N -> N and
   never fixes N. (WD) requires T_b(n) in Z_{>=1} for all n, which fails at
   n = 0 for every b (T_b(0) = 0), and the proof's Ax1 step "count(N) = N
   exactly" also needs the point set to be {1, 2, ...}. So N = Z_{>=1} is the
   only reading under which the statement is coherent; under N = Z_{>=0}
   Level M would be empty and (b) false. Recommend writing
   T_b : Z_{>=1} -> Z_{>=1} explicitly.
3. **Severity: low. Load-bearing: no.** In (c), "B(T_minus) is infinite with
   three disjoint cycles" reads as if B contains three cycles; the fixed point
   {1} is not in B (1 reaches 1). The intended reading, "B is infinite, and
   T_minus has three disjoint cycles", is what (b) proves and what the
   argument uses. A comma or "and" would remove the ambiguity.
4. **Severity: low (evidence quality). Load-bearing: no.** Leg 4 tests the
   strong Ax3 at N = 2^12 (quick) and N = 2^16 (full) with k + j = 7 and 9,
   so 2^(k+j) divides N and the rounding term the proof bounds is identically
   0 (the check reduces to exact uniformity). The leg would still fail on a
   non-uniform count (plant 4 shows the realizer check fails; a count of
   3 * N/2^(k+j) for some word would fail the bound by a wide margin), so it
   is not decoration, but adding one N not divisible by 2^(k+j) would exercise
   the < 2^j argument the claim actually makes. My independent leg covers this
   (attack 6).
5. **Severity: nit. Load-bearing: no.** Step 2 ends "An injective self-map
   between finite sets of equal size 2^m is a bijection"; the map is between
   two different sets (odd classes mod 2^(m+1) and Z/2^m) of equal size, not a
   self-map. The conclusion is correct.

No finding touches the truth of (a), (b), or (c), the constants, the strong
Ax3, or the map convention.

## Verdict

**refutation-failed.** The frozen statement's clauses (a), (b), (c) and its
map convention survive every attack above; the proof is complete on its
load-bearing steps, the one external premise (L32) stands at tier 1 with no
stale mark in the frozen rows and is used only for what it states, and the
evidence reruns green and fails under planted defects. The single real error
found (Finding 1) is a false sentence in the scope paragraph and in a remark
the proof marks as not needed; it warrants an in-place correction of the
statement field's scope paragraph and the proof's consistency remark, and I
flag it for the grader to weigh, but it does not refute the claim as stated.

## Limitations

- I read only the frozen extraction, `tools/core/harness.py`,
  `tools/__init__.py`, and the two law pages. I did not read the L33 card, so
  I cannot say whether the card's Standing or History text already discloses
  anything in the findings.
- Dependency standing is read from the frozen `standing_rows.md` as of
  2026-09-18; I could not consult the live ledger at filing. If L32's
  standing changed after 2026-09-18 the grader must apply the live reading to
  (e).
- I did not audit L32's proof; L32 is taken at its recorded tier 1 for the one
  sentence that consumes it.
- The corpus convention for N (Finding 2) is not in the extraction; I inferred
  N = Z_{>=1} from (WD) and the proof.
- The scope paragraph's remark that 5n+1 is not in class A was checked only
  under the natural structure maps (s = id, pi = parity, where Ax2 fails with
  unbounded error n + 1/2); whether some other (s, pi) could dress 5n+1 as a
  class-A member was not investigated, and the paragraph itself says nothing
  in L33 speaks to 5n+1.
- Finite computations (28 (Nd) tables, k up to 9, m up to 299, N up to 4097)
  are base-case coverage; the general case rests on the re-derived proof.

## Independence facts

- Fresh context; role: reviewer; model: Claude Fable 5.1.
- Material allowed and actually read: the extraction folder listed above, the
  worktree's `wiki/verification.md`, `wiki/anatomy.md` (Evidence, Tiers),
  `tools/__init__.py`, `tools/core/harness.py`.
- Frozen subject unchanged: the worktree held the repository as it stood on
  2026-09-18 and is clean; the extraction names the paths read.
- No messages received or sent to any agent or person; no delegation; no tree
  search; no excluded material read. Nothing was written outside the
  reviewer's scratch folder.
