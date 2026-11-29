---
name: theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/report
title: "Refutation review of L13494: rate for depths at present-dominated times"
desc: |
  Refutation-charge whole-claim review of L13494 (rate of depth against
  height at present-dominated times), examined 2026-11-29 by a
  fresh-context reviewer (Claude Opus 5.5), not the author. Attacks: the
  windows against L13493's statement field clause by clause, with other
  runs between anchors and the order of the choices; the facts on
  present-dominated times on real orbits by a forward scan with a proved
  stopping rule; every numerical inequality in exact rationals; an
  abstract sequence that satisfies everything the proof derives; and the
  fallback of section 7 on its own, item by item against the library's
  page. Findings are presentation and coverage notes, none in a step of
  the proof. Verdict: refutation-failed; the fallback, ruled apart, also
  survives.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-11-29T13:17:13Z
---

# Refutation review of L13494: rate for depths at present-dominated times

***

## Subject

- **Reviewer's role.** I am a fresh-context reviewer, not the author, and I was given only this assignment. Model: Claude Opus 5.5. My charge was to refute the claim.
- **Frozen subject.** Frozen on 2026-11-29 at 12:30:33Z. Repository-relative paths:
  - `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_index.md`, its `statement:` field and its Statement section only;
  - `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/_proof.md`;
  - `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/_index.md`;
  - `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py`.
- **Supplied premise and context material.**
  - The `statement:` field of `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`, with L13493's row of `wiki/standing.md`.
  - The library page `library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1.md`.
  - The page `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`, read only for what section 7 takes from it.
- **Claim scope and convention.**
  - The scope is the claim L13494 exactly as its `statement:` field reads, under `[map: T]`: `T(x) = x/2` for even x and `(3x+1)/2` for odd x, on the positive integers. `log2` is base 2; `ln` and `exp` are natural.
  - Section 7 of the proof page asserts a separate conditional rate. I review it on its own and give it a separate verdict.
- **Independent reasoning.**
  - I re-derived sections 1 to 9 of the proof page line by line.
  - I re-derived the parts of L13493's proof page that section 7 uses (sections 1 to 7, 9 and 10).
  - I checked the windows against L13493's statement field clause by clause.
  - I checked section 7 item by item against the library page of Theorem 20.1.
  - I attacked the proof with an abstract model of everything the proof derives.
- **Computation.**
  - I wrote two programs, `pd_structure.py` and `exact_inequalities.py`. Both are given in full under "Programs" below, with their commands and the outputs I rely on.
  - They are to be filed beside this report in `wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/`. Both use only the Python standard library (Python 3.10 or later).
  - To rerun from the repository root at the frozen checkout: `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/<program>.py`.

## Independence

- **Separation from authorship.** I took no part in writing the claim, its proof, its evidence, L13493 or the library page. I received the frozen extraction and the assignment only.
- **Material allowed and read.** I read the assignment, `contract.md`, and every file under `subject/`:
  - `statement.md`, `_proof.md`, `evidence/_index.md`, `evidence/main.py`;
  - `premises/L13493.md`, `premises/theorem_20_1.md`;
  - `context/L13493_proof.md.txt`.

  I read nothing else about the mathematics. Listing the assignment folder showed that it also holds a file named `independence.md`. That file is outside the allowed read set, and I did not open it.

- **Frozen subject unchanged.** What I read is the extraction supplied as the frozen text. I did not open any file of the frozen checkout.
  - I ran the frozen evidence there with the command the assignment gives, once with `--quick` and once without. The quick run was followed by printing its exit status.
  - Every check label the run printed matches an f-string in the extracted `evidence/main.py`. This is consistent with the checkout matching the extraction.
  - I changed nothing outside the reviewer's scratch folder.
- **Excluded exposure.** None occurred: no web search, no other claim or repository file, and no communication about the claim.
  - The environment showed organization-wide agent instructions at the start. They are workflow rules and contain nothing on this claim.
  - The library page of Theorem 20.1 points to a "definitions" page for the norms `N_(E,v)` and the height `H_2`. That page was not supplied, and I did not seek it (see F6).

## (a) Restatement

Let x_0 be a positive integer whose T-orbit `x_t = T^t(x_0)` tends to infinity. For each time t define:

- `a_t = v2(x_t + 1)`, the depth;
- `h_t = log2(x_t + 1)`, the height.

Call a time t **present-dominated (pd)** when `3 a_t >= 3 a_(t+j) - 2j` for every integer `j >= 0`. Equivalently, `max_(j>=0)(3 a_(t+j) - 2j)` is attained at `j = 0`. The claim, for every such x_0:

1. For every time t_0 there is a pd time at or after t_0, so pd times are unbounded.
2. Take the pd times t with `h_t > e`. These are all but finitely many pd times, because `h_t` tends to infinity. Along them, the lower limit of `a_t ln ln h_t / h_t` as t tends to infinity is at most 10^7.

The claim is proved using claim L13493 and, through it, Theorem 3.1 of Evertse and Ferretti (2013) as published. The statement field says so. Nothing is assumed about the order of odd and even steps.

**Section 7 (not part of the claim).** Assume Theorem 20.1 of Evertse and Schlickewei (2002) in place of the 2013 theorem. Then every divergent positive orbit has `liminf over pd times of a_t sqrt(ln ln h_t) / h_t <= 1.5 * 10^5`.

## (b) Checklist verdicts

**Canonical failure modes**

- **"Almost all" quietly upgraded to "all": not applicable.** No density or almost-all statement occurs. The claim is about each divergent orbit. The thresholds T_1, T_2, c_* and U_* are carried explicitly.
- **Induction that presupposes termination: pass.** The only inductions are finite: the chain `h_(c_j) < 16^(j+1) U` for `j <= k`, and the prefix sums of L13493.
  - (P1) proves that the future maximum exists, from `B_s -> -infinity`. It does not assume it.
  - The divergence of the orbit is a hypothesis, not a terminating process.
- **Probabilistic or averaging heuristics presented as proofs: pass.** There are none in the proof. Section 9's remark about the method is labelled as where the method stops and is not used (F7).
- **Circular use of a statement equivalent to the claim: pass.** L13493 is a counting statement about windows on arbitrary orbits. It is not equivalent to the claim, and the claim's conclusion is not assumed anywhere.
- **Exceptional sets dropped from density arguments: not applicable.** There is no density argument. The finitely many early times are excluded by explicit thresholds.
- **Finite verification cited as more than base-case coverage: pass.** The evidence page states that its runs test the exit mechanism on convergent orbits, "not H1 and not the claim". The proof page says the checks "accompany this proof and do not replace it". See F3 and F9 for what those checks do and do not reach.
- **Convergence of a relaxed or averaged system standing in for the actual objects: not applicable.**
- **Repository addition, 2-adic conjugacy misuse: not applicable (pass).** Every argument is on integer orbits. The coordinate changes `y = x + 1` (section 1) and `y = 3x + 1` and `y = x - 1` (section 8) are integer bijections. No 2-adic shift statement is transferred to the integers.

**Named patterns**

- **Model-class transport instead of entailment: not applicable.** No axiom systems or certificate classes are involved.
- **Uniformity over an infinite family from finitely many instances: pass.**
  - Every inequality of sections 4 to 7 is proved for all k in the range used. I re-derived each and checked it exactly (F4).
  - The constants are 10^7, 16, 5000, `exp(1000k)` and `exp(4(k+30)^2)`. They do not depend on the orbit. The k-dependence of L13493's bound is explicit.
  - The evidence's ranges `k <= 2000` are not cited as uniformity.
- **Extremal claims audited in the claim's own units: pass.**
  - The claim is a one-sided bound on a liminf, not a sharpness claim.
  - Section 6's threshold 3.2 * 10^6 comes from `c / 2000 >= 1600` in the same units as (7). It is exact.
  - The height ratio 16 is not claimed sharp. The true constant `(1+b)/(1-3b/2)` lies in (12.9321, 12.9338), check S3'.
- **Consequence sentences are claim surfaces: pass with two minor findings.** I attacked each one separately:
  - the Reading paragraph;
  - "So the liminf is at most 10^7";
  - section 6's "any c >= 3.2 * 10^6";
  - section 7's "in particular finite";
  - section 8's "the claim is not a consequence of the pd definition alone";
  - section 9's "not even two scales fit" and "the method needs depths of order at least h / ln ln h".

  All hold, except two imprecisions in section 9, recorded as F7.

- **Carry hypotheses actually used by a quantified argument: pass.**
  - Divergence and the liminf hypothesis are stated.
  - H1 is derived, not assumed.
  - The reliance on L13493 and on the 2013 theorem is in the statement field.
  - Section 7's condition is named.
- **A composition inherits its unproved premises: pass.**
  - L13493 is consumed with every clause met (F1). Its own conditionality on the 2013 theorem is carried into the statement field.
  - Section 7 inherits Theorem 20.1 at the library's read status and says so (F6).
  - The Statement section's omission is F5.
- **Reproducibility notes are claims: pass.** I reran the stated line verbatim, with and without `--quick`:
  - the full run printed 18 checks and "ALL CHECKS PASS (18 checks)";
  - the quick run did the same and exited with status 0.

  I did not time the runs. Each completed in one short run, consistent with "a few seconds".

- **Verifier quotations are claims: not applicable for this reviewer.** The subject quotes no verifier ruling. The card's standing text is excluded. The proof page's quotation of Theorem 20.1's read status matches the supplied library page.
- **Verdict words spelled in full: pass.** This report spells them in full.
- **Certified-bracket functions fail loudly: pass.**
  - The evidence counts an uncertain ball comparison as a failure, and has no capped iteration that could return a cap artifact.
  - My programs use exact integers and rationals. The orbit scan has no cap: it ends by a proved bound and extends the orbit as needed.
- **A harness leg with no failing input is decoration: pass with a note (F9).** For each leg I name the input that would make it fail.
  - One leg ("S hop bounds") checks only fixed constants. It can fail only if the page's constants change. It checks the page's arithmetic, not the mathematics.
- **A gate that reads caches instead of re-running: pass.** `main.py` recomputes every quantity and reads no stored result.
- **Neighbouring disciplines.**
  - Correlated samples: not applicable, since no statistical inference is made.
  - Evidence coverage: matched to what each check covers (F3, F9).

## (c) Weakest steps, re-derived

**1. The exit rule (P4), including other runs between the exit and the next pd anchor.**

Setup: let `B_t = 3 a_t - 2t`. Let c be a pd anchor with `c >= t_1`, where pd times at or after t_1 are odd. Let `e = c + a_c`.

1. `x_e` is even, so `a_e = 0`. Since `e > t_1`, e is not pd.
2. By (P1), `M_e = max_(s>=e) B_s` exists, and `M_e > B_e = -2e`.
3. Let s* be the least `s >= e` with `B_s = M_e`. Then `s* > e`.
4. `x_(s*)` is odd: otherwise `B_(s*) = -2 s* < -2e`.
5. `x_(s*-1)` is even, because an odd predecessor would have score `B_(s*) + 5 > M_e`. So s* is an anchor.
6. s* is pd, by the definition of `M_e`.
7. No pd anchor lies strictly between c and s*:
   - the times `c+1, ..., e` are not anchors;
   - a pd anchor rho with `e < rho < s*` would satisfy `M_e >= B_rho >= B_(s*) = M_e`, against the minimality of s*.

Hence `c' = s*`, and `3 a_(c') - 2c' > -2e`, that is `2(c' - e) < 3 a_(c')`.

The argument never uses the shape of the stretch between e and c'. So it covers any number of intervening runs. On actual orbits, by a route independent of the author's, the rule held in all 34966 cases. In 3874 of them, other runs lay between the exit and the next pd anchor, up to 33 of them. The largest observed value of `2G/(3d')` was 0.981, so the constant 3/2 is used nearly to equality.

**2. The hop bounds (7) and the separation of scales.**

- **Lower bound.** Take `U_* <= U <= exp(exp(2000k))`. Every anchor `c_(i+1)` lies after c^-, so `h_(c_(i+1)) >= U >= e^e`.
  - `phi(u) = u / ln ln u` is increasing on `[e^e, infinity)`, because `(ln phi)' = (1/u)(1 - 1/(ln u ln ln u))` and `ln u ln ln u >= e` there.
  - Also `0 < ln ln U <= 2000k`.
  - So `K_i > d_(i+1) > 10^7 phi(h_(c_(i+1))) >= 10^7 U / (2000k) = 5000 U / k`.
- **Upper bound.** `K_i = G_i + d_(i+1) < (5/2) d_(i+1) <= (5/2) h_(c_(i+1))`. By (P5), iterated from c^-, whose height is below U, this is `< (5/2) 16^(i+2) U <= (5/2) 16^(k+1) U`.
- **Separation of scales.** With `U_(j+1) = k 16^(k+2) U_j`, every hop at the larger scale exceeds `5000 * 16^(k+2) U_j`. That is 32000 times the largest possible hop at the smaller scale, `(5/2) 16^(k+1) U_j`. So for each index `i < k`, the i-th hop increases strictly from one scale to the next.
- **The two bounds can conflict only when k is small, and there they are vacuous.** The two bounds are compatible only when `k 16^(k+1) > 2000`, which fails at `k = 1` (check S7). At `k = 1` the range of U is empty, because the hypothesis forces `U_* > exp(exp(10^7))` (F3).

**3. The count of scales against `e^(1000k)`.**

- k is an integer with `k >= ln U_*`. So `ln U_0 = max(ln U_*, 3 ln k) <= 3k`.
- `ln rho = ln k + (k+2) ln 16 < k + 3(k+2) <= 10k` for `k >= 1`.
- Put `X = e^(1000k) >= 13k`. Then `X^2 - ln U_0 - X ln rho >= X(X - 10k) - 3k >= 39k^2 - 3k > 0`.
- So `J + 1 > (e^(2000k) - ln U_0) / ln rho > e^(1000k)`, which contradicts L13493's `M <= e^(1000k)`.

I checked this exactly in rational arithmetic at k = 3, 4, 5 and 10 (S11). For large k up to 10^30 I checked the two reductions exactly (S11').

## (d) Strongest attack and why it failed

**Attack A: make a window inadmissible in L13493's exact sense, or break the increase.**

The most promising route was the case where non-pd runs lie between consecutive pd anchors, because then the gap G_i spans several runs.

- L13493 defines `G_i = c_(i+1) - c_i - d_i`. That is exactly the number of steps from the exit of c_i to c_(i+1), intervening runs included. Its proof page explicitly allows stretches that contain whole runs.
- Condition (W1) for such a gap is (P4), whose proof is indifferent to intervening runs (step 1 of part (c)).
- Conditions (W2) and (W3), and the increase, use only (7), `h_(c_0) < 16U` and `U >= k^3`.

I checked every clause (F1). None fails.

**Attack B: the order of choices.**

- k is chosen after U_*, and the scales after k.
- L13493's statement field bounds M by `exp(1000k)` for every finite sequence of admissible windows with strictly increasing hops, "taken on the orbits of any positive integers". The bound depends on k alone.
- So applying it to windows chosen after k is sound. There is no hidden dependence on the orbit, the heights or the scales.

**Attack C: a sequence that satisfies everything the proof derives, on which a count step fails.**

Take the abstract model:

- `d_i = h_i`, with all of the height as depth;
- `G_i = 1`;
- `h_(i+1) = (1+b) h_i - 1`;
- `h_0` with `ln ln h_0 > 2 * 10^7`.

It satisfies everything the proof derives:

- The step facts hold: `h_(i+1) <= h_i + b(d_i + G_i)`.
- The exit rule holds: `2 < 3 d_(i+1)`.
- The height ratio is about 1.585, below 16.
- The scores fall along anchors: `B_(c_(i+1)) - B_(c_i) = -(2 - 3b) h_i - 5`. So every anchor is pd and no exit is pd.
- The quotient is above 10^7 at every pd time: at anchors it equals `ln ln h_i`; inside runs, pd forces `a >= 0.95 h`.

On this model the proof's construction produces windows that meet every clause of L13493's hypothesis. No step of (7), of admissibility, of the increase or of the count fails, because each is a deduction from those derived facts. The construction then yields more than `e^(1000k)` such windows.

What excludes the model is L13493 alone. The model is not an integer orbit: from `y = 2^d` with bank 1, the next anchor's value would have to be `(3^d + 1)/2`, a power of 2 times a small bank. So the attack fails, and it confirms that the whole contradiction rests on L13493 and, through it, on the 2013 theorem. This is as the proof says.

**Attack D: a parameter at which a stated inequality is false.**

I recomputed every numerical inequality of sections 1 to 9 in exact rational and integer arithmetic. This covers the smallest k the proof admits (k = 3), the boundary cases k = 1 and k = 2, and large k. None is false (F4). The thinnest margin is `ln 200 < 5.3`, which holds with `e^53 / 200^10 > 1.016`.

**What a finite computation can and cannot test.**

- No divergent orbit is known. Under the hypothesis, every late pd time has `h_t > exp(exp(10^7))`, and k exceeds `e^(10^7)` (F3). No computation can exhibit such an orbit, test H1, or test the claim.
- A computation can test:
  - the universal lemmas (P1), (P2), (P4) and (P5) on actual orbits, all of which hold on every orbit when the exit is not pd;
  - the exact truth of the stated inequalities at specific parameters, and the reductions that extend them to all parameters;
  - the controls.
- Everything beyond that is carried by proof.

## (e) Dependencies

- **The claim's proof rests on exactly one ledger claim, L13493**, through its `statement:` field. Its supplied standing row reads: status proved, tier 1, no lean entry, no `standing: stale` mark.
  - Per the assignment and its own statement field, L13493 is conditional on Theorem 3.1 of Evertse and Ferretti (2013) as published.
  - L13494's statement field carries that condition: "The proof uses L13493, and through it Evertse and Ferretti (2013), Theorem 3.1, as published."
  - I found no other premise:
    - (P1) to (P5) are proved in section 2 from the step facts alone;
    - `D3` is defined inline, so L527 is terminology and not a premise;
    - sections 3 to 6 are elementary.
- **Dependency reading used.** I used the supplied row, frozen with the subject. I had no access to the live ledger. The grader must confirm at filing that L13493 still stands at tier 1 or above without a stale mark. If it does, (e) is met under the reading supplied.
- **Section 7, not part of the claim, rests on:**
  - Theorem 20.1 of Evertse and Schlickewei (2002), as stated on the library page, at read status "claims checked in the author preprint; proof not verified", and not compared with the journal edition;
  - the library's definitions page for `N_(E,v)` and `H_2`, which was not supplied;
  - sections 1 to 7, 9 and 10 of L13493's proof page, which I re-derived as taken (F6);
  - sections 2 to 5 of this proof page.

  It does not use L13493's statement or the 2013 theorem.

- **Assignment defects.** None material. The assignment lists the consumed premises correctly. The only gap in the read set is the definitions page that the theorem page points to, which affects section 7 only (F6).

## Findings

**F1. L13493 is applied exactly as its statement field states.** No defect. Clause by clause, for each window `W(U_j)`:

- **Positive integer and orbit.** The window's integer is x_0, and the times are times of its orbit. Sequences on any positive integers are allowed, including one orbit.
- **Anchor.** "A time c >= 0 with x_c odd and either c = 0 or x_(c-1) even". The pd anchors are anchors in exactly this sense; section 1 of the proof page uses the identical definition.
- **Depth.** `v2(x_c + 1) = a_c`.
- **k and n.** k is an integer with `k >= ln U_* >= e`, so `k >= 3`, and `n = k + 1`.
- **Anchors of the window.** `c_0 < ... < c_k` are consecutive pd anchors, strictly increasing. Consecutive anchors are not required, and non-pd anchors between them are allowed.
- **Gaps and hops.**
  - `G_i = c_(i+1) - c_i - d_i = c_(i+1) - e(c_i)`, which counts every intervening step;
  - `K_i = G_i + d_(i+1)`;
  - `N = sum of K_i`;
  - `h = h_(c_0)`.
- **(W1).** `2 G_i < 3 d_(i+1)` for every `i < k`, by (P4) applied to `(c_i, c_(i+1))`, all at or after `T_2 >= t_1`.
- **(W2).** `N > 5000 U > 1600 U > 100 h_(c_0)`, by (P5) applied to `(c^-, c_0)` with `h_(c^-) < U`.
- **(W3).** `N > 5000 U >= 5000 k^3 >= 1000 (k+1) log2(2k+2)`. This holds for all `k >= 1` and is tight in the chain at k = 1 (checks S6 and S6').
- **Increase.** For every `i < k` and every `j < J`, `K_i(W(U_(j+1))) > K_i(W(U_j))` strictly.
- **Bound and order.** `M = J + 1 <= exp(1000k)` holds for every sequence, so it may be applied after k and the scales are chosen.
- **k = 1 clause.** "For k = 1 no window is admissible" is not used, and it is consistent with the proof (F3).

**F2. Section 2 is correct.** I verified it on actual orbits by an independent route (`pd_structure.py`).

- I re-derived (F1), (F2) and (P1) to (P5). Two details:
  - (P1) needs only `5 - 3 alpha > 0`, which follows from `3^5 < 2^8`.
  - (P3) uses H1 only with `V = 0`.
- On 2191 orbits, checking every time before the orbit reaches 1, there were 0 failures:
  - (P1): 235698 times;
  - (P2): 59226 anchors;
  - (P4) and (P5): 34966 pd anchors with non-pd exits.
- The (P4) cases include 3874 with other runs between the exit and the next pd anchor.
- The test set includes 12 starts built from prescribed parity vectors that force deep runs separated by gaps containing other runs, with `2G < 3d'`. All 12 were realized exactly.

**F3. The hypothesis forces `ln ln h_t > 10^7` at every pd time `t >= T_1`.** This is an observation, not a defect.

- At such t we have `a_t > 10^7 h_t / ln ln h_t` and `a_t <= h_t`. Hence:
  - `U_* > exp(exp(10^7))`;
  - every admissible k exceeds `e^(10^7)`.
- Consequences:
  - (7) is vacuous for every `k < 5000`, because `[U_*, exp(exp(2000k))]` is then empty. At `k = 1` its two bounds are incompatible (S7), which matches L13493's k = 1 clause.
  - The proof's "k >= 3" is a valid but very weak lower bound. Its algebra holds for every `k >= 3`, so nothing breaks.
  - The evidence's S and F checks for `k = 1..2000` exercise only parameters that the proof never uses under the hypothesis. They are sanity checks of the algebra. The evidence page does not present them as more.

**F4. Every numerical inequality holds exactly** (`exact_inequalities.py`, all checks ok). Notable values:

- `(1+b)/(1-3b/2)` lies in (12.9321, 12.9338).
- `ln rho` at k = 3 is 14.9616, below 30.
- The count is exact at k = 3, 4, 5 and 10.
- Section 6's thresholds are exact:
  - `c / 2000 = 1600`;
  - `c > 312.5`;
  - `1600 k^3 >= 1000 (k+1) log2(2k+2)` holds for k = 2 to 3000 and fails at k = 1.
- Section 7's constants:
  - `3 ln 2 < 2.1`;
  - `ln 200 < 5.3`, with a thin margin of `e^53 / 200^10 > 1.016`;
  - `ln C_2(n) < 3(n+8)^2` directly for n = 2 to 80, with smallest margin 59.45 and `ln C_2(2) < 240.55`;
  - `sqrt(8)(k+30) <= 88k` is tightest at k = 1, where `7688 <= 7744`;
  - `150000 / 88 > 1704`, and only `c_2 > 140800` is needed;
  - the cutoff `(2n)^(1000n) > n^(400n+1)` holds;
  - the exact counts at beta = 4356 and beta = 4624 hold.
- The fallback count remains true if the 2002 constant were the 2013 paper's comparison value `2^(3(n+9)^2)` (S24).

**F5. The Statement section and the statement field say the same thing, except for one sentence.** This is a minor presentation finding.

- They agree on the map, the depth, the height, the pd definition and its D3 form, "pd times occur after every time", the quotient, the liminf over pd times, the bound 10^7, and the domain "pd times with h_t > e, which include all sufficiently late times".
- The section omits the field's last sentence, which records the reliance on L13493 and on the 2013 theorem "as published". The section's **Claim** paragraph, read alone, therefore states a conditional conclusion without its condition.
- The binding field does expose the condition. Neither text uses the word "conditional".
- Recommendation: give the Statement section the field's sentence. This does not affect validity.
- The Reading paragraph is correct. If `a_t >= h_t / sqrt(ln ln h_t)`, the quotient is at least `sqrt(ln ln h_t)`, which tends to infinity, so the claim excludes it. Such depths are a vanishing fraction of the height.

**F6. Section 7 is correct, conditional on Theorem 20.1 as the library page states it.** Minor findings follow the table.

I re-derived what it takes from L13493's proof page: (T1) to (T4), (P), (H), (R), (M), (V), (G1) to (G4), (I), and the counting of section 10. I found no error. The changes for the height `H_2` hold:

- `H <= H_2 <= sum of x_j <= sum of z_j`, so `log2 H_2 < 2N`;
- every `u'` lies in `[0, 1000/999]`;
- the product margin `(3/100)N` exceeds `(1/100) log2 H_2`;
- the variation sums stay at most 12, because `log2 H_2 >= log2 H`.

Item by item against the library page:

| Library page | Section 7 | Verdict |
| --- | --- | --- |
| `n >= 2` | `n = k + 1` (`k >= 3` in 7.2) | met |
| number field E, finite S | Q, `{inf, 2, 3}` | met |
| maximum over Galois conjugates | x is rational, so every sigma fixes it | met |
| rank-n family, each form with a coefficient 1 | `X_0, ..., X_k` and `X_0 + ... + X_k`; `r = n + 1` | met |
| an independent tuple for each v; `Delta_v` | identity at inf and 3; sum form as first row at 2; all determinants 1 | met |
| `[E(L):E] <= D` | `D = 1` | met |
| `H_2(L) <= H` | 1 and `sqrt n`, so `H = sqrt n` | met |
| `sum e_iv <= -n - delta`, `0 < delta <= 1` | sum `= -(n + 1/200)`, `delta = 1/200` | met |
| `sum over v of max_i e_iv <= n` | at most 0 | met |
| ratio `<= H_2(x)^(e_iv)` | `x_j / H_2` at inf, `r_(j,p)` at 2 and 3, bounded by the grid exponents | met, given the norm definitions below |
| `H_2(x) > max(H, n^(2n/delta))` | `log2 H_2 >= N - log2 n > 400 n log2 n`, strictly | met |
| count `2^(3(n+8)^2) delta^(-n-4) log(4rD) loglog(4rD)` | `C_2(n) <= e^(3(n+8)^2)` | met |
| a union of proper subspaces defined over E | fewer than `e^(48n) C_2(n)` subspaces over Q | met |

Minor findings:

- **(i) The definitions page was not supplied.** The theorem page defers the norms to it. I took "Euclidean at inf, maximum at the finite places" from section 7's paraphrase and the page's own naming, "absolute Euclidean height". I could not confirm it from the read set.
- **(ii) The condition is the preprint statement.** Section 7 discloses that the statement was not compared with the journal edition, but its opening sentence cites the 2002 journal paper. The conclusion is robust to the one variant the page records (S24).
- **(iii) 7.2 does not restate the choice of k.** Its estimate `ln U_0 <= 3k` needs `k >= ln U_*` from section 5. "The thresholds and windows are defined as before" covers U_* but not k. Read with section 5, the argument is complete.

**F7. Section 9 has two imprecisions.** Neither is used by the proof.

- For the hops to increase under depths `sqrt h`, the requirement is `sqrt(U') > (5/2) 16^(k+1) U`, that is `U' > (25/4) 16^(2k+2) U^2`. The page writes `U' > (25/4) 16^(2k+2)`. That is a weaker necessary condition, so "that needs" stays true, and so does "not even two scales fit" (S28).
- The closing sentence, "the method needs depths of order at least h / ln ln h", is a heuristic about an informally defined method. It is plausible, because the scales must reach `ln ln U` of order k, but it is not proved. It should be read as a remark.

**F8. Section 6 and section 8 are correct.**

- Section 6 uses the letter c both for the constant and for anchors. This is cosmetic.
- Section 8:
  - the `5x+1` and `3x-1` coordinate changes are exact;
  - `5^3 > 2^5` makes both the toll budget and the coefficient of (P5) fail;
  - the 3x-1 map has the cycle 5, 7, 10;
  - the residue-9 map from `y = 3` gives `y_(2j) = 3 * 2^j` and `y_(2j+1) = 9 * 2^j`, with pd exactly at even times and `a/h -> 1`.

  I checked the residue map by iterating in y-coordinates, a different route from the evidence, which iterates on x (S26).

**F9. The evidence runs and can fail.** One leg checks only constants.

- Reran: both modes pass all 18 checks.
- Failing inputs for each leg:
  - **D legs** fail on any orbit that violates a lemma, or on a pd routine that compares wrongly. My data show the exit rule within 2% of equality, and `G >= d'` in 20980 of 34966 cases, so a sharper constant would fail.
  - **S and F legs** fail if a page constant or exponent changes. For example, 10^6 in place of 10^7 makes the hop-bounds leg fail, since 500 < 1600. The "remark" leg is two-sided: it asserts failure at k = 1.
  - **X legs** fail if a closed form or a conjugacy were wrong.
- "S hop bounds" checks only fixed constants, so it checks the page's arithmetic rather than the mathematics.
- The D part skips pd exits that are themselves pd (166489 in the full run). This is correct, since H1 excludes them late.
- The evidence page's statement of what is not checked is accurate.

**F10. Abstract model.** The facts derived in section 2, together with the hypothesis, are consistent on a non-integer model (part (d), Attack C). No step of the count fails on it. The contradiction is carried by L13493 alone. This is the intended dependency structure, not a defect.

## Section 7, verdict kept apart

Section 7 is not part of the claim. Its assertion survives my attacks:

- every number of its count is exact (F4);
- every item of Theorem 20.1 is met (F6);
- what it takes from L13493's proof page is correct.

It holds conditional on Theorem 20.1 as stated in the author preprint and recorded on the library page, with that page's norm definitions. The library page holds the theorem at read status "claims checked; proof not verified". The minor findings F6 (i) to (iii) remain. If a verdict word is wanted for this section alone: **refutation-failed**, conditional as stated. This has no bearing on the claim's verdict.

## Programs

The reruns in this review used:

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/<program>.py`

As filed, run from the repository root:

`PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/verify/refutation_review/<program>.py`

**Independent routes.**

- **Orbit lemmas.**
  - The author follows each orbit to 1 and 8 steps into the cycle {1, 2}, and takes a backward suffix maximum of the scores.
  - My route takes, for each time, a forward scan that stops at a bound proved from (F1): `3 bitlen(y_s) - 2s`. It never uses the cycle and extends the orbit as needed. It finds s* by a forward scan from e, and the next pd anchor by a separate direct search.
  - A wrong horizon or a fault in the suffix recurrence cannot reproduce in a stopping rule based on a proved bound. The identification of the next pd anchor is done two ways.
- **Inequalities.**
  - The author uses ball arithmetic at 256 bits for k up to 2000, with `3k` in place of `ln U_0`.
  - My route uses exact rationals with self-built brackets for e and ln, integer bit-length comparisons, exact counts at k = 3, 4, 5 and 10 and at beta = 4356 and 4624, and the algebraic reductions for k up to 10^30.
  - A precision or library fault in ball comparisons cannot affect exact integer and rational comparisons in the same way.

### pd_structure.py

```python
#!/usr/bin/env python3
"""Reviewer's independent check of (P1), (P2), (P4), (P5) on actual orbits.

Route. The future maximum M_t = max_{s >= t} B_s, with B_s = 3 v2(y_s) - 2s
and y_s = x_s + 1, is computed by a FORWARD scan from t with a certified
stopping rule, not by a backward suffix maximum down to the cycle {1, 2}.
For s' >= s the step fact log2 y_(s') <= log2 y_s + b (s' - s) with
2 - 3b > 0 gives B_(s') <= 3 log2 y_s - 2s < 3 bitlen(y_s) - 2s =: ub(s).
So once ub(s) <= R, the running maximum R of B over [t, s) is M_t, and no
later time attains it. The orbit is extended lazily; nothing assumes that
it reaches 1.

Orbits: odd starts 3..ODD_TOP; starts 2^m - 1 (depth m at time 0) for
m = 2..MERSENNE_TOP; random odd starts; and starts built from a prescribed
parity vector (deep odd runs separated by gaps that contain other odd runs,
each gap shorter than 3/2 of the next deep run), realized exactly by the
residue-class construction T^t(x + 2^t) = T^t(x) + 3^(o_t).

Checked, at every time t before the orbit first reaches 1:
  P1  the scan terminates, and the last maximiser of B on [t, oo) is pd;
  P2  a pd time c + i (0 <= i < a_c) in the run of an anchor c makes c pd;
  P4  for every pd anchor c whose exit e = c + a_c is not pd, the least
      s* >= e with B_(s*) = M_e is > e, odd, an anchor, pd, equals the next
      pd anchor found by direct search, and 2 (s* - e) < 3 a_(s*);
  P5  2^(a_c + G) y_(s*) <= 3^(a_c + G) y_c and y_(s*) < y_c^16.
It also counts the pd exits that have other (non-pd) anchors strictly
between e and s*, so that the case "other runs between" is seen to occur,
and records how near the exit rule comes to equality (largest 2G / 3d',
times 1000, floored) and how often G >= d', so that the leg is seen to be
able to fail under a sharper constant.
"""

import random
import sys

ODD_TOP = 4001
MERSENNE_TOP = 80
RANDOM_COUNT = 100
RANDOM_BITS = (48, 200)
PARITY_COUNT = 12
SEED = 20261129


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def v2(n: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


class Orbit:
    """An orbit with lazily extended arrays and memoised forward scans."""

    def __init__(self, x0: int) -> None:
        self.xs = [x0]
        self.a = [v2(x0 + 1)]
        self.score = [3 * self.a[0]]
        self.ub = [3 * (x0 + 1).bit_length()]
        self.memo: dict[int, tuple[int, int, int]] = {}

    def extend_to(self, length: int) -> None:
        while len(self.xs) < length:
            s = len(self.xs)
            x = step(self.xs[-1])
            self.xs.append(x)
            d = v2(x + 1)
            self.a.append(d)
            self.score.append(3 * d - 2 * s)
            self.ub.append(3 * (x + 1).bit_length() - 2 * s)

    def scan(self, t: int) -> tuple[int, int, int]:
        """Return (M_t, first maximiser, last maximiser) by forward scan."""
        if t in self.memo:
            return self.memo[t]
        best = None
        first = last = t
        s = t
        while True:
            if s >= len(self.xs):
                self.extend_to(2 * len(self.xs) + 64)
            if best is not None and self.ub[s] <= best:
                break
            value = self.score[s]
            if best is None or value > best:
                best, first, last = value, s, s
            elif value == best:
                last = s
            s += 1
        self.memo[t] = (best, first, last)
        return self.memo[t]

    def pd(self, t: int) -> bool:
        return self.scan(t)[1] == t

    def is_anchor(self, t: int) -> bool:
        self.extend_to(t + 1)
        return bool(self.xs[t] & 1) and (t == 0 or self.xs[t - 1] % 2 == 0)


def realize(parities: list[int]) -> int:
    """Return the x in [0, 2^L) whose first L parities are the given ones."""
    x = v = odd = 0
    for t, bit in enumerate(parities):
        if (v & 1) != bit:
            x += 1 << t
            v += 3 ** odd
        if v & 1:
            odd += 1
        v = step(v)
    return x


def parity_vector(rng: random.Random) -> list[int]:
    """Deep odd runs d_i with gaps G_i, 1 <= G_i, 2 G_i < 3 d_(i+1)."""
    depths = [rng.randint(8, 16)]
    while sum(depths) < 250:
        depths.append(int(depths[-1] * rng.uniform(1.0, 1.6)) + rng.randint(0, 3))
    bits: list[int] = []
    for d, d_next in zip(depths, depths[1:]):
        bits += [1] * d
        gap = rng.randint(1, max(1, (3 * d_next - 1) // 2))
        middle = [int(rng.random() < 0.55) for _ in range(max(0, gap - 2))]
        bits += [0] + middle + ([0] if gap >= 2 else [])
    bits += [1] * depths[-1] + [0]
    return bits


def check_orbit(x0: int, tally: dict[str, int]) -> None:
    orbit = Orbit(x0)
    end = 0
    while True:
        orbit.extend_to(end + 1)
        if orbit.xs[end] == 1:
            break
        end += 1
    end += 1
    for t in range(end):
        _, _, last = orbit.scan(t)
        tally["P1 times"] += 1
        tally["P1 fail"] += not orbit.pd(last)
    anchors = [c for c in range(end) if orbit.is_anchor(c)]
    pd_anchor_list = []
    for c in anchors:
        tally["anchors"] += 1
        inside = any(orbit.pd(c + i) for i in range(orbit.a[c]))
        tally["P2 fail"] += inside and not orbit.pd(c)
        if orbit.pd(c):
            pd_anchor_list.append(c)
    for c in pd_anchor_list:
        e = c + orbit.a[c]
        if orbit.pd(e):
            tally["pd exits (skipped)"] += 1
            continue
        tally["P4 cases"] += 1
        m_e, star, _ = orbit.scan(e)
        orbit.extend_to(star + 2)
        ok = star > e and orbit.xs[star] & 1 and orbit.is_anchor(star) and orbit.pd(star)
        # next pd anchor after c by direct search, independent of s*
        nxt = c + 1
        while not (orbit.is_anchor(nxt) and orbit.pd(nxt)):
            nxt += 1
        ok = ok and nxt == star
        between = sum(1 for r in range(e + 1, star) if orbit.is_anchor(r))
        if between:
            tally["P4 cases with other runs between"] += 1
            tally["most other runs between"] = max(tally["most other runs between"], between)
        gap = star - e
        ok = ok and 2 * gap < 3 * orbit.a[star]
        tally["P4 fail"] += not ok
        # sharpness of the exit rule: cases with G >= d' (so 2G < 2d' would fail)
        tally["P4 cases with G >= d' (a rule 2G < 2d' would fail)"] += gap >= orbit.a[star]
        worst = tally["largest 2G / 3d' seen (x1000)"]
        tally["largest 2G / 3d' seen (x1000)"] = max(worst, 2000 * gap // (3 * orbit.a[star]))
        y, y2 = orbit.xs[c] + 1, orbit.xs[star] + 1
        span = orbit.a[c] + gap
        tally["P5 fail"] += not ((y2 << span) <= 3 ** span * y and y2 < y ** 16)
        tally["largest bitlen ratio h'/h seen (x1000)"] = max(
            tally["largest bitlen ratio h'/h seen (x1000)"],
            1000 * y2.bit_length() // y.bit_length())


def main() -> int:
    rng = random.Random(SEED)
    tally: dict[str, int] = {key: 0 for key in (
        "orbits", "P1 times", "P1 fail", "anchors", "P2 fail", "P4 cases", "P4 fail",
        "P5 fail", "pd exits (skipped)", "P4 cases with other runs between",
        "most other runs between", "P4 cases with G >= d' (a rule 2G < 2d' would fail)",
        "largest 2G / 3d' seen (x1000)", "largest bitlen ratio h'/h seen (x1000)")}
    starts = list(range(3, ODD_TOP + 1, 2))
    starts += [(1 << m) - 1 for m in range(2, MERSENNE_TOP + 1)]
    starts += [rng.getrandbits(rng.randint(*RANDOM_BITS)) | 1 for _ in range(RANDOM_COUNT)]
    built = 0
    for _ in range(PARITY_COUNT):
        bits = parity_vector(rng)
        x0 = realize(bits)
        # confirm the realized orbit follows the prescribed parities
        x, good = x0, x0 > 0
        for bit in bits:
            good = good and (x & 1) == bit
            x = step(x)
        built += good
        starts.append(x0)
    for x0 in starts:
        tally["orbits"] += 1
        check_orbit(x0, tally)
    for key, value in tally.items():
        print(f"  {key}: {value}")
    print(f"  parity-vector starts realized exactly: {built}/{PARITY_COUNT}")
    failures = tally["P1 fail"] + tally["P2 fail"] + tally["P4 fail"] + tally["P5 fail"]
    exercised = tally["P4 cases with other runs between"] > 0 and built == PARITY_COUNT
    print("PASS" if failures == 0 and exercised else "FAIL")
    return 0 if failures == 0 and exercised else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on:

```text
  orbits: 2191
  P1 times: 235698
  P1 fail: 0
  anchors: 59226
  P2 fail: 0
  P4 cases: 34966
  P4 fail: 0
  P5 fail: 0
  pd exits (skipped): 17588
  P4 cases with other runs between: 3874
  most other runs between: 33
  P4 cases with G >= d' (a rule 2G < 2d' would fail): 20980
  largest 2G / 3d' seen (x1000): 981
  largest bitlen ratio h'/h seen (x1000): 1562
  parity-vector starts realized exactly: 12/12
PASS
```

### exact_inequalities.py

```python
#!/usr/bin/env python3
"""Reviewer's exact recomputation of every numerical inequality of L13494.

Route. Only Python integers and fractions.Fraction. Real constants are
enclosed by rational brackets built here: e by its Taylor partial sum with
the tail bound 1/(N! N); ln by 2 atanh((x-1)/(x+1)) after reduction by
powers of 2, with the series tail bounded by |z|^(2N+3)/((2N+3)(1-z^2)),
each bracket rounded outward to 200 fractional bits; log2 of integers by
bit lengths and integer powers. No ball arithmetic and
no floating point decides any check. Each check prints its label and
result; the exit status is 0 only if every check holds.

Checks are grouped by the proof page's sections. The section 5 and 7.2
counts are done exactly at the smallest k the proof admits (k = 3) and at
k = 4, 5, 10, and for large k (up to 10^30) through the proof's reduction
to e^(beta) >= 13k and ln rho <= 10k, each verified exactly.
"""

import sys
from fractions import Fraction as Q

FAILS: list[str] = []


def check(label: str, ok: bool) -> None:
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILS.append(label)


# ---------- rational brackets ----------

def e_bracket(terms: int = 40) -> tuple[Q, Q]:
    total, fact = Q(0), 1
    for i in range(terms + 1):
        if i:
            fact *= i
        total += Q(1, fact)
    return total, total + Q(1, fact * terms)


E_LO, E_HI = e_bracket()


BITS = 200


def outward(lo: Q, hi: Q) -> tuple[Q, Q]:
    """Round a bracket outward to dyadic rationals with BITS fractional bits."""
    scale = 1 << BITS
    lo_num = (lo.numerator * scale) // lo.denominator
    hi_num = -((-hi.numerator * scale) // hi.denominator)
    return Q(lo_num, scale), Q(hi_num, scale)


def atanh_bracket(z: Q, terms: int = 60) -> tuple[Q, Q]:
    assert abs(z) < 1
    total, power, z2 = Q(0), z, z * z
    for i in range(terms + 1):
        total += power / (2 * i + 1)
        power *= z2
    tail = abs(power) / ((2 * terms + 3) * (1 - z2))
    return outward(*((total, total + tail) if z >= 0 else (total - tail, total)))


LN2_LO, LN2_HI = (2 * v for v in atanh_bracket(Q(1, 3)))


def ln_bracket(x: Q) -> tuple[Q, Q]:
    """Return rationals lo <= ln x <= hi for rational x > 0."""
    x = Q(x)
    assert x > 0
    m = x.numerator.bit_length() - x.denominator.bit_length()
    r = x / Q(2) ** m
    while r > Q(4, 3):
        m, r = m + 1, r / 2
    while r < Q(2, 3):
        m, r = m - 1, r * 2
    lo, hi = (2 * v for v in atanh_bracket((r - 1) / (r + 1)))
    if m >= 0:
        return m * LN2_LO + lo, m * LN2_HI + hi
    return m * LN2_HI + lo, m * LN2_LO + hi


def ln_of_bracket(lo: Q, hi: Q) -> tuple[Q, Q]:
    lo, hi = outward(lo, hi)
    return ln_bracket(lo)[0], ln_bracket(hi)[1]


def log2_int_upper_times(base: int, power: int) -> int:
    """Return an integer strictly above power * log2(base)."""
    return (base ** power).bit_length()


# ---------- section 1 and 2 ----------

def section_2() -> None:
    check("S1 3^5 = 243 < 256 = 2^8, so alpha < 8/5 and b < 3/5", 3 ** 5 < 2 ** 8)
    check("S2 3^3 < 2^5, so alpha < 5/3 and 2 - 3b = 5 - 3 alpha > 0", 3 ** 3 < 2 ** 5)
    b_hi = Q(3, 5)
    check("S3 with b < 3/5: 1 - 3b/2 > 1/10 and 1 + b < 8/5, and (8/5)/(1/10) = 16",
          1 - Q(3, 2) * b_hi == Q(1, 10) and 1 + b_hi == Q(8, 5)
          and Q(8, 5) / Q(1, 10) == 16)
    # alpha bracket from integer powers: 2^158496 < 3^100000 < 2^158497
    lo, hi = Q(158496, 100000), Q(158497, 100000)
    ok = 2 ** 158496 < 3 ** 100000 < 2 ** 158497
    b_lo, b_hi2 = lo - 1, hi - 1
    ratio_hi = (1 + b_hi2) / (1 - Q(3, 2) * b_hi2)
    ratio_lo = (1 + b_lo) / (1 - Q(3, 2) * b_lo)
    check(f"S3' the true constant (1+b)/(1-3b/2) lies in ({float(ratio_lo):.4f},"
          f" {float(ratio_hi):.4f}), below 16", ok and ratio_hi < 16)


# ---------- section 4 ----------

def third(constant: int, k: int) -> bool | None:
    """Decide constant k^3 >= 1000 (k+1) log2(2k+2) exactly, or None."""
    upper = log2_int_upper_times(2 * k + 2, k + 1)          # > (k+1) log2(2k+2)
    if constant * k ** 3 >= 1000 * upper:
        return True
    lower = upper - 1                                         # <= (k+1) log2(2k+2)
    if constant * k ** 3 < 1000 * lower:
        return False
    return None


def section_4() -> None:
    check("S5 10^7 / 2000 = 5000 exactly, 5000 > 1600 = 100 * 16, so N > 100 h_(c_0)",
          Q(10 ** 7, 2000) == 5000 and 5000 > 100 * 16)
    top = 3000
    third_ok = all(third(5000, k) is True for k in range(1, top + 1))
    power_ok = all(2 * k + 2 <= 2 ** (k + 1) for k in range(1, top + 1))
    chain_ok = all((k + 1) ** 2 <= 4 * k * k and 4000 * k * k <= 5000 * k ** 3
                   for k in range(1, top + 1))
    check(f"S6 5000 k^3 >= 1000 (k+1) log2(2k+2), k = 1..{top}, exactly; and the"
          f" proof's chain 2k+2 <= 2^(k+1), (k+1)^2 <= 4k^2, 4000k^2 <= 5000k^3",
          third_ok and power_ok and chain_ok)
    # tightest case of the proof's chain at k = 1: (k+1)^2 = 4 = 4 k^2
    check("S6' the chain is tight at k = 1: 2k+2 = 2^(k+1) and (k+1)^2 = 4k^2",
          2 * 1 + 2 == 2 ** 2 and (1 + 1) ** 2 == 4)
    # the two hop bounds of (7) are compatible only when k 16^(k+1) > 2000
    check("S7 (7) is vacuous at k = 1: 5000U/k < (5/2)16^(k+1)U needs k 16^(k+1) > 2000;"
          " 1 * 256 <= 2000, but 2 * 4096 > 2000",
          1 * 16 ** 2 <= 2000 and 2 * 16 ** 3 > 2000)
    check("S8 scale ratio: 5000 16^(k+2) > (5/2) 16^(k+1), i.e. 5000 * 16 > 5/2;"
          " margin factor exactly 32000", Q(5000 * 16) / Q(5, 2) == 32000)


# ---------- section 5 ----------

def ln_rho_bracket(k: int) -> tuple[Q, Q]:
    return ln_bracket(Q(k * 16 ** (k + 2)))


def count_exact(k: int, beta: int) -> bool:
    """Decide (e^(2 beta) - 3k)/ln(k 16^(k+2)) > e^beta exactly (rationals)."""
    _, ln_rho_hi = ln_rho_bracket(k)
    low = E_LO ** (2 * beta) - 3 * k
    high = E_HI ** beta * ln_rho_hi
    return low > high


def section_5() -> None:
    check("S9a proof's route to ln rho < 10k: 16 < e^3 (ln 16 < 3), ln k < k,"
          " 4k + 6 <= 10k for k >= 1", E_LO ** 3 > 16)
    e10 = E_LO ** 10 > 2 ** 14
    top = 10 ** 4
    route_b = all(k.bit_length() <= 10 * k - 8 for k in range(1, top + 1))
    check(f"S9b reviewer's route: e^10 > 2^14 and k 2^(4k+8) <= 2^(14k) (k <= 2^(10k-8)),"
          f" k = 1..{top}; for all k since 10k - 8 >= 2k >= log2 k", e10 and route_b)
    for k in (1, 3, 50):
        lo, hi = ln_rho_bracket(k)
        check(f"S9c ln rho at k = {k} lies in [{float(lo):.6f}, {float(hi):.6f}],"
              f" below 10k = {10 * k}", hi < 10 * k)
    check("S10 e^1000 > 13 (so e^(1000k) > 13k for k >= 1, as e^(1000k)/k increases)",
          E_LO ** 1000 > 13)
    for k in (3, 4, 5, 10):
        check(f"S11 exact count at k = {k}: (e^({2000 * k}) - 3k)/ln(k 16^(k+2))"
              f" > e^({1000 * k}), so J + 1 > e^(1000k)", count_exact(k, 1000 * k))
    # large k: the proof's reduction. With X = e^(1000k) >= 13k and ln rho <= 10k,
    # X^2 - 3k - X ln rho >= X (X - 10k) - 3k >= 13k * 3k - 3k > 0.
    ok = True
    for k in (10 ** 3, 10 ** 6, 10 ** 12, 10 ** 30):
        ok = ok and (13 * k).bit_length() <= 1000 * k             # 2^(1000k) > 13k
        ok = ok and k.bit_length() <= 10 * k - 8                  # ln rho <= 10k
        ok = ok and 13 * k * (13 * k - 10 * k) - 3 * k > 0         # X(X - 10k) - 3k > 0 at X = 13k
    check("S11' large k (10^3, 10^6, 10^12, 10^30): e^(1000k) >= 2^(1000k) > 13k and"
          " ln rho <= 10k, and the reduction X(X - 10k) - 3k > 0 for X >= 13k", ok)


# ---------- section 6 ----------

def section_6() -> None:
    c = Q(32 * 10 ** 5)
    check("S12 c = 3.2e6: c/2000 = 1600 exactly, so N > 1600U > 100 h_(c_0)",
          c / 2000 == 1600)
    check("S13 scale comparison c 16^(k+2)/2000 > (5/2)16^(k+1) iff c > 312.5;"
          " threshold exactly 312.5", Q(5, 2) * 2000 / 16 == Q(625, 2))
    top = 3000
    ok = all(third(1600, k) is True for k in range(2, top + 1))
    check(f"S14 1600 k^3 >= 1000 (k+1) log2(2k+2) for k = 2..{top} exactly,"
          f" and false at k = 1 (1600 < 4000)", ok and third(1600, 1) is False)
    check("S14' proof's chain: (k+1)^2 <= (9/4)k^2 and 2250 <= 1600k for k >= 2",
          all(4 * (k + 1) ** 2 <= 9 * k * k and 2250 <= 1600 * k for k in range(2, top + 1)))


# ---------- section 7 ----------

def ln_c2_upper(n: int) -> Q:
    """Rational upper bound for ln C_2(n), C_2 = 2^(3(n+8)^2) 200^(n+4) ln(4(n+1)) lnln(4(n+1))."""
    l1_lo, l1_hi = ln_bracket(Q(4 * (n + 1)))
    l2_lo, l2_hi = ln_of_bracket(l1_lo, l1_hi)     # lnln(4(n+1)) > 0 as 4(n+1) > e
    assert l2_lo > 0
    l3_lo, l3_hi = ln_of_bracket(l2_lo, l2_hi)     # lnlnln, may be negative
    _, ln200_hi = ln_bracket(Q(200))
    return 3 * (n + 8) ** 2 * LN2_HI + (n + 4) * ln200_hi + l2_hi + l3_hi


def section_7() -> None:
    check("S15 3 ln 2 < 2.1 (8^10 < e^21) and ln 200 < 5.3 (200^10 < e^53)",
          8 ** 10 < E_LO ** 21 and 200 ** 10 < E_LO ** 53)
    margin = E_LO ** 53 / 200 ** 10
    check(f"S15' the ln 200 < 5.3 margin is thin: e^53/200^10 in ({float(margin):.5f}, ...)",
          margin > 1)
    check("S16 (n+8)^2 - 16(n+4) = n^2 (n = 0..1000) and 13.3 <= 0.9 * 16",
          all((n + 8) ** 2 - 16 * (n + 4) == n * n for n in range(1001))
          and Q(133, 10) <= Q(9, 10) * 16)
    top_n = 80
    worst = None
    ok = True
    for n in range(2, top_n + 1):
        up = ln_c2_upper(n)
        ok = ok and up < 3 * (n + 8) ** 2
        gap = 3 * (n + 8) ** 2 - up
        worst = gap if worst is None or gap < worst else worst
    check(f"S17 ln C_2(n) < 3(n+8)^2 directly, n = 2..{top_n}; smallest margin"
          f" {float(worst):.2f}", ok)
    check("S17' at n = 2 (the smallest dimension): ln C_2(2) < "
          f"{float(ln_c2_upper(2)):.3f} < 300", ln_c2_upper(2) < 300)
    top = 3000
    ok = all(k * k + 138 * k + 3309 > k - 1 and
             4 * (k + 30) ** 2 - 3 * (k + 9) ** 2 - 48 * (k + 1) == k * k + 138 * k + 3309
             for k in range(1, top + 1))
    check(f"S18 4(k+30)^2 - 3(k+9)^2 - 48(k+1) = k^2 + 138k + 3309 > k - 1 >= ln k,"
          f" k = 1..{top}", ok)
    check("S18' proof's own route: ln k + 48k + 48 <= 49k + 48 <= (k+30)^2 and"
          " 3(k+9)^2 <= 3(k+30)^2, k = 1..3000",
          all(49 * k + 48 <= (k + 30) ** 2 for k in range(1, top + 1)))
    check("S19 cutoff (20.11): (2n)^(1000n) > n^(400n+1), i.e. 1000n log2(2n) - log2 n"
          " > 400 n log2 n, and n^(800n) >= n (H_2 > n^(400n) >= sqrt n), n = 2..40",
          all((2 * n) ** (1000 * n) > n ** (400 * n + 1) and n ** (800 * n) >= n
              for n in range(2, 41)))
    ok = all(8 * (k + 30) ** 2 <= 7744 * k * k for k in range(1, top + 1))
    check(f"S20 sqrt(8)(k+30) <= 88k iff 8(k+30)^2 <= 7744k^2, k = 1..{top};"
          f" at k = 1: 7688 <= 7744; 7736k^2 - 480k - 7200 increases for k >= 1",
          ok and 8 * 31 ** 2 == 7688)
    check("S21 150000/88 > 1704 > 1600 and 1704 * 16 > 5/2",
          Q(150000, 88) > 1704 > 1600 and 1704 * 16 > Q(5, 2))
    check("S21' and 150000/88 > 1600 needs only c_2 > 140800",
          Q(140800, 88) == 1600)
    ok = all(third(1704, k) is True for k in range(2, top + 1))
    check(f"S22 1704 k^3 >= 1000 (k+1) log2(2k+2), k = 2..{top}", ok)
    for k in (3, 4):
        beta = 4 * (k + 30) ** 2
        check(f"S23 exact count at k = {k}, beta = {beta}: (e^(2 beta) - 3k)/ln rho"
              f" > e^beta", count_exact(k, beta))
    ok = True
    for k in (10, 10 ** 3, 10 ** 6, 10 ** 12):
        beta = 4 * (k + 30) ** 2
        ok = ok and (13 * k).bit_length() <= beta and k.bit_length() <= 10 * k - 8
    check("S23' large k: e^beta >= 2^beta > 13k and ln rho <= 10k (k = 10..10^12)", ok)
    # robustness: the 2013 paper's comparison constant 2^(3(n+9)^2)
    ok = all((n + 9) ** 2 - 16 * (n + 4) == n * n + 2 * n + 17 for n in range(1001))
    ok = ok and all(4 * (k + 30) ** 2 - 3 * (k + 10) ** 2 - 48 * (k + 1) > k - 1
                    for k in range(1, top + 1))
    check("S24 robustness: with 2^(3(n+9)^2) in place of 2^(3(n+8)^2) the count is"
          " <= e^(3(n+9)^2) and M < exp(4(k+30)^2) still holds", ok)


# ---------- section 8 and 9 ----------

def sections_8_9() -> None:
    check("S25 5^3 > 2^5, so (3/5) log2 5 > 1 and 5 - 3 log2 5 < 0", 5 ** 3 > 2 ** 5)
    # residue map iterated in y-coordinates (not x), 600 steps from y = 3
    y, ys = 3, [3]
    for _ in range(600):
        if y % 9 == 0:
            y = 2 * y // 3
        elif y % 3 == 0:
            y = 3 * y
        ys.append(y)
    closed = all(ys[2 * j] == 3 * 2 ** j and ys[2 * j + 1] == 9 * 2 ** j for j in range(300))
    on_x = all((2 * (x + 1) // 3 - 1 == (2 * x - 1) // 3 and (2 * x - 1) % 3 == 0
                and (2 * x - 1) // 3 > 0) if (x + 1) % 9 == 0
               else (3 * (x + 1) - 1 == 3 * x + 2) if (x + 1) % 3 == 0 else True
               for x in range(1, 2000))
    check("S26 residue map from y = 3: y_(2j) = 3 2^j, y_(2j+1) = 9 2^j (j < 300);"
          " x-forms 3x + 2 and (2x - 1)/3", closed and on_x)
    check("S27 3x-1 map: 5 -> 7 -> 10 -> 5",
          (3 * 5 - 1) // 2 == 7 and (3 * 7 - 1) // 2 == 10 and 10 // 2 == 5)
    check("S28 section 9: (25/4) 16^(2k+2) > k^2 / 10^4 for k = 1..3000",
          all(Q(25, 4) * 16 ** (2 * k + 2) > Q(k * k, 10 ** 4) for k in range(1, 3001)))


def main() -> int:
    print(f"e in [{float(E_LO)!r}, {float(E_HI)!r}], ln 2 in"
          f" [{float(LN2_LO)!r}, {float(LN2_HI)!r}]")
    section_2()
    section_4()
    section_5()
    section_6()
    section_7()
    sections_8_9()
    print("ALL PASS" if not FAILS else f"{len(FAILS)} FAILED")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on:

```text
e in [2.718281828459045, 2.718281828459045], ln 2 in [0.6931471805599453, 0.6931471805599453]
  [ok] S1 3^5 = 243 < 256 = 2^8, so alpha < 8/5 and b < 3/5
  [ok] S2 3^3 < 2^5, so alpha < 5/3 and 2 - 3b = 5 - 3 alpha > 0
  [ok] S3 with b < 3/5: 1 - 3b/2 > 1/10 and 1 + b < 8/5, and (8/5)/(1/10) = 16
  [ok] S3' the true constant (1+b)/(1-3b/2) lies in (12.9321, 12.9338), below 16
  [ok] S5 10^7 / 2000 = 5000 exactly, 5000 > 1600 = 100 * 16, so N > 100 h_(c_0)
  [ok] S6 5000 k^3 >= 1000 (k+1) log2(2k+2), k = 1..3000, exactly; and the proof's chain 2k+2 <= 2^(k+1), (k+1)^2 <= 4k^2, 4000k^2 <= 5000k^3
  [ok] S6' the chain is tight at k = 1: 2k+2 = 2^(k+1) and (k+1)^2 = 4k^2
  [ok] S7 (7) is vacuous at k = 1: 5000U/k < (5/2)16^(k+1)U needs k 16^(k+1) > 2000; 1 * 256 <= 2000, but 2 * 4096 > 2000
  [ok] S8 scale ratio: 5000 16^(k+2) > (5/2) 16^(k+1), i.e. 5000 * 16 > 5/2; margin factor exactly 32000
  [ok] S9a proof's route to ln rho < 10k: 16 < e^3 (ln 16 < 3), ln k < k, 4k + 6 <= 10k for k >= 1
  [ok] S9b reviewer's route: e^10 > 2^14 and k 2^(4k+8) <= 2^(14k) (k <= 2^(10k-8)), k = 1..10000; for all k since 10k - 8 >= 2k >= log2 k
  [ok] S9c ln rho at k = 1 lies in [8.317766, 8.317766], below 10k = 10
  [ok] S9c ln rho at k = 3 lies in [14.961556, 14.961556], below 10k = 30
  [ok] S9c ln rho at k = 50 lies in [148.086637, 148.086637], below 10k = 500
  [ok] S10 e^1000 > 13 (so e^(1000k) > 13k for k >= 1, as e^(1000k)/k increases)
  [ok] S11 exact count at k = 3: (e^(6000) - 3k)/ln(k 16^(k+2)) > e^(3000), so J + 1 > e^(1000k)
  [ok] S11 exact count at k = 4: (e^(8000) - 3k)/ln(k 16^(k+2)) > e^(4000), so J + 1 > e^(1000k)
  [ok] S11 exact count at k = 5: (e^(10000) - 3k)/ln(k 16^(k+2)) > e^(5000), so J + 1 > e^(1000k)
  [ok] S11 exact count at k = 10: (e^(20000) - 3k)/ln(k 16^(k+2)) > e^(10000), so J + 1 > e^(1000k)
  [ok] S11' large k (10^3, 10^6, 10^12, 10^30): e^(1000k) >= 2^(1000k) > 13k and ln rho <= 10k, and the reduction X(X - 10k) - 3k > 0 for X >= 13k
  [ok] S12 c = 3.2e6: c/2000 = 1600 exactly, so N > 1600U > 100 h_(c_0)
  [ok] S13 scale comparison c 16^(k+2)/2000 > (5/2)16^(k+1) iff c > 312.5; threshold exactly 312.5
  [ok] S14 1600 k^3 >= 1000 (k+1) log2(2k+2) for k = 2..3000 exactly, and false at k = 1 (1600 < 4000)
  [ok] S14' proof's chain: (k+1)^2 <= (9/4)k^2 and 2250 <= 1600k for k >= 2
  [ok] S15 3 ln 2 < 2.1 (8^10 < e^21) and ln 200 < 5.3 (200^10 < e^53)
  [ok] S15' the ln 200 < 5.3 margin is thin: e^53/200^10 in (1.01697, ...)
  [ok] S16 (n+8)^2 - 16(n+4) = n^2 (n = 0..1000) and 13.3 <= 0.9 * 16
  [ok] S17 ln C_2(n) < 3(n+8)^2 directly, n = 2..80; smallest margin 59.45
  [ok] S17' at n = 2 (the smallest dimension): ln C_2(2) < 240.550 < 300
  [ok] S18 4(k+30)^2 - 3(k+9)^2 - 48(k+1) = k^2 + 138k + 3309 > k - 1 >= ln k, k = 1..3000
  [ok] S18' proof's own route: ln k + 48k + 48 <= 49k + 48 <= (k+30)^2 and 3(k+9)^2 <= 3(k+30)^2, k = 1..3000
  [ok] S19 cutoff (20.11): (2n)^(1000n) > n^(400n+1), i.e. 1000n log2(2n) - log2 n > 400 n log2 n, and n^(800n) >= n (H_2 > n^(400n) >= sqrt n), n = 2..40
  [ok] S20 sqrt(8)(k+30) <= 88k iff 8(k+30)^2 <= 7744k^2, k = 1..3000; at k = 1: 7688 <= 7744; 7736k^2 - 480k - 7200 increases for k >= 1
  [ok] S21 150000/88 > 1704 > 1600 and 1704 * 16 > 5/2
  [ok] S21' and 150000/88 > 1600 needs only c_2 > 140800
  [ok] S22 1704 k^3 >= 1000 (k+1) log2(2k+2), k = 2..3000
  [ok] S23 exact count at k = 3, beta = 4356: (e^(2 beta) - 3k)/ln rho > e^beta
  [ok] S23 exact count at k = 4, beta = 4624: (e^(2 beta) - 3k)/ln rho > e^beta
  [ok] S23' large k: e^beta >= 2^beta > 13k and ln rho <= 10k (k = 10..10^12)
  [ok] S24 robustness: with 2^(3(n+9)^2) in place of 2^(3(n+8)^2) the count is <= e^(3(n+9)^2) and M < exp(4(k+30)^2) still holds
  [ok] S25 5^3 > 2^5, so (3/5) log2 5 > 1 and 5 - 3 log2 5 < 0
  [ok] S26 residue map from y = 3: y_(2j) = 3 2^j, y_(2j+1) = 9 2^j (j < 300); x-forms 3x + 2 and (2x - 1)/3
  [ok] S27 3x-1 map: 5 -> 7 -> 10 -> 5
  [ok] S28 section 9: (25/4) 16^(2k+2) > k^2 / 10^4 for k = 1..3000
ALL PASS
```

### The frozen evidence, rerun

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g1_tower/L13494_pd_depth_lnln_rate/evidence/main.py` was run with and without `--quick`.

- **Full run.** 11500 orbits; 324989 pd exits that are not pd; 166489 pd exits that are themselves pd, skipped; largest bit-length ratio seen 1.429. Every S, F and X check printed `[ok]`. The run ended with "ALL CHECKS PASS (18 checks)".
- **Quick run.** 1150 orbits; 29477 non-pd exits; 15105 skipped. The run ended with "ALL CHECKS PASS (18 checks)", exit status 0.

## Verdict

**refutation-failed**

The claim L13494, exactly as its statement field reads, survives every attack commissioned and every attack I added. Its proof uses L13493 exactly as L13493's statement field states it, with every hypothesis met, and in a sound order (F1). Everything else in the proof is proved in the page and checks out (F2, F4). The claim is conditional on L13493 at its supplied standing (tier 1) and, through it, on Theorem 3.1 of Evertse and Ferretti (2013) as published. The statement field exposes that condition; the Statement section should carry the same sentence (F5).

Section 7, kept apart from this verdict, also survives. It is conditional on Theorem 20.1 of Evertse and Schlickewei as the library page states it, with the minor findings F6 (i) to (iii).

The findings F3 and F5 to F9 are presentation or coverage notes. None of them defeats a step of the proof.
