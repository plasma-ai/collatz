---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/report
title: 'L31 refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L31 at subject revision 4b32b39b7
  by a fresh-context session (Claude Fable 5.1): eleven attacks on clauses
  (i) to (vi) with a standard-library leg in exact arithmetic (the floor
  chain at and past arrival at 1, the enumeration of positive 3n-1 cycles,
  the recoding by substitution), eleven mutants and two planted map defects
  on the author evidence; five findings, none a counterexample or a defect
  in a load-bearing step; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-18T21:10:00Z
updated: 2026-09-18T21:10:00Z
---

# L31 refutation-charge whole-claim review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1.
- Independence facts: fresh context; not the author or a collaborator; no
  message from any other agent was received during the review; no delegation;
  the only material read is listed under Read set below.
- Frozen subject revision: 4b32b39b7 (full hash 4b32b39b725ee42af9a3d2dfdacdfcc00bab1495,
  verified with `git rev-parse HEAD` in a read-only worktree of that revision,
  whose working tree was clean).
- Extraction folder (read in full): a scratch folder, not filed (the subject
  is `git show 4b32b39b7:<path>`),
  holding exactly seven files: `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L29_statement.md`, `premises/L30_statement.md`,
  `standing_rows.md`. The folder was byte-unchanged at the end of the review
  (seven files, no bytecode written; every run used `PYTHONDONTWRITEBYTECODE=1`).
- Repository-relative paths the extraction was taken from, as the files name
  themselves (wiki-root-relative names; the standing rows header names the
  wiki root as `collatz/`, so the repository paths carry that prefix):
  - statement field, Conventions and Scope paragraphs of
    `theory/wall/foundations/L31_divergent_boundary_conditions/_index`
    (`statement.md`; the extraction header says only "frozen at 4b32b39b7");
  - `theory/wall/foundations/L31_divergent_boundary_conditions/_proof`
    (`_proof.md`, front-matter name);
  - `theory/wall/foundations/L31_divergent_boundary_conditions/evidence`
    (`evidence/_index.md`) and
    `theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py`;
  - statement fields of `theory/wall/foundations/L29_divergence_dichotomy/_index`
    and `theory/wall/foundations/L30_golden_mean_conjugacy/_index`
    (`premises/`);
  - the L29 and L30 rows of `collatz/standing.md` at 4b32b39b7
    (`standing_rows.md`).
- Read set outside the extraction: `wiki/verification.md` (whole page) and the
  `## Tiers` section of `wiki/anatomy.md` in the read-only worktree, plus
  `tools/__init__.py`, `tools/core/maps.py`, `tools/core/harness.py` and a
  file listing of `tools/`. A `grep -n -i tier` over `wiki/anatomy.md` also
  printed twenty one-line fragments from outside the Tiers section (field
  names, generated-view sentences); none carried mathematics or anything about
  L31.
- Not read: the L31 card file itself, any other card, research pages, any
  `evidence/verify/` folder, any review or grade, the live ledger
  `collatz/lemmas.md`, the live `collatz/standing.md`. No search of the tree
  was made outside `tools/`.
- Exact claim scope and convention: the whole statement field of L31,
  clauses (i) through (vi), with the Conventions paragraph (C and T from the
  tools package `collatz_c`, `collatz_t`; pi, Sigma_GM, Q, mu_M are L30's; K and
  Lambda are L29's; every logarithmic comparison reduces to an integer-power
  inequality) and the Scope paragraph (pointwise throughout; (iv) uses
  empirical measures rigorously; the 2^{-72} clause is conditional on a named
  external input; (vi) discriminates in the known directions). "Divergent"
  means n_k -> infinity, equivalently unbounded by L29(i).
- Independent reasoning: sections (a) through (e) below. Reviewer code: a
  scratch `work/` folder at review time, filed as the record folder
  `collatz/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_4b32b39b7/`,
  holding `independent_leg.py` (standard library only; rerun
  `python3 independent_leg.py`, about 12 s, exit 0, ten checks),
  `mutants/` (edited copies of the author program, each a one-line change),
  and, not filed, `shim2/tools` and `shim3/tools` (copies of the shared
  package with one planted map defect each). Author evidence rerun line, as
  commissioned, with the repository root written by role in place of the
  review worktree's path:
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick`
  (omit `--quick` for full mode).

## (a) Restatement

Fix a positive integer n_0, its charter orbit n_k = C^k(n_0), its parity
itinerary s = pi(n_0), a(k) the number of odd steps among steps 0..k-1,
e(k) = k - a(k), alpha_k = a(k)/k. The claim asserts, for every positive n_0
unless a clause says otherwise:

(i) For every k, 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, where rho follows the
stated recursion and equals the stated closed-form sum over odd steps; rho_k is
nonnegative, positive once an odd step happened, and n_k >= 3^{a(k)} n_0 / 2^{e(k)}.

(ii) log n_k - log n_0 = a(k) log 3 - e(k) log 2 + E_k with E_k the sum over
odd steps j < k of log(1 + 1/(3 n_j)); 0 <= E_k <= a(k) log(4/3),
E_k <= sum 1/(3 n_j); if the orbit diverges, E_k / k -> 0.

(iii)(a) a(k) <= ceil(k/2) for k >= 1, so limsup alpha_k <= 1/2.
(iii)(b) liminf alpha_k >= 1/3 for every positive orbit; an orbit reaching 1
has alpha_k -> 1/3; on (1, 4, 2) the chain's inequalities are tight.
(iii)(c) For a divergent orbit liminf alpha_k >= log2/log6, so all limit
points of alpha_k lie in [log2/log6, 1/2]; graded: liminf alpha_k >=
(log 2 + c)/log 6 with c = liminf (log n_k)/k; every positive orbit satisfies
n_k <= n_0 2^{(k+3)/2}; every divergent orbit has limsup (log n_k)/k <=
(1/2) log(3/2), and hence no positive orbit grows faster than sqrt(3/2) per
step asymptotically.
(iii)(d) A positive cycle of period p with a odd steps has delta = a/p in
[1/3, log2/log6), with delta = 1/3 exactly for the trivial cycle; a nontrivial
cycle has delta >= log2/log(20/3); if every element of a nontrivial cycle
exceeds 2^71 then 0 < log2/log6 - delta < 2^{-72}; an eventually periodic orbit
has alpha_k -> delta of its terminal cycle. No cycle exclusion is claimed.
(iii)(e) With t = Q(n_0), b(m) its ones count, beta_m = b(m)/m: a divergent
orbit has liminf beta_m >= log2/log3, and the windows correspond under
alpha = beta/(1 + beta).

(iv) For a divergent orbit, the weak-* limit set V(s) of the empirical
measures on Sigma_GM is nonempty, compact and connected; each of its members
is sigma-invariant, supported on X_s = pi(K), with mu[1] in [log2/log6, 1/2];
every sigma-invariant probability on Sigma_GM has mu[1] <= 1/2; mu_M[1] = 1/3
< log2/log6 (6 < 8); and mu[1] - 1/3 > 1/20 for every mu in V(s), certified by
2^60 = 1152921504606846976 > 789730223053602816 = 6^23 and 23/60 - 1/3 = 1/20.

(v)(a) (iii)(c) is a prefix-liminf statement; 0-runs of s have length
v_2(n_k), which can be as large as log_2 n_k, so no per-window floor follows.
(v)(b) The statistics attach to V(s), not to every invariant measure on X_s;
0^infinity lies in X_s iff 0 lies in Lambda.

(vi) For 5n+1 the same accounting gives liminf alpha_k >= log2/log10 < 1/3
(8 < 10), so it cannot obstruct 5n+1 divergence; for 3n-1 the error terms are
negative and the cycle inequality reverses to delta > log2/log6; the named
period-5 and period-18 positive 3n-1 cycles satisfy 6^2 > 2^5 and 6^7 > 2^18.

## Attacks run

1. (iii)(a) ceiling. Re-derived the count k >= 2a(k) - 1 from no-11 and the
   step to ceil(k/2) for odd and even k, including itineraries starting with 1
   (k = 1, a = 1). Checked '11' absent as a substring and a <= ceil(k/2) on all
   n_0 < 2^12 x 60 steps and 40 seeded 64-bit starters x 300 steps
   (`independent_leg.py`). Witness (10)^30 0 for 2^30 - 1 recomputed. Outcome:
   holds.
2. (iii)(b) floor. Re-derived the constant collapse 3 * 2 * (4/3) = 8 exactly
   (Fraction), the substitution direction (E_k is replaced by the larger
   a(k) log(4/3) on the side that must stay >= -log n_0, so the inequality is
   preserved), and the de-logarithmed chain n_0 8^{a(k)} >= 2^k, checked at
   every step INCLUDING the arrival step at 1 and three laps beyond for all
   n_0 < 3000. Tightness: equality at n_0 = 2^m, k = m (orbit actually run) and
   at n_0 = 1, k = 3 where 7^a fails (7 < 8). Outcome: holds; constant 8 is
   sharp.
3. (iii)(c). Graded form: along a subsequence realizing liminf alpha_k, a
   further subsequence makes (log n_k)/k converge to L >= c (it is bounded by
   the envelope); E_k / k -> 0 along the full sequence, so the limit relation is
   (liminf alpha_k) log 6 = log 2 + L >= log 2 + c; the -E_k term enters with
   the vanishing sign, no sign error. Envelope: 3a - k <= (k+3)/2 from
   2a <= k + 1; equality at (n_0, k) = (1, 1): 16 = 16; the k+2 mutant of the
   author's check fails on n_0 = 1. Divergent asymptotic: a log 6 - k log 2 <=
   (k/2) log(3/2) + (1/2) log 6. Outcome: holds.
4. (iii)(d). a >= 1 from "pure halving strictly decreases n_0"; error cap
   log(10/9) needs every odd cycle value >= 3, which holds because an odd
   value 1 forces the trivial cycle; constant 3 * 2 * (10/9) = 20/3 exactly;
   equality analysis delta = 1/3 iff E_p = a log(4/3) iff all odd values 1;
   2^{-72} chain (1/2)(1/3) 2^{-71} < 2^{-72} with a/p < 1/2 (from
   delta < log2/log6 < 1/2) and ln 6 > 1 (e < 3 < 6). Outcome: holds; see
   Finding 4 on how the ln 6 > 1 step sits with the Conventions paragraph.
5. (iii)(e). Recomputed the substitution psi (0 -> 0, 1 -> 10) on the
   T-itinerary string and compared it with the C-itinerary; k(m) = m + b(m),
   C^{k(m)} = T^m, a(k(m)) = b(m), alpha = beta/(1+beta) as exact Fractions on
   609 starters x 80 T-steps. The interpolation gap is exactly
   (K - a(K))/(K(K+1)) for the one intermediate time k = K + 1; its sharp bound
   is 1/k, attained when a(K) = 0; the proof's 2/k is valid but not sharp.
   Threshold identity u/(1+u) = p/(p+q) for u = p/q checked. Outcome: holds.
6. (iv). Re-derived weak-* compactness of probabilities on the compact
   metrizable Sigma_GM, the invariance estimate 2||f||/k, support in the
   closed set X_s, pi(cl A) = cl(pi A) for a homeomorphism, the upper edge
   mu[1] = mu[01] <= 1 - mu[1] using the empty cylinder [11], the
   vanishing-step connectedness lemma (first exit index from the
   eps-neighbourhood of A lands at distance in [eps, 2eps) from A, hence > eps
   from B), and that step sizes vanish in every metric compatible with the
   weak-* topology (a compactness argument, not only in one chosen metric).
   Certificate: 2^60 > 6^23 reduced to 2^37 > 3^23; the decimal strings of
   both powers recomputed; 23/60 - 1/3 = 1/20. Outcome: holds.
7. (v). The 0-run beginning at any position k has length exactly v_2(n_k)
   (also when s_k = 1, length 0); checked on n_0 < 1500 and ten 64-bit
   starters x 300 steps, and the finite form of the (v)(b) link (maximum
   completed 0-run equals maximum v_2 over the window). Each link of
   0^infinity in X_s iff unbounded 0-runs iff sup v_2 = infinity iff 0 in Lambda
   re-derived; the last link is L29(iv) verbatim, stated there for any positive
   orbit. Outcome: holds.
8. (vi). Enumerated all positive 3n-1 cycles with minimum element <= 2 x 10^5
   (author: two hard-coded cycles): exactly three exist in that range, through
   1 (p = 2, a = 1), 5 (p = 5, a = 2, odd values 5, 7) and 17 (p = 18, a = 7,
   odd values 17, 25, 37, 41, 55, 61, 91). For each, n_0 (2^e - 3^a) = rho_p < 0
   with rho from the (i)-analog recursion (deposit -2^{e(j)}), 3^a > 2^e and
   6^a > 2^p. The 5n+1 algebra 2^e n_k = 5^a n_0 + rho and the no-11 property
   checked on 200-step windows; 8 < 10. Outcome: the mathematics holds; the
   count "two known positive 3n-1 cycles" is wrong (Finding 2).
9. Quantifier hygiene. Sorted every clause by its quantifier: (i), (ii)'s
   identity and bounds, (iii)(a), (iii)(b) and the envelope hold for every
   positive orbit; (ii)'s o(k), (iii)(c)'s window, graded form and asymptotic,
   (iii)(e) and (iv) hold for divergent orbits; (iii)(d) for cycles. (ii)'s
   E_k = o(k) uses only n_j -> infinity along odd steps. The graded refinement
   does not restate its divergence hypothesis (Finding 3).
10. Evidence. Rerun verbatim: quick exit 0, 7 checks, 0.56 s; full exit 0,
    7 checks, 2.7 s (index says ~0.5 s and ~3 s). Read every leg for what it
    can fail on. Mutants of the author program (one-line edits, quick mode
    unless stated): envelope k+3 -> k+2 FAILS (good); ceiling 2a <= k+1 ->
    2a <= k FAILS (good); 6^23 last digit changed FAILS (good); period-18
    cycle declared with 6 odd values FAILS (good); 0-run successor symbol 1 ->
    0 FAILS (good); tail band +3 -> +1 FAILS (band is needed); recoding gap
    2/k -> 1/k PASSES (consistent with the sharp bound 1/k, not a harness
    weakness); floor chain 8 -> 7 PASSES in quick AND full mode; 8 -> 6 PASSES
    in full mode; 8 -> 5 fails. Diagnosis of the surviving mutants: Finding 1.
    Planted controls on copies of the shared package: C odd branch 3n+1 ->
    3n+3 makes the cycles and tightness legs print FAIL, then the program
    hangs in `check_convergent_tail` (killed by a 90 s alarm; the planted orbit
    of 1 cycles through 1, 6, 3, 12) -- Finding 5; T odd branch (3n+1)/2 ->
    (3n+1)/2 + 1 makes the recoding leg FAIL with exit 1 (good).
11. Premise fit. Read L29 and L30 statement fields against every citation in
    the proof: L29(i) dichotomy and distinctness in (ii) and the setting; L29(ii)
    K and L29(iii) Lambda as definitions; L29(iv) as the last link of (v)(b);
    L30(iii) for no-11, the block substitution, pi a homeomorphism with
    pi o C = sigma o pi; L30(v) for mu_M[1] = 1/3 (stationarity of (2/3, 1/3)
    under the stated transition matrix recomputed). Nothing beyond the premise
    statements is consumed; L30(i), (ii), (iv) are unused. C^{k(m)} = T^m is
    elementary from the map definitions in `tools/core/maps.py`.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": absent. Every limit statement is about
  liminf/limsup or all limit points, and each is derived as such.
- Induction presupposing termination: absent. (i) is an unconditional induction
  on k.
- Probabilistic or averaging heuristics presented as proofs: absent. The only
  heuristic sentence (5n+1 typical statistics) is labelled heuristic and proves
  nothing; mu_M is a comparison point only.
- Circular use of an equivalent statement: absent.
- Exceptional sets dropped from density arguments: absent. The finitely many
  small odd values in (ii) are carried explicitly as E_{K_0}.
- Finite verification cited as more than base-case coverage: not in the
  statement or proof; the 2^71 clause is conditional and names its input. In
  the evidence index, "at every C-step" overstates the sweep by the arrival
  step (Finding 1).
- Convergence of a relaxed or averaged system standing in for the actual
  objects: absent. (iv) is about the actual itinerary's empirical measures and
  every conclusion drawn is a statement about V(s), with (v)(b) refusing the
  transfer to X_s.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: absent; the
  constants 1/2, 1/3, log2/log6 are orbit-independent and the n_0 dependence is
  displayed (log n_0 / k terms).
- Extremal claims audited in the claim's own units: done. Floor-chain equality
  at n_0 = 2^m, k = m and at n_0 = 1, k = 3 (exact integers); envelope equality
  16 = 16 at (1, 1); ceiling attained at 2^30 - 1 for odd k; delta = 1/3 iff
  trivial. All hold. The author's own floor-chain tightness leg does not audit
  in these units (it reads no orbit) -- Finding 1.
- Consequence sentences are claim surfaces: attacked separately -- "so limsup
  alpha_k <= 1/2", "so its prefix densities are asymptotically confined",
  "hence rho_k >= 0", "no positive orbit outruns sqrt(3/2)", "this accounting
  can never obstruct 5n+1 divergence", the rigidity-room sentence. All hold.
  The descriptor "the two known positive 3n-1 cycles" is inaccurate
  (Finding 2).
- Carry hypotheses actually used: the graded refinement's divergence
  hypothesis is inherited, not restated (Finding 3); "nontrivial" and the 2^71
  input are carried where used.
- A composition inherits its unproved premises: both premises stand at tier 1
  in the frozen rows; the proof consumes only what their statements state.
- Reproducibility notes are claims: rerun line executed verbatim, exit 0, 7
  checks, timings consistent; "at every C-step" overstated by one step
  (Finding 1); the tail leg's "plus records" means the two starters 27 and
  837799, not the six path records (harmless understatement).
- Verifier quotations are claims: outside the reviewer's subject.
- Verdict words spelled in full: done throughout.
- Certified-bracket functions fail loudly: `check_convergent_tail` has an
  uncapped `while n != 1`; under a planted map defect it hangs rather than
  failing (Finding 5).
- A harness leg with no failing input is decoration: the floor-chain tightness
  leg `all((2**m) * 8**0 == 2**m for m in range(1, 61))` is an arithmetic
  identity with no orbit input (Finding 1).
- A gate that reads caches instead of re-running: absent; `main.py` recomputes
  everything on each run.
- Collatz-specific, 2-adic conjugacy misuse: absent. Facts flow from the
  integer orbit to the shift (V(s) inherits (iii)(c)); the shift-side facts
  (mu[1] <= 1/2 for invariant measures, mu_M[1] = 1/3) are never transported to
  integers, and (v)(b) explicitly blocks the transfer from V(s) to X_s.

## (c) Weakest steps, re-derived

1. (iii)(b) substitution. From (ii) and n_k >= 1:
   a log 3 - (k - a) log 2 + E_k >= -log n_0. E_k <= a log(4/3) makes the left
   side no smaller when E_k is replaced, so
   a (log 3 + log 2 + log(4/3)) >= k log 2 - log n_0. The constant is
   log(3 * 2 * 4/3) = log 8 = 3 log 2 exactly, giving
   alpha_k >= 1/3 - log_2(n_0)/(3k). Integer avatar: each odd step multiplies
   the value by (3n+1)/n <= 4, each even step by 1/2, so 1 <= n_k <= n_0 4^a
   2^{-(k-a)} = n_0 8^a / 2^k. Verified with exact integers at every step of
   every orbit tested, including the arrival at 1 where the second inequality
   is tight, and 7 in place of 8 fails at n_0 = 1, k = 3.
2. (iii)(c) graded refinement. alpha_k log 6 = log 2 + (log n_k - log n_0 -
   E_k)/k is an identity. Take k_i with alpha_{k_i} -> liminf alpha; since
   0 <= (log n_k)/k <= (log n_0)/k + (k+3)/(2k) log 2 is bounded, a further
   subsequence has (log n_{k_i})/k_i -> L, and L >= c by definition of liminf.
   E_{k_i}/k_i -> 0 and (log n_0)/k_i -> 0. Hence (liminf alpha) log 6 =
   log 2 + L >= log 2 + c. No sign is lost: the -E_k/k term tends to 0.
3. (iv) connectedness. d(delta^{(k+1)}, delta^{(k)}) -> 0 in any metric
   compatible with the weak-* topology: if not, a subsequence has d >= eps while
   both terms converge (compactness) to limits mu, nu with
   integral f d(mu - nu) = lim (1/(k+1)) (f(sigma^k s) - integral f d delta^{(k)})
   = 0 for all continuous f, so mu = nu, contradiction. Then the limit set of a
   sequence with vanishing steps in a compact metric space is connected: if it
   were A union B with dist(A, B) = 3 eps, the sequence visits both
   eps-neighbourhoods infinitely often, and at each crossing the first index
   outside N_eps(A) lies within 2 eps of A, hence at distance in [eps, 2eps)
   from A and more than eps from B; these terms have a limit point outside
   A union B.

## (d) Strongest attack

Mathematically, the attempt to break (iii)(b) at its tight points: an orbit
with alpha_k below 1/3 for long stretches would need n_0 8^{a(k)} < 2^k at
some k, which is impossible because n_0 8^a / 2^k >= n_k >= 1 at every k; the
inequality was checked exactly at every step, including the steps the author's
sweep does not reach (arrival at 1 and beyond), and the sharpness of 8 was
exhibited. It failed because the chain is an identity plus two elementary
inequalities.

Against the evidence, the strongest attack succeeded in a limited sense: the
floor-chain constant 8 can be replaced by 7 or by 6 and the author program
still passes in full mode. The cause is structural: `sweep_orbit` evaluates
its checks at the top of the loop and breaks as soon as `n == 1` after a step,
so the arrival step (the only step where the chain is tight on non-power-of-two
orbits) is never checked; an instrumented run shows n_0 = 1 is checked at
k = 0, 1, 2 only, n_0 = 8 at k = 0, 1, 2 only, n_0 = 3 at k <= 6 only. On all
checked steps the slack prod 4 n_j/(3 n_j + 1) over odd values >= 3 exceeds
(8/7)^a, so the 7-mutant survives; continuing the same sweep nine steps past
arrival makes the 7-mutant fail (verified). This does not touch the claim's
truth; it is an evidence-contract finding (Finding 1).

## (e) Dependencies

Premises consumed by the proof, from `standing_rows.md` at 4b32b39b7:

| Claim | Role in the proof | Status | Tier | Stale mark |
|---|---|---|---|---|
| L29 | (i) dichotomy load-bearing in (ii), (iii)(c), setting; (ii) K and (iii) Lambda definitional; (iv) load-bearing in (v)(b) | proved | 1 | none in the frozen row |
| L30 | (iii) conjugacy load-bearing in (iii)(a), (iii)(e), (iv); (v) mu_M load-bearing for the comparison mu_M[1] = 1/3; Q definitional | proved | 1 | none in the frozen row |

No other claim is cited by the statement or the proof; the two `depends_on`
entries match the citations. The definitional material (K, Lambda, pi, Q,
Sigma_GM, mu_M) is well defined from the premise statements without any tier-0
input. The 2^71 clause is an explicit hypothesis and is exposed as such in the
statement and Scope paragraph. The live ledger was not in the read set; this
reading is the frozen one (see Limitations).

## Findings

1. Severity medium; not load-bearing for the claim. EVIDENCE: the floor-chain
   leg cannot see the constant it certifies, and its tightness leg is
   decoration. Witness: replacing `pow8a *= 8` by `pow8a *= 7` (or `*= 6`) in
   `evidence/main.py` leaves all 7 checks passing in quick and full mode; the
   sweep never evaluates the arrival step at 1 (instrumented: n_0 = 1 checked at
   k = 0, 1, 2; n_0 = 8 at k = 0, 1, 2; n_0 = 3 at k <= 6), which is where the
   chain n_0 8^{a(k)} >= 2^k is tight; the separate tightness check
   `all((2**m) * 8**0 == 2**m for m in range(1, 61))` computes no orbit and
   cannot fail for any claim about orbits. The index sentence "at every
   C-step" is therefore true only of steps strictly before arrival. Repair
   available: check at arrival (and a few laps beyond), and run the orbit of
   2^m in the tightness leg. The mathematics is unaffected: the reviewer's leg
   verifies the chain at and past arrival with the sharp constant.
2. Severity low; not load-bearing. STATEMENT (vi) wording: "the two known
   positive 3n-1 cycles" miscounts. Enumeration below 2 x 10^5 finds three
   positive 3n-1 cycles, through 1, 5 and 17; the proof's own parenthetical
   lists the negative C-cycles through -1, -5, -17. The omitted trivial cycle
   (1, 2) also complies: p = 2, a = 1, 3 > 2, 6 > 4, delta = 1/2 > log2/log6.
   Correct phrasing: "the two known nontrivial positive 3n-1 cycles", or name
   all three.
3. Severity low; not load-bearing. QUANTIFIER HYGIENE in (iii)(c): the graded
   refinement "liminf alpha_k >= (log 2 + c)/log 6" does not restate that it
   concerns a divergent orbit; read for every positive orbit it is false (the
   trivial cycle has c = 0 and alpha_k -> 1/3 < log2/log6). The clause
   structure makes the divergent reading the natural one and the proof
   restricts correctly through E_k = o(k). Recommend restating "for a divergent
   orbit" in that sub-clause.
4. Severity low; not load-bearing. CONVENTIONS overreach: "every logarithmic
   comparison in the statement reduces to an inequality between integer
   powers ... the proofs carry these exact forms inline" is too broad in two
   places. (a) The 2^{-72} clause needs ln 6 > 1, i.e. e < 6, exact but not an
   integer-power inequality (natural log is also what makes the (ii) bound
   log(1 + x) <= x valid; the base is never named). (b) The "sharper" in
   "sharper unconditional floor delta >= log2/log(20/3)" is the comparison
   log2/log(20/3) > 1/3, whose integer form 24 > 20 appears in the evidence
   but not in the proof text.
5. Severity low; not load-bearing. HARNESS ROBUSTNESS: `check_convergent_tail`
   iterates `while n != 1` with no step cap. Under a planted defect in the
   charter map (odd branch 3n+3) the program prints two FAIL lines and then
   hangs (killed by alarm after 90 s), so no exit code is produced; the
   fail-loudly pattern asks for a cap that raises.

Observations, not defects: the proof's interpolation bound 2/k in (iii)(e) is
valid but not sharp (the exact gap is (K - a(K))/(K(K+1)) <= 1/k, attained when
a(K) = 0), so the 1/k mutant passing is expected; the tail leg's "plus records"
means two starters; the quick-mode description omits that the six path records
also run in quick mode.

## Verdict

refutation-failed. No clause of the frozen statement is false and no
load-bearing step of the proof is missing or unsupported. The five findings are
an evidence-contract weakness (Finding 1), a miscount in a display descriptor
(Finding 2), and three presentation issues (Findings 3-5); none changes the
truth of any clause or the validity of any proof step.

## Limitations

- The live claim ledger and live standing table were outside the read set;
  dependency standing is reported from `standing_rows.md` at 4b32b39b7 (L29
  tier 1, L30 tier 1, no stale mark). The grader should confirm the live
  reading at filing.
- The evidence index speaks of "quoted five-digit decimal truncations" of four
  constants; no such decimals appear in the statement field, proof, or index
  provided. They presumably sit in card text outside the subject; the
  certificates themselves were verified.
- The asymptotic clauses ((ii) o(k), (iii)(c), (iii)(e), (iv)) have no
  computational instance, as the index says; they rest on the proof, which was
  re-derived by hand in this report.
- The extraction's `statement.md` names no repository path of its own; the
  card path is inferred from the proof's back-link and the standing rows.
- The reviewer's `independent_leg.py` runs in about 12 s and uses only the
  standard library; it is scratch code preserved in the work folder, not a
  filed evidence leg.

## Independence

- Fresh-context session; not the author and not a collaborator on L31, L29 or
  L30; identified by role and model only.
- Material allowed and actually read: the seven extraction files in full;
  `wiki/verification.md` in full; the Tiers section of `wiki/anatomy.md`
  (plus twenty one-line grep fragments from the same page, none mathematical);
  `tools/__init__.py`, `tools/core/maps.py`, `tools/core/harness.py` and a
  listing of `tools/`. No card, research page, `evidence/verify/` folder,
  review or grade was opened; no tree search beyond `tools/`.
- Frozen subject unchanged: the worktree resolves to
  4b32b39b725ee42af9a3d2dfdacdfcc00bab1495 with a clean status; the extraction
  folder holds the same seven files, unmodified, at the end of the review.
- No excluded communication reached this session; no messages were received
  from any agent during the review; no work was delegated.
- Nothing under the read-only worktree or the main checkout was created,
  edited or deleted; all writes went to the review folder and its `work/`
  subfolder.
