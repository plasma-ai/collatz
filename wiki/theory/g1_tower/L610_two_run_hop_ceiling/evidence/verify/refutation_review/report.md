---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/report
title: L610 tier-1 refutation review
desc: |
  On 2026-10-07 a fresh-context reviewer (Claude Opus 5.5) ran a tier-1
  refutation-charge review of L610. It re-derived every display, re-ran the
  three evidence programs, and built an independent interval-arithmetic leg:
  hop identities by simulation, the Psi_0 side conditions, the 9.4e13
  coefficient against the envelope crossover on 201 conductors, and the
  kappa = 1 bounds. The verdict is refutation-failed, conditional on L591
  (A.4) and (C.2), with five non-refuting findings.
tags: []
sources: []
created: 2026-10-07T23:22:23Z
updated: 2026-10-07T23:22:23Z
---

# L610 tier-1 refutation review

***

## Subject

- **Reviewer.** The tier-1 refutation-charge reviewer: a fresh-context
  session of the model Claude Opus 5.5, with no prior context on L610. The
  reviewer is not the author of L610, did not help construct it, and had no
  exchange with its author. The reviewer does not grade this report.
- **Frozen subject, frozen 2026-10-07.** The `statement:` field of
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md`, with its
  in-statement convention, as carried in the commissioner's extraction (held
  in ignored scratch as `tmp/review_L610/subject.md`). The assignment also
  names `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_proof.md`; no such
  file exists in the tree, and the extraction's proof section is empty. Every
  proof of L610 sits inside its statement field, and that is what was
  reviewed. The extraction states that the card has no separate Conventions
  or Scope paragraphs. The evidence programs reviewed are
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/main.py`,
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py`
  and
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py`.
  The premises are the statement fields and standing rows of L29, L328, L379
  and L591, as carried in the extraction. No library sources are named.
- **Claim scope and convention.** `log` is the natural logarithm,
  `lambda_M = log max(M,2)`, and the constants `C_A, K, A_2, delta, P(t)` are
  L591's source-literal ones. The objects are L379 plus-lane anchor hops
  `x = 2^d m - 1 -> x' = 2^{d'} m' - 1` of the shortcut map T. A hop is
  bounded-bank when `m <= M` and `m' <= M`.
- **Independent code.** The program is
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/independent_leg.py`,
  and its full printed output from 2026-10-07 is beside it as
  `independent_leg_output.txt`. Rerun it from the repository root with
  `python3 wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/independent_leg.py`.
  It needs only the Python standard library and takes about four minutes;
  `--quick` uses a sparser conductor grid. It exits 0 if and only if all 48
  checks behave as stated, including 8 mutation controls that must come out
  false. The output is printed only; nothing is written to the tree.
- **Author programs rerun.** Each was rerun on 2026-10-07 with its output
  sent to ignored scratch, so that the tree stayed unchanged:
  `python3 main.py --output <scratch>/main_results.json`,
  `python3 resolve_recheck.py <scratch>/resolve_recheck_results.json` and
  `python3 two_run_sweep.py --output <scratch>/sweep_results.json`, from the
  evidence folder. All three printed `RESULT PASS`: main.py passed 15
  checks, resolve_recheck.py 36 of 36, and two_run_sweep.py 8 checks over
  100,554 seeds and 1,888,645 hops.

## Independence

- **Separation from authorship.** This was a distinct, isolated
  assignment. The reviewer received only the commission and its read set,
  and received no plans, advocacy, sibling verdicts or earlier reviews.
- **Material read.** The extraction `tmp/review_L610/subject.md`, read in
  full. `docs/verification.md`, read whole. `docs/anatomy.md`, section
  "Tiers". The three evidence programs, read in full. In
  `wiki/standing.md`, the rows of L29, L328, L379 and L591, plus the file's
  header and its first two rows (L1, L2), which are unrelated.
- **Material not read.** The card file
  `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md`,
  `evidence/_index.md`, and everything under `evidence/verify/` other than
  this record folder, which the reviewer created. One directory listing of
  the claim folder showed the names `verify/_index.md` and `verify/main.py`;
  their contents were not opened. No premise card beyond the extraction was
  opened, and no broad filesystem search was run.
- **Subject unchanged.** The reviewer edited no subject file. The evidence
  folder listing was the same before and after the reruns. The evidence
  programs were read from the working tree on the freeze date, 2026-10-07,
  because the extraction names them but does not copy them.
- **Exposure inside the subject.** The docstring of `resolve_recheck.py`
  says that its certificates N1 (the slope step of the linear ceiling), N2
  (the epsilon branch monotonicity) and N3 (a share floor) "close the gaps
  the earlier checks found", and it cites a `RESOLUTION.md` that is not in
  the tree. This text is part of the commissioned evidence, not excluded
  communication. It does show where earlier checks had found gaps. The
  reviewer disclosed it here for the grader's materiality ruling. Both the
  slope step and the epsilon endpoint argument are announced in the
  statement's own text, at sections 3(b) and 5, and the reviewer re-derived
  both independently (checks D1 to D3, E2 and E4 to E6). N3 is not part of
  the statement.
- **Other exposure.** None. No excluded message, search result or earlier
  report reached the reviewer.

## (a) Restatement

Fix the conventions above. For one plus-lane anchor hop with source mantissa
`m`, depth `d`, landing `(d', m')` and gap `g = v_2(3^d m - 1)`:

1. **Exact displays, asserted outright.** `m' 2^{d'+g} = 3^d m + 2^g - 1`
   holds (0.1). With `A = d' + g` and `f = m' 2^A/(3^d m)`, the form
   `A log 2 - d log 3 - log(m/m')` equals `log f`, which lies strictly
   between 0 and `min(2^g/(3^d m), log 2)` (0.2). The binary expansion of
   `3^d m` is exactly `bits(m'-1) 1^{d'} 0^{g-1} 1`, with at most
   `floor(log_2 m') + 4` maximal runs (0.3). For `m <= M`,
   `max(d, A) < 2d + 2 + lambda_M/log 2` (1.2).
2. **Conditional on L591 (A.4), (C.2) and (C.3).** For every source
   `m <= M`, `g <= G_M(d)` (1.1). Every bounded-bank hop satisfies
   `d log 3 < R_M(d)`, through (2.2) on the face `m != m'` (via A.4) and
   (2.3) on the face `m = m'` (via L328 alone), followed by (1.1). Hence,
   for every `M`, `d <= Psi_0(M)`, the displayed closed form (3.1). For
   every `M <= 10^100`, `d <= 9.4*10^13 lambda_M` (3.2). Iterating
   `Psi_{k+1} = R_M(Psi_k)/log 3` gives valid bounds at every stage
   (3(c)). Its finite sub-claim says that, at the tested conductors from
   `M = 1` to `10^100`, eight rounds end within a factor 2 of the
   envelope's crossover, with computed ratios below `1 + 10^{-11}`.
3. **Orbit consequence, conditional through Psi_0.** On a divergent positive
   T-orbit the anchors are pairwise distinct, by the C-to-T lemma and L29(i).
   So the number of bounded-bank hops ever made is at most
   `ceil(M/2) Psi_0(M)` (4.1), and every bounded-bank source anchor is below
   `2^{Psi_0(M)} M` (4.2). The C-to-T lemma (a)-(c) is asserted outright.
4. **Low-landing floor, conditional.** For `m' <= M'` and `m != m'`,
   `log m >= F_{M'}(d)` (5.2). For `d <= 10^100` this becomes the
   first-power-log floor (5.3), with `eps(d) < 1.4*10^{-8}`. The
   log-d-free sentence says that (C.2)'s bracket equals 10 when
   `d/log H_m + 1/log 3 <= exp(10 - delta)`, that this threshold exceeds
   21301, and that the resulting cap is `g <= 22845 log H_m`.
5. **Scope.** Section 6 states that (1.1), (2.2), (3.1)-(3.2) with 3(c),
   (4.1)-(4.2) and (5.2)-(5.3) are explicit conditionals on L591's (A.4),
   (C.2) and (C.3) as filed. The displays (0.1)-(0.3), (2.3) and the C-to-T
   lemma are asserted outright. No novelty is claimed.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all".** Not applicable: no density or
  almost-all statement appears. Every quantifier is over all hops, or over
  all hops on a divergent orbit.
- **Induction that presupposes termination.** Passes. The only induction is
  over `k` in the C-to-T lemma (a), along the natural numbers, with no
  termination assumed. The refinement 3(c) runs a fixed eight rounds.
- **Probabilistic or averaging heuristics as proofs.** Not applicable: none
  is used.
- **Circular use of an equivalent statement.** Passes. No bound on `d` is
  assumed. The pinch comes from (0.2), A.4 or L328, and (1.1), none of which
  presupposes the ceiling.
- **Exceptional sets dropped from density arguments.** Not applicable.
- **Finite verification cited as more than base-case coverage.** Passes.
  Each uniform claim ((3.1), (3.2), and the epsilon bound in (5.3)) is
  proved symbolically, by monotone pieces, a slope bound or an endpoint
  argument. The one finite claim in 3(c) is scoped to "every tested
  conductor". The hop sweeps are falsifiers and are not cited as proofs.
- **Relaxed or averaged system standing in for the objects.** Passes. The
  envelope `R_M` is used only as an upper bound inside a theorem about
  actual hops. The refinement's convergence to the envelope crossover is
  stated as a property of the bound, not of the hops.
- **Model-class transport instead of entailment.** Not applicable: no axiom
  system or certificate class is classified.
- **Uniformity asserted from finitely many instances.** Passes. The
  constants depend on the family parameter only through `lambda_M`, as
  displayed. The `M <= 10^100` range of (3.2) and the `d <= 10^100` range of
  (5.3) are stated. Uniformity inside each range is proved by monotonicity
  (checks D1 to D3, E2 and E4), not by sampling.
- **Extremal claims audited in the claim's own units.** Passes, after
  recomputation. The claim "first closes at 9.4e13 on the 5e11 grid" was
  checked in units of `gamma`: the point step fails at 9.35e13 (D4) and
  closes at 9.4e13 (D1), with tight brackets. The claim "cannot give a
  coefficient below 7.5e13" was checked with a certainly-permitted witness
  above the 7.5e13 line at `M = 3` (C5). The claim "ratios below
  1 + 10^{-11}" was checked as the ratio of the eighth iterate to a
  certified lower crossover (C6). The sup of crossover/lambda over 201
  conductors is 9.3618e13, at `M = 10^100` (C3). The epsilon maximum sits at
  an endpoint (E4, with 142 samples in E5).
- **Consequence sentences are claim surfaces.** Each "hence" or "so" was
  attacked separately. The run bound of (0.3) is attained (least slack 0 over
  98,304 generated hops). "Distinct bounded-bank hops therefore have
  distinct (d,m)" holds because `x` determines `(d,m)`. "The infinite tail
  is consumed ONLY through L29(i)" is true of the proof as written. The
  claim that `d > Psi_0(M')` forces `m != m'` holds, because `m = m'` makes
  the hop bounded-bank at level `M'`. "kappa = 1 ... NOT from the 2-adic
  leg" is true on the stated range. Some sentences about other rows were not
  audited, because they lie outside the read set (Finding F5).
- **Carry hypotheses actually used.** Passes. The bounded-bank hypothesis,
  divergence for (4.1)-(4.2), `m != m'` and `m' <= M'` for (5.2), and
  `d <= 10^100` for (5.3) are each stated where they are used.
- **A composition inherits its unproved premises.** Passes, as a
  conditional. L591 is tier 0, and its clauses (A.4), (C.2) and (C.3) are
  consumed. Section 6 states the dependent displays as explicit
  conditionals on exactly those clauses as filed. The reviewer read the
  filed clauses against their uses and they match: integer `A_j`,
  first-power `log(eB)`, the `log(b/a)` sign covered by `|.|` and the
  symmetric pair, and the (C.2) prefactor and bracket with `H_m = max(m,2)`.
  (C.3) is classical LTE, which the reviewer proved and checked independently
  (leg check F1, all `k < 4000`), so it is discharged. (A.4) and (C.2)
  remain open antecedents. Finding F1 notes two conditional conclusions that the
  section 6 list does not name.
- **Reproducibility notes are claims.** The rerun lines were rerun verbatim,
  with redirected output paths, and match. Two docstring claims are false or
  stale: see Findings F3 and F4.
- **Verifier quotations are claims.** Not applicable to the reviewer, whose
  subject excludes the card's standing text. Left to the grader.
- **Verdict words spelled in full.** Passes: the verdict is written as
  refutation-failed.
- **Certified-bracket functions fail loudly.** Passes, with a defect. The
  log routines of the author programs use a fixed number of terms plus a
  rigorous tail bound, so no cap artifact can be returned. Some side
  conditions, however, are decided on the wrong side of a bracket (Finding
  F2). The reviewer's own log routine raises if its enclosure does not
  close. It was anchored by hand to the 30-digit value of `log 2` (Z1).
- **A harness leg with no failing input is decoration.** Defect found in
  the evidence, not in the claim (Finding F3). Every leg of the reviewer's
  program names its failing input. Eight mutation controls must come out
  false, and they do: C4, D4, D5, E3, E10, E12, A10 and A11.
- **A gate that reads caches instead of re-running.** Passes. All three
  author programs recompute everything and parse no earlier output. The
  reviewer re-ran them.
- **2-adic conjugacy misuse (Collatz-specific).** Not applicable. The only
  2-adic content is valuations of explicit integers (`v_2(3^d m - 1)`, LTE).
  No shift conjugacy is used.
- **Correlated samples (approach_vetting).** Not applicable: no statistical
  inference is made.
- **Evidence coverage (anatomy, Evidence).** Each display's coverage was
  matched. The imported theorems (A.1), (C.1) and Rhin's measure are not
  verified by any finite check, and the statement does not claim they are.

## (c) Weakest steps, re-derived

1. **The uniform linear ceiling (3.2).** Write `t = gamma lambda` with
   `lambda` in `[log 2, log 10^100]`. Then `R_M(t)/lambda` is at most the
   sum of two parts:
   - The increasing part `A_2 log 2 P(gamma lambda)^2 +
     K(1 + log(2 gamma lambda + 2 + lambda/log 2))`. Each term increases in
     `lambda`.
   - The decreasing part `[c + 14.3 log lambda]/lambda`, with
     `c = 2 log 2 + log(gamma + 1/log 3) + log(360/log 2) + 13.3 log gamma`.
     This is the second branch of `G` plus the L328 face. Its derivative is
     negative when `c > 14.3(1 - log lambda)`. The worst case is
     `lambda = log 2`, which needs `c >= 19.54`.

   Bounding the first part at `log 10^100` and the second at `log 2`, with
   `gamma = 9.4e13`, gives a total below `1.02861e14 < gamma log 3 =
   1.03270e14` (D1). For `t >= gamma lambda`, the right derivative of
   `R_M` is at most `2 A_2 log 2 P(t)/t + 14.3/t + K lambda/t`, and each term
   decreases in `t`. Since `P(t)/t` decreases once `P >= 10`, this is at most
   `U = 2 A_2 log 2 P(gamma lambda_max)/gamma + 14.3/(gamma log 2) + K/gamma`,
   about 0.0278, which is below `log 3` (D3). By the Dini mean-value
   inequality for the continuous function `t log 3 - R_M(t)`, the pinch
   fails for every `t >= gamma lambda`, so `d < gamma lambda_M`.

   The attack: the envelope crossover itself was computed on 201
   conductors. The largest ratio is 9.3618e13, at `M = 10^100`, so the
   coefficient has a 0.4% margin, and the envelope cannot do much better.
   Below 9.35e13 the bound fails (C4). The step holds.
2. **The closed form (3.1).** With `S = 11 + log lambda + log t`, four facts
   are used:
   - `P(t) <= S`, from `t/log 2 + 1/log 3 <= e t` and
     `1 + delta <= 11 + log log 2`.
   - `1 + log(2t + 2 + lambda/log 2) <= 1 + log(8 t lambda) <= S`. The
     minimum of `8 t lambda - 2t - 2 - lambda/log 2` is `8 log 2 - 5 > 0`,
     at `(1, log 2)`, and both partial derivatives are positive.
   - The second branch of `G` times `log 2` is at most
     `log 12 + log t + log lambda`, which is at most `S`.
   - The L328 face is at most `20 S`, which is at most `K lambda S`.

   Together these give `t log 3 < (A_2 lambda log 2 + 1 + K lambda) S^2
   <= 2 lambda W S^2`. For the fixpoint step, `phi(u) = u/(A + log u)^2`
   increases where `A + log u > 2`, which covers every `t >= 1` because
   `A >= 10.63`. At `u0 = 4c(A + log c)^2` with `v = A + log c >= 21`, the
   inequality `phi(u0) >= c` reduces to `v >= log 4 + 2 log v`. So
   `phi(t) < c <= phi(u0)` forces `t < u0`, and `d <= floor(u0)`. Every side
   condition was re-certified on the correct side of its bracket (B1 to
   B12), including `c >= e^11` from the lower bracket of `c`. The step
   holds.
3. **The low-landing floor (5.2)-(5.3).** Put `y = log max(m,2)`.
   - If `y <= d`, apply (1.2) with `M = m`. This gives
     `max(d, A) < 2d + 2 + d/log 2 < 6d`, since `4 - 1/log 2 > 2` (E8).
   - The reduced pair's height is at most `max(y, lambda') <= y + lambda'`.
   - Summing (C.2) and (C.3) gives
     `g log 2 <= A_2 log 2 y P(d)^2 + 3 log 2 + log d`, since
     `r <= d/log 3` and `log_2(1 + 1/log 3) < 1`.
   - Inserting these into (0.2) with A.4 and dropping `log m >= 0` gives
     `y C(d) > Z(d)`.
   - If `y > d`, then `Z <= d log 3 < y log 3 < y C(d)`.
   - Finally, `log m >= y - log 2`.

   For (5.3): `C(d) <= (1 + eps) K log(6ed)`. On the constant branch of
   `P`, `eps` decreases. On the log branch it increases, because
   `L(d) >= P(d)` and `dP/du >= 1/2`. So the maximum is at
   `d = 1` (2.17e-9) or `d = 10^100` (1.3814e-8 < 1.4e-8). The tail
   `(3 log 2 + log d)/(K log 6ed)` increases, and is below 1e-12 at
   `10^100`. Finally, `1.0000001 K = 2.6169e12 <= 2.4e12 log 3 = 2.6367e12`
   (E2, E4 to E7). The step holds.

## (d) Strongest attack

The strongest attack was on the explicit coefficient 9.4e13 in (3.2), the
sharpest numeric claim, which carries a margin the author's own table puts
at 0.02%. The author's `main.py` reports a crossover of 2.16395e16 at
`M = 10^100`, a ratio of 9.3979e13. If the envelope's true crossover ratio
anywhere in `[log 2, log 10^100]` exceeded 9.4e13, then (3.2) would be
unproved, and the point-plus-slope certificate would have to contain an
error. The reviewer computed, with outward-rounded intervals, the largest
integer `t` with `t log 3 < R_M(t)` at 201 conductors: `M = 1`, `3`, and
`10^k` and `3*10^k` for `k = 1..100`. It checked that the set of permitted
`t` is an interval. The function `t log 3 - R_M(t)` is negative on
`[1, ~14800]`, where `R_M >= K lambda`, and convex beyond that, where `R_M`
is a sum of concave logs and squared logs with `P >= 10`. Points 2, 10 and
1000 times beyond the bisection point were also sampled.

The attack failed. The sup is 9.3618e13, at `M = 10^100` (C1 to C3). The
gap between this and the author's 9.3979e13 comes from a valid but wide
bracket of `sqrt 3` in `main.py` (Finding F4), not from an error in the
claim. The uniform certificate was re-derived independently (D1 to D3), and
the "first closes at 9.4e13" sentence was confirmed in `gamma` units (D4).

The second attack was on the conditional framing. L591 is tier 0, so any
display presented as unconditional while it consumed (A.4) or (C.2) would
fail (e). The reviewer traced every use. (0.1)-(0.3), (1.2), (2.3) and the
C-to-T lemma use nothing from L591. Every display that consumes (1.1), (2.2)
or (A.4) is listed in section 6, except the two noted in Finding F1. This
attack produced a wording finding, not a refutation.

A third attack, on the hops themselves, generated all hops with odd
`m <= 4095` and `1 <= d <= 48` (98,304 hops) by step-by-step simulation
of T. It found no failure of (0.1)-(0.3), the run bound, `h | 2^g - 1`,
(1.2), (C.3), or the L328 bound on the three equal-face hops (A1 to A9).
The carry-sign and low-bit mutations were rejected on every hop (A10, A11).

## (e) Dependencies

The standing was read live in `wiki/standing.md` on 2026-10-07, at verdict
filing. No dependency grade is pending.

| Row  | Consumed for                                 | Status | Tier | Stale |
| ---- | -------------------------------------------- | ------ | ---- | ----- |
| L29  | (i), C-to-T lemma (c), section 4             | proved | 1    | no    |
| L328 | EIM(14.3, 360, 1), face `m = m'`, (2.3)      | proved | 1    | no    |
| L379 | anchor convention, THEOREM U (0.1)           | proved | 1    | no    |
| L591 | (A.4), (C.2), (C.3): sections 1, 2, 3, 4, 5  | proved | 0    | no    |

L29, L328 and L379 satisfy (e). THEOREM U and L29(i) are also elementary,
and the reviewer re-derived them (A1, A2, and the lemma's proof).

L591 stands at tier 0. The literal reading of assignment item 6, "each at
tier at least 1", fails for it. Under `docs/verification.md` "Report
contract", however, an explicit hypothesis of a conditional statement is
assumed, not certified, and the audit can warrant the implication. Section 6
of L610 states its L591-dependent conclusions as explicit conditionals on
L591 (A.4), (C.2) and (C.3) as filed. (C.3) is classical and was discharged
independently, so the open antecedents are (A.4) and (C.2) alone. This
review therefore warrants L610 only as that implication. Each display listed
in point 2 to point 4 of (a) holds conditional on L591 (A.4) and (C.2), and
no display is warranted unconditionally beyond those listed as outright. The
grader must decide whether this conditional reading satisfies (e).

**Consumed rows check.** Re-derived from the frozen bytes, the consumed
premises are exactly L29, L328, L379 and L591. The commissioner's list omits
none. The statement also names L579, L580, L595 and L597, and "the scout",
"the door's no-go 1", "the near-critical staircase harness" and "the
post-tape obstruction class". These appear only in positioning or
comparison sentences, which no display or proof step consumes. They are not
(e) citations (see Finding F5).

## Findings

None of these refutes the claim or defeats its proof.

- **F1. Two conditional conclusions are missing from the section 6 list.**
  The bold Lemma of section 2 ("Every bounded-bank hop satisfies
  `d log 3 < R_M(d)`") is stated without qualification. Its proof
  substitutes (1.1) on both faces and uses (A.4) on one. Section 6 lists
  (1.1) and (2.2) but not the Lemma by name. Likewise, the section 5 sentence
  giving the log-d-free cap `g <= 22845 log H_m` rests on (C.2), and it says
  only "available from the filed import". The conditionality can be inferred
  from the listed components, so this is a wording gap, not a conclusion
  falsely presented as unconditional. Suggested repair: name the Lemma and
  the 22845 cap in the section 6 list. A minor point: the letter `P` also
  names a smoothness bound in the Lemma's proof, which clashes with the
  function `P(t)`.
- **F2. Bracket-direction lapses in the evidence.** Each of these
  certificates decides on the wrong side of a bracket:
  - `main.py` `elementary_envelope_certificates` (the `c_M >= e^11` and
    `v >= 21` checks), which uses the upper bracket of `c_M`.
  - `resolve_recheck.py` `fixpoint_v_at_least_21`, which has the same
    issue.
  - `resolve_recheck.py` `env_step_ln2_times_3_minus_inv_ln3_ge_1`, which
    uses `1/LN3HI` where a lower bound needs `1/LN3LO`.
  - `main.py` `mutation_plan_line_detected`, which uses `envelope_hi` to
    claim that the envelope permits a `t`. The sound version is the
    `envelope_lo` check in `resolve_recheck.py`.

  The margins are enormous (`c_M` is about 3.6e12 against `e^11` of about
  59,874), so every inequality is true. The reviewer's checks B1 to B12 and
  C5 certify each one on the correct side.

- **F3. Decoration legs and float decisions in `main.py`.**
  - `realized_hop_control` cannot fail. Its largest realized `d` is 6,
    against a ceiling of 2.9e14.
  - `mutation_K_over_1000_ceiling_refuted` does not mutate `K`. It only
    checks that the envelope permits `t` = crossover/1000, which is true by
    the definition of the crossover.
  - The checks `refinement_is_monotone_and_converges` and
    `refinement_within_2x_of_crossover` decide on floats. This contradicts
    the docstring's "no floats enter any certificate". The docstring's
    "within a few percent" also understates the actual value of 1e-11.

  Neither defect touches a statement claim: the reviewer's C6 re-certifies
  the 3(c) sub-claim exactly. In `two_run_sweep.py`, `BL_C2_finite_shadow`
  likewise cannot fail, because `g` never approaches 13,000; it is labelled
  exploratory.

- **F4. Evidence hygiene.**
  - `main.py` brackets `sqrt 3` by `265/153` and `266/153`, an upper end
    about 0.38% high. This inflates its `K` upper bracket, so its printed
    "envelope_crossover" column is a valid upper bound but sits about 0.4%
    above the tight value (9.3979e13 against 9.3618e13 at the top). The
    sentence "computed ratios below 1 + 10^{-11}" still holds with tight
    brackets (C6).
  - `main.py` and `two_run_sweep.py` share the default output path
    `output/results.json`, so a default run of one overwrites the other.
  - `resolve_recheck.py` by default writes `resolve_recheck_results.json`
    into the evidence folder.
  - `resolve_recheck.py` cites `RESOLUTION.md`, which is absent from the
    tree (convention 8). It also carries "probe" checks (the `3^n` coset
    law, the 7153 S-unit rung, the H = 87 polynomial break) that no
    sentence of the statement uses.
- **F5. Sentences outside the read set, not audited.** Three groups of
  sentences make claims about rows or documents outside the commissioned
  read set:
  - "L580's visit-once step consumes the identical bridge and is
    retroactively covered".
  - The positioning of L580(a) (Evertse 1984), L579's gap hypothesis,
    L591 C3 against L595(4), and L597.
  - "The post-tape obstruction class is cleared by construction" and "the
    near-critical staircase harness is passed".

  None is a premise of any display. The reviewer neither confirms nor
  refutes them, and the grader should not read this review as covering
  them. The L591 C3 part was checked against L591's filed (I.5)-(I.9) and
  is accurate: `b_T` depends on `c = 2^g - 1`, which is a priori unbounded.

## Verdict

**refutation-failed.** No counterexample, no unproved load-bearing step and
no checklist failure was found in the frozen L610 statement, read as an
explicit conditional on L591 (A.4) and (C.2), with (C.3) discharged
independently. The outright parts are (0.1)-(0.3), (1.2), (2.3) and the
C-to-T lemma (a)-(c). The conditional parts are (1.1), the section 2 Lemma,
(2.2), (3.1), (3.2), 3(c), (4.1)-(4.2), (5.2)-(5.3) and the 22845 cap.
Findings F1 to F5 are non-refuting: F1 is wording, F2 to F4 concern the
evidence programs, and F5 marks sentences outside the read set. Under (e),
L29, L328 and L379 stand at tier 1 with no stale mark. L591 stands at
tier 0 and is consumed only as the explicit antecedent. Whether that
reading satisfies (e) for a tier-1 assertion is for the grader to rule.
