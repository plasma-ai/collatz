---
name: g0_cycles/L576_uniform_area2_exclusion/evidence/verify/report
title: 'Independent verification report: area-2 shell docket'
desc: Independent verification report for the area-2 shell docket (L587 and L576, plus the W2S implementation sweep), judged from a pinned commit by verifier-owned harness legs -- pre-adjudication refutation-failed verdicts with recorded reproducibility discrepancies; no tier change is made.
tags: []
sources: []
created: 2026-07-30T09:47:37Z
updated: 2026-07-30T09:47:37Z
---

# Independent verification report: area-2 shell docket

This is a pre-adjudication verifier report. It makes no tier change.

## Header — vehicle and freeze

- **Verify vehicle:** `main.collatz.g0.verify_area2_shell`, a leaf verify
  steward distinct from the authoring chain.
- **Source branch:** `main.collatz.g0`.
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
  two were inspected only to test the docket's implementation-count assertion,
  never consumed as mathematical premises.
- **Frozen dependency surfaces consulted:** `math/lemmas.md`;
  `math/g0_cycles/L372_area1_shell/_proof.md` and the relevant checks in
  `evidence/main.py`; and the L328 ledger statement. The governing report
  contract was read from `wiki/nodes/verify.md` at the same pin.
- **Read method:** the files above were extracted beneath node scratch only by
  `git archive 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa ... | tar -xf ...`. No
  claim or proof was read from an author's working tree.
- **Verifier artifacts:** `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/verify/README.md` and its three independent
  legs; `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/README.md` and its four independent legs. Scratch
  transcripts are not evidence of record; every result cited below is
  reproducible with the commands printed in the harness READMEs.

## Independence

The PREPARE and EXECUTE checks were read from command output, not inferred.

1. **Committed-clean/no merge at each freeze check.** The first PREPARE printed
   `## main.collatz.g0.verify_area2_shell` followed only by the node's own
   untracked estate row (a session-local home, not retained); the tracked
   project surface was clean. The L576 PREPARE began from the committed L587
   result `05ce69ce` and printed `nothing to commit, working tree clean`. In both
   iterations `git log --merges main.collatz.g0..HEAD --oneline` printed nothing
   and the MERGE_HEAD check printed `no_MERGE_HEAD`. Subsequent changes are
   confined to this report, verifier harnesses, and this node's own records.
2. **Merge base fixed.** `git merge-base HEAD main.collatz.g0` printed
   `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`, identical to the first PREPARE
   value and to the artifact pin.
3. **Pin resolves.** In both iterations
   `git cat-file -t 2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa` printed `commit`;
   `git archive ... --list` printed the pinned tree inventory.
4. **Archive, not worktree.** The extraction command and its complete file
   inventory are recorded in the execution record. All author reruns invoked
   code beneath that extraction.
5. **Subscriptions.** PREPARE found two automatic subscriptions to the parent's
   `outbox` and `public`, before any feed was listed or read, and removed both.
   The current `fractal radio subs` output is the header
   `sub_id,node,target,channel,created_at` with no rows. Thus the late-found
   auto-wiring was caught before message consumption.
6. **Inbox seal.** Every PREPARE and EXECUTE listing through the L576 filing
   printed `0 unread (0 total)` and `[]`. There are no arrival UUIDs and no
   KILL/STOP directive. The inbox was listed passively but never opened.
7. **Only sanctioned live read.** The sole parent-branch content read was
   `git show main.collatz.g0:math/lemmas.md` for contract part (e). No merge,
   fetch, subscription, author plan, author memory, or sibling material was
   used.
8. **Final-row isolation check.** The L588 PREPARE began from committed row 2 at
   `7a0a77e1` and printed `nothing to commit, working tree clean`,
   `no_MERGE_HEAD`, and no rows between the markers around
   `git log --merges main.collatz.g0..HEAD`. The merge base again printed
   `2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa`; the pin type printed `commit`;
   and the archive inventory printed the L588 card, proof, evidence index,
   driver, and supplied output from that pin. The subscription command printed
   only its header, while the passive inbox listing printed `0 unread (0 total)`
   and `[]`; there are still no arrival UUIDs. The later dirty status consists
   only of this verifier's permitted report, L588 harness, and own node records.

## L576 — verdict

**refutation-failed.**

This is a pre-adjudication verdict and moves no tier. The repaired proof's
uniform two-defect exclusion survived the attacks below. Three exact
reproducibility or exposition discrepancies were found and are recorded rather
than silently normalized:

1. `math/g0_cycles/L576_uniform_area2_exclusion/_proof.md:456` prints the
   two-application L328 additive constant as `76.79`, while
   `5.37 * (1 + 13.3) = 76.791`. This is an underestimate by `1/1000`. It is not
   load-bearing: with the exact value, the displayed right side is
   `25174869/3125 = 8055.95808 < 8057`, so the asserted integer ceiling remains
   valid.
2. `math/g0_cycles/L576_uniform_area2_exclusion/evidence/util/uniform_check.py:210`
   comments that `49 >= 3^3.543`. The direction is false, witnessed without
   floating point by `49^1000 < 3^3543`. The program's branch decision does not
   use that comment or a decimal approximation; it tests the exact integer
   predicate `3^x >= 49 q_(j+1)`.
3. The docket expected no third W2S implementation. The pinned tree contains at
   least three semantic implementation carriers:
   `math/g0_cycles/L576_uniform_area2_exclusion/evidence/util/uniform_check.py`,
   `math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/main.py`,
   and `math/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py`. Their
   existence does not refute L576's weaker claim-page assertion that W2S was
   checked by two independent implementations.

## L576 (a) claim restated

Let `p_j/q_j` be the convergents to `log_2(3)`, `D_j = 2^(p_j) - 3^(q_j)`, and
`s_j` the standard word of length `q_j` and letter sum `p_j`. Starting from any
rotation of `s_j`, choose two distinct cyclic seams and independently move one
unit of height across each seam in either direction. For every `j >= 4`, whether
or not the resulting letters remain positive, the resulting word `w'` satisfies
`D_j` does not divide `rho(w')`. At `j = 3`, the same conclusion is asserted
only for letter-valid words; the four formal divisibility configurations in the
fixed standard representative are all letter-invalid.

Consequently, using the rotation-invariance and Bohm–Sontacchi cycle step
already supplied by L372, no integer cycle of `x -> (3x+c)/2^e`, `c in {-1,+1}`,
on either sign of the integers has a parity word in this
two-distinct-unit-defect shell at any `j >= 4`. The claim does not cover the
magnitude-two single-defect part of the metric area-two shell, area at least
three, or nonconvergent cells.

## L576 (b) audit-checklist verdicts

### Canonical modes

1. **“Almost all” upgraded to “all” — survived.** The conclusion is all-`j`, but
   its coverage is genuinely partitioned into exhaustive base levels
   `3 <= j <= 5`, exact Cond2/Cond2'' levels `6 <= j <= 13`, branch closures
   `14 <= j <= 16`, and a proved tail `j >= 17`. No density or genericity
   assertion is promoted.
2. **Induction presupposing termination — not applicable.** The only iteration
   is four explicit applications of L328's denominator inequality. The final
   all-`x` comparison is a base-and-increment inequality, not an orbit induction
   and not a termination assumption.
3. **Probabilistic or averaging heuristic — not applicable.** Every finite
   count, size comparison, and cover inequality is exact; no probability or
   average is used.
4. **Circular Collatz-equivalent premise — survived.** The proof consumes the
   proved ledger rows L328 and L372 only. Its collapse, normalization, finite
   census, and size cover do not assume termination or a cycle exclusion of
   comparable strength.
5. **Exceptional set dropped — survived.** Letter-invalid words are included for
   every `j >= 4`; the `j = 3` exception is stated expressly and checked.
   Terminal seams, the wrap seam, the diagonal, `a_j = 1`, the top pair, and the
   Cond-failing levels are all assigned separate proof cases.
6. **2-adic conjugacy misuse — not applicable.** The cycle consequence uses the
   exact integer Bohm–Sontacchi numerator and L372's rotation argument, not a
   shift-space conjugacy.
7. **Finite verification overreach — survived.** Exhaustive computation closes
   only the declared finite region (and independently probes later certificate
   rows); the infinite range is supplied by the exact cover and L328 tail, not
   extrapolation.
8. **Relaxed or averaged dynamics substituted — not applicable.** The
   divisibility predicate is evaluated for the exact signed seam perturbations
   and the corollary concerns the exact integer map.

### Named patterns

1. **Model-class transport instead of entailment — not applicable.** No
   axiom-system or model-class extension is classified.
2. **Finite instances asserted uniformly — survived.** Constants `49` and `16`
   are independent of `j`, and their uniform use is derived symbolically from
   (S), (V), the theta bound, and (R); it is not inferred from levels `j <= 8`.
3. **Consequence sentence — survived.** The no-cycle corollary needs only `D_j`
   not dividing `rho(w')`, rotation invariance modulo `D_j`, and the
   Bohm–Sontacchi cycle divisibility implication from L372. It does not enlarge
   the shell or include `j = 3`.
4. **Sequence inventory bounds — survived.** The inventory is explicit:
   convergent levels `j`, rotations of `s_j`, unordered pairs of distinct cyclic
   seams, and four sign pairs. No unstated realizability quantifier is added.
5. **Reproducibility notes — survived with findings.** The frozen aggregate
   driver reran to `ALL GREEN: True` with the advertised `3280/3280`,
   `5512/5512`, `186660/186660`, and `883120/883120` closures and `4,0,0`
   finite-hit counts. The false source comment and the at-least-three W2S
   carriers are the exact surface discrepancies listed above; neither changes an
   executed decision.
6. **Verdict words — survived.** This row uses **refutation-failed** in full.
7. **Certified-bracket functions — survived.** The proof decisions use integer
   power comparisons and rational arithmetic. No capped enclosure is returned as
   certified; the one decimal-comment error is nonexecuted and disclosed.
8. **Decorative harness — survived.** All four verifier legs have
   mathematics-changing controls, and every control printed `VERDICT=FAIL` and
   exited 1.

The neighbouring deduplication discipline is not applicable because no orbit
ensemble or statistical significance claim occurs. The evidence-per-clause
discipline survives: direct numerator census tests the finite and `j = 3`
clauses, exact margin and interlock legs test the uniform bridge, and the cycle
sentence rests on the separately checked L372 consequence interface.

### Docket-specific attack surfaces

1. **K1 first — survived.** Exact integer comparison gives
   `40^15 * 2^4 < 49^15`. Putting all four multiplicative slacks over a common
   sixtieth power gives the strict order `K1 < K3 < K2 < K4`, so K1 is uniquely
   binding; the H2a/K2 line is not.
2. **SZ splice fidelity — survived.** The four D'-cases use only
   `3^x >= 49 q_(j+1)`; the D'' alpha case uses `3^x >= 16 q_(j+1)`, and the
   other D'' cases use `49 q_(j+1)`. Exact first-true exponents for both
   predicates were checked at every table level `4 <= j <= 13`, including the
   preceding false exponent. The constant witnesses K1–K4, R, `49^2 < 3^11`,
   `49^3 < 3^11`, and `49^2 * 16 < 3^12` all hold.
3. **X2'' and top-pair interlocks — survived.** The beta-to-X2'' and
   alpha-to-X2'' boundary inequalities hold at every known finite `a_j = 1`
   level `j = 6,12,13`. The top-pair bounds were checked directly at those
   levels, while the symbolic proof uses Cond2'', `q'' >= 1`, and the universal
   integer witnesses `3^13 > 80` and `3^14 > 256`. Thus the uniform delegation
   is not a `j = 6` extrapolation.
4. **L328 strength and tail — survived with one display correction.** The proof
   uses only the ledger's strict denominator consequence
   `q_(k+1) < 360 q_k^(133/10)`, safely weakened by the exact witness
   `360^100 < 3^537`. Four applications, not three, take `j+1` to `j-3`. Exact
   rational iteration gives `13.3^4 = 31290.0721` and additive term
   `13660.35099`; the tail ceilings `93871,40994`, base `q_14 = 10590737`, and
   increment `2 q_14` close `j >= 17`. The `76.79` typo does not cross its
   integer ceiling, as quantified above.
5. **`j = 3` fidelity — survived.** A definition-first scan of the fixed
   standard representative found exactly four divisibility configurations,
   printed with their seams, signs, and words; every word has a zero letter.
   Across all five base rotations these give 20 configuration occurrences,
   uniformly four per rotation, and three word necklaces. Thus “four” is the
   fixed-representative configuration count under the cyclic convention, not a
   claim of four distinct rotated words. The claim itself is letter-valid-only
   at `j = 3`.
6. **No third W2S implementation — failed as an audit expectation, not as an
   L576 assertion.** The exact third carrier is
   `math/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py`; the pinned
   tree therefore has at least three. An independent definition-first verifier
   calculation also checked W2S at every `2 <= j <= 13`. The sweep establishes
   source-carrier count; it does not treat the other carriers' committed outputs
   as evidence.
7. **Wrap-seam accounting — survived.** In absolute coordinates the proof uses
   `B_tilde(s) = q-s` and a Wronskian 3-exponent shifted by one relative to the
   interior perturbation convention. Re-derivation shows that this is a common
   factor `3`, hence a unit modulo `D_j`, not the row-1 false valuation claim.
   The direct-rho harness treats the wrap by rescaling every noninitial summand
   and agrees with the dossier at all enumerated levels.
8. **Decimal posing as exact — survived with two non-load-bearing findings.**
   All branch decisions use integers or exact rationals. Exact re-derivation
   found only the `76.79` display underestimate and the false `3^3.543` source
   comment already stated; neither feeds a predicate or invalidates a terminal
   ceiling.

## L576 (c) weakest steps re-derived

1. **The repaired size currency.** From L372's lower size estimate, a normalized
   monomial `X` is below `|D_j|/4` whenever
   `log_3(X) <= q_j - log_3(q_(j+1)) - log_3(40/3)`. For the T2/X2 first
   monomial, the excess above its common base is at most `1 + (4/15) log_3(2)`.
   The `49 q_(j+1)` predicate supplies `log_3(49)`, and the remaining gap is
   positive exactly because `40^15 * 2^4 < 49^15`. The analogous H2a, D'' alpha,
   and H2b gaps are witnessed respectively by
   `40^1500 * 2^275 < 3^5211 < 49^1500`, `3^1237 < 16^500`, and `40 < 49`. Every
   other coefficient excess is at most (R), whose worst level is `q' = 41` and
   whose integer form is `4^60 * 2^197 < 205^60`. Thus each fired case places
   all three normalized monomials below `|D_j|/4`, so their signed sum has
   magnitude below `3|D_j|/4`; W2, W3, or W4 separately proves that sum nonzero.

2. **The D'' corner cover and terminal family.** If the H2'' predicate fails,
   the strict integer complement locates `s_2` above its `49 q_(j+1)` threshold.
   Splitting at `s_2 = q'`, failure of the applicable T2'' predicate forces `g`
   into X2''. Cond2'' supplies the required gap because `49^2 * 16 < 3^12`; the
   beta branch needs only the weaker `49^2` interlock. Terminal X2'' uses its
   actual nonnegative high-lambda magnitudes, not the generic expression with a
   negative exponent. The sole remaining top pair `(q-1,q)` normalizes to
   `f = (q''+1,1,0)`, so W3 proves nonvanishing, while Cond2'' and (S) put
   `24 * 3^(q'')`, `24 |D''|`, and `32 |D''|` strictly below `|D_j|`.

3. **The level splice and tail.** Exact continued-fraction arithmetic makes
   Cond2/Cond2'' false at `j = 4,5` and true for `6 <= j <= 13`; branch
   inequalities close `14,15,16`. Four applications of
   `log_3(q_(k+1)) < 13.3 log_3(q_k) + 5.37` yield
   `log_3(q_(j+1)) < 31290.0721 log_3(q_(j-3)) + 13660.35099`. Hence it suffices
   that `x >= 93871 log_3(x) + 40994`. Writing `x = q_14 * 3^t * s`,
   `1 <= s < 3`, reduces this to a checked base at `t = 0` and increments
   `2 q_14 > 93871`. The direct census supplies the omitted base levels: no hits
   at `j = 4,5`, while all four formal hits at `j = 3` are letter-invalid. These
   regions are adjacent and leave no unproved level.

## L576 (d) strongest attack attempted and why it failed

The strongest attack was to bypass the certificate machinery and enumerate the
defining numerator itself. `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py` derives an
`O(1)` update of `rho(w) = SUM_m 3^(q-1-m) 2^(E_m)`, including a separate wrap
formula, and exhausts all `4 * binom(q,2)` fixed-representative seam/sign
configurations for `3 <= j <= 8`. It found `4,0,0,0,0,0` hits among respectively
`40,264,3280,5512,186660,883120` configurations, with no letter-valid hit. It
also checked the rotation-unit identity at every base-word cut and compared the
optimized update to a literally rebuilt word for every configuration through
`j = 6`. A global rotation translates the two cyclic seam labels, so the
fixed-representative census covers all rotation orbits. This route never forms
C1, W2S, a staircase normalization, or a certificate, so it does not share the
author's principal bug class.

The remaining legs then attacked the uniform bridge rather than merely repeating
the census:

- `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py` compares every size margin and splice boundary
  using integers and `Fraction`;
- `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py` independently reconstructs the L328
  iteration, finite/branch/tail cover, `a_j = 1` interlocks, and top-pair
  bounds;
- `math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py` calculates W2S from the literal word recurrence
  and audits the pinned implementation surface.

Run from the repository root:

```sh
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py
```

Each printed `FAILURES=0`, `VERDICT=PASS`, and exited 0. The frozen author's
aggregate driver was also rerun from its archived evidence directory; it printed
`ALL GREEN: True` after all advertised rows. That rerun is agreement, not the
independent reproduction leg.

The planted mathematical controls were:

```sh
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/finite_ground_truth.py --control bad-conductor
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/margin_splice.py --control weaken-49
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/tail_interlocks.py --control exponent-133
python3 math/g0_cycles/L576_uniform_area2_exclusion/evidence/verify/w2s_surface.py --control wrong-sign
```

They respectively replace `D_4` by `1`, replace `49` by `40`, replace the
exponent `13.3` by `133`, and reverse the W2S determinant sign. The observed
outputs were `FAILURES=1,4,4,12`, each with `VERDICT=FAIL` and exit 1. The first
attack therefore failed because direct ground truth found no counterexample; the
analytic attack failed because all exact margins and interlocks remain strict
even after correcting the `1/1000` display error.

## L576 (e) dependency check

At verdict-filing time the sole sanctioned live command

```sh
git show main.collatz.g0:math/lemmas.md |
  rg '^\| L(328|372|576) \|'
```

printed L328 as `proved`, tier `1`, with no stale mark; L372 as `proved`, tier
`1`, with no stale mark; and L576 as `open`, with no tier or stale mark. L328
supplies exactly the strict two-sided effective measure and its stated
continued-fraction consequence `q_(k+1) < 360 q_k^(133/10)`. L372 supplies the
Wronskian, coprimality, (S), (V), theta, rotation, and cycle interfaces used on
the page. No other claim is a mathematical premise. In particular L587's earlier
row only informed the wrap and decimal attack genres; its refuted proof surfaces
are not consumed. The W2S implementation paths in L587 and L618 were inspected
only as code-existence witnesses, not cited for truth. There is no
batch-internal dependency and no citation cycle. Contract part (e) passes,
supporting the pre-adjudication **refutation-failed** verdict.

