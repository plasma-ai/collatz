---
name: theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/report
title: L31 refutation review 3
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of L31 by a
  fresh-context reviewer (Claude Opus 5.5). Attacks: every clause
  re-derived, exact equality sets of the floor chain and envelope,
  C/T recoding via the block substitution, cycle census of C, 3n-1 and
  5n+1, constants, empirical-measure invariance, mutation of the
  evidence. Verdict: refutation-failed; one finding, a tautological
  evidence sub-check that carries no part of the proof.
tags: []
sources: []
created: 2026-10-07T21:51:05Z
updated: 2026-10-07T22:08:35Z
---

# L31 refutation review 3

***

## Subject

- **Reviewer.** A fresh-context reviewer session, model Claude Opus 5.5,
  given only the commissioned assignment. It is not the author of L31, did
  not help construct it, and had no prior context on it.
- **Frozen subject, frozen on 2026-10-07.** The `statement:` field with its
  Conventions and Scope paragraphs of
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/_index.md`,
  read only through the commissioner's extraction
  `tmp/review_L31/subject.md`; the proof
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/_proof.md`;
  the evidence program
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/main.py`;
  the statement fields and standing rows of L29 and L30 as carried in the
  extraction; no library sources.
- **Claim scope and convention.** The whole statement, clauses (i) to (vi).
  C is the charter map (n/2 on evens, 3n + 1 on odds) and T the shortcut map
  (n/2, (3n + 1)/2), as fixed by `collatz_c` and `collatz_t` in
  `tools/core/maps.py`. Everything is pointwise over one positive orbit or
  over all cycles. pi, Sigma_GM, Q and mu_M are L30's objects; K and Lambda
  are L29's.
- **Independent code.** In this folder: `review_legs.py` (seven legs,
  standard library only, its own map implementations, exact integer and
  Fraction arithmetic) with its output `review_legs_output.txt`, and
  `decoration_probe.py` (mutation probe for finding F1) with its output
  `decoration_probe_output.txt`. Rerun from the repository root:

  ```sh
  python3 wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/review_legs.py
  uv run --no-sync python wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/decoration_probe.py
  ```

  Each exits 0 iff its expectations hold, and each runs in a few seconds.
  The evidence program was also rerun as committed, in the repository
  environment, both in full and with `--quick`: 7/7 checks pass, exit 0,
  about 2.3 s for the full run.

## Independence

- **Separation.** The reviewer works from the assignment alone. No author
  plans, notes, motivating narrative, sibling verdicts or earlier reviews
  were supplied or read. No messages were received during the review.
- **Material read.** `tmp/review_L31/subject.md` (whole);
  `docs/verification.md` (whole); `docs/anatomy.md` section "Tiers";
  `_proof.md` (to confirm that its body equals the extraction's proof,
  which it does byte for byte); `evidence/main.py`; `tools/core/maps.py`
  (the map definitions that the statement says fix C and T);
  `tools/__init__.py` and the `Checker` and `evidence_parser` parts of
  `tools/core/harness.py` (to run the evidence and the probe); the header
  and the L29 and L30 rows of `wiki/standing.md` and `wiki/lemmas.md`.
- **Not read.** The card
  `wiki/theory/wall/foundations/L31_divergent_boundary_conditions/_index.md`,
  `evidence/_index.md`, and everything under `evidence/verify/` other than
  this folder.
- **Exposure.** A directory listing of the claim folder showed only file
  names and sizes (`_index.md`, `_proof.md`, `evidence/`, `main.py`,
  `verify/`). A search of `wiki/standing.md` and `wiki/lemmas.md` for stale
  marks displayed fragments of the unrelated rows L302, L303 and L585. None
  of this concerns L31's mathematics or its standing; no excluded material
  about L31 was seen.
- **Subject unchanged.** The reviewer edited nothing outside this folder.
  The text read is the frozen text of the named paths; the proof file
  matches the extraction exactly.

## (a) Restatement

Fix a positive integer n_0, its C-orbit n_k, its parity itinerary s, the
odd-step count a(k) over the first k steps, e(k) = k - a(k) and
alpha_k = a(k)/k. Divergent means n_k tends to infinity, which by L29 is the
same as unbounded.

- (i) For every k, 2^{e(k)} n_k = 3^{a(k)} n_0 + rho_k, where rho_k is built
  by the stated recursion and equals the stated closed sum. So rho_k >= 0,
  rho_k > 0 after the first odd step, and n_k >= 3^{a(k)} n_0 / 2^{e(k)}.
- (ii) log n_k - log n_0 = a(k) log 3 - e(k) log 2 + E_k, with E_k the sum
  of log(1 + 1/(3 n_j)) over odd steps j < k. Always
  0 <= E_k <= a(k) log(4/3) and E_k <= sum 1/(3 n_j). On a divergent orbit
  E_k = o(k).
- (iii)(a) a(k) <= ceil(k/2) for every k >= 1, so limsup alpha_k <= 1/2.
- (iii)(b) Every positive orbit has liminf alpha_k >= 1/3. An orbit reaching
  1 has alpha_k -> 1/3. On the trivial cycle every link of the chain is
  attained.
- (iii)(c) A divergent orbit has liminf alpha_k >= log2/log6, and more
  precisely >= (log 2 + c)/log 6 with c = liminf (log n_k)/k >= 0. Every
  positive orbit has n_k <= n_0 2^{(k+3)/2}. Every divergent orbit has
  limsup (log n_k)/k <= (1/2) log(3/2).
- (iii)(d) Calibration only, no cycle exclusion. A positive cycle with
  period p and a odd steps per period has a/p in [1/3, log2/log6), with 1/3
  exactly for the trivial cycle and only for it. A nontrivial cycle has
  a/p >= log2/log(20/3). If every element of a nontrivial cycle exceeds 2^71
  (an explicit external hypothesis), then 0 < log2/log6 - a/p < 2^{-72}. An
  eventually periodic orbit has alpha_k converging to its terminal cycle's
  density.
- (iii)(e) With t = Q(n_0) and beta_m the density of ones in t_0..t_{m-1}, a
  divergent orbit has liminf beta_m >= log2/log3, and the C- and T-side
  windows correspond under alpha = beta/(1 + beta).
- (iv) For a divergent orbit, the set V(s) of weak-* limit points of the
  empirical measures (1/k) sum_{j<k} delta_{sigma^j s} on Sigma_GM is
  nonempty, compact and connected. Each of its members is shift-invariant,
  is supported on X_s = pi(K), and gives the cylinder [1] mass in
  [log2/log6, 1/2]. Every invariant probability on Sigma_GM gives [1] mass
  at most 1/2, and mu_M gives it 1/3 < log2/log6. Hence every member of
  V(s) exceeds 1/3 on [1] by more than 1/20, certified by 2^60 > 6^23.
- (v) Caveats: (iii)(c) is a prefix statement and gives no floor on
  windows; 0-runs have length v_2(n_k) <= log_2 n_k. The forced statistics
  belong to V(s), not to every invariant measure on X_s, which contains
  0^infinity exactly when 0 lies in Lambda.
- (vi) For charter-style 5n+1 the same accounting gives the floor
  log2/log10 < 1/3 (8 < 10). For 3n-1 the error terms are negative and a
  positive cycle has density > log2/log6. The cycles through 5 (period 5,
  two odd values) and 17 (period 18, seven odd values) satisfy 6^2 > 2^5
  and 6^7 > 2^18.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all": pass.** Every universal sentence ((i),
  (ii), (iii)(a), (iii)(b), the envelope, (iii)(d), (iv)) is proved for
  each orbit or each cycle by a deterministic argument. No density-one input
  appears.
- **Induction that presupposes termination: pass.** The induction in (i) is
  on the step index k and needs no termination. (iii)(b)'s tail statement
  is explicitly conditioned on reaching 1.
- **Probabilistic or averaging heuristics as proofs: pass.** The empirical
  measures in (iv) are deterministic Cesaro averages of point masses, used
  with weak-* compactness. "Heuristically typical" in (vi) is labelled as
  heuristic and carries no conclusion beyond the exact comparison 8 < 10.
- **Circular use of an equivalent statement: pass.** No step assumes a
  density bound on the orbit; all bounds come from (i), (ii) and n_k >= 1.
- **Exceptional sets dropped from density arguments: pass.** No exceptional
  set occurs. In (iii)(e) the C-times that are not of the form k(m) are
  handled by the interpolation bound.
- **Finite verification beyond base cases: pass.** The only finite input is
  the 2^71 cycle floor. It enters only as the antecedent of the stated
  conditional, and the statement says so.
- **Relaxed or averaged system standing in for the actual objects: pass.**
  V(s) is built from the actual itinerary. mu_M is used only as a
  comparison number, never to conclude anything about orbits.
- **Model-class transport instead of entailment: not applicable.** No axiom
  system or certificate class is classified.
- **Uniformity from finitely many instances: pass.** The constants (1/3,
  log2/log6, log2/log(20/3), 1/2, 2^{(k+3)/2}) are absolute and proved for
  all orbits. The evidence sweeps are confirmations only.
- **Extremal claims in the claim's own units: pass.** The tightness claims
  were checked in their own coordinates. Leg 1 computes, from actual
  orbits, the exact set where n_0 8^{a(k)} = 2^k (exactly the pairs
  (2^m, m + 3j)) and where n_k^2 = n_0^2 2^{k+3} (exactly (1, 1)). Leg 4
  checks that on the trivial cycle every odd value is 1, so each error term
  equals log(4/3) exactly. The ceiling a(k) = ceil(k/2) is attained by
  2^30 - 1.
- **Consequence sentences are claim surfaces: pass.** Attacked separately:
  "so limsup alpha_k <= 1/2"; "so its prefix densities are asymptotically
  confined to [log2/log6, 1/2]"; "no positive orbit outruns sqrt(3/2) per
  step asymptotically" (true: bounded orbits have limsup (log n_k)/k = 0);
  "strictly below the divergence window"; the rigidity-room "more than
  1/20" (strict, since mu[1] >= log2/log6 > 23/60); "so the forced window
  CONTAINS the heuristically typical statistics" (1/3 lies in
  [log2/log10, 1/2]); "the cycle inequality REVERSES". All hold.
- **Carry hypotheses actually used: pass.** Divergence is stated wherever
  E_k = o(k) is used ((ii), (iii)(c), (iii)(e), the window in (iv)). The
  external 2^71 floor is carried as a named hypothesis.
- **A composition inherits its unproved premises: pass.** The consumed
  premises are L29 (i), (ii), (iii) and (iv), and L30 (iii) and (v). Each
  consumed clause is asserted in the premise statements as extracted.
- **Reproducibility notes are claims: pass.** The evidence's "Exit 0 iff
  all checks pass", its seven-check transcript and its runtime notes (about
  3 s full) were reproduced: 7/7 checks, exit 0, about 2.3 s.
- **Verifier quotations are claims: not applicable.** The reviewer's
  subject excludes the card's standing text.
- **Verdict words spelled in full: pass.** This report writes
  refutation-failed in full.
- **Certified-bracket functions fail loudly: pass.** The evidence uses no
  enclosure routine. The decimal truncations it certifies are decided by
  exact integer powers.
- **A harness leg with no failing input is decoration: FINDING F1.** In
  `evidence/main.py`, `check_tightness` claims to check "floor chain
  equality at n0 = 2^m (k = m <= 60)". Its expression is
  `all((2**m) * 8**0 == 2**m for m in range(1, 61))`. It hard-codes
  a(m) = 0 and never runs an orbit, so no input can make it fail.
  `decoration_probe.py` replaces the program's map with a mutant that sends
  32 to 97, which makes the chain strict at (2^m, m) for m >= 5. The
  evidence check still passes; this review's leg 1 fails, as it should. The
  other parts of that check (the envelope at n_0 = 1, k = 1 and the ceiling
  witness 2^30 - 1) do run the map. The remaining checks have failing
  inputs: a wrong rho recursion or closed form, a wrong T/C correspondence,
  a wrong valuation, a wrong cycle, or wrong certificate digits. F1 does
  not touch the statement, which claims tightness only on the trivial
  cycle, and it does not touch the proof, which proves the equality set
  (2^m, m + 3j) by argument. Leg 1 confirms that set from actual orbits.
- **A gate that reads caches instead of re-running: pass.** The evidence
  recomputes everything from the map; nothing is cached.
- **2-adic conjugacy misuse (Collatz-specific): pass.** pi is used only as
  a homeomorphism that identifies the closure of the itinerary's shift
  orbit with pi(K). The itinerary s is literally the parity sequence of the
  integer orbit. Shift-side facts (mu_M[1] = 1/3, mu[1] <= 1/2 for
  invariant measures) are stated as comparisons and never transferred to
  integers.

Disciplines: no statistical inference is made, so the correlated-samples
discipline is not applicable. Each evidence check's coverage matches what
it claims, except F1 above.

## (c) Weakest steps re-derived

1. **Connectedness of V(s).** Fix a metric for the weak-* topology on the
   probability measures of the compact metrizable space Sigma_GM. For
   example, d(mu, nu) = sum_i 2^{-i} |mu(f_i) - nu(f_i)| over a dense
   sequence f_i of continuous functions with sup norm at most 1. From
   delta^{(k+1)} - delta^{(k)} = (delta_{sigma^k s} - delta^{(k)})/(k + 1)
   we get d(delta^{(k+1)}, delta^{(k)}) <= 2/(k + 1). On a compact space
   every compatible metric is uniformly equivalent to this one, so "in any
   weak-* metric" is correct. Suppose V(s) = A union B with A and B
   disjoint, nonempty and closed, and dist(A, B) = 3 eps. Eventually every
   step is below eps, and the sequence enters both eps-neighbourhoods
   infinitely often. Take the first term after a visit near A that leaves
   the eps-neighbourhood of A. It is within 2 eps of A, so it is more than
   eps from B. These terms have a limit point at distance >= eps from both
   A and B, which is impossible. The step holds.
2. **The graded floor and the transfer of liminf in (iii)(e).** From (ii),
   alpha_k log 6 = log 2 + (log n_k)/k - (log n_0 + E_k)/k. Since
   liminf(x_k + y_k) >= liminf x_k + liminf y_k and the last term tends to
   0, (liminf alpha_k) log 6 >= log 2 + c. The value c is finite by the
   envelope. For (iii)(e), the times k(m) = m + b(m) are increasing with
   gaps of 1 or 2. A time k not of that form is k(m) + 1, inside a T-odd
   block, and |alpha_k - alpha_{k(m)}| <= 1/k. So the liminf over all k
   equals the liminf over k(m). f(x) = x/(1 + x) is continuous and
   increasing, so liminf f(beta_m) = f(liminf beta_m). Solving
   f(x) = log2/log6 gives x = log2/(log 6 - log 2) = log2/log3. The step
   holds. Leg 2 checks pi(n_0) = psi(Q(n_0)) and
   alpha_{k(m)} = beta_m/(1 + beta_m) exactly.
3. **The cycle clauses of (iii)(d).** On a cycle,
   n_0 (2^e - 3^a) = rho_p > 0 gives 3^a < 2^e, that is a/p < log2/log6.
   Using n >= 1, so that each odd step multiplies by at most 4, gives
   2^e <= 4^a, that is p <= 3a. Equality p = 3a forces every multiplier to
   be exactly 4, so every odd value is 1 and the cycle is (1, 4, 2). A
   nontrivial cycle has no odd value 1, since 1 lies only on the trivial
   cycle. So every odd value is >= 3, each multiplier is <= 10/3, and
   2^e <= (10/3)^a, that is p log 2 <= a log(20/3). Under the 2^71
   hypothesis, log2/log6 - a/p = E_p/(p log 6), and E_p < a/(3 * 2^71).
   With a/p < 1/2 and log 6 > 1 the difference is below 2^{-72}/3. The step
   holds. Leg 5 finds, from every start up to 20000, only the trivial
   C-cycle, with 2^e > 3^a and p = 3a. It also finds exactly the 3n-1
   cycles {1, 2}, the period-5 cycle through 5 with odd values {5, 7}, and
   the period-18 cycle through 17 with the seven stated odd values, all
   with 3^a > 2^e.

## (d) Strongest attack

The strongest attack targeted the claim that ties divergence to the shift:
every mu in V(s) gives [1] mass in [log2/log6, 1/2] and is supported on
X_s = pi(K), with the caveat that X_s may contain 0^infinity. The attack had
two parts.

First, could the cylinder value be pulled below log2/log6 along a
subsequence where the orbit dips? mu[1] = lim alpha_{k_i} along the
realizing subsequence, because [1] is clopen and its indicator is
continuous. Every subsequential limit of alpha_k is at least liminf
alpha_k. The (iii)(c) bound is a liminf over all k and uses only n_k >= 1
and E_k = o(k). A dip in n_k only makes log n_k smaller, and log n_k >= 0
is already the bound used. So no subsequence escapes.

Second, is the support claim consistent with (v)(b)? A low-density point
0^infinity in X_s does not contradict (iv), because (iv) says only that
each mu is supported in X_s, not that X_s carries only high-density
measures. The statement's caveat says exactly this. 0^infinity = pi(0), and
0^infinity lies in pi(K) iff 0 lies in K. Since 0 is not a positive orbit
value, that holds iff 0 lies in Lambda (L29 (iii) and (iv)). The proof's
route through sup_k v_2(n_k) agrees with this.

Leg 7 checks the measure-side facts on actual prefixes. Cylinder
frequencies satisfy the invariance defect
|f_k(w) - f_k(0w) - f_k(1w)| <= 2/k for words of length at most 4,
f_k(11) = 0 and f_k([1]) = alpha_k. The attack failed.

Other attacks that failed:

- Hunting for a pair where n_0 8^{a(k)} = 2^k outside {(2^m, m + 3j)}, or
  where n_k^2 = n_0^2 2^{k+3} outside {(1, 1)} (leg 1). None exists in the
  range, and the argument above rules them out in general.
- Checking the closed form of rho at every step, not only at the end
  (leg 1).
- Checking the exact multiplicative form of (ii),
  2^e n_k = n_0 3^a prod(1 + 1/(3 n_j)), with prod <= (4/3)^a and
  prod <= sum_{i<=a} S^i/i! <= exp(S) (leg 3).
- Testing the 5n+1 analog: every 5n+1 cycle found (through 1, 13 and 17)
  has 2^e > 5^a, consistent with the stated accounting (leg 5).
- Re-deriving 2^60 and 6^23 digit by digit, 23/60 - 1/3 = 1/20, e < 6 and
  the 2^{-72} arithmetic (leg 6).

## (e) Dependencies

Consumed rows, re-derived from the frozen bytes:

- **L29.** Statement: "equivalently unbounded, L29", "L29's working object"
  K, Lambda and "L29's criterion". Proof: L29's divergence package
  (n_k -> infinity, distinct values) in (ii), and the degenerate-point
  criterion in (v)(b).
- **L30.** Statement: pi, Sigma_GM, Q and mu_M. Proof: no factor 11 in
  (iii)(a), pi = psi o Q in (iii)(e), pi a homeomorphism in (iv), and
  mu_M[1] = 1/3 in (iv).

The commissioner's list (L29, L30) is complete; no consumed row is omitted.
The "every element of a nontrivial cycle exceeds 2^71" input is an explicit
antecedent of a conditional clause. It is assumed, not certified, and the
statement presents it as conditional, so it is not an (e) citation. The
`tools` package definitions are definitional and are not ledger rows.

Standing read in `wiki/standing.md` at filing, 2026-10-07:

| id  | claim                 | area | status | tier | lean |
| --- | --------------------- | ---- | ------ | ---- | ---- |
| L29 | divergence dichotomy  | wall | proved | 1    |      |
| L30 | golden mean conjugacy | wall | proved | 1    |      |

Both stand at tier 1 with no stale mark; `wiki/lemmas.md` agrees. (e) is
satisfied.

## Findings

- **F1 (evidence, not load-bearing): tautological floor-chain tightness
  sub-check.** `evidence/main.py`, `check_tightness`, first expression. It
  has no failing input; witness: `decoration_probe.py` and
  `decoration_probe_output.txt`. Suggested repair: compute a(m) along the
  actual orbit of 2^m and check n_0 8^{a(k)} = 2^k at k = m + 3j; or
  replace the line with this review's leg 1 equality-set check. This
  finding does not affect the statement or the proof.

Observations (not defects):

- (iii)(b)'s "every inequality in the chain is tight" holds in the sense
  the proof gives: every link is an equality at the lap times k = 3j from
  n_0 = 1, and in the limit. It does not hold at every k (n_1 = 4 > 1).
- (v)(a)'s "0-runs of length up to log_2(current value)" is a valid upper
  bound but is never attained on a divergent orbit. v_2(n_k) = log_2 n_k
  would make n_k a power of 2, and the orbit would reach 1. This is
  harmless because the caveat restricts consumers and asserts nothing they
  could rely on.
- In the proof of (v)(a), "the factor k/(k + L), which is o(1) precisely
  when L = o(k)" should read "which tends to 1", or "the change in alpha is
  o(1)". This is wording in a caveat's justification and is not
  load-bearing.
- (iv)'s "no measure-theoretic input is used" is to be read with the Scope
  paragraph: weak-* compactness is used, and no reference measure is a
  premise.

## Verdict

**refutation-failed.** Every clause of the frozen L31 statement survived
the attacks above. The proof is complete and correct for clauses (i) to
(vi). The one conditional clause is properly exposed as conditional. Both
consumed premises stand at tier 1 with no stale mark. The single finding,
F1, is a tautological sub-check in the evidence program. It does not
support the statement or the proof, and the review's own leg 1 replaces it.
The grader should decide whether F1 needs a repair to the evidence program
before integration.
