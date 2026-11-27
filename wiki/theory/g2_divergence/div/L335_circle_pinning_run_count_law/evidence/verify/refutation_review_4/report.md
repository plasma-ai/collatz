---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_4/report
title: Refutation-charge review of L335 (circle pinning run-count law)
desc: |
  Refutation-charge whole-claim review of L335 as frozen at
  2026-11-11T00:28:46Z, by a fresh-context reviewer (Claude Opus 5.5):
  restatement, checklist verdicts, three weakest steps re-derived, the
  strongest attack on the passage from real arcs to integers, three exact
  legs and the dependency readings. Verdict: refutation-failed, with two
  defects outside theorem content (the evidence-check pointer in (f) and
  the forcing phrase in exploratory clause (g)).
tags: []
sources: []
created: 2026-11-11T02:59:46Z
updated: 2026-11-11T02:59:46Z
---

# Refutation-charge review of L335 (circle pinning run-count law)

## Subject

- **Reviewer.** A fresh-context refutation-charge reviewer: a Claude Opus 5.5 session that started with no prior context on L335, its premises, its author or any earlier review or grade. The reviewer is independent of the claim's author, of anyone who helped construct the claim, of the preparer of the assignment and of the grader.
- **Claim.** L335: the whole `statement:` field of `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md` (clauses (a)-(g), the GUARD, the FENCES and the closing bracket), together with its supplied proof and evidence.
- **Frozen subject**, by repository-relative path, as frozen at 2026-11-11T00:28:46Z:
  - `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md` (the `statement:` field only);
  - `.../L335_circle_pinning_run_count_law/_proof.md`;
  - `.../L335_circle_pinning_run_count_law/evidence/main.py`;
  - `.../L335_circle_pinning_run_count_law/evidence/_index.md` (less the `verify/` link paragraph and one sentence, as the extraction states);
  - the `statement:` fields of `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`, `.../L327_occupancy_criterion_capacity/_index.md`, `.../L329_inblock_dwell_rigidity/_index.md` and `.../L330_entry_crossing_run_ledger/_index.md`;
  - the header and the L325, L327, L329 and L330 rows of `wiki/standing.md`;
  - `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`.
- **Date of examination:** 2026-11-11 (UTC).
- **Scope and convention.** Every clause of the statement field, read under its inline convention:
  - the map is T(x) = (3x+1)/2 for odd x and x/2 for even x;
  - odd points are read in Syracuse form, x -> (3x+1)/2^v with v = v_2(3x+1);
  - j >= 2 and B_j = [2^j, 2^{j+1});
  - runs, dwell, internal words, E_min, W and L* are as in L329's statement field (supplied).

  The card has no separate Conventions or Scope paragraph at the pinned revision.

- **Independent reasoning.** Sections (a)-(e) below, "Remaining clauses re-derived", "Imported facts re-derived", and three computational legs.
- **Code and rerun.** The legs sit in this folder with their recorded outputs beside them. Run them from this folder with Python 3.9 or later and the standard library only:
  - `python3 leg1_circle_complexity.py` (about 1.5 s; `--quick` about 0.3 s);
  - `python3 leg2_block_census.py` (about 30 s; `--quick` under 1 s);
  - `python3 leg3_counts_certificates.py` (about 11 s).

  Each leg prints one line per check, ends with ALL CHECKS PASS or names the failures, and exits nonzero on any failure. None imports the subject's program, the `tools` modules or the import shim.

## Independence

- **Separation from authorship.** The reviewer did not write, discuss or see drafts of L335 or its premises. There was no contact with the author, the preparer, other reviewers or the grader before filing.
- **Material read.**
  - The assignment.
  - Every file under `subject/`: the manifest, the four L335 files, the four premise statement fields, the standing-row excerpt and the three `tools/core` modules.
  - The two files of the preparer's import shim under `run/`.
  - The reviewer's own files.

  The only repository access was the assignment's dependency-standing lookup, run once (see (e)), plus `git hash-object` on subject files. A listing of this review's top-level folder showed the names `prep`, `run` and `subject`; nothing under `prep/` was opened or listed.

- **Frozen subject unchanged.** At the start, the whole-file extractions (`_proof.md`, `evidence/main.py` and the three `tools/core` modules) hashed to the source objects named in the manifest. Before filing, every subject file gave the same identity as at the start. The excerpted files differ from their source objects, as the manifest says they should. The subject files are read-only, and nothing was written under `subject/` or `run/`.
- **Exposure.** No excluded material reached the reviewer: no card body text or tier; no earlier review, report, grade or verification leg of L335 or of a premise; no author notes or research collection. The session began with general operating instructions (organization-wide agent guidance on workflow and writing style). They contain nothing about L335, its premises or this program's mathematics. The commissioning text said that sibling folders hold reviews of the premises; none was opened. There was no web use apart from the repository fetch that the standing lookup requires.
- **Subject program rerun.** The evidence page's rerun line runs from the repository root, which is outside the read set. I used the assignment's substitute command (its section 3.4). I read the shim first: it only re-exports Checker, evidence_parser and syr_step from the frozen copies.

## (a) Restatement

**Setting.** Fix j >= 2. Syr(x) = (3x+1)/2^{v(x)}, with v(x) = v_2(3x+1), is the odd-to-odd step of T. Let b_j = floor((2^{j+2}-2)/3), and let gamma_j = (2^{j+2}-1)/3, the real point where 3x+1 = 2^{j+2}.

For odd x in B_j, dwell_j(x) is the number of terms of x, Syr(x), Syr^2(x), ... before the first term outside B_j. So dwell_j(x) >= L exactly when x, ..., Syr^{L-1}(x) all lie in B_j. On any orbit with pairwise distinct values, a j-run that starts at x has dwell dwell_j(x).

Clauses (a)-(e) hold for every odd integer of every block (in (a) and (b), for every real point too). The orbit statements are corollaries with explicit hypotheses.

**(a)** Let f(x) = (3x+1)/2 on [2^j, gamma_j) and f(x) = (3x+1)/4 on [gamma_j, 2^{j+1}). For every j >= 2:

- (i) both branches are strictly increasing, with images [(3*2^j+1)/2, 2^{j+1}) and [2^j, (3*2^{j+1}+1)/4), both inside B_j;
- (ii) the images are disjoint, separated by a gap [3*2^{j-1}+1/4, 3*2^{j-1}+1/2) of length 1/4, so f is injective;
- (iii) (3 gamma_j+1)/2 = 2^{j+1} and (3 gamma_j+1)/4 = 2^j. So on the circle C_j (B_j with 2^{j+1} glued to 2^j), f is an injective, orientation-preserving circle map. It is continuous except for one jump at the seam, and gamma_j is the only point it maps to the seam;
- (iv) for odd integers x other than gamma_j, x <= b_j iff x < gamma_j. Here b_j < gamma_j <= b_j+1, with equality iff j is even. gamma_j is an integer iff j is even. It is then odd, v_2(3 gamma_j+1) = j+2 >= 4, and its next odd point is 1, so it always leaves the block and dwell_j(gamma_j) = 1. Whenever the next odd point of an odd x in B_j stays in B_j, that point is f(x), and v(x) equals the region letter of x (1 on [2^j, gamma_j), 2 on [gamma_j, 2^{j+1})).

**(b)** For every j >= 2 and m >= 1, let p_j(m) be the number of distinct length-m letter words over all real points of C_j. Then p_j(m) <= m+1. The word changes only at the points of S_m = {seam} ∪ {f^{-k}(gamma_j) : k <= m-1}, which number at most m+1. Each point of S_m carries the word of the arc to its right.

- Finite datum, explicitly not a for-all claim: p_j(m) = m+1 at m = L*(j)-1 for j = 2..16, and at every (j, m) with 3 <= j <= 16 and m <= 20.
- Proved for all m: at j = 2 the chain dies at 19/3, which lies in [25/4, 13/2), and p_2(m) = 3 for every m >= 2.
- Comparison: m+1 < W(m) for every m >= 5.

**(c)** For every j >= 2 and L >= 2, #{odd x in B_j : dwell_j(x) >= L} <= 2^{j-E_min(L)} + L.

- Corollary: on any positive orbit with pairwise distinct values (any divergent orbit qualifies), R_j(L) obeys the same bound.
- Comparison with L329(c)'s bound W(L-1) max(1, 2^{j+1-E_min(L)}): the new bound is strictly smaller at every j for every L >= 6. The old bound is strictly smaller at exactly seven pairs: (2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (5,5). All seven have E_min(L) >= j+1.
- Both bounds are asserted valid.

**(d)** For every j >= 2, H_j := #{odd x in B_j : dwell_j(x) >= L*(j)} <= L*(j) <= (2/3)(j+1)+3.

**(e)** Let tail(L_0) = sum_{L > L_0} 2^{-E_min(L)}. It equals (12/7) 8^{-L_0/2} for even L_0 and (5/7) 8^{-(L_0-1)/2} for odd L_0. Let delta'(L_0) = L_0 2^{-E_min(L_0)} + tail(L_0). For every j >= 2 and every 2 <= L_0 < L*(j):

2^{-j} sum{dwell_j(x) : x odd in B_j, L_0 <= dwell_j(x) < L*(j)} <= delta'(L_0) + Q_j(L_0) 2^{-j},

where Q_j(L_0) = L_0^2 + sum_{L_0 < L < L*(j)} L <= L_0^2 + L*(j)^2/2.

- Exact values: delta'(5) = 5/56; delta'(10) = 73/57344 < 13/10^4; delta'(15) = 55/7340032 < 8/10^6; delta'(20) = 143/1879048192 < 8/10^8.
- The bound decays by 2^{-3} every two dwell steps.
- For fixed L_0, the term Q_j 2^{-j} is summable over j. delta'(L_0) does not depend on j, so it is not summable over blocks.

**(f)** Conditional statement. Take a divergent orbit, a block index j_1 >= 2, and caps D_j such that every hover run (dwell >= L*(j)) in every B_j with j >= j_1 has dwell <= D_j. Then the hover mass sum dwell 2^{-j} is at most sum_{j >= j_1} L*(j) D_j 2^{-j}, plus a finite contribution from blocks j < j_1. So the hover mass is finite whenever that series converges.

- D_j = 2^j/(j+1)^3 qualifies, with sum_{j>=2} L*(j)/(j+1)^3 <= 13/12, certified exactly.
- D_j = 2^{beta j} qualifies for every fixed beta < 1. This contains L330(e)'s range beta < 18/25.
- A cap of capacity order makes the terms grow linearly, so this criterion needs caps a factor j^{2+eps} below capacity.
- No cap is proved; the cap is a hypothesis.

**(g)** Labelled exploratory and framing grade, not theorem content.

**GUARD and FENCES.**

- No sub-L3 strip-language result is consumed.
- Real-arc counting bounds integer realizers only from above.
- No dwell cap is proved.
- (c) is per-block counting and cannot by itself give a summable-over-j bound.
- Census legs are finite verification.

## (b) Checklist verdicts

### Canonical failure modes

- **"Almost all" quietly upgraded to "all": not triggered.** No density or almost-all statement appears. Each "for every" clause has an all-members proof, re-derived below. The sharpness datum is labelled finite.
- **Induction that presupposes termination: not triggered.** (c)-(e) use dwell only through the events {dwell >= L}, which need no termination. On a divergent orbit a run must end, because the orbit cannot stay in a finite block. One definitional edge (a hypothetical cycle inside a block) is noted under Other findings; no clause depends on it.
- **Probabilistic or averaging heuristics presented as proofs: not triggered.** The (e) "mass" is an exact finite sum. The only heuristic text is (g), which is labelled non-theorem.
- **Circular use of a statement equivalent to the claim: not triggered.** The proof imports L329(a), L329(b) (no 11), L329(c) (Lemma T) and L325(a). None is equivalent to an L335 clause. L329(c)'s count law is not used to prove (c).
- **Exceptional sets dropped from density arguments: not triggered.** These exceptions are all carried explicitly: the integer gamma_j at even j, the j = 2 sharpness exception, and the blocks j < j_1 as a finite prefix. B_0 and B_1 are outside every clause.
- **Finite verification cited as more than base-case coverage: not triggered.**
  - The sharpness datum is labelled "never a for-all-m claim".
  - The comparison grid is cited only as confirming an analytic proof "on its range".
  - 13/12 combines an exact finite sum with a proved tail bound.
  - The FENCES say census legs are finite.
- **Convergence of a relaxed or averaged system standing in for the actual objects: not triggered.** f is not a relaxation. It equals the integer step exactly on every continuing point ((a)(iv)), and it is used only to bound integer realizers from above.

### Named patterns

- **Model-class transport: inapplicable.** No axiom system or certificate class is involved.
- **Uniformity over an infinite family from finitely many instances: not triggered.** Every constant is explicit and proved for all j and L. The "seven points" and "every L >= 6 at every j" statements are proved analytically for all j (see (c), step 3).
- **Extremal claims audited in the claim's own units: done, no failure.**
  - p_j(m) was recomputed as the count itself, by a different route (leg 1).
  - The set where the old law is smaller was found by comparing the two laws themselves in exact rationals (leg 3), and re-derived for all j.
  - The 13/12 bound was checked on the sum itself, which lies in [0.354944, 0.355110].
- **Consequence sentences are claim surfaces: each one attacked.** All hold except the forcing phrase in non-theorem clause (g).
  - (a)(ii) "so f is injective": holds.
  - (a)(iii), the circle-map properties and the unique seam preimage: hold. The lift is continuous at gamma_j and jumps forward by exactly 1/4 at the seam (leg 1, check A).
  - (a)(iv) "always exits, never internal": holds; the next odd point is 1.
  - (b) "|S_m| <= m+1" and "so p_j(m) <= m+1": hold (step 1 below).
  - (b) "p_2(m) = 3 for all m >= 2": holds for all m, by proof.
  - (b) "p_j(m) = m+1 wins from m = 5 on": holds, since W(m+1) - W(m) = W(m-4) >= 2 from m = 5.
  - (c), the orbit corollary: holds.
  - (c) "smaller for every L >= 6" and "exactly 7": hold (step 3).
  - (c) "Both stand; a consumer cites the minimum": holds. L329(c)'s law is re-derived below in a stronger form.
  - (d) "LINEAR in j": holds.
  - (e) "Q_j 2^{-j} summable; delta' never sums over blocks": holds for fixed L_0.
  - (f) "closed by ANY cap sequence with convergent sum": holds as a conditional.
  - (f) displays and "widening L330(e)": hold.
  - (f) "one factor of j^{2+eps} below capacity": holds for this criterion. Caps 2^j/j^{2+eps} with eps > 0 suffice. Caps 2^j/j^2 do not, since L*(j)/j^2 ~ (2/3)/j.
  - FENCES "(c) cannot by itself produce a summable bound": holds. (c) is true for the integers of every block, so it is consistent with every occupancy pattern. At L = 2 it allows density 1/2, and it says nothing about dwell-1 points.
  - **(g) "mass mu_j forces non-hover dwells <= c log(1/mu_j), c = (2/3)(1+o(1))": forcing phrasing.** mu_j is undefined and the log base is not stated. Read literally, as a cap on each non-hover dwell with c = 2/3, it is false. Witness: x = 825 in B_9 has the run 825, 619, 929, 697, 523, 785, 589. Its letters are 2,1,2,2,1,2, and it exits with v = 3 to 221. Its dwell 7 is below L*(9) = 8, so the run is non-hover. Any orbit through 825 has mu_9 >= 7/512, and (2/3) log_2(512/7) < 4.2 < 7. The unspecified 1+o(1) makes the sentence unfalsifiable by finite data. The budget form does follow from (e): mass at dwell >= L_0 is at most delta'(L_0) + Q_j 2^{-j}. So a block mass mu_j at dwell >= L_0 needs L_0 <= (2/3)(1+o(1)) log_2(1/mu_j) as mu_j -> 0, with mu_j much larger than j^2 2^{-j}. (g) declares itself not theorem content, so this is not a defect of the theorem. If (g) is kept, restate it in this budget form.
- **Carry hypotheses actually used: pass.** "Pairwise distinct values", "divergent" and the cap hypothesis, 2 <= L_0 < L*(j), and j >= 2 are all carried where they are used. No realizability hypothesis is assumed: (c) bounds integer realizers from above only.
- **A composition inherits its unproved premises: pass on content; standing is under (e).** Each consumed clause is asserted outright in the supplied source statement: L329(a), L329(b)'s no-11 clause, L329(c)'s Lemma T and count law, and L325(a)'s distinct-values sentence. None is left owed. Each is also re-derived below.
- **Reproducibility notes are claims: one mismatch, which does not change the verdict.**
  - With the substitute command, --quick and full each print 20 named checks and ALL CHECKS PASS, exit 0, in about 0.2 s. This matches the runtime note and "both modes cover every check". The repository rerun line itself is outside the read set.
  - Mismatch: `_proof.md` (f) Display 1 cites the 13/12 certificate as "(evidence check 7, exact rationals)". In `evidence/main.py`, item and section 7 are the suppression sharpening (e). The 13/12 certificate is item and section 8, printed as "13/12 certificate: exact partial sum j = 2..300 plus 1/301 tail". The pointer should read "evidence check 8". The certificate exists, passes, and is independently confirmed (leg 3, check 7), so no step is left unsupported.
  - Minor wording: the comparison grid is described as "exact integers", but the program compares exact Fractions.
- **Verifier quotations: inapplicable.** No verifier ruling is quoted in the subject.
- **Verdict words spelled in full: complied with.**
- **Certified-bracket functions fail loudly: pass.**
  - The subject's cylinder_census raises past its cap.
  - In the legs, preimage solving raises on a double preimage, the dwell routine raises on a cycle inside a block, and the 13/12 sum is rounded in both directions.
  - Hand-derived instances agree with the code: j = 3, m = 3 gives cuts {8, 233/27, 31/3, 121/9} and words 121, 122, 212, 221; delta'(5) = 5/64 + 5/448 = 5/56.
- **A harness leg with no failing input is decoration: three weak checks in the subject program, none load-bearing.**
  - "widening chain 18/25 < 9/10 < 1" compares constants only, so it is decoration.
  - "hover linearization (d): H_j <= L*(j) on census" has no power on its range: H_j = 0 there, and on the reviewer's census up to j = 24. (d) rests on its short proof, re-derived below.
  - "partial sums below the exact closed form" in the beta = 9/10 display holds automatically. That check's content is 2*934^10 > 10^30 and L*(j) <= j+5.

  Every other subject check fails on a concrete wrong input. Each reviewer check is listed with the input that would make it fail (see Computational legs). Leg 2 also carries negative controls NC1-NC3. Scratch mutations, not filed, confirmed that the checks bite:

  - closing the letter cells on the right fails leg 1, check B4;
  - dropping the low-branch preimages fails leg 2, check 5;
  - shrinking the law's main term to a third fails leg 2, check 6a.
- **A gate that reads caches: not triggered.** The subject program and the legs recompute everything from scratch.

### Collatz-specific item

- **2-adic conjugacy misuse: not triggered.** Lemma T is used only in the direction "two positive integers with the same first N T-parities are congruent mod 2^N". That is a statement about integers, proved below by induction.

### Neighboring disciplines

- **Correlated samples: no statistical inference is drawn.** The reference orbits are finite checks of a proved corollary.
- **Coverage: each subject check matches its stated range, and the for-all clauses rest on proofs.** Two coverage notes: the (d) census check is vacuous, and --quick covers the sharpness datum only up to j = 8, as the program's docstring states.

## (c) Weakest steps, re-derived

### Step 1: the cut set and right-continuity in (b)

Let l(y) be the region letter. List the points of S_m in [2^j, 2^{j+1}) as 2^j = c_1 < ... < c_n, and let A_i = [c_i, c_{i+1}), with c_{n+1} = 2^{j+1}.

Claim: for every k < m, f^k is affine and increasing on A_i, and f^k(A_i) is a half-open interval inside one letter cell.

Proof by induction on k:

- **k = 0.** 2^j and gamma_j are in S_m, so A_i lies inside one cell.
- **k to k+1 <= m-1.** f is affine on the cell that holds I_k = f^k(A_i). So I_{k+1} is a half-open interval, and it lies inside B_j by (a)(i). Suppose gamma_j were interior to I_{k+1}. Then some interior x of A_i would satisfy f^{k+1}(x) = gamma_j, so x would be in f^{-(k+1)}(gamma_j), which is part of S_m. That is impossible. The seam is never interior to I_k, because each I_k is a real subinterval of [2^j, 2^{j+1}).

So the word is constant on each half-open A_i, including its left endpoint. That is the right-continuity claim, with no limit argument needed, and it gives p_j(m) <= n = |S_m|.

Injectivity makes each f^{-k}(gamma_j) empty or one point. Together with f^{-1}(seam) = {gamma_j}, the union over i < m of f^{-i}({seam, gamma_j}) has at most m+1 points.

Leg 1 confirms each ingredient exactly for j <= 40 and m <= 60:

- the seam chain is the gamma chain shifted by one step (check B1);
- every open arc's forward images avoid gamma_j (check B3);
- every cut point carries its right arc's word (check B4);
- adjacent arcs carry different words, so the cut set is exactly S_m (check B5).

### Step 2: from real arcs to integers in (c)

Let x be odd in B_j with dwell_j(x) >= L, and let x_{i+1} = Syr(x_i). For i < L-1 the next point x_{i+1} is in B_j, so:

- v = 1 forces x_i < gamma_j;
- v = 2 forces x_i >= gamma_j, and x_i != gamma_j because gamma_j has valuation j+2;
- v >= 3 is impossible, because (3x_i+1)/8 < 2^j.

So the intrinsic word w of x equals its f-word, and x_{i+1} = f(x_i).

No f-word contains 11: after letter 1 at y, f(y) >= (3*2^j+1)/2 > gamma_j. So E_w >= E_min(L).

The first E_w T-parities of x are 1 0^{v_0-1} 1 0^{v_1-1} ..., which w fixes. By Lemma T, all such x are congruent mod 2^{E_w}.

By step 1, every such x in an arc A_i of S_{L-1} carries the arc's word. A residue class mod 2^E has fewer than |A_i|/2^E + 1 members in A_i. Summing over at most L arcs whose total length is 2^j gives the bound 2^{j-E_min(L)} + L.

Leg 2 checks every link of this argument on every odd integer of B_2..B_24, at every L:

- the letter dichotomy;
- the interface at full run length, with Syr^k(x) = f^k(x) exactly;
- no 11 and no 222;
- one residue class per word;
- the per-arc inequality;
- the law itself.

The largest ratio of count to bound is just below 4/9 and is attained at L = 3. The "+L" term is never needed on the census.

### Step 3: the comparison in (c), for all j

Write t = 2^{j-E_min(L)}. The new bound is t + L and the old is W(L-1) max(1, 2t).

- If t >= 1/2: old - new >= W - L - 1/2.
- If t < 1/2: old - new > W - L - 1/2.

So the new bound is smaller whenever W(L-1) >= L+1. That holds for every L >= 6: W(5) = 7, and W(m+1) - W(m) = W(m-4) >= 2 for m >= 5. The recurrence W(k) = W(k-2) + W(k-3) is checked in leg 3 by enumeration and by an automaton.

For L <= 5, W(L-1) = L:

- **L = 2:** t >= 2, and old = 4t > t + 2.
- **L = 3:** the old bound is smaller only at j = 2 (3 < 3.5). For j >= 3, old = 6t > t + 3.
- **L = 4:** the old bound is smaller only at j = 2 and 3, where old = 4 < t + 4. For j >= 4, old = 8t > t + 4.
- **L = 5:** the old bound is smaller only at j = 2..5, where old = 5 < t + 5. For j >= 6, old = 10t > t + 5.

That gives exactly the seven pairs, each with E_min(L) >= j+1. Leg 3 confirms this on j, L <= 400 in exact rationals, with no other pair where the old bound is smaller and no ties at L >= 6.

### Remaining clauses re-derived

- **(a).**
  - The images, the gap from (6*2^j+1)/4 to (6*2^j+2)/4, and 3 gamma_j + 1 = 2^{j+2} are direct.
  - Lift: F = (3x+1)/2 on [2^j, gamma_j) and (3x+1)/4 + 2^j on [gamma_j, 2^{j+1}). F is continuous at gamma_j, where both sides equal 2^{j+1}. At the seam it jumps forward by exactly 1/4.
  - On the low branch, the seam's preimage would be (2^{j+1}-1)/3 < 2^j, outside the domain. So gamma_j is the only preimage.
  - b_j = gamma_j - 1 for even j and gamma_j - 1/3 for odd j.
  - For even j, gamma_j is odd and 3 gamma_j + 1 = 2^{j+2}.
  - Leg 1, check A confirms all of this for j <= 200.
- **(b), j = 2.**
  - f^{-1}(5) = 19/3. f^{-1}(19/3) would be 35/9 < 4 or 73/9 >= 8, so it is empty, and S_m = {4, 5, 19/3}.
  - The arcs [4,5), [5,19/3) and [19/3,8) carry the words 12, 21 and 22.
  - f is total, so p_2 is nondecreasing, and p_2(m) = 3 for every m >= 2.
- **(b), sharpness datum.** Leg 1 recomputes it from the backward chain, a different route from the subject's forward cylinders, and confirms it.
  - Beyond the stated range equality does fail. For j >= 3 the first failures are at (j, m) = (3, 51) and (5, 47).
  - No other j from 3 to 40 fails up to m = 60.
  - So the hedge is needed, and it is in place.
- **(d).** L*(j) >= 2, and E_min(L*) >= j+1. So H_j <= L* + 1/2, and since H_j is an integer, H_j <= L*. Also L*(j) = 1 + ceil(2(j+1)/3) <= (2/3)(j+1) + 5/3, checked in leg 3 for j <= 20000.
- **(e).**
  - Layer sums give sum d <= L_0 N(L_0) + sum_{L_0 < L < L*} N(L). Insert (c), and use the tail and L*(L*-1)/2 bounds.
  - The tail formulas follow from separate even and odd geometric sums. Leg 3 checks the closed forms against this parity-split sum for L_0 <= 300, and also checks the display values and the Q_j bound.
  - Leg 2 checks the mass inequality exhaustively for j <= 24. The largest ratio of mass to bound is 0.42.
- **(f).**
  - A divergent orbit has distinct values, so distinct hover runs in B_j have distinct entries. There are at most H_j <= L*(j) of them, each with dwell <= D_j.
  - Blocks j < j_1 hold finitely many distinct odd values.
  - 13/12: directed-rounding sums up to j = 4000, plus the tail bound (2/3)/4001 + (5/3)/(2*4001^2), put the true sum in [0.354944, 0.355110] (leg 3, check 7).
  - For beta < 1, the series converges by the ratio test.

### Imported facts re-derived

- **L329(a).** This is step 2.
- **L329(b).**
  - No 11: step 2.
  - No 222: a fourth in-block point would need (27x+37)/64 >= 2^j, so x > 2^{j+1}, which is impossible.
- **L329(c), Lemma T, the injective half.** Induction on N. Suppose x and y share their first N T-parities, so both have parity e. By induction T(x) ≡ T(y) mod 2^{N-1}. Then 3^e(x-y) ≡ 0 mod 2^N, so x ≡ y mod 2^N. Leg 3 checks the full bijection for N <= 16.
- **L329(c), count law (used for "Both stand").**
  - There are at most W(L-1) words of length L-1 without 11 or 222.
  - Each word's realizers form one residue class mod 2^{E_w}, with E_w >= E_min(L).
  - Such a class has at most max(1, 2^{j-E_w}) members in B_j.
  - So R_j(L) <= W(L-1) max(1, 2^{j-E_min(L)}), which is at most L329(c)'s bound (leg 2, check 6b).
- **L325(a), the part used.** A positive orbit with a repeated value is eventually periodic, hence bounded. So a divergent orbit has pairwise distinct values.

## (d) Strongest attack

The strongest attack targeted the conversion of real arcs into an integer count in (c), and behind it the cut-set bound of (b). (c) takes its count of at most L arcs from (b), so a failure in any of these places would bring down both:

- a cut point carrying a word other than its arc's;
- the word changing inside an arc;
- an integer with dwell >= L whose intrinsic word differs from its arc's f-word (as gamma_j's does: its v = j+2, while its region letter is 2);
- the realizers in one arc splitting across residue classes.

The attack had four parts.

- **Boundary points.** I tested every cut point: the seam, gamma_j, which is an integer at even j, and every pull-back of gamma_j. The cells and branch domains are closed on the left, and f maps each right half-neighbourhood [c, c+eps) into a right half-neighbourhood of f(c). At gamma_j, the high branch starts exactly at the seam value. Step 1 replaces the open-arc argument by an induction on half-open arcs. Leg 1, check B4 confirms the property exactly, and a mutation that closes the cells on the right makes it fail.
- **Integer words against arc words.** The interface (a)(iv) holds on every continuing step, and gamma_j always exits. Leg 2 tests all of about 16.8 million odd integers in B_2..B_24, at full run length and arc by arc.
- **Direct counterexample search for (c)-(e).** On the census for j <= 24, counts stay below 4/9 of the (c) bound, H_j = 0, and the (e) mass stays at or below 0.42 of its bound. The margin comes from realized words having E_w well above E_min. The theorem does not need it.
- **Definitional edge.** For a hypothetical cycle inside a block, read dwell as infinite or as the cycle length. Either way, {dwell >= L} is contained in {stays L-1 steps}, which is the set the proof bounds. So (c)-(e) survive, and (f) concerns only divergent orbits.

The attack failed because the mechanism is exact. On continuing points the integer step is the real map. The word is constant on half-open arcs cut by an injective backward chain. Realizers of a word are pinned to one residue class.

Two defects were found outside theorem content:

- the mis-numbered pointer "evidence check 7" in `_proof.md` (f), which should be check 8;
- the forcing phrase in (g), false under a literal c = 2/3 reading, with witness x = 825 at j = 9.

## (e) Dependencies

### Consumed rows by role

- **Load-bearing:**
  - L329(a), the letter dichotomy, used in (a)(iv) and through it in (c)-(f);
  - L329(b), the no-11 clause, used in (c);
  - L329(c), Lemma T, used in (c)-(f);
  - L325(a), that non-eventually-periodic orbits have distinct values, used to apply the (c) corollary to divergent orbits and in (f).
- **Load-bearing for one consequence sentence only:** L329(c)'s count law, for "Both stand".
- **Definitional:** L329's setting. I confirmed it is well-defined from its explicit definitions, without using any asserted L329 result. E_min and L* are also restated in L335 itself.
- **Comparison, fence or terminology only:**
  - L329(c)'s bound W(m) <= 2(4/3)^m, L329(d) and L329(e);
  - L330(e), including the remark "which remains true", which is L330's own content;
  - L327(c), and the L327(b) capacity figure;
  - L325(c)(5).

Every load-bearing clause is re-derived above. The ledger rule is applied below as written; whether these derivations discharge the citations is for the grader.

### Readings

- **Live rows**, read at 2026-11-11T01:29:39Z from `wiki/standing.md` on the default branch using the assignment's lookup:
  - L325 proved, tier 1;
  - L327 proved, tier 0;
  - L329 proved, tier 1;
  - L330 proved, tier 1;
  - no stale mark in any of these rows.

  These rows differ from the pinned rows for L325 and L329, which are tier 0 there. They may describe a different premise text, and I cannot check which text the live tier covers. **Result: (e) passes,** provided the grader confirms that the live tier-1 standing of L329 and L325 covers the consumed clauses as they read in the pinned statement fields. L327 is tier 0 but is not load-bearing.

- **Pinned-revision rows:** L325 tier 0, L327 tier 0, L329 tier 0, L330 tier 1. **Result: (e) fails,** because the load-bearing clauses of L329 and L325 stand at tier 0.
- **Prospective reading,** with L325 and L329 at tier 1. **Result: (e) passes.**

### Assignment-list disclosures

No consumed row is missing from the assignment's list. Two consumption sites are missing:

- `_proof.md` (f) Display 2 uses L327(b)'s capacity figure (dwell <= 2^j/3 + 3) without citing it. It is not load-bearing: any cap of order 2^j gives the same result, for example the trivial bound 2^{j-1}.
- `_proof.md` (f) uses L325(a)'s distinct-values sentence without citing it at that spot.

## Other findings

None of these changes the verdict.

1. In `_proof.md` (f) Display 1, "evidence check 7" should read "evidence check 8".
2. The (g) forcing phrase should be restated in the budget form given above, or the parenthetical deleted.
3. dwell_j is undefined on a hypothetical Syracuse cycle inside one block. No clause depends on it, and a one-line convention would close the gap.
4. The comparison grid is called "exact integers"; it uses exact rationals.
5. Census data for j <= 24 (finite data only):
   - H_j = 0;
   - the largest dwell in B_j lies between L*(j)-4 and L*(j)-1;
   - the "+L" term of (c) is never needed.

## Computational legs

All three legs use exact integer or Fraction arithmetic, are deterministic, and exit 1 on any failure.

**leg1_circle_complexity.py** (output in .out). It builds the coding partition from the backward chain, not by forward cylinder refinement. Each check fails on the input named:

- **A:** the (a) identities for j <= 200. Fails on a wrong image, gap, seam or parity identity, or a lift jump other than 1/4.
- **B1:** the seam chain is the gamma chain shifted by one. Fails if the seam had a second preimage.
- **B2:** |S_m| and p_j(m) are at most m+1. Fails on any coding with more than m+1 words.
- **B3:** exact forward intervals. Fails if an arc's image straddles gamma_j.
- **B4:** a cut point's word equals its right arc's. Fails if the cells are closed on the right.
- **B5:** adjacent arcs differ. Fails if a cut point were redundant.
- **C1, C2:** the sharpness datum and the j = 2 facts. Fail on p < m+1 in range.
- **D:** the hand instance at j = 3, m = 3.
- The output also records where equality first fails beyond the stated range.

**leg2_block_census.py** (output in .out). Exhaustive for j = 2..24, with its own valuation routine and memoized pointer chasing.

- Checks 1-8 are listed in step 2 and under "Remaining clauses re-derived".
- Check 9 covers 2003 orbits.
- Negative controls, each of which must find a violation:
  - NC1: dropping the per-arc +1;
  - NC2: a main term four times smaller;
  - NC3: an (e) bound four times smaller.

**leg3_counts_certificates.py** (output in .out). Each check fails on a wrong constant, a wrong recurrence, a wrong seven-point set, or a sum above 13/12.

- W(m) by enumeration and by automaton;
- the L*(j) closed form;
- the comparison grid for j, L <= 400;
- the tails, against the parity-split sum and partial-sum brackets;
- the delta' values;
- the Q_j bound;
- 13/12 by directed rounding to j = 4000;
- Lemma T for N <= 16;
- the hand value delta'(5).

## Verdict

**refutation-failed.** The frozen statement of L335 and its supplied proof survived the commissioned attacks. Every theorem clause (a)-(f), and every consequence sentence of theorem content, was re-derived independently and checked by independent exact computation. No counterexample, invalid step or unproved load-bearing step was found.

Two defects outside theorem content should be corrected:

- the pointer "evidence check 7" in `_proof.md` (f), which should be check 8;
- the forcing phrase in exploratory clause (g).

Part (e) passes under the live reading, subject to the grader confirming that the live tier-1 rows of L325 and L329 cover the pinned statement texts. It also passes under the prospective reading. It fails under the pinned-revision reading, where L329 and L325 stand at tier 0. The grader applies the reading in force.
