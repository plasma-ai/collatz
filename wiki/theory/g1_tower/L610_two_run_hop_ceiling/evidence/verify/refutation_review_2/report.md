---
name: theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/report
title: 'L610 Refutation Review: Two-Run Hop Ceiling'
desc: |
  Refutation-charge whole-claim review of L610 as frozen at
  2026-11-11T00:20:14Z, by a fresh-context reviewer (Claude Opus 5.5): three
  weakest steps re-derived (the two-face pinch, (3.1)-(3.2), (5.2)-(5.3)), a
  four-prong attack on (3.2), and three legs (interval certificates, a T-walk
  of 571,775 distinct hops, an audit of evidence notes); verdict
  refutation-failed, outright for (0.1)-(0.3), (1.2), (2.3) and the C->T
  lemma and, for the rest, as an implication from L591 (A.4), (C.2) and
  (C.3) as filed; four wording points and evidence findings E1-E6.
tags: []
sources: []
created: 2026-11-11T02:59:24Z
updated: 2026-11-11T02:59:24Z
---

# L610 Refutation Review: Two-Run Hop Ceiling

## Subject

- **Reviewer.** The reviewer, working under a whole-claim refutation charge. I am a fresh-context session (Claude Opus 5.5). I was isolated from the author, from anyone who built the subject, and from any earlier review of it. I worked only from the assignment and the extraction it names.
- **Frozen subject.** The files listed below, as frozen on 2026-11-11 (as they stood at 00:20:14Z). I read the extraction prepared for this review. All 14 extracted files match the sizes and blob ids in its manifest. I checked this by recomputing them; no id is copied here.
  - `wiki/theory/g1_tower/L610_two_run_hop_ceiling/_index.md` (the `id:` line and the `statement:` field)
  - `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index.md` (cut as the assignment states)
  - `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/main.py`
  - `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/resolve_recheck.py`
  - `wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence/two_run_sweep.py`
  - premises (statement fields): `wiki/theory/wall/foundations/L29_divergence_dichotomy/_index.md`, `wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md`, `wiki/theory/g1_tower/L379_break_rewrite_dissolved/_index.md`, `wiki/theory/g1_tower/L591_linear_forms_import_row/_index.md`
  - positioning rows (statement fields): `wiki/theory/g1_tower/L579_bounded_recycling_exclusion/_index.md`, `wiki/theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index.md`, `wiki/theory/g1_tower/L595_pd_pair_three_log_exclusion/_index.md`, `wiki/theory/g1_tower/L597_saturated_flat_family/_index.md`
  - `wiki/standing.md` (header and the eight rows)
- **Date of examination.** 2026-11-11 (UTC).
- **Claim scope and convention.** The whole `statement:` field of L610:
  - the Conventions paragraph;
  - sections 0-5, with their proofs and every consequence sentence;
  - the section 6 Scope, with its closing sentence;
  - the three evidence programs and the reproducibility notes that they and the evidence index make.

  The conventions are as follows. `log` is the natural logarithm. `lambda_M` is `log max(M,2)`. The constants `C_A, K, A_2, delta, P` are copied source-literally from L591. The map is the shortcut map T (`[map: T]`), on the plus lane. The hop and anchor convention is L379's.

- **Independent reasoning.** The derivations are in parts (c) and (d) and in the sentence audit. The code is in this folder, together with its outputs:
  - `envelope_certificates.py` checks the numeric claims of sections 3 and 5. Output: `envelope_certificates.out`, 39/39 PASS.
  - `hop_bruteforce.py` checks the exact displays and the C->T lemma on real orbits. Output: `hop_bruteforce.out`, 10/10 PASS.
  - `evidence_notes_check.py` checks four reproducibility notes and harness legs of the evidence. Output: `evidence_notes_check.out`, 5/5 PASS.

  Rerun from this folder at nice 10. Each program exits 1 on any failure.

  ```sh
  nice -n 10 python3 envelope_certificates.py
  nice -n 10 python3 hop_bruteforce.py            # optional SEED_MAX, default 1000000
  nice -n 10 python3 -B evidence_notes_check.py \
      ../subject/wiki/theory/g1_tower/L610_two_run_hop_ceiling/evidence
  ```

  Once filed under `evidence/verify/refutation_review_2/`, the last program takes `../..` as its argument. The programs use only the standard library. Every decision is an exact comparison of `int` or `fractions.Fraction` values.

## Independence

- **Separation from authorship.** I had no contact with the author, the commissioner's notes, or any other review, grade or verification record. My only inputs were the assignment and the extraction under `subject/` in the commissioning folder (not filed).
- **Material I read.**
  - `assignment.md`.
  - All 14 files of the extraction, including `MANIFEST.tsv`, which I used for the integrity check.
  - One repository read: the section 6 standing command, which printed only the rows of L29, L328, L379, L579, L580, L591, L595 and L597 from the default branch.

  I read no other repository content, no other workspace content, and nothing on the web. I ran no searches.

- **Frozen subject unchanged.** The extraction matches its manifest byte for byte, as stated in the Subject block. I never wrote inside `subject/`. I ran the evidence on a copy in a scratch folder outside the repository. My `evidence_notes_check.py` imports the evidence read-only with bytecode writing disabled. After the runs, `subject/` contained no `__pycache__` and no `output/`.
- **Exposure.**
  - No excluded material reached me.
  - The session's standing context carried the organization's generic agent instructions on coding, writing and git conventions. They contain nothing about L610, its premises or any review.
  - The subject's own text mentions "the scout", "the plan", "the earlier probe scripts and the independent audit scripts" and "the gaps the earlier checks found". These phrases are inside `resolve_recheck.py`, `two_run_sweep.py`, `main.py` and the evidence index. They carry no content of those earlier checks beyond what the subject shows.
  - The direction and strength of my attacks came from the statement and from the checklist.

## (a) Restatement

All quantities are positive integers unless stated otherwise. Write `x = 2^d m - 1` for a plus-lane anchor of a positive T-orbit, in L379's sense. That is, an anchor is an odd orbit value whose predecessor is even, or the first odd value of the orbit. Here `d = v_2(x+1) >= 1` and `m` is odd. A *hop* applies the odd branch `d` times, to reach `3^d m - 1`, and then halves `g = v_2(3^d m - 1) >= 1` times, to reach the next anchor `x' = 2^{d'} m' - 1`. Put `A = d' + g`. A hop is *bounded-bank at level M* when `m <= M` and `m' <= M`.

**Unconditional parts** (no L591 input):

1. (0.1) For every hop, `m' 2^A = 3^d m + 2^g - 1`.
2. (0.2) For `f = m' 2^A/(3^d m)`, `0 < log f = A log 2 - d log 3 - log(m/m') < 2^g/(3^d m)`, and `f < 2`.
3. (0.3) The binary expansion of `3^d m` is the bits of `m' - 1`, then `d'` ones, then `g - 1` zeros, then a final `1`. It therefore has at most `floor(log_2 m') + 4` maximal runs.
4. (1.2) If `m <= M`, then `max(d, A) < 2d + 2 + lambda_M/log 2 =: B_M(d)`.
5. (2.3) If `m = m'`, then L328 gives `d log 3 < g log 2 + log(360/log 2) + (133/10) log d`.
6. The C->T lemma. The T-orbit is the charter orbit with each value `3t+1` that follows an odd `t` deleted. Unboundedness of the two orbits is equivalent. On an unbounded positive T-orbit the values tend to infinity and are pairwise distinct (this uses L29(i)), and so are the anchors.

**Conditional parts.** These hold if L591(A.4), (C.2) and (C.3) hold as filed, together with L328.

1. (1.1) Every hop with `m <= M` has `g <= G_M(d)`.
2. Every bounded-bank hop at level `M` satisfies `d log 3 < R_M(d)`, with `R_M` as in (2.1). On the face `m != m'` this rests on (2.2).
3. (3.1) Every bounded-bank hop satisfies `d <= Psi_0(M) = floor(4 c_M (11 + log lambda_M + log c_M)^2)`, for every `M`, where `c_M = 2 lambda_M (A_2 log 2 + K)/log 3`.
4. (3.2) For every `M <= 10^100`, `d <= 9.4*10^13 lambda_M`.
5. Section 3(c). Each stage `Psi_{k+1} = R_M(Psi_k)/log 3` is again a ceiling. At the tested conductors from `M = 1` to `M = 10^100`, the iteration comes within a factor 2 of the envelope's crossover within eight rounds.
6. (4.1)-(4.2). On an unbounded positive T-orbit, at most `ceil(M/2)*Psi_0(M)` hops are ever bounded-bank at level `M`. Every bounded-bank source anchor satisfies `x < 2^{Psi_0(M)} M`.
7. (5.2). Fix `M' >= 1`. Every hop with `m' <= M'` and `m != m'` satisfies `log m >= F_{M'}(d)`.
8. (5.3). On `1 <= d <= 10^100`, `log m >= d/(2.4*10^12 log(6ed)) - lambda' - 1`.
9. The section 5 cap. On `d <= 21300 log H_m`, `g <= 22845 log H_m`.

**Numeric and positioning sentences:**

- `K/(A_2 log 2) > 1.6*10^10`.
- `eps(d) < 1.4*10^-8` on `d <= 10^100`.
- The (C.2) threshold `exp(10 - log log 2 - 2/5)` exceeds 21301.
- The point comparison fails at `7.5*10^13` and first closes at `9.4*10^13` on a `5*10^11` grid.
- The section 6 positioning against L580, L579, L591's interface C3, L595 and L597.

## (b) Checklist verdicts

Canonical failure modes (`docs/verification.md`):

| Mode | Verdict |
| ---- | ------- |
| "almost all" quietly upgraded to "all" | **Not present.** No density or "almost all" statement appears. (4.1) is a count over all hops, proved by an injection into `(d,m)` pairs. |
| induction that presupposes termination | **Not present.** The C->T lemma inducts on the step index `k` and never assumes the orbit ends. The section 3(c) refinement is a finite chain of implications. |
| probabilistic or averaging heuristics presented as proofs | **Not present.** |
| circular use of a statement equivalent to the claim | **Not present.** Every input is a premise row or an elementary fact. None is equivalent to a hop ceiling. |
| exceptional sets dropped from density arguments | **Not present.** There is no density argument. I checked the analogous risk, a face silently dropped. The dependent face `m = 3^r` (including `m = 1`) is handled by (C.3). The equal face `m = m'` is handled by L328. `M < 3` leaves only the equal face. One wording gap is not a dropped case. The section 5 sentence "(C.2) as filed ... gives the log-d-free cap" covers only non-powers of 3. On powers of 3 the cap follows from (C.3); see the sentence audit. |
| finite verification cited as more than base-case coverage | **Not present in the statement.** Section 3(c)'s factor-2 sentence says "tested". (3.2) and the `eps` bound are proved uniformly over their stated ranges by monotone or box arguments, not by sampling. **Present in an evidence docstring**: `resolve_recheck.py` calls its share-floor certificate "UNIVERSAL" from a certificate that holds only on `d <= 10^100`. Witness under "Uniformity" below. |
| convergence of a relaxed or averaged system standing in for the actual objects | **Not present.** Section 3(c) claims convergence only of the envelope iteration. Each stage is separately a bound on actual hop depths. |

Named patterns:

| Pattern | Verdict |
| ------- | ------- |
| Model-class transport instead of entailment | **Inapplicable.** No axiom system or certificate class is classified. |
| Uniformity over an infinite family asserted from finitely many instances | **Not present in the statement.** `Psi_0(M)` depends on `M` explicitly. The constant in (3.2) is stated only for `M <= 10^100`. The (5.3) constants are stated only for `d <= 10^100`, and my leg confirms that this restriction binds: `eps(d) > 1.4*10^-8` from `d = 10^102` on. **Found in evidence docstrings** (findings E1 and E2): (i) the `resolve_recheck.py` N3 line "for ALL ... d >= 1e15(lambda'+1)log(6ed)" is not implied by (5.2). Witness: `d = 10^(10^11)`, `lambda' = log 2`. There the (5.2) floor in bits is at most `1.761*10^-25*d`, while the claimed share floor is `2.616*10^-24*d`. The evidence index already discloses this. (ii) The `resolve_recheck.py` N2 line "eps(d) <= max(eps(1), eps(1e100)) for every d" is false at `d = 10^102`. The index does not disclose this. |
| Extremal claims audited in the claim's own units | **Survives**, audited in own units. "First closes at 9.4*10^13 on the 5*10^11 grid": the comparison fails at 9.35*10^13 and holds at 9.4*10^13. The envelope's own least coefficient on the range is `t*/lambda = 9.3617948*10^13`, at `lambda = log 10^100`. "Cannot give a coefficient below 7.5*10^13" is true and weaker than the fact (below 9.36*10^13). "Computed ratios below 1 + 10^-11": my sound upper bound is `1 + 3.587*10^-12` (worst case, at `M = 1`). `eps(10^100) = 1.38139*10^-8 < 1.4*10^-8`. `K/(A_2 log 2) = 1.6526*10^10`. The threshold is `21301.077`. `100 A_2 = 22844.615`. |
| Consequence sentences are claim surfaces | **Applied.** Every consequence and positioning sentence is audited separately in the sentence audit below. None is refuted. Three are imprecise and recorded there. |
| Carry hypotheses actually used by a quantified argument | **Survives.** The hypotheses are all stated where used: the bounded bank (`m, m' <= M`), divergence for (4.1), `M <= 10^100` for (3.2), `d <= 10^100` for (5.3), and `m != m'` and `m' <= M'` for section 5. The section 5 cap's implicit domain is noted in the sentence audit. |
| A composition inherits its unproved premises | **Survives under the stated conditional.** L591 is tier 0 and supplies (A.4), (C.2) and (C.3) to most displays. Section 6 "Import exposure" states every one of these displays as an explicit conditional on those three clauses. I checked the list against every place L591 enters: (1.1), the Lemma, (2.2), (3.1), (3.2), section 3(c), (4.1), (4.2), (5.2), (5.3) and the section 5 cap. Nothing is missing. I also checked that each hypothesis of the clauses is met where it is used: coprime odd `a != b` and `r, s >= 1` for (A.4); `m` not a power of 3 for (C.2). |
| Reproducibility notes are claims | **Reran verbatim; all stated lines reproduce.** `main.py` prints 17 checks, all PASS. `two_run_sweep.py` reports 100,554 seeds, 1,888,645 hops and 695,100 hops with `m' <= 31`, all PASS. `resolve_recheck.py` reports 36/36. The index note that the K/1000 control "fails with K unchanged" reproduces. The printed least gamma is 94000000000000. The main.py ratios are at most `1 + 3.59*10^-12`. **Notes found inaccurate:** E1-E2 above, and E3-E6 under "Evidence-side findings". |
| Verifier quotations are claims | **Inapplicable to the reviewer.** The card's standing text is excluded from the subject. |
| Verdict words spelled in full | **Complied.** |
| Certified-bracket functions fail loudly | **Survives for the load-bearing legs.** Two non-load-bearing defects are found (E4). (i) `main.py`'s (C.2) constant-branch leg compares in the wrong direction; the index discloses this, and `resolve_recheck.py` has the correct direction. (ii) `main.py`'s section 3(c) gate compares against an *over*-approximated crossover. So "within a factor 2" is not soundly gated there. My leg gates it against a certified *lower* crossover, and it holds. I hand-derived one instance of each key number before trusting code: `K ~ 2.617*10^12`, the M = 3 crossover `~ 8.85*10^13`, `eps(10^100) ~ 1.381*10^-8` and the threshold `~ 21301.08`. All agree. |
| A harness leg with no failing input is decoration | **Found in the evidence, not load-bearing** (E5). See E5 for the list. The statement does not rest on any of these legs. The load-bearing numeric legs each have a failing input; for example, gamma = 5*10^11 and 7.5*10^13 fail the point step. |
| A gate that reads caches instead of re-running is defective | **Not present.** Every driver recomputes. The `output/` files are written, never read. |
| Collatz: 2-adic conjugacy misuse | **Not present.** All 2-adic content is valuations of integers (`v_2(3^d m - 1)`, `v_2(x+1)`). Only L29(i), on positive integers, is consumed, not its `Z_2` clauses. |

The two disciplines:

- **Evidence contract** (`docs/anatomy.md`). The drivers are deterministic, state what they check, and exit nonzero on failure. Two gaps are noted:
  - `main.py` documents no expected runtime, which the contract requires.
  - Several checks do not test what their names say: the E4-E5 items.
- **Correlated samples** (`docs/approach_vetting.md`). The sweep's "695,100 hops with `m' <= 31`" are occurrences across merged orbits. They cover only **860 distinct hops** (E3). The count is used for coverage, not for statistical inference. The index should still state the effective sample. My own leg deduplicates by source anchor: 571,775 distinct hops.

## (c) Weakest steps, re-derived

**1. The two-face pinch: the use of L591(A.4) and L328 (section 2 Lemma and (2.2)-(2.3)).**

Take a bounded-bank hop. By (0.1), `f = 1 + u` with `u = (2^g - 1)/(3^d m)`. We have `2^g <= 3^d m - 1`, because `2^g` divides `3^d m - 1 >= 2`. So `0 < u < 1` and `0 < log f < u < 2^g/(3^d m)`.

Expanding, `log f = A log 2 - d log 3 + log(m'/m)`.

Let `h = gcd(m,m')`, `a = m/h` and `b = m'/h`. Then `a` and `b` are coprime, odd and at most `M`.

- **Face `a != b`.** Here `-log f = d log 3 - A log 2 - log(b/a)`. This is (A.4) with `r = d >= 1` and `s = A = d' + g >= 2`. The hypotheses of (A.4) are symmetric under swapping `a` and `b`, so the sign of the ratio is immaterial.
  - Height. `max(a,b) >= 3`, so `M >= 3`, and `H(a,b) = max(log max(a,b), 0.16) <= log M = lambda_M`.
  - Coefficient. `m' >= 1` and `2^g - 1 < 3^d m` give `2^A <= m' 2^A < 2*3^d m`. So `A < 1 + d log_2 3 + log_2 M < 2d + 2 + lambda_M/log 2 = B_M(d)`. This uses `log_2 3 < 8/5`, which holds because `3^5 < 2^8`.

  So `log f > exp(-K lambda_M log(e B_M(d)))`. Combining with `log f < 2^g/3^d` gives (2.2).

- **Face `a = b`.** Coprimality forces `a = b = 1`, so `m = m'` and `log f = log 2*(A - d log_2 3) > 0`. L328 applies with `p = A` and `q = d >= 1`. It gives `log f > log 2/(360 d^{13.3})`, and with (0.2) this is (2.3).

Substituting (1.1) into either face gives `d log 3 < R_M(d)`.

(1.1) itself:

- **`m` not a power of 3.** The (C.2) bracket decreases in `log H_m`, and `log H_m >= log 2`. So the bracket is at most `P(d)`. The prefactor `log H_m` is at most `lambda_M`.
- **`m = 3^r`, including `m = 1`.** By (C.3), `g <= 2 + v_2(d+r) <= 2 + log_2(d+r)`, with `r <= lambda_M/log 3`.

(C.3) is elementary. For odd `n`, `3^n - 1 = 2*(an odd sum of n odd terms)`. For `n = 2^s n'` with `n'` odd, `3^n - 1 = (3^{n'} - 1)*prod_{i<s}(3^{n' 2^i} + 1)`, whose factors have valuations 1, 2, 1, ..., 1. My leg checks `n <= 4000` exactly.

Result: every filed hypothesis is met, and the step survives as an implication.

**2. The printed ceilings (3.1) and (3.2).**

*(3.1).* Take `t >= 1`, `lambda >= log 2` and `S = 11 + log lambda + log t >= 10.63`. Four bounds hold:

- `P(t) <= S`, because `t/log 2 + 1/log 3 <= e t` (`1/log 2 + 1/log 3 ~ 2.353 < e`).
- The second G-branch times `log 2` is at most `2 log 2 + log(3 t lambda) <= S`, because `1 + lambda/log 3 <= 3 lambda`.
- `1 + log(2t + 2 + lambda/log 2) <= 1 + log(8 t lambda) <= S`.
- The L328 face is at most `20S <= K lambda S`, because `K lambda >= 1.8*10^12`.

Hence `t log 3 < (A_2 lambda log 2 + 1 + K lambda) S^2 <= 2 lambda W S^2`, that is, `t < c(A + log t)^2` with `A = 11 + log lambda >= 10.63`.

Next, the fixpoint step. Suppose `t >= T = 4c(A + log c)^2`. The function `u/(A + log u)^2` increases wherever `A + log u > 2`. Then `t/(A + log t)^2 >= T/(A + log T)^2 >= c`. The last inequality is `v >= log 4 + 2 log v` for `v = A + log c >= 39`. This contradicts `t < c(A + log t)^2`, so `d < T` and `d <= floor(T)`.

My leg certifies the elementary inequalities. Independently, at 23 conductors from `M = 1` to `M = 10^300`, it certifies that `floor(Psi_0)` is excluded and that the envelope slope beyond it is below `log 3`.

*(3.2).* I certified the point step by a different route from the author's monotone-piece split. I subdivided `[log 2, log 10^100]` into 6000 boxes and enclosed `R_M(gamma lambda)/lambda` on each. The worst box gives `1.029601*10^14 <= gamma log 3 = 1.032696*10^14`, with `gamma = 9.4*10^13`; the margin is about 0.30%. This route needs no "c >= 20" monotonicity lemma.

For the slope, take `t >= gamma lambda`. The upper right derivative is at most `2 A_2 lambda log 2 * P(t)/t + 1/t + 2 K lambda/(2t + 2 + lambda/log 2) + 13.3/t`. This uses `P'(t) <= 1/t`. `P(t)/t` decreases, since `t P' <= 1 < 10 <= P`. So the derivative bound is at most `2 A_2 log 2 * P(gamma lambda)/gamma + 14.3/(gamma lambda) + K/gamma <= 0.02787 < log 3`.

By the mean-value inequality for continuous functions with a Dini derivative bound, `t log 3 - R_M(t)` is nondecreasing on `[gamma lambda, infinity)`. Since it is nonnegative at `gamma lambda`, every hop has `d < gamma lambda`.

The envelope's own crossover at the top of the range is certified to be `t* in [21556329192416083, 21556329192416084]`. So `t*/lambda = 9.3618*10^13`, which explains why the first grid point is 9.4*10^13.

**3. The section 5 floor (5.2) and its first-power form (5.3).**

Let `y = log max(m,2)`.

- **Case `y <= d`.** By (1.2) with `M = m`, `max(d,A) < 2d + 2 + d/log 2 <= 6d`.
  - On the independent face, (C.2) gives `g log 2 <= A_2 log 2 * y * P(d)^2`.
  - On the dependent face (`m = 3^r`, `r <= d/log 3`), (C.3) gives `g log 2 <= 2 log 2 + log(1.91 d) < 3 log 2 + log d`.
  - The sum bounds both faces.
  - The reduced height is at most `max(y, lambda') <= y + lambda'`.
  - (A.4), with (0.2) and `log m >= 0`, gives `y * C(d) > Z(d)`.
- **Case `y > d`.** Here `Z/C <= d log 3/C < d < y`, because `C > log 3`.

Then `log m >= y - log 2`, and `log m >= 0`.

For (5.3) there are two sub-cases.

- If `Z >= 0`, then `Z/C >= Z/((1+eps) K L)` with `L = log(6ed)`. The tail is `(3 log 2 + log d)/(K L) < 1/K < 10^-12`, because `3 log 2 < 1 + log 6`.
- If `Z < 0`, the right side of (5.3) is already negative.

`eps` takes the value `2.167*10^-9` at `d = 1` and `1.381*10^-8` at `d = 10^100`. It decreases on P's constant branch. It increases on the log branch, because `d(P^2/L)/du = P(2 P_u L - P)/L^2` with `P_u >= 1/2` and `L >= P`. That reduces to `1 + log 6 >= log(1/log 2 + 1/log 3) + delta`, which my leg certifies.

The last line of (5.3) needs `1.0000001*K/log 3 <= 2.4*10^12`, and it holds: the left side is `2.382*10^12`.

Result: the step survives.

## (d) Strongest attack and why it failed

**The strongest attack was on the linear ceiling (3.2).** It is the only display whose truth rests on a thin numeric margin (about 0.3%), and its constant was located by a grid search. The attack had four prongs:

1. **Any `lambda` in range where the point comparison fails.** I used box subdivision, which is sharper and differently structured than the author's endpoint split. The worst box clears with 0.30% margin.
2. **The true envelope's coefficient against 9.4*10^13.** The certified crossover at `lambda = log 10^100` gives `9.3618*10^13 < 9.4*10^13`. Since `t*/lambda` increases with `lambda`, the top of the range binds.
3. **The slope extension.** The slope bound `0.0279` is far below `log 3 = 1.0986`.
4. **The edges of the range.** At `lambda = log 2`, the `1/lambda` pieces are at their largest, and they stay below 700 against a total near 1.03*10^14.

The attack failed on every prong. The coefficient 9.4*10^13 is valid on the stated range, and it is within 0.41% of the best that this envelope can give.

**Second attack: is the conditional exposed?** I looked for any conclusion that depends on the tier-0 premise L591 but is presented without qualification. Some displays in sections 1-5 are worded flatly, such as "every bounded-bank hop satisfies" and "every stage is a theorem". But section 6 lists each of them by number as an explicit conditional on (A.4), (C.2) and (C.3), "never a silent citation". It also separates the parts that consume nothing from L591. I found no L591-dependent display that is missing from that list. The attack failed for the statement field. The L610 standing text is outside my read set, so I cannot check whether the standing also exposes the qualification. That check is the grader's.

**Other attacks, all failed against the statement:**

- **(0.3) and its run bound.** I checked bit-field masks on 571,775 distinct hops and on 20,000 random anchors below `2^256`. The bound `floor(log_2 m') + 4` is attained by 293 hops, so it is sharp but never exceeded.
- **(0.1), `f in (1,2)`, (1.2) in source-only form, and `h | 2^g - 1`.** I tested them on the same set, with `d` and `g` counted by walking the T-map rather than taken from the closed form. There were no failures. Two negative controls fire as intended: a weakened (1.2) is violated by 3 hops, and the twin-lane sign is rejected on every hop.
- **The equal face.** At each realized hop with `m = m'`, L328's floor holds, and so does the realized `log f` against it.
- **The C->T lemma.** For seeds 1 to 29,999 and five large ones, deleting the `3t+1` value after each odd value of the charter orbit gives exactly the T-orbit.
- **Section 3(c).** I gated against a *certified lower* crossover rather than the author's upper approximation. Every one of 21 conductors from 1 to `10^100` is within a factor 2 after one round. After eight rounds the ratio is below `1 + 3.6*10^-12`.

  "Approaches the crossover" holds for every `M`, not only the tested ones. For `t >= 10^6`, `R_M` is a sum of concave functions: `(log(at+b) + delta)^2` with its argument above `e`, and `log(2t + c)`. So `R_M(t) - t log 3` is concave and strictly negative beyond `t* >= 5*10^13`. Hence `t*` is the only fixed point the decreasing iteration can reach.

- **The threshold.** `21301*log 2 < e^{9.6}` is certified by a rational Taylor lower bound for `e^{9.6}`, which is a different route from the author's log brackets. The threshold is `21301.077`.

## (e) Dependencies

**Reading used.** Live `wiki/standing.md` on the default branch, read 2026-11-11T01:23:40Z (UTC) after a fetch. Every row is identical to its frozen row in the subject, and none carries a `stale` mark. No grade is pending as far as I was told.

| Row | Live status, tier | Role in L610 | (e) reading |
| --- | ----------------- | ------------ | ----------- |
| L379 | proved, 1 | Anchor and hop convention (definitional); THEOREM U, which I re-derived in two lines from the definitions | satisfied |
| L328 | proved, 1 | Load-bearing on the `m = m'` face (2.3). Through the Lemma it feeds (3.1)-(3.2), section 3(c) and (4.1)-(4.2). | satisfied |
| L29 | proved, 1 | L29(i) is load-bearing for pairwise distinctness and for values tending to infinity on unbounded orbits, via the C->T lemma. It feeds (4.1). | satisfied |
| L591 | proved, **0** | (A.4), (C.2) and (C.3) are load-bearing for (1.1), the Lemma, (2.2), (3.1)-(3.2), section 3(c), (4.1)-(4.2), (5.2)-(5.3) and the section 5 cap. The constants `C_A, K, A_2, delta, P` are explicit numbers and well defined without any L591 assertion. | **Explicit antecedent, not certified.** Section 6 states these displays as conditionals on exactly these clauses. Under the contract the audit warrants the implication and leaves the antecedent unresolved. (C.3) is elementary (proof in (c)1), so the open antecedent is in substance (A.4) and (C.2). If the grader instead reads L591 as a load-bearing citation, (e) fails for every display listed in this row. |
| L579, L580, L595, L597 | proved 1, 0, 0, 0 | Named only in positioning sentences (section 4 "retroactively covered", section 6). None is consumed by any display or proof. | not (e) citations |

I found no consumed row missing from the assignment's lists. This is a single claim, so there is no batch ordering.

## Sentence audit

Each consequence and positioning sentence was audited on its own.

- **Survives as stated.**
  - Section 0: "f < 2, hence log f < log 2"; the disjoint blocks and the exact expansion (0.3); the run bound; "the +1 sign-site ... final low bit"; "(0.3) ... carries the run bound"; "three-term linear form ... of bounded height".
  - Section 1: the (C.2) weakening and the (C.3) face with `r <= lambda_M/log 3`; "2^g < 3^d m".
  - Section 2: "h | 2^g - 1"; "P_M-smooth" (true and unused); "No local cofactor-conditioning claim is made anywhere" (none found); the face computations.
  - Section 3(a): the four envelope steps; the fixpoint lemma; "Psi_0 = O(lambda_M (log lambda_M)^2)" as `lambda -> infinity`; "Nothing here is a search".
  - Section 3(b): every sentence, including "FAILS at 7.5*10^13", "permits a t above the 7.5*10^13 line at M = 3" (certified permitted `t = 88468071299607`), and "first closes at 9.4*10^13".
  - Section 3(c): "R_M is nondecreasing"; "every stage is a theorem" (conditional, exposed in section 6).
  - Section 4: "Distinct bounded-bank hops therefore have distinct (d,m)"; "The infinite tail is consumed ONLY through L29(i)'s divergence input"; "the lemma adds no strength to L29(i)".
  - Section 5: "which d > Psi_0(M') already forces" (by (3.1) at level `M'`); all of "kappa = 1"; "comes from L591(A.4)'s own first-power log(eB), NOT from the 2-adic leg"; "self-referential ... only the tautology log H_m >= d/21300"; "NOT the source of (5.3)".
  - Section 6: "No bound on WHEN ..."; "L580(a) ... qualitative, hypothesis-free, ineffective (Evertse 1984)", which matches L580's own statement; "L591's interface C3 ... located by search; its b_T depends on the carry"; "UNIFORMIZATION"; "no per-hop L328 pricing (L328 enters ONLY on the m = m' face)"; "no local cofactor conditioning"; "No CGN/coset-cost shape (L597's wall)". L610 has no cofactor-novelty factor; the gcd only reduces the ratio. The import-exposure paragraph is complete.
- **Survives, with imprecise wording** (recommended for correction; none changes a truth value):
  - Section 3(c), "the largest t with t log 3 < R_M(t)". The set is open, so no largest real `t` exists. The intended object is the supremum, the crossover; the evidence uses the largest integer.
  - Section 5, "(C.2) as filed ... gives the log-d-free cap g <= 22845 log H_m". (C.2) as filed covers only `m` not a power of 3. On `m = 3^r` the cap holds by (C.3), which is in the section 6 antecedent: `g <= 2 + log_2(d + r)`, and for `d <= 21300 log H_m` this is far below `22845 log H_m`. The domain should be stated.
  - Section 6, "L595(4) runs the same import against the same fixpoint". L595(4)'s crossover is linear against first-power log, with (A.4) only. L610's fixpoint is linear against squared log, because the (C.2) carry cap enters. The contrast that follows, "add the counting corollary (4.1) and the value threshold (4.2), which L595 does not carry", is accurate against L595's statement.
  - Section 6, "The marginal content here is effectivity in displayed form plus the deletion of L579's gap hypothesis". L580(a) already deleted the gap hypothesis, ineffectively. L610's margin is the combination of the two, and that is how the sentence reads.
- **Rests on material outside the read set** (not decided here):
  - "the post-tape obstruction class is cleared by construction" (section 4);
  - "the door's no-go 1 ... respected by construction" and "the near-critical staircase harness is passed because no per-hop pricing and no corridor allowance is used" (section 6). The subject shows only that the Lemma is a single-hop inequality with no sum over a chain. Whether that is "no per-hop pricing" depends on the harness's definition.
  - "no H-REC/H-DROP increment sign, no finite-cylinder equidistribution, ... no x_N - kappa N corridor": none of these appears in the subject.
  - "standing embargo pending the scout's prior-art verdict".
  - "L580's visit-once step ... is retroactively covered" is true as mathematics. L580's statement applies L29(i) to T-orbit anchors, which is exactly lemma (c). Its effect on L580's ledger is for the integrator.

## Evidence-side findings (filed; none lies in the statement field or its proof)

- **E1.** The `resolve_recheck.py` docstring, item N3, says the share floor holds "for ALL lambda' >= log2 and ALL d >= 1e15(lambda'+1)log(6ed)". The certificate uses `eps <= 1.4*10^-8`, which holds only on `d <= 10^100`. Witness: at `d = 10^(10^11)` the (5.2) floor does not imply the share floor (figures under "Uniformity" in (b)). The evidence index already discloses this.
- **E2.** The `resolve_recheck.py` docstring, item N2, says "eps(d) <= max(eps(1), eps(1e100)) for every d". This is false at `d = 10^102`, where `eps > 1.4*10^-8 > eps(10^100) = 1.381*10^-8`. It should read `1 <= d <= 10^100`. The index does not disclose it.
- **E3.** The index says "on all 695,100 hops with m' <= 31". These are 695,100 occurrences of **860** distinct hops. The effective sample should be stated.
- **E4.** Two certificates in `main.py` are not soundly directed:
  - The (C.2) constant-branch leg compares in the wrong direction. The index discloses this.
  - The section 3(c) factor-2 gate compares with an over-approximated crossover. The index does not disclose this, but it is immaterial: my sound gate passes.

  Separately, `main.py`'s docstring says "certified relative error below 2e-8 for every d <= 1e100", but `main.py` checks only `d = 10^100`. The rest of the range is covered only together with `resolve_recheck.py`.

- **E5.** Decoration legs:
  - In `two_run_sweep.py`, the carry-sign mutation is the identity "mutated source = source - 2" on every hop. The planted-third-run mutation adds two runs by construction. Neither has a failing input. The display checks are identities given `anchor_hop`, so they can fail only through a bug in it. The (C.2) "finite shadow" `g < 13327` cannot fail on the battery.
  - `main.py`'s realized-hop ceiling (about `3*10^14`, against realized `d <= 6`) and its "largest realized d - 1" mutation always pass.
  - Eight of `resolve_recheck.py`'s 36 certificates (`probe_*`) check a "probe 3^n law" and S-unit facts that L610's statement does not contain.
- **E6.** `main.py` documents no expected runtime, as `docs/anatomy.md` requires.

## Verdict

**refutation-failed.**

The statement field of L610 survives the commissioned attacks under the full contract. The verdict covers two kinds of content:

- **Outright:** the exact displays (0.1)-(0.3) and (1.2), the equal-face bound (2.3) (on L328, tier 1), and the C->T transfer lemma (on L29, tier 1).
- **As stated, an explicit conditional:** the implication from L591(A.4), (C.2) and (C.3), as filed, to (1.1), the two-sided pinch, (2.2), (3.1)-(3.2) with the section 3(c) refinement, (4.1)-(4.2), (5.2)-(5.3) and the section 5 log-d-free cap.

The antecedent stands at tier 0 and remains unresolved. The audit does not certify it.

I found no counterexample, no invalid step, and no unproved load-bearing step inside that implication. Every numeric constant was recomputed by an independent route and holds. Three sentences carry imprecise wording, recorded in the sentence audit. Six evidence-side defects are filed as E1-E6. One of them (E1) is an instance of the uniformity failure mode, located in an evidence docstring and already disclosed by the evidence index. None of them touches the statement or its proof. Whether evidence-side findings bear on standing is for the grader.
