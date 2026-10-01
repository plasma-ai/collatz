---
name: theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_4b32b39b7/report
title: 'L259 (packing consumption cadence): refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L259 at revision 4b32b39b7 by a
  fresh-context session (Claude Fable 5.1): all five clauses re-derived --
  the reciprocal-R ledger in sum and product form on five rides, the
  path-cap kills two-sidedly in exact arithmetic, the band exclusion by
  exact stretch sums with an analytic all-M bound, the counting legs --
  and the author evidence rerun with twelve planted controls; verdict
  refutation-failed, eight findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L259 (packing consumption cadence): refutation-charge whole-claim review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; not the author and no part of the author's working context; read
  only the frozen extraction folder, the shared package `tools/` and the two
  law pages named below; received no messages; delegated nothing.
- Frozen subject revision: `4b32b39b7` (full `4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`,
  the HEAD of the read-only review worktree at that revision, which resolves).
- Extraction folder: a frozen extraction folder in scratch outside the
  repository, not filed; its files are named below.
- Repository-relative paths the extraction was taken from, as the files name
  them (wiki names under the `collatz/` root; the card path is inferred from
  the proof page's `[[..]]` link, the L63 path from its standing row):
  - `collatz/theory/wall/drift/L259_packing_consumption_cadence/_index.md`
    (statement field, Conventions paragraph, Scope paragraph) -> `statement.md`
  - `collatz/theory/wall/drift/L259_packing_consumption_cadence/_proof.md` -> `_proof.md`
  - `collatz/theory/wall/drift/L259_packing_consumption_cadence/evidence/_index.md` -> `evidence/_index.md`
  - `collatz/theory/wall/drift/L259_packing_consumption_cadence/evidence/main.py` -> `evidence/main.py`
  - `collatz/theory/wall/drift/L63_quantified_drift_floor/_index.md` (statement field) -> `premises/L63_statement.md`
  - L29 and L92 statement fields (paths not given in the extraction) ->
    `premises/L29_statement.md`, `premises/L92_statement.md`, both marked
    UNDECLARED PROOF-CITED ROW
  - `collatz/standing.md` row for L63 -> `standing_rows.md`
- Read set: the eight extraction files above; `wiki/verification.md` (whole)
  and `wiki/anatomy.md` section `Tiers` in the worktree; `tools/__init__.py`,
  `tools/cli/__init__.py` (first lines), `tools/core/harness.py` (whole),
  `tools/core/maps.py` (`syracuse`, `syr_step`).
- Not read: the L259 card file itself, any other card, research pages, any
  `evidence/verify/` folder, any review or grade, the rest of `wiki/anatomy.md`,
  the ledger. No tree search was run.
- Exact claim scope and convention: as restated in (a) below; Syracuse side,
  exact rationals, e-enclosures `2718281/10^6 < e < 2719201/10^6 = (1649/1000)^2`,
  `c = 4947/1000 = 3 * 1649/1000`.
- Independent reasoning and code: this report; independent code at
  `independent.py` in this folder (rerun:
  `PYTHONDONTWRITEBYTECODE=1 python3 independent.py`, ~30 s, exit 0; the
  filed copy puts the repository root, resolved from its own location, on
  `sys.path` for `tools.core.maps.syr_step`); planted-control mutants and
  their outputs under `planted/` in this folder.
- Author evidence rerun (verbatim line from the assignment, run from the
  extraction's `evidence/`):
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`,
  with `<worktree>` the read-only review worktree at `4b32b39b7`
  -> exit 0, `ALL CHECKS PASS (20 checks)`, 0.2 s. Full mode (omit `--quick`)
  -> exit 0, `ALL CHECKS PASS (25 checks)`, 0.4 s. Interpreter: Python 3.13.12
  with `typer 0.27.0` installed; with `typer`/`shellingham` blocked, `import
  tools` fails with `ModuleNotFoundError: No module named 'typer'` (the
  program itself imports only the standard library plus `tools`).

## Independence

Fresh context; the only material read is listed above. The frozen subject is
the extraction; the commit resolves in the worktree. I did not open the
worktree copies of the card, proof or evidence, so I did not myself confirm
that the extraction bytes equal the committed files at `4b32b39b7` (see
Limitations). No excluded communication reached me; the only inputs were the
assignment text and the files named. No search of the tree was run beyond
locating `Checker`, `evidence_parser` and the Syracuse map inside `tools/`.

## (a) Restatement

Setting: Syracuse map on odd positive integers, `x_{j+1} = (3x_j+1)/2^{e_{j+1}}`,
`S_j = e_1 + ... + e_j`, `R_j = 3^j/2^{S_j}`, `y_j = x_j/R_j`, `P_p = y_p/x_0`.
For a divergent orbit (values pairwise distinct) `P_p <= e^{1/2} p^{1/6}` (L63(ii)
with `k_p = p`). The schedule: `c = 4947/1000`, `q_0 = max{q : (2^30 c)^6 >= (6q)^5}
= 78007953752`, `q_m = q_0 6^m`, `u_m = min{u >= 30 : (2^u c)^6 >= q_{m+1}^5}`.
Nothing about realizability is claimed; each leg either excludes a reading of the
schedule by a divergent orbit or reports a test not fired.

(i) `y_{j+1} = y_j + 1/(3R_j)` exactly; `sum_{j<p} 1/R_j = 3x_0(P_p - 1) <=
3x_0(e^{1/2}p^{1/6} - 1)`; hence `#{j<p : R_j <= 6^V} <= 3x_0 6^V (e^{1/2}p^{1/6}-1)`.

(ii) If `R_j <= (A/x_0) j^{5/6}` for all `j` in `[j_0, p)` then `sum_{j<p} 1/R_j >=
(x_0/A) sum_{j_0<=j<p} j^{-5/6} ~ (6/A) x_0 p^{1/6}`; for every rational
`A < 2000/1649` there is an explicit `p*(A, j_0)` at which the certified lower
sum exceeds the certified budget, contradicting any divergent orbit riding the
cap on `[j_0, p*)`. `2000/1649 = 6 * 1000/4947` exactly. Instances: `A = 1000/4947`
at `p* = 2` (`j_0 = 1`) and `225` (`j_0 = 100`); `A = 9/10` at `73` and `84372`,
with `6^{5/6}/c < 9/10` certified by `6^5 1000^6 10^6 < 4947^6 9^6`.

(iii) The reading `R_j <= 2^{u_m}/x_0` on every stretch `(q_m, q_{m+1}]`, `m < M`,
contradicts the budget at `p = q_M` for `M = 2` and for every `M` in `[2, 60]`
(exact rational stretch sums, endpoint term dropped). With band top `2^{u_{m+1}}`
(two marks ahead) the same test does not fire for any `M <= 60`, and the
asymptotic margin `6^{5/6} > 445/100 > 326/100 > g(6)` is certified.

(iv) With marks spaced by `lambda` and dwell at `Lambda` times the demand
`q_m^{5/6}/c` at stretch start, the over-consumption factor (asymptotic, against
the certified budget) is `lambda^{5/6} g(lambda)/Lambda`, `g(lambda) =
sum_{i=0}^{5} lambda^{-i/6}`; one-mark-ahead has `Lambda = r lambda^{5/6}`,
`r in [1,2)`, and is excluded at both `lambda = 6` and `lambda = 10` (decade
staircase fires at `K* = 2`). Certified: `g(6) > 3 > g(10)` by the ten per-term
brackets.

(v) Distinct values alone exclude the value-band reading `x_j <= 2^{u_m}` on a
stretch, via `10 q_m > 2^{u_m} + 1` for all `m <= 60`; the odd-harmonic bound
`sum_{i<p} 1/(2i+1)` is strictly below `3(e^{1/2}p^{1/6} - 1)` at `p` in
`{10, 100, 10^4, 10^6}`; counting says nothing about R-bands (exhibit from the
703 ride: 12 steps with `R <= 1`, distinct values spanning a factor `> 100`).

## Attacks run

1. **Re-derivation of (i).** `y_{j+1} = (3x_j+1) 2^{S_j}/3^{j+1} = y_j + 2^{S_j}/3^{j+1}
   = y_j + 1/(3R_j)`; telescoping from `y_0 = x_0` gives the ledger; `y_{j+1}/y_j
   = 1 + 1/(3x_j)` so `P_p = prod_{j<p}(1 + 1/(3x_j))`, which is L63's product at
   the C-cut where exactly `p` odd steps have occurred (same odd values). Checked
   both the sum and the product form exactly on five rides (27, 703, 7,
   `2^180*5-1`, `2^40+1`) generated with `tools.core.maps.syr_step`. Outcome:
   holds; dwell-count step (`6^{-V}` per counted step) is immediate.
2. **(ii) threshold direction and constants.** Asymptotic condition `6/A > 3e^{1/2}`
   gives `A < 2e^{-1/2} = 1.213061`; the stated `2000/1649 = 1.212856...` is smaller
   (checked exactly: `(2000/1649)^2 * 2718281/10^6 < 4`), so using the upper
   enclosure is the conservative direction. The constant terms `-6 j_0^{1/6}/A`,
   the convergent `sum j^{-5/3}` loss from `m_j = ceil(j^{5/6})`, and `+3` are
   `O(1)` against a linearly growing excess in `p^{1/6}`, so eventual excess is
   unaffected. Outcome: holds.
3. **(ii) kills reproduced two-sidedly.** Own route: Newton integer sixth roots,
   decimal scale `10^40`, BOTH floor and ceil sums. Floor sum first fires at
   `p* = 2, 73, 225, 84372` and the ceil sum does not fire at `p* - 1`, so the
   stated `p*` are exactly the first firings of the `1/m_j` lower sum, not
   fixed-point artifacts. Hand check of `p* = 2`: single term `4.947 + 3 = 7.947`,
   `7.947^6 > 4.947^6 * 2`; at `p = 1`, `3^6 < 4.947^6`. Outcome: holds. Side
   result: the "true" first violation using real `j^{-5/6}` and real `e^{1/2}`
   (Decimal, 60 digits, floor and ceil rounding agree) is `2, 33, 224, 82464`, so
   the stated `p*` are method-relative (Finding 2).
4. **Cover certificate and rounding.** `6^5 1000^6 10^6 < 4947^6 9^6` holds
   (`6^{5/6}/c = 0.899741`). Depths satisfy `2^{u_m} c = r_m 6^{5/6} q_m^{5/6}` with
   `r_m in [1, 2)` (exact `r_m^6` in `[1, 63.007)` for `m <= 61`; `u_0 = 30`
   follows from `q_0`'s maximality, and `(2^30 c)^6 < (6(q_0+1))^5 < q_2^5` forces
   `u_1 >= 31`). The effective path-cap coefficient on stretch `m` is
   `r_m 6^{5/6}/c`, ranging over `[0.8997, 1.7948]` and exceeding `2000/1649` on
   37 of the 61 stretches `m <= 60`. So `A = 9/10` covers only the unrounded
   level (Finding 3); the actual band is excluded by (iii), not by (ii).
5. **(iii) exact stretch sums.** Own loop, exact `Fraction`s, depths from bit
   lengths. One-ahead: first fires at `M* = 2` (ratio `(lb/3+1)/(1.649 q_M^{1/6})`
   = 0.840 at `M = 1`, 1.087 at `M = 2`, rising to 2.35 at `M = 60`), fires at
   every `M` in `[2, 60]`. Two-ahead: does not fire for any `M <= 61`, including
   `M = 60` and `61` which the author's loop does not reach (Finding 4); ratios
   `<= 0.53`. Analytic all-`M` bound with only `r >= 1`: ratio `<=
   g(6)/6^{5/6} * (1 - 3/(c q_1^{1/6}))^{-1} = 0.730 < 1`, so "not a horizon
   artifact" is right for every `M`. Budget at `p = q_M` with the endpoint term
   dropped is a valid pair of bounds (lower bound on `sum_{j<q_M}`, upper bound
   at the same `p`), hence conservative. `6^{5/6} > 445/100` holds tightly
   (`7776 > 7765.33`) and `6^{5/6} < 446/100`.
6. **(iv) overshoot norm.** Derived the finite-`M` ratio exactly:
   `((lambda-1) c/Lambda) q_0^{1/6} (lambda^{M/6}-1)/(lambda^{1/6}-1)` over
   `c q_0^{1/6} lambda^{M/6} - 3`; the `c` cancels only because the certified
   budget coefficient `3 * 1649/1000` equals `c`; the limit is
   `lambda^{5/6} g(lambda)/Lambda` using `lambda - 1 = (lambda^{1/6}-1)
   lambda^{5/6} g(lambda)` (the `s^6 - 1` factorization at `s = lambda^{1/6}`).
   Against the true budget the factor is larger by `c/(3e^{1/2}) = 1.000169`.
   So (iv)'s first sentence is an asymptotic normal form (Finding 5). All ten
   per-term brackets verified as exact `Fraction` sixth-power comparisons; lower
   sum 221 (`g(6) > 3.21`), upper sums 226 (`g(6) < 3.26`) and 185 (`g(10) <
   2.85`). "Dies at both cadences" via `g/r > 1` with `r < 2` needs `g(10) > 2`,
   which is true (`10^{-1/6} > 68/100`, `10^{-1/3} > 46/100`) but is not among
   the frozen evidence's certificates (Finding 6); the decade kill `K* = 2` and
   the sweep over `k in [2, 55]` were reproduced exactly, and the decade
   two-ahead does not fire for `k <= 55`.
7. **(v) counting legs.** Distinct odd values `<= X` number at most `(X+1)/2`, so
   `5 q_m > (2^{u_m}+1)/2` iff `10 q_m > 2^{u_m} + 1`: holds for `m <= 61` and
   analytically for every `m` (`2^{u_m} < 2 * 6^{5/6} q_m^{5/6}/c < 1.8 q_m^{5/6}`).
   Packing shadow: `prod(1+a_j) >= 1 + sum a_j` gives `sum 1/x_j <= 3(P_p - 1)`
   (checked on the rides). Odd-harmonic vs shadow: exact `Fraction` sums at
   `p = 10, 100, 10^4` and a ceiling-rounded 50-digit Decimal sum at `10^6`
   (`H = 7.8895 < 46.44`); all four strictly below the lower shadow. The 703
   exhibit reproduces: indices `{0, 51..61}`, values `[703, 157, 59, 89, 67,
   101, 19, 29, 11, 17, 13, 5]`, span 140.6.
8. **Finite horizons.** Every horizon word in the statement (`M in [2, 60]`,
   `M <= 60`, `m <= 60`, tested `p`) is finite and matches a scanned range, except
   the two-ahead `M <= 60` whose evidence scan stops at 59 (Finding 4); the only
   extension beyond a scan is the certified asymptotic margin in (iii)/(iv),
   which I verified analytically.
9. **Evidence program audit and planted controls.** Read every leg; each has a
   failing input. Twelve mutants of `main.py` were run in quick mode: `p* 73 ->
   74`, `445 -> 446`, `q_0 + 1`, `c -> 4948/1000`, two-ahead replaced by
   one-ahead, lower bracket `74 -> 75`, `M* -> 3`, exhibit `12 -> 13` all FAIL
   (exit 1, the intended check named). Aggregate `< 245 -> < 226` FAILS (sum is
   exactly 226) and `<= 226` PASSES, proving the author's `< 245` certifies only
   `g(6) < 3.45` (Finding 7). Flipping the band budget enclosure to `1648/1000`
   still passes (direction probe, weaker budget). Extending the two-ahead loop to
   `M = 60` passes (Finding 4 verified). The path-cap routine raises on its
   fence (fails loudly).
10. **Conventions and enclosures.** `sum_{i<=12} 1/i! > 2718281/10^6`; tail
    `< 14/(169 * 12!) < 1/(12 * 12!)` since `168 < 169`, so `e < 2719201/10^6 =
    1.649^2`; `1.648^2 = 2715904 < 2718281`; `c = 3 * 1649/1000`. All hold.
11. **Edge case p = 0.** `P_0 = 1`, `e^{1/2} 0^{1/6} = 0`; the statement's cap and
    the ledger display fail at `p = 0` as written (Finding 1).

## (b) Checklist verdicts

- "almost all" upgraded to "all": not present; every "every" is over a
  finite scanned range or proved (the `A < 2000/1649` family by the integral
  comparison). Pass.
- induction presupposing termination: no induction. Not applicable.
- probabilistic or averaging heuristics as proofs: none; all order facts on
  exact rationals. Pass.
- circular use of a statement equivalent to the claim: none; the only
  consumed result is L63(ii). Pass.
- exceptional sets dropped from density arguments: no density argument. Not
  applicable.
- finite verification cited as more than base-case coverage: the sweeps are
  cited only for their scanned ranges; the one extension (two-ahead beyond
  `M = 60`) is carried by a certified asymptotic margin that I confirmed
  analytically. Pass (with Finding 4 on the scan's off-by-one).
- convergence of a relaxed system standing in for the actual objects: not
  applicable (the schedule is explicitly a schedule, and all legs are
  exclusions).
- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: the
  `A < 2000/1649` family is proved uniformly by the asymptotic argument, with
  `p*` depending on `(A, j_0)` as stated. Pass.
- Extremal claims audited in the claim's own units: the stated `p*` are first
  firings of the certified lower sum, reproduced two-sidedly in exact
  arithmetic; they are not first violations in the true metric (33, 224,
  82464 differ) — see Finding 2; the statement does not assert true
  minimality. Pass with finding.
- Consequence sentences are claim surfaces: "realizations must overshoot its
  standing peaks" follows from the `M = 2` exclusion; "not a horizon artifact"
  verified analytically; "packing binds strictly tighter at the factor-6
  cadence, in the overshoot norm" is `g(6) > g(10)`, certified. Pass.
- Carry hypotheses actually used: the distinct-values hypothesis is carried
  ("DIVERGENT", L63(ii)'s own clause); no realizability is used. Pass.
- A composition inherits its unproved premises: only L63(ii) is consumed; its
  clause used is exactly its stated cap for `k_p >= 1`. Pass (Finding 1 on
  the omitted `p >= 1`).
- Reproducibility notes are claims: the rerun line runs verbatim, 20/25
  checks, exit 0 both modes; the evidence label "does NOT fire at any M <= 60"
  overstates the scan by one (Finding 4); the label "326/100 > g(6)" is not
  what the aggregate inequality certifies (Finding 7).
- Verifier quotations are claims: outside the reviewer's subject (the card's
  standing text was not supplied). Not applicable here.
- Verdict words spelled in full: this report writes refutation-failed in full.
- Certified-bracket functions fail loudly: `pathcap_pstar` raises past its
  fence; `band_fire_marks` and the schedule search have no caps. Pass.
- A harness leg with no failing input is decoration: every leg was shown to
  fail on a planted input, except that the aggregate `< 245` term would pass
  with brackets summing up to 244 (Finding 7, partial decoration).
- A gate that reads caches: none; the program recomputes everything. Pass.
- Collatz-specific 2-adic conjugacy misuse: no 2-adic argument. Not
  applicable.
- Correlated samples (approach_vetting discipline): no statistics. Not
  applicable. Coverage matching (evidence contract): each leg's coverage
  matches its finite claim except Finding 4.

## (c) Weakest steps, re-derived

1. **The cover sentence in (ii).** `2^{u_m} = r_m 6^{5/6} q_m^{5/6}/c` with
   `r_m in [1,2)`; on stretch `m` the band `R_j <= 2^{u_m}/x_0` implies `R_j <=
   (r_m 6^{5/6}/c / x_0) j^{5/6}` and no better, so its path-cap coefficient is
   `r_m 6^{5/6}/c`, up to 1.795. `A = 9/10` covers the `r = 1` level only; the
   actual schedule is excluded by (iii)'s exact sums (and asymptotically by
   `g(6)/r > 1`), never by (ii)'s `A = 9/10` instance.
2. **(iv)'s factor.** Finite-`M` ratio equals `[(lambda-1)/(Lambda(lambda^{1/6}-1))]
   * (1 - lambda^{-M/6}) / (1 - 3/(c q_0^{1/6} lambda^{M/6}))`; only the limit is
   `lambda^{5/6} g(lambda)/Lambda`, and only against the certified coefficient
   `3 * 1649/1000 = c`. "Dies at both cadences" then needs `g(lambda) > 2 >= r`
   uniformly in `m`, which holds (`g(10) > 2.14`).
3. **Two-ahead for all `M`.** Consumption per stretch `<= 5 q_m c/(6^{10/6}
   q_m^{5/6})` (using `r >= 1`), sum `<= (5c/6^{10/6}) q_0^{1/6} 6^{M/6} 6^{-1/6}
   /(1 - 6^{-1/6})`; budget `>= c q_0^{1/6} 6^{M/6} (1 - 3/(c q_1^{1/6}))`; ratio
   `<= g(6)/6^{5/6} * 1.0094 = 0.730 < 1`.

## (d) Strongest attack

The strongest attack was on (ii)'s kill instances: I asked whether the
"explicit `p*`" values are intrinsic to the mathematics or to the certificate.
Computing the true first violation of `(1/A) sum_{j_0<=j<p} j^{-5/6} > 3(e^{1/2}
p^{1/6} - 1)` in 60-digit Decimal with both rounding directions gives `2, 33,
224, 82464` against the stated `2, 73, 225, 84372`. The gap comes from the
integer sixth root `m_j = ceil(j^{5/6})`, which loses up to 21% per term at small
`j`. The attack fails as a refutation because the statement asserts only that
each `A` "dies at" an explicit `p*`, which any valid kill point satisfies, and
the proof defines `p*` as the first firing of the certified lower sums, which
I reproduced exactly and two-sidedly. It leaves Finding 2 as a fidelity issue.
The second strongest attack was on the cover sentence (Finding 3), which also
fails to refute because the parenthetical states exactly what is certified and
(iii) independently excludes the rounded band.

## Findings

1. **Omitted `p >= 1` qualifier (severity: low; not load-bearing).** The
   statement's `P_p <= e^{1/2} p^{1/6}` and the ledger display read `1 <= 0` and
   `0 <= -3x_0` at `p = 0`. L63(ii), invoked by reference, restricts its cap to
   `k_p >= 1`. Every quantitative use in L259 has `p >= 1`. Recommend adding
   `p >= 1`.
2. **`p*` is method-relative, not intrinsic (severity: low-to-medium; not
   load-bearing).** The stated `p* = 73, 225, 84372` are the first firings of
   the `ceil(j^{5/6})` lower sum against the `1649/1000` budget; the true first
   violations are `33, 224, 82464`. The statement does not disclose the
   dependence; the proof does, in a parenthesis. Any of these `p` is a valid
   kill point, so the exclusion stands.
3. **The `A = 9/10` "cover" covers only the unrounded dwell level (severity:
   low-to-medium; not load-bearing).** With bit-rounding `r_m in [1, 1.995)` the
   one-mark-ahead band's path-cap coefficient is `r_m 6^{5/6}/c`, exceeding
   `2000/1649` on 37 of 61 stretches; (ii)'s `A = 9/10` kill does not exclude the
   actual schedule reading. (iii) does, by exact sums.
4. **Two-ahead evidence sweep stops at `M = 59` while the check label and the
   statement say `M <= 60` (severity: low; not load-bearing).**
   `band_fire_marks` loops `range(1, len(depths) - ahead)` although `depths[60]`
   exists. Verified independently that `M = 60` and `61` do not fire.
5. **(iv)'s first sentence is an asymptotic normal form, worded as exact
   (severity: low; not load-bearing).** The factor `lambda^{5/6} g(lambda)/Lambda`
   is the `M -> infinity` limit against the certified budget; against the true
   budget it is `1.000169` times larger; finite `M` differ by the partial
   geometric sum and the `-3`. The exclusions the statement actually asserts
   (`M* = 2`, `K* = 2`, the sweeps) are exact.
6. **"Dies at BOTH cadences" asymptotically needs `g(10) > 2`, which the frozen
   evidence does not certify (severity: low; not load-bearing).** It is true
   (`10^{-1/6} > 68/100`, `10^{-1/3} > 46/100`); the finite decade kill is
   certified.
7. **The aggregate `75 + 56 + 41 + 31 + 23 < 245` certifies `g(6) < 3.45`, not
   the `326/100` the check label and the statement name (severity: low; not
   load-bearing).** The per-term brackets do sum to exactly 226, so `g(6) <
   3.26` is true (strict per-term brackets); the certificate should read `<=
   226`. The margin actually needed, `445/100 > g(6)`, is certified either way.
8. **Observation (no severity).** The 703 exhibit's span `> 100` relies on
   including `j = 0` (`R_0 = 1`, value 703); without it the span is 31.4. The
   exhibit remains a correct witness of the qualitative point.

No finding is load-bearing; none refutes a sentence of the frozen statement.

## (e) Dependencies and standing read

- **L63** (consumed, load-bearing: clause (ii), the packing cap `P_p <= C(k_p)`,
  `E_p <= 1/2 + (1/6) log k_p` for `k_p >= 1` under pairwise distinct odd-step
  values). Standing row at `4b32b39b7` in `standing_rows.md`: `proved`, tier 1,
  no stale mark. The proof uses exactly this clause with `k_p = p`, plus the
  definitional identity of the product (which I re-derived), and nothing from
  (i), (iii), (iv), (v). Satisfies (e).
- **L29** (undeclared proof-cited row; not in `depends_on`). Used for
  "divergent implies pairwise distinct values"; elementary (a repeat closes a
  cycle) and also the hypothesis clause L63(ii) itself names. Premise file
  header: `proved`, tier 1. Its standing row is not in `standing_rows.md`. Not
  load-bearing beyond L63(ii)'s own clause; would satisfy (e) at the header's
  tier.
- **L92** (undeclared proof-cited row). Cited as terrain for the telescoping
  identity, which the proof re-derives completely and I verified. Premise file
  header: `proved`, tier 0. Not consumed; not an (e) citation.
- **L134** named as informative in Conventions; not supplied, not consumed.
- Assignment defect disclosed: L29 and L92 are cited in the frozen statement
  and proof but absent from `depends_on`; the grader resolves.

## Verdict

**refutation-failed.** Every load-bearing step re-derives; every stated numeric
reproduces by structurally different routes in exact arithmetic; the evidence
runs green in both modes and fails on planted falsities. The seven findings
are fidelity and wording defects that do not falsify any clause of the frozen
statement.

## Limitations

- `standing_rows.md` holds only L63's row; the rows for L29, L92 and L259
  itself were not supplied, so L29's and L92's tiers are read from the premise
  files' header lines only.
- `statement.md` carries `depends_on` but no status or tier line, although the
  assignment describes it as carrying them; the card's tier is outside my
  subject in any case.
- I did not compare the extraction bytes to the committed files at
  `4b32b39b7` (that would require opening the card in the worktree, which the
  read set forbids); the subject is the extraction as supplied.
- The repository-relative paths of the L29 and L92 cards are not given in the
  extraction.
- "True first violation" values in Finding 2 are 60-digit Decimal results with
  agreeing floor and ceil rounding, not exact-rational certificates (the
  quantities involve real powers); they are reported as observations.
- Nothing about the mathematical significance of the schedule (why these
  marks and depths) was assessed; the claim states only exclusions and I
  audited only those.

## Independence facts

Fresh context. Read only the extraction folder, `tools/` in the read-only
worktree, `wiki/verification.md` and the `Tiers` section of `wiki/anatomy.md`.
No messages received or sent; no delegation; no search of the tree. The frozen
commit resolves. Reviewer identified by role and model only: fresh-context
session, Claude Fable 5.1.
