---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/report
title: 'Independent verification report: area-2 shell assessment'
desc: Independent verification report for the area-2 shell assessment (L587 and L576, plus the W2S implementation sweep), judged from a pinned commit by verifier-owned harness legs -- the L587 pinned artifact is refuted-as-stated pre-adjudication, with the surviving legs recorded; no tier change is made.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-09-05T00:54:50Z
---

# Independent verification report: area-2 shell assessment

***

This is a pre-adjudication verifier report. It makes no tier change.
Historical subject paths below identify files at the pinned revision; rerun
commands use the verifier harnesses at their current repository locations.

## Auditor and frozen subject

- **Independent auditor:** the independent reviewer, distinct from
  the authoring chain.
- **Source branch:** the G0 author branch, frozen at the commit below.
- **Pinned commit:** `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`.
- **Frozen L587 surfaces read:**
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/_index.md`;
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/_proof.md`;
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/` (aggregate
  driver, `cover/`, `mag2_census/`, and their committed outputs).
- **Frozen L576 surfaces read:**
  `math/g0_cycles/L576_uniform_area2_exclusion/_index.md`;
  `math/g0_cycles/L576_uniform_area2_exclusion/_proof.md`;
  `math/g0_cycles/L576_uniform_area2_exclusion/evidence/_index.md`,
  `evidence/main.py`, `evidence/util/uniform_check.py`, and
  `evidence/util/tail_closure.py`; and
  `math/g0_cycles/L576_uniform_area2_exclusion/leads/_index.md`.
- **Frozen W2S implementation-sweep surfaces read:** the L576 evidence path
  above,
  `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/main.py`,
  and `math/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py`. The last
  two were inspected only to test the audit brief's implementation-count assertion,
  never consumed as mathematical premises.
- **Frozen dependency surfaces consulted:** `math/lemmas.md`;
  `math/g0_cycles/L372_area1_shell/_proof.md` and the relevant checks in
  `evidence/main.py`; and the L328 ledger statement. The governing report
  contract was read from `wiki/nodes/verify.md` at the same pin (the review
  contract of that time; its surviving law is `wiki/verification.md`).
- **Read method:** the files above were extracted from the pinned commit with
  `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa ... | tar -xf ...`. No
  claim or proof was read from an author's working tree.
- **Verifier artifacts:** `collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/README.md` and its three independent
  legs; `collatz/theory/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/README.md` and its four independent legs. Every result cited below is
  reproducible with the commands printed in the harness READMEs.

## Independence

The verifier was separate from the authoring chain and assessed the frozen
subject without author plans, author memory, sibling material, or live messages.
The recorded isolation checks establish a clean tracked starting tree, no
author-branch merges, and a fixed merge base equal to
`2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` throughout the L587, L576, and
L588 assessments. The pin resolved to a commit, and its archived inventory
contained the audited subject files.

All author material and author-code reruns used that archive, never an author's
working tree. Automatically enabled parent-message subscriptions were removed
before any message was consumed. The only live source read was
the G0 author branch's `math/lemmas.md`, solely for the dependency check in
part (e); it did not supply the candidate statement or proof. The independent
harnesses and mathematical findings below retain the assessment's substantive
record.

## L587 — verdict

**refuted-as-stated.**

This verdict is pre-adjudication and concerns the complete pinned claim
artifact, including the auditable mechanism and proof surfaces. I did not find a
counterexample to the canonical exclusion conclusion itself. I did find three
exact errors, two in load-bearing proof lines, so the frozen dossier does not
warrant that conclusion:

1. The claim card says (V\\ge -1)
   (`math/g0_cycles/L587_single_seam_shell_all_magnitudes/_index.md:144`). At
   (j=5), (s=1), (\\delta=-4), one has (E_1=2), hence (V=E_1-4=-2). The
   magnitude is inside the exact claim bound because \[
   2^{8}53^2=719104\<3^{22}=31381059609. \] This is an exact counterexample to
   an auditable sentence on the claim page.
2. Proof section 5 says (\\nu=0) in normalization T and purports to include the
   wrap merely because (c\\ge0) (`_proof.md:164-167`). At (j=5), (s=q_5=41), and
   (\\mu=1), (c=v_3(2^\\mu-1)=0), so the second 3-exponent is (q-1-s+c=-1) and
   (\\nu=-1), not (0). The displayed normalized terms therefore are not the
   integer (C_0) at this claimed row.
3. The size derivation uses (0.631\\mu\\le K+0.631), (K=\\log_3(2^\\mu-1))
   (`_proof.md:175-176`). At the allowed row ((j,\\mu)=(9,10000)), exact integer
   comparison gives [ 3^{631(10000-1)}>(2^{10000}-1)^{1000}, ] so that decimal
   inequality is false. Membership in the claim range is itself exact:
   (2^{20000}31867^2\\le3^{15601-665-7}).

The exact replacement (\\mu\\log_3 2\\le K+\\log_3 2) is true, and a separate
corrected wrap estimate also appears viable; the independent finite scan closes
all tested rows. Those observations identify repairs, not a proof contained in
the frozen dossier. They do not reverse the **refuted-as-stated** verdict.

## L587 (a) claim restated

At a convergent cell ((q_j,p_j)), start with the standard cyclic word (s_j). At
one cyclic seam transfer an integer magnitude (\\mu) from one adjacent letter to
the other, preserving total height: \[
(e\_{s-1},e_s)\\longmapsto(e\_{s-1}+\\delta,e_s-\\delta), \\qquad |\\delta|=\\mu
. \] For every level satisfying (q_j-q\_{j-1}\\ge3.2\\log_3q\_{j+1}+12), and
every integer \[ 1\\le\\mu\\le \\frac{q_j-q\_{j-1}-2\\log_3q\_{j+1}-7}{2\\log_3
2}, \] the claim says that no rotation, seam (including wrap), or sign makes the
Laurent numerator (\\rho) divisible by (D_j=2^{p_j}-3^{q_j}). At the three
levels failing the displayed condition, only (\\mu=2) is additionally discussed:
(j=4,6) have no formal hit; (j=3) has one canonical formal hit, but it contains
a nonpositive letter, so the letter-valid subfamily is empty. For (\\mu\\ge2)
every such moved word is letter-invalid, making the integer-cycle consequence
vacuous; (\\mu=1) is the previously excluded L372 area-1 shell.

## L587 (b) audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all”: not applicable.** The proof attempts a
   deterministic all-row cover. Its failure is in the stated normalization and
   size inequalities, not a density quantifier.
2. **Induction presupposing termination: not applicable.** No orbit induction or
   termination premise occurs.
3. **Probabilistic/averaging heuristic as proof: not applicable.** All
   mathematical steps are intended as deterministic identities or inequalities.
4. **Circular use of a Collatz-equivalent statement: not found.** The proof
   consumes the L372 Wronskian/size package and L328 denominator control, not a
   cycle-exclusion equivalent to L587.
5. **Exceptional sets dropped: survived.** The (j=3) formal hit is stated, the
   failing levels are individually scoped, and (\\mu\\ge3) at those levels is
   explicitly not claimed.
6. **2-adic conjugacy misuse: not applicable.** Divisibility is handled in
   (\\mathbb Z[1/2]) modulo an odd conductor. The verifier's exact-rational
   transport leg found zero failures in 45,852 rotation identities.
7. **Finite verification overreach: failed.** Finite evidence is not enough to
   repair the false infinite-(\\mu) decimal step. Separately, the claim card's
   “exhaustive runs” sentence says every magnitude through 16, 192, and 256 was
   run (`_index.md:120-122`), while the frozen driver enumerates only the sparse
   lists at `evidence/cover/main.py:183-186`. The fresh author rerun printed
   exactly those sparse lists. The verifier later exhausted the omitted
   magnitudes independently, but that does not make the frozen reproducibility
   assertion accurate. The card also says the overlap requirement was checked
   exactly through (j=22) (`_index.md:115-116`); the only cover driver
   constructs 14 continued-fraction terms, checks import rows only for (3\\le
   j\\le10), and runs certificates only at (j=5,7,8)
   (`cover/main.py:61,183-186,205`).
8. **Relaxed or averaged dynamics substituted for the orbit: not applicable.**
   The formal-word calculation is exact, and the page candidly says the
   (\\mu\\ge2) cycle corollary is vacuous.

### Named patterns

1. **Model-class transport instead of entailment: not applicable.** No
   axiom-system classification is made.
2. **Uniformity inferred from finitely many instances: failed.** The advertised
   uniform proof uses a false inequality at an allowed large magnitude. The
   finite (j=5,7,8) scans cannot supply the infinite family.
3. **Consequence sentences are claim surfaces: failed.** The card's
   parenthetical (V\\ge-1) is false at the exact (j=5,s=1,\\delta=-4) witness
   above.
4. **Sequence quantifiers require inventory bounds: survived.** Levels,
   rotations, seams, signs, and the magnitude inventory are explicitly bounded.
   The (j=3,4,6) exceptions are not silently extrapolated.
5. **Reproducibility notes are claims: failed.** The author reruns did reproduce
   their committed outputs byte-for-byte, and the verbatim aggregate
   `python3 main.py` ended `ALL PROBES GREEN`; however, the cover's domain is a
   sparse magnitude ladder rather than all magnitudes beneath the three
   advertised ceilings and contains no (j=22) check. Also, `cover/main.py:46-67`
   derives the continued fraction, (\\alpha), and `log3` from fixed-precision
   `Decimal` values, contrary to that file's “exact integer arithmetic
   throughout” description. The independent verifier legs use exact comparisons.
6. **Verdict words spelled in full: satisfied by this report.** The audit brief
   artifact had no prior verifier verdict.
7. **Certified-bracket functions fail loudly: not directly applicable.** The
   cover routines do not expose a capped bracket API. Their uncertified
   `Decimal` approximants are instead recorded under the reproducibility finding
   above.
8. **Harness leg with no failing input: survived.** Each verifier leg has a
   mathematical negative control. Deleting the wrap multiplier causes 2,148
   wrap-identity failures; replacing (D_4) by (1) causes 24/24 canonical
   magnitude-2 hits; replacing one (D_5) test modulus by (1) injects a
   claimed-range hit. Every control prints `VERDICT=FAIL` and exits nonzero.

The neighboring evidence-clause discipline bites here: neither the false
(V\\ge-1) sentence nor the omitted intermediate magnitudes had a frozen leg that
would turn red. Ensemble deduplication is not applicable.

## L587 (c) weakest steps re-derived

### 1. Wrap and rotation transport

At the wrap, (e\_{q-1}\\mapsto e\_{q-1}+\\delta) and (e_0\\mapsto e_0-\\delta),
so every proper nonzero prefix drops by (\\delta). Directly, \[
2^\\delta\\rho(w') =\\rho(w)+(2^\\delta-1)3^{q-1}. \] For the standard word,
(2^p\\equiv3^q\\pmod D). Thus the dossier's Laurent perturbation \[
F=\\rho(w)+\\varepsilon(2^\\mu-1)2^V3^{-1} \] satisfies
(F\\equiv2^\\delta\\rho(w')\\pmod D) for either sign. Since (2^\\delta) is a
unit, the divisibility transport is correct. What is not correct is treating the
(t=0) wrap's 3-minimum as zero when (c=0).

The verifier re-derived the rotation identity \[ 2^{E_i}\\rho(r_iw)=3^i\\rho(w)+
\\left(\\sum\_{m\<i}3^{i-1-m}2^{E_m}\\right)D(w) \] as an exact rational
identity. `python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/transport.py` tested 7,656 interior, 2,148 wrap,
2,148 wrap-congruence, and 45,852 rotation cases with zero failures.

### 2. The size currency

Put (a=\\log_3 2) and (K=\\log_3(2^\\mu-1)). The safe inequality is \[
2^\\mu\\le2(2^\\mu-1)\\quad\\Longrightarrow\\quad \\mu a\\le K+a, \] not the
rounded inequality printed in the proof. The claimed magnitude bound does imply
the overlap condition: \[ \\mu\\le\\frac{q-q'-2Q-7}{2a} \\Longrightarrow
q-q'\\ge2Q+2\\mu a+7\\ge2Q+2K+7. \] At a wrap with (c=0), normalization T must
instead take (\\nu=-1); the terms are \[ 3,2^{p+p'-2-V} \\quad\\text{and}\\quad
(2^\\mu-1)|D'|, \] up to signs. They still fit the available overlap budget
after a separate estimate, but that estimate is absent from the pinned proof.
The exact finite stress leg found no hit and a valid two-shift certificate in
every claimed row at (j=5,7,8), including all 922 wrap rows.

### 3. Imported height bounds and the base levels

L372's (V) applies to both unit signs: \[ s\\alpha-2.1\\le E_s\\le
s\\alpha+1.1,\\qquad s\\alpha-2.1\\le E_s-1\\le s\\alpha+1.1. \] Using the upper
half of the first and lower half of the second gives exactly (s\\alpha-1.1\\le
E_s\\le s\\alpha+1.1). At (s=q), the convergent error gives the tighter endpoint
bound. The one-step L587 collapse consumes (D\_{j-1}), not (D\_{j-2}). A
(D\_{j-2}) collapse appears only as the frozen author's alternate (j=6) evidence
route; the verifier's direct base census does not use it. L328 enters through
L372's already-stated all-tail Cond+ result.

For (j=3), (s_3=(2,1,2,1,2)), (D_3=2^8-3^5=13). The seam (s=2,\\delta=+2) gives
((2,3,0,1,2)) and [ \\rho=81+108+288+96+64=637=49\\cdot13. ] The zero letter
makes it invalid. Its four non-wrap cut presentations explain the “four
redundant” count. The disjoint census independently found its rotation
((3,0,1,2,2)), with (\\rho=481=37\\cdot13), and found zero hits at (j=4) (24
canonical, 264 redundant) and (j=6) (106 canonical, 5512 redundant).

## L587 (d) strongest attack

The strongest statement-level counterexample search used a different enumeration
and arithmetic primitive from the author:

- author route: recursively generated standard words, a Wronskian collapse,
  modular Laurent evaluation, and certificate shifts;
- verifier route: lower mechanical words from floor differences, sparse cyclic
  seam vectors, exact denominator clearing, and ordinary integer divisibility.

That attack failed to refute the canonical exclusions at the finite surfaces:
the mandatory (j=3,4,6,\\mu=2) counts agreed exactly, and
`uniform_and_surface.py` found zero hits across 466,572 claimed configurations
at (j=5,7,8). It also found zero hits through all intermediate magnitudes under
the card's advertised ceilings.

The attack on the proof and claim-page surfaces did not fail. It produced the
exact (V=-2), wrap (\\nu=-1), and allowed-(\\mu=10000) witnesses stated in the
verdict. These are why the complete pinned artifact is **refuted-as-stated**
despite the finite corroboration.

Re-run and control commands:

```sh
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/transport.py
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/transport.py --control
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/mag2_direct.py
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/mag2_direct.py --control
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/uniform_and_surface.py
python3 collatz/theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/uniform_and_surface.py --control
```

Normal runs print `VERDICT=PASS`; every `--control` run prints `VERDICT=FAIL`
and exits nonzero.

## L587 (e) dependency check

The assessment's dependency check read the G0 author branch's live
`math/lemmas.md`; anchored to the pinned commit, the command is

```sh
git show 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa:math/lemmas.md |
  rg -n '^\| L(328|372|587) '
```

The command reported L328 and L372 as `proved`, tier `1`, with no stale mark. L587 lists
exactly those two dependencies. L328 supplies the effective continued-fraction
denominator bound consumed by L372's Cond+ tail; L372 supplies the one-step
Wronskian, consecutive-conductor coprimality, size and balanced-path facts, the
finite failing-level context, and Cond+. No L576, L588, L337, or L375 assertion
is load-bearing here. There is no batch-internal premise and no dependency
cycle; L587 is audited before it may merely inform the later L576 row. Contract
part (e) therefore passes, but it cannot cure the **refuted-as-stated** proof
surfaces.
