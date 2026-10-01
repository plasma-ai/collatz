---
name: theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review_01e88d5a0/report
title: L2 whole-claim refutation-charge review
desc: |
  Refutation-charge whole-claim review of L2 at 01e88d5a0 by a
  fresh-context session (Claude Fable 5.1): eleven attacks on the cycle
  equation, its four consequences and the closing sentence, with an
  independent leg (cycles by integer enumeration, extremizer sets by
  bitmask enumeration, the realizer set equality) and seven planted
  controls on the author evidence; four findings, none a counterexample
  or an unproved load-bearing step; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# L2 whole-claim refutation-charge review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; read only the frozen extraction, the shared package
  `tools/` and the two law pages named below; no messages received; no
  delegation; the reviewer is not the author and had no earlier contact
  with this claim.
- Frozen subject revision: `01e88d5a0` (a read-only worktree of that
  revision; `git rev-parse HEAD`
  = `01e88d5a0095d98557da460abc3b43cf79eda510`, checked at review time).
- Extraction folder: the frozen extraction of L2 at `01e88d5a0`,
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `standing_rows.md`. No `premises/` folder is
  present, which matches `depends_on: []`.
- Repository-relative paths the extraction names (all under
  `theory/g0_cycles/L2_cycle_equation_admissibility/`):
  - the `statement:` field of `_index.md` (path as `standing_rows.md`
    links it; `statement.md` says "L2 statement field (frozen at
    01e88d5a0)" and records `status: proved  tier: 0  depends_on: []`;
    its conventions paragraph is "(none found by heading; the statement
    field carries its conventions)");
  - `_proof.md` (front-matter name
    `theory/g0_cycles/L2_cycle_equation_admissibility/_proof`);
  - `evidence/_index.md` and `evidence/main.py` (front-matter name
    `theory/g0_cycles/L2_cycle_equation_admissibility/evidence`).
- Exact claim scope and convention: shortcut map T(x) = x/2 (x even),
  (3x+1)/2 (x odd) on the nonzero integers, tag `[map: shortcut T]`;
  positions are 0-indexed (0 <= q_1 < ... < q_k <= n-1); the whole
  statement field including consequences (a)-(d) and the closing
  necessary-condition sentence.
- Read set: the five extraction files; in the read-only worktree
  `wiki/verification.md` (whole page), `wiki/anatomy.md` section
  "Tiers", `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/words.py`, `tools/core/harness.py`, `tools/core/maps.py`
  (lines 1-140, covering `t_step`).
- Not read: the L2 card file itself (`_index.md`) beyond the extracted
  statement field and standing row, any other card, any research page,
  any `evidence/verify/` folder, any review or grade, the Lean tree, the
  ledger. No search of the tree was run; the only `grep` was inside
  `tools/` to locate the six imported names.
- Reviewer code and rerun: `independent_leg.py` beside this report
  (`python3 independent_leg.py`; standard library only; ~135 s; exit 0)
  and the seven one-line harness mutations, scratch copies of the
  harness at review time (run each with `PYTHONDONTWRITEBYTECODE=1` and
  `PYTHONPATH` set to the frozen worktree's root, `python3 <file>`;
  filed as unified diffs under `mutations/` beside this report).
- Author evidence rerun, verbatim line from the assignment, from the
  extraction's `evidence/` folder with `PYTHONPATH` pointing at the
  frozen worktree (interpreter: pyenv `python3` 3.13.12 with typer 0.27.0
  and plasma-wiki 1.4.0 importable; `tools` resolved to the frozen
  worktree's `tools/`): full mode
  exit 0, `ALL CHECKS PASS (17 checks)`, 0.20 s wall; `--quick` exit 0,
  `ALL CHECKS PASS (17 checks)`, 0.15 s wall. No `__pycache__` was
  written into the extraction.

## Independence

Separation from authorship: the reviewer received only the commissioning
text and the frozen extraction; it did not write or edit any part of the
subject. Allowed and actually read material: as listed in the read set
above, nothing else. The frozen subject stayed unchanged: the worktree
HEAD resolves to `01e88d5a0` and the extraction files were the bytes
read and run; the extraction folder's listing before and after the runs
is identical (five files, no new directories). No excluded communication
reached this context and no search exposure occurred. The reviewer wrote
only under a scratch folder outside the repository.

## (a) Restatement

Convention: T on the nonzero integers, T(x) = x/2 for even x and
(3x+1)/2 for odd x. Let x_0, x_1, ..., x_n = x_0 be any closed T-walk of
length n >= 1 (n need not be the least period). Let k be the number of
indices j in {0, ..., n-1} with x_j odd, listed as 0 <= q_1 < ... < q_k
<= n-1. Then

    x_0 (2^n - 3^k) = rho_n,  rho_n := sum_{i=1}^{k} 3^{k-i} 2^{q_i}.

(a) Every such cycle on the nonzero integers has k >= 1 (and n >= 1, its
standing hypothesis). (b) If x_0 > 0 then 2^n > 3^k; if every element is
negative then 2^n < 3^k. (c) For every finite set {q_1 < ... < q_k} of k
integers inside [0, n-1] (any n >= 1, any 0 <= k <= n), the number rho_n
formed from it satisfies 3^k - 2^k <= rho_n <= 2^{n-k} (3^k - 2^k); the
left equality holds if and only if q_i = i-1 for every i, and the right
equality holds if and only if q_i = n-k+i-1 for every i. (d) If the cycle
lies in Z+ and n is its least period, and the traversal is rotated so
that x_0 is the smallest element x_min, then x_min is odd, q_1 = 0, and
x_min = rho_n / (2^n - 3^k), which lies between (3^k - 2^k)/(2^n - 3^k)
and 2^{n-k}(3^k - 2^k)/(2^n - 3^k). Closing scope sentence: the equation
is only a necessary condition; the statement does not assert that an
arbitrary parity word whose realizer rho/(2^n - 3^k) is an integer is
realized by a positive cycle.

## Attacks run

1. **Re-derivation of Lemma A (orbit formula) and its induction step.**
   Re-derived by hand: x_{j+1} = (3^{v_j} x_j + v_j)/2 with x_j =
   (3^{a_j} x_0 + rho_j)/2^j gives (3^{a_j+v_j} x_0 + 3^{v_j} rho_j +
   2^j v_j)/2^{j+1}; the recurrence rho_{j+1} = 3^{v_j} rho_j + 2^j v_j
   matches the positional definition because every earlier exponent
   grows by v_j and the new index j contributes 2^j iff v_j = 1. The
   rational, prescribed-parity form is the same algebra. Outcome: no
   defect. Machine cross-check: my leg computes rho by iterating the
   affine composite from y_0 = 0 (rho = 2^n y_n) and by the positional
   sum, two routes that share no code, and they agree on every traversal
   tested.
2. **Cycle equation at the cycle {1, 2}, its rotation {2, 1}, and the
   three negative cycles, in every rotation and at traversal periods
   1x, 2x, 3x the least period.** My leg finds the cycles by integer
   enumeration over 0 < |x| <= 100000 (exactly four cycles, least
   elements 1, -1, -10, -136, lengths 2, 1, 3, 11), then checks the
   equation, (a) and (b) on all 2+1+3+11 rotations times three periods.
   Outcome: all hold. Hand-checked instances: {1,2} n=2,k=1,q_1=0,
   rho=1, 1*(4-3)=1; rotation {2,1} q_1=1, rho=2, 2*(4-3)=2;
   non-minimal 1,2,1,2 n=4,k=2,q=(0,2), rho=3+4=7, 1*(16-9)=7;
   -5,-7,-10: n=3,k=2,q=(0,1), rho=3+2=5, -5*(8-9)=5; -17 cycle:
   n=11,k=7, -17*(2048-2187)=2363.
3. **0-indexing of positions against rho's exponents.** A 1-indexed
   reading (2^{q_i+1}) doubles rho and breaks the equation on every
   fixture; planted mutation m1 confirms the harness sees this (exit 1,
   four failures). The statement's "0 <= q_1" and Lemma A's "2^i for
   0 <= i < j" are consistent with `word_affine`'s `1 << i` over
   `enumerate(word)`. Outcome: consistent.
4. **(a): could a pure-halving cycle (k = 0) exist?** k = 0 gives
   x_0(2^n - 1) = 0; with x_0 != 0 this forces 2^n = 1, n = 0, against
   n >= 1. Also directly: x_n = x_0/2^n = x_0 forces x_0 = 0. Checked
   that T maps nonzero integers to nonzero integers (x/2 = 0 iff x = 0;
   (3x+1)/2 = 0 has no integer solution), so a cycle "on the nonzero
   integers" is a genuine class. Outcome: (a) holds; the "n >= 1" part is
   the standing hypothesis restated.
5. **(b) at both signs.** rho_n > 0 needs k >= 1 (from (a)); then the
   sign of x_0 fixes the sign of 2^n - 3^k. Checked that T preserves
   sign on the nonzero integers (odd x <= -1 gives (3x+1)/2 <= -1), so
   "positive cycle" and "all elements negative" exhaust the cases. The
   three negative cycles satisfy 2 < 3, 8 < 9, 2048 < 2187. Outcome: no
   defect.
6. **(c) bounds and both "iff"s, including k = n and k = 0.**
   Re-derived: k strictly increasing integers in [0, n-1] satisfy
   i-1 <= q_i <= n-k+i-1; 2^{q} is strictly increasing so each term is
   extremal iff its q_i is, and the sum is extremal iff every term is;
   the sum at q_i = i-1 is sum 3^{k-i} 2^{i-1} = 3^k - 2^k by
   a^k - b^k = (a-b) sum a^{k-i} b^{i-1}; at q_i = n-k+i-1 it is
   2^{n-k} times that. For k = n both bounds coincide and the single
   admissible set satisfies both characterizations; for k = 0 the set is
   empty, rho = 0 = both bounds, and both "iff"s hold vacuously. Machine
   route different from the author's: bitmask enumeration of all 2^n
   words for n <= 14 and k = 0..n, computing the argmin and argmax SETS
   of rho per (n, k) and checking they equal {all-first} and {all-last}
   exactly (uniqueness), and that min and max equal the closed forms.
   Outcome: no defect; extremizers unique at both ends for every (n, k).
   Factorization identity also verified for k <= 400 and as a polynomial
   identity on other (a, b) pairs.
7. **(d): x_min odd and q_1 = 0.** If x_min were even, T(x_min) =
   x_min/2 is a cycle element with 0 < x_min/2 < x_min, contradicting
   minimality; this uses only x_min > 0, so the Z+ hypothesis is
   load-bearing. Counter-instances outside the hypothesis: the negative
   cycles have even least elements -10 and -136, so (d) would be false
   without "on Z+"; the statement carries the restriction. The
   "minimal-period" qualifier is not needed for x_min odd or q_1 = 0 (a
   non-minimal traversal rotated to its least element has the same
   property), so the statement is weaker than what holds, which is not a
   defect. Division by 2^n - 3^k > 0 (from (b)) is legitimate, and
   dividing (c) by a positive number transports the bounds. Outcome: no
   defect.
8. **Proof-page remark "integrality forces parity match".** Re-derived
   the 2-adic argument: before the first mismatch all y_j are integers;
   at a mismatch 3^{v_j} y_j + v_j is odd, so v2(y_{j+1}) = -1; for
   v2(y) < 0, v2(3^v y + v) = v2(y) and the halving lowers it by one, so
   valuations strictly decrease and y_n cannot equal the integer y_0.
   Machine route different from the author's per-word faithfulness
   scan: for each n <= 12 compare the SET of nonzero integral realizers
   of length-n words with the SET of nonzero x, |x| <= B_n, with
   T^n(x) = x, where B_n = max_k 2^{n-k}(3^k - 2^k) is the (c)-bound on
   |x_0|. Set equality holds for every n <= 12 (47 realizer instances,
   matching the author's count of 47 at length <= 12). Outcome: no
   defect. Note that this remark is proof-page material; the statement
   field does not assert it.
9. **Closing sentence.** The word (1,1,0) has realizer 5/(8-9) = -5, an
   integer that is not a positive cycle element, so "not claimed
   sufficient from integrality alone" for a positive cycle is warranted
   and not an over-claim. Outcome: no defect.
10. **Evidence program audit.** Read every check; ran full and quick
    (exit 0 both). The random leg is seeded (`random.Random(20260723)`,
    line 83) and only exercises Lemma A's formal identity; the exact
    checks (cycle equation, exhaustive (c), min normalization, realizer
    scan, mutation) do not consume it. Python's floor-mod makes
    `abs(x) % 2` and `x % 2` agree, and `t_step_z` divides exactly on the
    even branch for negatives. `rho_positions` implements the statement's
    positional sum with 0-indexed `enumerate`. Docstring reproducibility
    claims checked: N = 10/12, word lengths 12/14, trials 100/500,
    starts 200/1000, runtime "< 1 s" (0.2 s observed), "Exit 0 iff all
    checks pass" (via `Checker.finish`). Outcome: the notes match the
    bytes.
11. **Planted-control mutations of a harness copy** (one line each; the
    extraction was never edited): m1 1-indexed rho exit 1 (4 failures);
    m2 loosened upper bound exit 1 (upper sharpness fails at n=1,k=1);
    m3 rotate to max instead of min exit 1; m4 compare reversed word in
    the realizer scan exit 1 (18/51 faithful); m6 off-by-one in the
    formal orbit formula exit 1 (seeded word reported); m7 swap the
    lower-sharpness reference set exit 1. m5 weaken the fixture check
    `k >= 1` to `k >= 0`: exit 0, ALL CHECKS PASS. Outcome: every
    mathematical leg can fail; the (a) fixture leg cannot (see finding
    3).

## (b) Checklist verdicts

- "almost all" upgraded to "all": not applicable; no density language.
- induction that presupposes termination: pass; Lemma A's induction is
  on the finite step index j and presupposes nothing about orbits.
- probabilistic or averaging heuristics presented as proofs: pass; the
  seeded random leg is a test of an algebraic identity, not a proof step.
- circular use of a statement equivalent to the claim: pass; no premise
  is consumed.
- exceptional sets dropped from density arguments: not applicable.
- finite verification cited as more than base-case coverage: pass; the
  exhaustive n <= 12 legs are labelled with their bounds and the general
  case is carried by the proof.
- convergence of a relaxed or averaged system standing in for the actual
  objects: pass; the rational "formal" Lemma A is labelled formal, used
  only for the necessary direction, and the remark proves that an
  integral realizer's affine iterates are the true integer iterates.
- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: pass;
  (c) has no constants and is proved for all n, k.
- Extremal claims audited in the claim's own units: pass; (c)'s two
  "iff" sentences were re-derived and the argmin/argmax sets computed in
  rho's own integer units with uniqueness checked at both ends for every
  (n, k) with n <= 14; (d) asserts no sharpness in the statement field.
- Consequence sentences are claim surfaces: pass; (a), (b), (c), (d) and
  the closing sentence were each attacked separately (attacks 4-9).
- Carry hypotheses actually used: pass; (d) states Z+ (load-bearing, see
  attack 7) and minimal period; (b) relies on k >= 1 supplied by (a).
- A composition inherits its unproved premises: pass; no premise is
  consumed (depends_on empty, no premises folder, L3/L5 are pointers).
- Reproducibility notes are claims: pass; rerun verbatim, 17 checks, exit
  0 in both modes, runtime and range claims match.
- Verifier quotations are claims: not applicable to the reviewer (card
  standing text is outside the subject).
- Verdict words spelled in full: complied with below.
- Certified-bracket functions fail loudly: not applicable; no numeric
  bracketing.
- A harness leg with no failing input is decoration: partial; the
  `k = 0 degeneration` leg and the fixture-only `k >= 1` part of the
  (a)+(b) leg cannot fail (finding 3); every other leg fails under a
  planted defect (attack 11).
- A gate that reads caches instead of re-running: pass; `main.py`
  recomputes everything and reads no files.
- 2-adic conjugacy misuse (Collatz-specific): pass; the remark's 2-adic
  valuation argument is applied to the actual rational iterates, not
  transported from the shift.

## (c) Weakest steps, re-derived

1. **(c)'s equality characterizations.** Each term 3^{k-i} 2^{q_i} is a
   strictly increasing function of q_i, bounded by i-1 <= q_i <=
   n-k+i-1. A sum of terms each bounded above (below) equals the sum of
   the bounds iff every term equals its bound, and each term equals its
   bound iff q_i equals its bound, because 2^q is injective. The bound
   sets q_i = i-1 and q_i = n-k+i-1 are themselves admissible, so both
   extremes are attained and unique. This is sound.
2. **(d)'s x_min odd.** Needs three facts: T(x_min) is a cycle element
   (closure), x_min/2 < x_min (x_min > 0), x_min/2 is in Z+ (x_min even
   and >= 2). All hold under the Z+ hypothesis. Without it the step
   fails (-10, -136), and the statement carries the hypothesis.
3. **The remark's valuation descent** (proof page only). The claim
   "v2(3^v y + v) = v2(y) for v2(y) < 0" holds because v2(v) is 0 or
   +infinity, both larger than v2(y), so the sum's valuation is the
   smaller one. The descent then never returns to valuation >= 0, so
   y_n, which is a later iterate (mismatch index j <= n-1), is not an
   integer. Sound.

## (d) Strongest attack

The strongest attack was on (d) and (c) together: search for a case
where the statement's conclusion fails within its stated hypotheses, by
enumerating integers rather than trusting the four fixtures (attack 2),
and by computing the extremizer sets of rho rather than testing the
author's two reference sets (attack 6). If (d) overreached, an even
least element inside a positive cycle would appear; if (c)'s "iff" were
too strong, a second word would tie an extreme for some (n, k). Neither
happened: the only positive cycle has odd minimum 1, and every (n, k)
with n <= 14 has exactly one minimizer and one maximizer, equal to the
closed-form sets. The attack failed because the analytic argument
(strict monotonicity of 2^q termwise; x_min/2 < x_min in Z+) is airtight
and my computations agree with it. The secondary attack, the k = n and
k = 0 edges of (c), also failed: both bounds and both "iff"s coincide or
hold vacuously there, and the statement's phrasing covers them.

## Findings

1. **(low, not load-bearing, proof page)** In `_proof.md` (d), "under
   the forced q_1 = 0 that extremizer (all odd steps last) is excluded"
   is justified only when n - k > 0, since for k = n the all-last set is
   the all-first set and has q_1 = 0. The missing step is one line:
   (b) gives 2^n > 3^k, so k < n for a positive cycle. The statement
   field does not assert non-attainment, and the proof explicitly claims
   no tightness for (d), so nothing in the statement rests on this.
2. **(low, not load-bearing, statement wording)** The statement field
   says "for any admissible position set" without defining "admissible";
   the definition (0 <= q_1 < ... < q_k <= n-1) appears in the setup
   sentence and is spelled out in `_proof.md` (c). A reader of the
   statement alone recovers it from the setup sentence, and it is
   unambiguous.
3. **(low, not load-bearing, harness coverage)** Two evidence legs
   cannot fail: `k = 0 degeneration` (`realizer((0,)*n) == 0` is
   tautological because rho of an all-zero word is 0 by construction)
   and the `k >= 1` part of `consequences (a)+(b)` on hard-coded
   fixtures (mutation m5 weakening it to `k >= 0` leaves the run green).
   The input that would fail them, a pure-halving cycle, cannot exist,
   so they are decoration with respect to (a). (a) is carried by the
   analytic argument; this affects the evidence's coverage description,
   not the claim.
4. **(cosmetic, not load-bearing)** `evidence/_index.md`'s link line
   for `main.py` carries the placeholder description "...".

No finding is a defect in the frozen statement or in a load-bearing step
of the proof.

## (e) Dependencies and dependency standing

- `depends_on: []`; the extraction has no `premises/` folder and
  `standing_rows.md` holds only L2's own row:
  `| L2 | cycle equation admissibility | g0_cycles | proved | 0 |
  Collatz.L2.claim |`.
- `_proof.md` mentions **L3** in (b) "for the instance checks" of the
  negative cycles. Classification from the frozen bytes: illustrative
  pointer, not a premise; (b)'s proof (rho_n > 0, sign of x_0) is
  complete without it. Not an (e) citation.
- `_proof.md` mentions **L5** in (e) as where "uniform exclusion must
  live". Classification: forward pointer to research context inside a
  caveat paragraph that asserts nothing; not an (e) citation.
- No claim is consumed as a premise, so no tier-0 load-bearing citation
  exists. L3's and L5's standing rows were not supplied and were not
  looked up (limitation), which does not affect (e) because neither is
  consumed.

## Verdict

**refutation-failed.** Every statement sentence and every load-bearing
proof step was re-derived and attacked with independent computation; no
counterexample and no unsupported inference was found. The four findings
are low-severity presentation and harness-coverage notes that do not
bear on the truth of the frozen statement.

## Limitations

- The tiers of L3 and L5 are not in the extraction and were not read;
  both are classified as non-load-bearing pointers, so (e) does not need
  them.
- The standing row lists a Lean name `Collatz.L2.claim`; the Lean tree
  is outside this review's read set and no fidelity judgment is made.
- Computations are finite: cycles enumerated for 0 < |x| <= 100000,
  (c) for n <= 14, the remark's set equality for n <= 12; the general
  case rests on the re-derived proofs, not on these ranges.
- The author's evidence was run with the pyenv system `python3`
  (3.13.12) rather than the repository `.venv`, per the assignment, to
  keep `tools` resolved to the frozen worktree.
- The reviewer's leg is in scratch (`work/independent_leg.py`); under the
  contract a durable copy would need to be filed under the claim's
  `evidence/verify/` by the integrator, which this session cannot do.

## Independence facts

Fresh context; the reviewer read only the extraction folder, `tools/`
(the six imported definitions and the package `__init__` files) and the
two law pages `wiki/verification.md` and `wiki/anatomy.md` "Tiers"; no
tree search; no messages received or sent; no delegation; no edits
anywhere except under a scratch folder outside the repository; the
subject revision
`01e88d5a0` resolves and its bytes are what was read and run. Reviewer:
fresh-context session, Claude Fable 5.1.
