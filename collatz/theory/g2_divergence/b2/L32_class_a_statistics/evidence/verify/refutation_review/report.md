---
name: theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review/report
title: 'Review report: L32 (class-A statistics), refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L32 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the heavy-word count bound, the
  covering claim of part (i) and the part (ii) exponent bookkeeping
  re-derived by hand and confirmed by exact arithmetic to k = 1200, nine
  attacks including the Ax3 slack-allocation attack, six planted controls
  on the author evidence and a numerical probe on the genuine shortcut map;
  verdict refutation-failed, three findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Review report: L32 (class-A statistics), refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; the reviewer is not the author and had no prior contact with the claim;
  read only the frozen extraction, the shared package `tools/` and the two law pages
  named below; received no messages; delegated nothing.
- **Frozen subject:** the paths named below as of 2026-09-18 (the read-only
  worktree held the repository as it stood on that date; its `tools/`,
  `wiki/verification.md` and `wiki/anatomy.md` had no uncommitted changes).
- **Extraction folder read:** a frozen extraction folder in scratch (not
  filed; the subject is the paths below as they stood on 2026-09-18),
  containing exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `standing_rows.md`. No `premises/` folder was present (the
  claim's `depends_on` is empty and the proof cites no claim).
- **Repository-relative paths the extraction was taken from** (as the files name
  themselves; the wiki root is `collatz/`):
  - statement field of the claim card
    `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_index.md` (path inferred
    from the standing row's link and the proof's front-matter `name`; the card file
    itself was not opened, only its extracted statement field);
  - proof `collatz/theory/g2_divergence/b2/L32_class_a_statistics/_proof.md`
    (front-matter name `theory/g2_divergence/b2/L32_class_a_statistics/_proof`);
  - evidence `collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/_index.md`
    and `.../evidence/main.py`;
  - standing rows: the `collatz/standing.md` row of L32 as of 2026-09-18.
  The extraction's `_proof.md`, `evidence/main.py` and `evidence/_index.md` are
  byte-identical to the committed files of 2026-09-18 under the paths above
  (checked with `diff -q`).
- **Exact claim scope and convention:** the whole statement field of L32 as of
  2026-09-18: the definition of a (2,3) parity system with constants
  C0, C1, C2 >= 1 and axioms Ax1-Ax3, class A, sigma, upper density along
  `{s <= N}`, conclusions (i) and (ii) from Ax1-Ax3 alone, and the bracket that
  nothing is asserted about the charter map C. No separate conventions paragraph
  exists; the statement field carries its conventions.
- **Read set:** the five extraction files; in the worktree
  `wiki/verification.md` (whole page), `wiki/anatomy.md` section "Tiers",
  `tools/__init__.py`, `tools/core/__init__.py`, `tools/core/maps.py`,
  `tools/core/harness.py`, `tools/core/words.py`.
- **Not read:** the claim card file, any other card, research pages, any
  `evidence/verify/` folder, any review or grade, and any other page of the tree;
  no tree search was run.
- **Independent reasoning and code:** this report (mathematical re-derivations in
  (c) and (d)) and the reviewer's programs, retained in this folder
  (`collatz/theory/g2_divergence/b2/L32_class_a_statistics/evidence/verify/refutation_review/`):
  `independent_checks.py` (exact arithmetic, exit 0), `sweep_power.py` (exact),
  `probe_genuine_t.py` (numerical probe), `plant_a.py` .. `plant_f.py` (mutated
  copies of the author evidence used as planted controls). Rerun:
  `python3 <file>` from the repository root; the plant files need
  `PYTHONPATH` set to the repository root.
- **Author evidence rerun (verbatim line from the assignment):**
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py`
  (`<worktree>` the read-only worktree of the repository as it stood on
  2026-09-18) -> `ALL CHECKS PASS (17 checks)`, exit 0, 0.3 s; with `--quick`
  -> 17 checks, exit 0. `tools` resolved to that worktree's `tools/__init__.py`
  (system python 3.13.12 with typer importable; the repository `.venv` was not used).

## Independence

Separated from authorship by a fresh context with only the assignment text and the
extraction. Allowed material was the extraction, `tools/` and the two law pages; all
of it and nothing else was read. The frozen subject stayed unchanged: the commit
resolves, the worktree is at that commit with a clean read set, and the extraction's
proof and evidence bytes equal the committed blobs. No excluded communication or
search exposure occurred: no messages were received, no subagents were used, no
tree search was run. Verdict-bearing facts rest on the reviewer's own derivations
and exact-arithmetic programs, not on agreement with author output.

## (a) Restatement

Let S = (X, T, s, pi) with X countably infinite, T : X -> X, s : X -> {1, 2, ...},
pi : X -> {0, 1}, and constants C0, C1, C2 >= 1. Write count(N) for the number of
x with s(x) <= N, V_k(x) for the parity word (pi(x), ..., pi(T^{k-1} x)), and
count(w, N) for the number of x with s(x) <= N and V_k(x) = w. S is a (2,3) parity
system when: (Ax1) for every integer N >= 1, count(N) is within C0 sqrt(N) of N;
(Ax2) for every x, s(Tx) is within C1 of s(x)/2 when pi(x) = 0 and within C1 of
3 s(x)/2 when pi(x) = 1; (Ax3) for every integer N >= 4, every integer k with
1 <= k <= (1/2) log2 N, and every word w of length k, count(w, N) is within
C2 sqrt(N) of N / 2^k. Class A is the set of all such systems. For any member,
sigma(x) is the least k >= 1 with s(T^k x) < s(x) (infinity if none), and dbar(A)
is the upper density limsup_N #(A cap {s <= N}) / #{s <= N} (equivalently, by Ax1,
divided by N). Then, using only Ax1-Ax3 (so with no input about integers or the
Collatz maps): (i) for every fixed integer k >= 1, dbar({x : sigma(x) > k}) <=
e^{-k/200}, and hence {x : sigma(x) < infinity} has density exactly 1; (ii) with
theta = 0.97, the set E of x whose entire forward orbit keeps s(T^k x) >= s(x)^theta
for all k >= 1 has density exactly 0. The constants 1/200 and 0.97 do not depend
on (C0, C1, C2). The statement asserts nothing about the charter map C(n).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present.** Both conclusions are
  density statements; the exceptional sets ({sigma = infinity}, E) are named and
  kept.
- induction that presupposes termination: **not present.** No induction on orbit
  termination; Fact 3 unrolls a fixed finite number k of steps.
- probabilistic or averaging heuristics presented as proofs: **not present.**
  Fact 2's "exponential-moment" step is the exact identity
  sum_w e^{t S(w)} = (e^t + e^{-t})^k over all 2^k words, followed by the
  termwise series inequality cosh t <= e^{t^2/2}; no probability model is assumed.
  Re-derived in (c).
- circular use of a statement equivalent to the claim: **not present.** No claim
  is cited; the axioms are hypotheses.
- exceptional sets dropped from density arguments: **not present.** In (i) the
  small set {s <= R_k} is counted by Ax1 (a constant in N); in (ii) the small ball
  {s <= sqrt N} is counted by Ax1 as N^{1/2} + C0 N^{1/4}. Both are carried to
  the final display.
- finite verification cited as more than base-case coverage: **not present.** The
  evidence's k <= 400 sweep is presented as a certificate for those k only; Fact 2
  is proved for every k analytically. See Finding 1 for the sweep's power.
- convergence of a relaxed or averaged system standing in for the actual objects:
  **not present.** All bounds are on the actual counts count(w, N) and the actual
  orbit sizes s(T^k x).

Named patterns:

- Model-class transport instead of entailment: **not applicable.** No axiom-system
  extension is classified.
- Uniformity over an infinite family asserted from finitely many instances:
  **checked, passes.** The conclusion constants 1/200 and 0.97 are derived
  symbolically with no dependence on (C0, C1, C2). The thresholds are N1 = 2^73
  (absolute) and N2 = N2(C1) (depends on C1, existence proved analytically; the
  evidence checks only the C1 = 1 instance). The thresholds affect only the rate
  of convergence in N, which the statement does not claim.
- Extremal claims audited in the claim's own units: **not applicable.** The
  statement makes no sharpness or inf/sup claim; the proof's remark that constants
  are not optimized is not a claim surface.
- Consequence sentences are claim surfaces: **checked, passes.** "consequently
  {sigma < infinity} has natural density 1" follows because
  {sigma = infinity} is inside {sigma > k} for every k, so its upper density is
  <= inf_k e^{-k/200} = 0, and a set whose complement has upper density 0 has
  density 1 along the filtration.
- Carry hypotheses actually used: **checked, passes.** The proof uses Ax1 (both
  parts), Ax2 (Fact 3), Ax3 at depth k with N >= 4^k (part i) and at depth
  k* = ceil(0.35 log2 N) <= (1/2) log2 N for N >= 128 (part ii), s >= 1, and the
  three exact inequalities of Fact 0. "X countably infinite" is not used (it
  follows from Ax1). No hidden hypothesis found.
- A composition inherits its unproved premises: **not applicable.** No component
  claim is consumed.
- Reproducibility notes are claims: **checked, passes.** The assignment's rerun
  line was run verbatim: 17/17 checks, exit 0, full and `--quick`. The evidence
  docstring's runtime note (~0.4 s full) is consistent with the observed 0.3 s.
- Verifier quotations are claims: **outside the reviewer's subject** (card standing
  text not read); nothing in the extraction quotes a verifier.
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **not applicable.** No iterative
  bracketing routine; all enclosures are closed-form rational bounds.
- A harness leg with no failing input is decoration: **checked; see Finding 1.**
  Planted controls made legs 1 (3^200 < 2^316), 4 (N1 = 2^72; N2 at j = 23),
  3 (rate 1/100 in full mode) and 5 (charter map substituted for T) fail. Leg 3
  in `--quick` mode and leg 3 for rates between 1/200 and about 1/150 have no
  failing input within the swept depth; the proof does not depend on the leg.
- A gate that reads caches instead of re-running is defective: **not present.**
  `main.py` recomputes everything on each run; no cached summary is read.

Collatz-specific item:

- 2-adic conjugacy misuse: **not applicable.** The claim is about abstract
  class-A systems and asserts nothing about integer orbits or the charter map; the
  Terras-bijection leg of the evidence concerns the shortcut map's residue classes
  only as a membership spot check, not as a proof step.

Two neighboring disciplines: correlated-sample statistics (approach vetting) is not
applicable (no statistical inference); coverage matching (evidence contract) is
addressed in Finding 1 and Attack 7.

## (c) Weakest steps, re-derived

**1. Fact 2 (heavy-word count), the step the assignment flags as load-bearing.**
Heavy means a(w) >= 11k/20, i.e. S(w) := 2a(w) - k >= k/10. For t > 0 the
indicator of heavy is at most e^{t(S(w) - k/10)}. Summing over all 2^k words and
factorizing over the k independent coordinates (each contributes e^t or e^{-t}):
#heavy <= e^{-tk/10} (e^t + e^{-t})^k = 2^k e^{-tk/10} cosh^k t. Termwise,
1/(2m)! <= 1/(2^m m!) because (2m)!/m! = (m+1)...(2m) has m factors each >= 2, so
cosh t <= e^{t^2/2}. At t = 1/10 the exponent per step is t^2/2 - t/10 =
1/200 - 1/100 = -1/200 (and t = 1/10 minimizes t^2/2 - t/10, so 1/200 is the best
this relaxation gives). Hence #heavy(k) <= 2^k e^{-k/200} for every k >= 1: a
finite combinatorial inequality, valid for all k, with no probabilistic content.
The remark that the true exponent is D(11/20 || 1/2) = 0.0050084 > 1/200 is
correct (0.55 ln 1.1 + 0.45 ln 0.9 = 0.0050084) but not needed. Independent exact
confirmation: `independent_checks.py` checks #heavy(k) <= 2^k L^k for
1 <= k <= 1200 with L = 1 - x + x^2/2 - x^3/6 < e^{-x}, x = 1/200 (a rational
LOWER bound on e^{-1/200}, stricter than the claim; by a Pascal-row recursion, not
`math.comb`); the bound uses at most 52.3 % of its cap (at k = 9). Brute-force
enumeration of all words agrees for k <= 20.

**2. The covering claim of part (i) and Fact 3.** By Ax2, s(Tx) <= m s(x) + C1
with m = 3/2 or 1/2 by pi(x); unrolling k steps with positive multipliers gives
s(T^k x) <= (3^a / 2^k) s(x) + C1 sum_{i<k} (suffix product) <=
(3^a / 2^k) s(x) + C1 k (3/2)^k = (3^a / 2^k) s(x) + D_k. If V_k(x) is light
(a <= 11k/20) then 3^a / 2^k <= lambda^k with log2 lambda = (11/20) log2 3 - 1 <
(11/20)(317/200) - 1 = -513/4000 < -1/8 (needs 3^200 < 2^317, an exact integer
fact with bit_length(3^200) = 317, tight to one bit). If also s(x) > R_k :=
ceil(D_k / (1 - lambda^k)) then D_k <= (1 - lambda^k) R_k < (1 - lambda^k) s(x)
and s(T^k x) < s(x), so sigma(x) <= k. Contrapositive: {sigma > k} is inside
{V_k heavy} union {s <= R_k}, where "not light" (a > 11k/20) implies heavy
(a >= 11k/20); the overlap at a = 11k/20 (only when 20 | k) is harmless because
no disjointness is used. Counting with Ax3 at N >= 4^k (so k <= (1/2) log2 N):
heavy mass <= #heavy (N 2^{-k} + C2 sqrt N) <= e^{-k/200} N +
2^k e^{-k/200} C2 sqrt N; small mass <= R_k + C0 sqrt(R_k) by Ax1. Dividing by N
(or by count(N) ~ N) and taking limsup gives dbar({sigma > k}) <= e^{-k/200},
with no dependence on (C0, C1, C2).

**3. Part (ii) exponent bookkeeping.** With k* = ceil((7/20) log2 N), N >= 128
gives k* <= (1/2) log2 N (since 0.15 * 7 >= 1), so Ax3 applies. On the shell
sqrt N < s(x) <= N with light V_{k*}(x): first term 2^{-k*/8} s(x) <=
N^{-7/160} s(x) = N^{-7/160} s(x)^{theta} s(x)^{3/100} <= N^{-7/160 + 3/100}
s(x)^theta = N^{-11/800} s(x)^theta < (1/2) s(x)^theta once N^{11} > 2^{800};
2^{73 * 11} = 2^{803} > 2^{800} while 72 * 11 = 792 <= 800, so N1 = 2^73 is the
least power of two that works. Second term: k* <= (7/20) log2 N + 1 <= log2(2N)
and log2(3/2) < 117/200 give C1 k* (3/2)^{k*} <= 2 C1 log2(2N) N^{819/4000};
against (1/2) s(x)^theta > (1/2) N^{1940/4000} the requirement is
log2(2N) <= N^{1121/4000} / (4 C1), which holds for all large N because
log2(2N) N^{-1121/4000} is decreasing for N >= 32 (its log-derivative is negative
once ln(2N) > 4000/1121 = 3.568..., and ln 64 > 4) and tends to 0. So every light
shell point leaves E at step k*. Then #(E cap {s <= N}) <= (N^{1/2} + C0 N^{1/4}) +
e^{-k*/200} N + 2^{k*} C2 N^{1/2} <= N^{1/2} + C0 N^{1/4} + N^{3993/4000} +
2 C2 N^{17/20}, using e^{-k*/200} <= N^{-(7/4000) log2 e} <= N^{-7/4000} (log2 e
> 1) and 2^{k*} <= 2 N^{7/20}. All exponents are below 1, so E has density 0.
Independent exact confirmation of every rational step and of the thresholds
(N2(C1 = 1) = 2^24, failing at 2^23; N2(2) = 2^29, N2(10) = 2^38,
N2(100) = 2^52) is in `independent_checks.py`.

## (d) Strongest attack

**Exhausting Ax3's slack with heavy words at the deepest allowed depth.** An
adversarial member could set count(w, N) = N 2^{-k} + C2 sqrt N for every heavy w
and compensate on light words, and could try to keep every heavy-word start from
dipping. The proof's exposure is the total heavy mass #heavy(k) (N 2^{-k} +
C2 sqrt N). At fixed depth k the slack contribution is #heavy(k) C2 sqrt N <=
2^k C2 sqrt N = o(N), so the density bound e^{-k/200} is untouched. At the
N-dependent depth k* = ceil(0.35 log2 N) the slack contribution is at most
2^{k*} C2 sqrt N <= 2 C2 N^{0.85} = o(N); pushing the depth to the axiom's limit
(1/2) log2 N would give 2 C2 N (not o(N)), which is exactly why the proof stops
at 0.35 log2 N, where it still has the exponent room 1/2 - 7/160 - 3/100 =
0.42625 > 0 for the first term and 1121/4000 for the second. I found no depth
choice that an adversary could force: the proof fixes k* independently of the
adversary, and the axioms then cap the adversary's heavy mass. Since the
covering is deterministic (any light start above R_k dips by step k), the only
route to a counterexample to (i) is #heavy(k)/2^k > e^{-k/200} for some k, which
Fact 2 excludes for every k. The attack fails.

A second serious attack, on the constant 1/200's thin margin above the binomial
rate D(11/20 || 1/2): if Fact 2 rested on the asymptotic rate, the margin
0.0000084 per step would make it fragile. It does not: the Chernoff form yields
the bound for every k directly (and in fact the true tail has an extra
k^{-1/2} factor, so the exact count uses at most about 52 % of the cap at any k
checked and less as k grows). Numerically, on the genuine shortcut map the
fraction {sigma > k} at N = 2^20 is <= 0.5 for every k <= 60 against a cap of
>= 0.74, so the statement's inequality holds with large room on the one member
probed.

## (e) Dependencies

`depends_on` is empty and the proof cites no claim; the extraction has no
`premises/` folder and `standing_rows.md` holds only L32's own row
(`proved`, tier 0, no stale mark). Nothing is consumed as a premise; (e) is
satisfied vacuously. The reading used is the frozen ledger as of 2026-09-18;
no live-ledger check was possible within the read set (see Limitations).

## Attacks run

1. **Re-derivation of Fact 2 (Chernoff count bound).** Outcome: correct for all
   k; independently confirmed by exact Pascal-row arithmetic to k = 1200 under a
   stricter rational bound and by brute force to k = 20.
2. **Re-derivation of Facts 1 and 3 and the covering claim of part (i).**
   Outcome: correct, including the boundary case a = 11k/20 and the strictness
   D_k < (1 - lambda^k) s(x) for s(x) > R_k.
3. **Re-derivation of the part (ii) exponents and thresholds.** Outcome: all
   rational identities hold (11/800, 819/4000, 1940/4000, 1121/4000, 3993/4000);
   N1 = 2^73 is the least power-of-two threshold; N2(1) = 2^24 located with the
   j = 23 failure; monotonicity of log2(2N) N^{-1121/4000} on N >= 32 holds with
   the cruder ln 64 > 4.
4. **Depth restriction of Ax3 against the depths used.** Outcome: part (i) uses
   depth k at N >= 4^k (inside); part (ii) uses k* <= (1/2) log2 N for
   N >= 128 (inside, with 0.15 log2 N - 1 >= 0 of room); no step uses Ax3
   beyond its range.
5. **Uniformity over the class.** Outcome: 1/200 and 0.97 are independent of
   (C0, C1, C2); only convergence rates depend on them, and the statement does
   not claim rates.
6. **Slack-allocation attack (heavy words absorb the full C2 sqrt N).**
   Outcome: fails; see (d).
7. **Evidence program audit.** What it checks: exact integer/Fraction
   certificates of Fact 0 (3^200 < 2^317, e > 2, e <= 2.71828183, e^4 < 64), the
   Fact 1 arithmetic, the Fact 2 count bound for k <= 400 (80 quick) via an upper
   enclosure of e^{1/200}, a non-vacuity control at k = 40, the N1 and N2
   thresholds with a located failing boundary, and finite membership spot checks
   of the genuine shortcut map (Ax2 error, Ax3 at k = 8 and N = 2^16, Terras
   bijection against `tools.class_word`). Rerun: exit 0 both modes, 17 checks.
   Could it pass while the claim is false? Yes in principle: it certifies the
   numeric inputs, not the logic (covering, density passes), so a logical gap
   would not be detected; that is expected for a proof-based claim and the
   docstring describes the coverage honestly. Planted controls: 3^200 < 2^316,
   N1 = 2^72, N2 at j = 23, and substituting the charter map for T each fail
   (exit 1). Planted heavy rate 1/100 fails in full mode (first failure k = 320)
   but passes `--quick`; planted rate 1/190 passes both modes and never fails to
   k = 3000; planted rate 1/150 would first fail at k = 1320; planted threshold
   gamma = 1/2 first fails at k = 126 (missed by `--quick`), gamma = 13/25 at
   k = 263, gamma = 27/50 at k = 1074.
8. **Numerical probe on the genuine shortcut map (a class-A member with
   constants (1, 1, 1)).** Outcome: at N = 2^20 the fraction with sigma > k is
   below e^{-k/200} for all k probed up to 60, and equals the covering bound only
   at k = 1, 2; in the shell (2^8, 2^16] no start fails to dip below n^{0.97}
   within 5000 steps.
9. **Statement edge cases.** Outcome: the normalization of dbar (by N or by
   count(N)) is not stated but the two agree by Ax1; s(x) = 1 points lie in E
   trivially but number at most 1 + C0; "X countably infinite" is implied by
   Ax1; Ax3 at N = 4 gives only k = 1; class A is non-empty (the genuine
   shortcut map satisfies Ax1-Ax3 with C0 = C1 = C2 = 1 by the Terras residue
   bijection), so the claim is not vacuous. No edge case breaks the argument.

## Findings

1. **Evidence leg 3 (heavy-count sweep) has weak discriminating power near the
   claimed rate.** Severity: minor. Load-bearing: no. The k <= 400 exact sweep
   certifies #heavy(k) <= 2^k e^{-k/200} for those k, but within that range it
   cannot separate the stated rate 1/200 from an incorrect rate 1/190 (planted
   X = 100527785 passes full mode) or 1/150 (first failure at k = 1320), and the
   `--quick` range k <= 80 misses even a rate of 1/100 (first failure k = 320)
   and the threshold gamma = 1/2 (first failure k = 126). The proof does not
   rely on the sweep: Fact 2 is proved for every k by the exact Chernoff
   argument, and the evidence index says the sweep certifies "depths to 400".
   Recorded so a reader does not take the sweep as the warrant for the rate.
   Witnesses: `work/plant_c.py`, `work/plant_d.py`, `work/sweep_power.py`.
2. **dbar's normalization is left implicit in the statement.** Severity:
   cosmetic. Load-bearing: no. "upper density dbar along the size filtration
   {s <= N}" does not say whether the denominator is N or count(N); Ax1 makes
   the two limits equal, so every conclusion is unaffected.
3. **Evidence leg 5 (genuine-T membership) checks non-vacuity of class A, not
   the claim.** Severity: informational. Load-bearing: no. The finite spot checks
   (Ax3 at one (k, N), Ax2 to 10^5) show the shortcut map is a member on a
   finite range; the docstring labels them as spot checks. The claim's truth is
   independent of whether class A is non-empty.

No finding is a defect in the statement or in a load-bearing step of the proof.

## Dependency standing read

From `standing_rows.md` as of 2026-09-18: L32 itself, `proved`, tier 0, no
stale mark. No premises are cited (`depends_on: []`; the proof cites no
claim), so there is no premise tier to record.

## Verdict

**refutation-failed.** The statement is correctly proved from Ax1-Ax3 alone: the
heavy-word count bound is an exact combinatorial inequality valid for every k,
the covering of {sigma > k} is deterministic, the exceptional sets are counted by
Ax1, both uses of Ax3 stay inside its depth range, the part (ii) exponents close
with positive room (11/800 and 1121/4000), and the constants 1/200 and 0.97 are
uniform over the class. No real defect survives the attacks above.

## Limitations

- The live claim ledger at verdict filing was not read (outside the commissioned
  read set); dependency standing is reported from the frozen rows as of
  2026-09-18. With no cited premises, no live standing could change part (e).
- The repository-relative path of the claim card is inferred from the standing
  row's link and the proof's front-matter name, not read from a manifest; the
  card exists at that path as of 2026-09-18, but its statement field was read
  only through `statement.md`.
- The numerical probe (Attack 8) is a sanity check on one member with finite
  ranges; it is not part of the proof's warrant and was not needed for the
  verdict.
- The reviewer's exact checks cover k <= 1200 (Fact 2) and specific C1 values
  for N2; the analytic proof covers all k and all C1, and the reviewer's checks
  are confirmations, not the warrant.
- No `evidence/verify/` home is available to the reviewer to file the
  independent programs; they remained in the reviewer's scratch folder for
  the integrator to preserve.

## Independence facts

Fresh context; the reviewer was given only the assignment text and the frozen
extraction; read only the extraction, `tools/` and the two law pages
(`wiki/verification.md`, `wiki/anatomy.md` "Tiers") in the read-only worktree of
the repository as it stood on 2026-09-18; received no messages; delegated
nothing; ran no tree search; did not open the claim card, any other card,
research pages, `evidence/verify/`, or any review or grade. Identified by role
and model only: Reviewer: fresh-context session, Claude Fable 5.1.
