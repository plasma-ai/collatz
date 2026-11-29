---
name: theory/g1_tower/L13493_increasing_hop_window_count/evidence/verify/refutation_review/report
title: "Refutation review of claim L13493: windows of k hops whose hop lengths increase"
desc: |
  Refutation-charge whole-claim review of L13493 (windows whose hop
  lengths increase), examined 2026-11-29 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: the application of the
  published theorem clause by clause against the library's pages, the
  count of profiles computed exactly, the proof's identities on windows
  read off forward orbits, the independence lemma with its hypothesis
  weakened, and the clause for one hop by exhaustive search. Findings are
  disclosures or cosmetic, none in the statement field or the proof's
  steps. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T11:44:02Z
updated: 2026-11-29T11:44:02Z
---

# Refutation review of claim L13493: windows of k hops whose hop lengths increase

***

## Subject

- **Role.** I am a fresh-context reviewer. I am not the author. I was given only this assignment. Model: Claude Opus 5.5.
- **Independence facts.** I had no part in building the claim, its proof or its evidence. I read only the commissioned folder, and the Independence section below lists what I read.
- **Frozen subject.** Frozen 2026-11-29 at 10:26:36Z, at these repository-relative paths:
  - `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_index.md`: only its `statement:` field and its Statement section;
  - `wiki/theory/g1_tower/L13493_increasing_hop_window_count/_proof.md`;
  - `wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/_index.md`;
  - `wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py`;
  - the premise pages `library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1.md` and `.../definitions.md`, as copied into `subject/premises/`.
- **Claim scope and convention.** `[map: T]`: T(x) = x/2 for even x and (3x+1)/2 for odd x, on the positive integers. log2 is base 2; ln and exp are natural. The claim says M <= exp(1000k) for every finite sequence of admissible windows of k hops whose hop lengths increase strictly in every position. It also says that no window is admissible when k = 1. It depends on Evertse and Ferretti (2013), Theorem 3.1, as published.
- **Independent reasoning.** I re-derived every step of the proof by hand. I checked the application of Theorem 3.1 clause by clause against `subject/premises/`.
- **Computation.** I wrote four programs, given in full under "Programs": `certified_numerics.py`, `windows_forward.py`, `chains_independence.py` and `short_windows_search.py`. They are filed beside this report. They use only the Python standard library and exact integer or rational arithmetic. Rerun each one with:
  `nice -n 19 uv run --no-sync --directory <checkout at the frozen text> python <path to program> [arguments]`.
  Plain `python3 <program> [arguments]` (Python 3.9 or later) also works. Each program's arguments are given with its code.

## Independence

- **Separation from authorship.** I am a fresh-context agent launched by a coordinating agent. The hand-off message contained only the rules for running commands, the path of the checkout, the frozen-evidence command and my scratch path. It contained no mathematical content and no conclusion of the author's.
- **Material allowed and actually read.**
  - `assignment.md` and `contract.md`.
  - `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`.
  - `subject/premises/theorem_3_1.md` and `subject/premises/definitions.md`.
  - I also listed the directory entries of `subject/`.
  - I opened no other file on the machine. That includes the checkout's files, the `tools` module that `main.py` imports, other claims, the ledger and the other library pages.
- **What I ran.**
  - The frozen evidence, in the named checkout, with the command given in the hand-off, both with and without `--quick`.
  - My own four programs, from my scratch folder, one at a time at `nice -n 19`.
  - No git commands, no network access, no web search.
- **Frozen subject unchanged.** I changed nothing outside my scratch folder. I was not allowed to open the checkout's files, so I could not compare its bytes with the extraction. The rerun printed exactly the 35 check labels and the sample counts (400, 300, 249 and so on) coded in the extracted `main.py`. That is consistent with identical code, but it is not a byte comparison.
- **Excluded exposure.**
  - The harness showed an org-wide agent instruction file at session start. It contains workflow and writing-style rules and nothing about this claim. It did not inform the mathematics.
  - I have general background knowledge of the subspace-theorem literature. I checked the theorem's hypotheses and conclusion only against the premise pages, and my verdict does not rest on recollection.
  - No other exposure occurred.

## (a) Restatement

Work with T on the positive integers, and write x_t = T^t(x).

- **Anchor.** An anchor of the orbit of x is a time c >= 0 with x_c odd and either c = 0 or x_(c-1) even.
- **Depth.** The depth of an anchor is d = v2(x_c + 1) >= 1. The values at times c, ..., c+d-1 are odd and the value at time c+d is even.
- **Window.** Fix an integer k >= 1 and put n = k + 1. A window of k hops is a positive integer x with anchors c_0 < c_1 < ... < c_k of its orbit. The anchors need not be consecutive anchors of the orbit.
- **Window quantities.** For a window put:
  - d_i = v2(x_(c_i) + 1);
  - G_i = c_(i+1) - c_i - d_i;
  - K_i = G_i + d_(i+1), the i-th hop length, for 0 <= i < k;
  - N = K_0 + ... + K_(k-1);
  - h = log2(x_(c_0) + 1).
- **Admissible.** A window is admissible when:
  - (W1) 2 G_i < 3 d_(i+1) for every i < k;
  - (W2) N >= 100 h;
  - (W3) N >= 1000 n log2(2n).
- **Claim.** Fix k >= 1. Let W_1, ..., W_M be admissible windows of k hops. They may lie on the orbits of different starting integers. Suppose that for every r < M and every i < k, K_i(W_(r+1)) > K_i(W_r). Then M <= exp(1000 k).
- **Additional sentence.** For k = 1 there is no admissible window, so M = 0.
- **Conditionality.** The claim is a theorem conditional on Evertse and Ferretti (2013), Theorem 3.1, as published. The `statement:` field says this.

Strict increase between consecutive members implies strict increase between any earlier and any later member.

## (b) Checklist verdicts

| Item | Verdict | Basis |
| --- | --- | --- |
| "almost all" quietly upgraded to "all" | **Pass (not applicable)** | No density or "almost all" statement appears anywhere. The claim is a bound for every sequence, and the proof is deterministic. |
| induction that presupposes termination | **Pass** | The proof has three inductions: over the length s of a stretch (finite), over i <= k in (P) (finite), and over n for C(n) < e^(50n) (base n = 2, step valid for n >= 2). None assumes that any orbit reaches 1. |
| probabilistic or averaging heuristics as proofs | **Pass** | None. |
| circular use of a statement equivalent to the claim | **Pass** | No claim of the corpus is used. The only outside result is the published theorem. |
| exceptional sets dropped from density arguments | **Pass** | There is no density argument. The theorem's small-height solutions (H < C_1) are excluded because the proof shows H >= n^(200n) for every admissible window (F2). Nothing is dropped. |
| finite verification cited as more than base-case coverage | **Pass** | The proof and the evidence page both say the finite checks accompany the proof and do not replace it. The verified range of starts (about 2^71) is never used. Every constant is proved for all n (F4). |
| relaxed or averaged system standing in for the actual objects | **Pass** | The fixed systems of (G4) are relaxations. The implication runs from the actual object to the relaxed system: each real window satisfies its own profile's system. There is no averaging and no limiting step. |
| Model-class transport instead of entailment | **Not applicable** | No axiom systems or certificate classes are involved. |
| Uniformity over an infinite family asserted from finitely many instances | **Pass** | The variation bound 12, the per-place count e^(16n), C(n) < e^(50n), the cutoff and the final inequality are all proved analytically for every n >= 2 or k >= 1. The n-dependent constants (2400n, 7201n) are stated as functions of n. The computations up to n = 4000 (author) and n = 600 or 4000 (mine) are supplementary. |
| Extremal claims audited in the claim's own units | **Not applicable** | There is no sharpness or attained/unattained claim. The nonexistence sentence for k = 1 was checked in its own units, N against h, by exact comparisons 2^N against (x_(c_0)+1)^40 (F6). |
| Consequence sentences are claim surfaces | **Pass with one cosmetic finding** | Each "so" and "hence" sentence was attacked separately (sections (c) and (d), F3 to F7). All hold. Section 12's list of where (W1) and (W2) enter is incomplete but carries no load (F7). |
| Carry hypotheses actually used | **Pass** | Positivity of the orbit, (W1) to (W3) and the dependence on Theorem 3.1 are all explicit. |
| A composition inherits its unproved premises | **Pass, with disclosure** | The one outside premise, Theorem 3.1, is consumed exactly as the premise page states it (F2), and the `statement:` field names it. The extracted Statement section does not repeat the conditionality (F1). One proof sentence points to library material outside my read set (F8). |
| Reproducibility notes are claims | **Pass** | I reran the stated line. Full mode: 35 of 35 checks, exit 0, 6.9 s wall time (the page says "about ten seconds"). `--quick`: 32 of 32 checks, exit 0. Sample counts match the page. |
| Verifier quotations are claims | **Not applicable to the reviewer** | This is a grader check. For the record, the proof's quotation of the library read status ("claims checked … proof not verified") matches `premises/theorem_3_1.md`. |
| Verdict words spelled in full | **Complied** | |
| Certified-bracket functions fail loudly | **Pass** | The author's ball comparisons count only when certain. `grid_floor` returns None when a floor is not certain, and that fails the check. My enclosures use directed rounding with explicit tail bounds. A control shows they refuse a false bound just below the true value. |
| A harness leg with no failing input is decoration | **Pass with minor notes** | Two author legs are weak but carry no load (F9). Each of my legs has an injected or boundary input that makes it fail (controls in the outputs). |
| A gate that reads caches instead of re-running | **Pass** | `main.py` regenerates every quantity. It reads no cached summary. |
| 2-adic conjugacy misuse (repository addition) | **Pass** | Every valuation is of an actual integer: prefix sums of integer vectors built from real orbits. Nothing is transferred from the 2-adic shift. The author's windows are realized by actual positive integers and recomputed forward with T. Mine are read off forward orbits. |

The two neighbouring disciplines: no statistical inference is used, so correlated samples do not arise. Each finite check matches its stated coverage (F9).

## (c) Weakest steps, re-derived

**1. From exponents that depend on the window to finitely many fixed systems that meet Theorem 3.1.**

- Let x = z/g be the primitive vector of an admissible window and H = max x_j.
  - H > 1, because log2 H >= N - log2 n >= (999/1000) N.
  - Since x is primitive, ||x||_2 = ||x||_3 = 1 and ||x||_inf = H.
- For each place v and form L_(j,v), the ratio r = |L_(j,v)(x)|_v / ||x||_v is positive. Write r = H^(-u).
  - At inf and 3: u lies in [0, 1], because 1/H <= 1/x_j <= r <= 1.
  - For the sum form at 2: r = 2^(-N) exactly, so u = N / log2 H <= 1000/999.
- The product of all 3n ratios equals 2^(-N) times the product of out(x_j), divided by H^n, where out(y) is the part of y prime to 6. Since out(x_j) <= w_j, the product is at most 2^(-N) m_0 A_0 ... A_(k-1) H^(-n).
- So (sum u) log2 H >= n log2 H + N - log2 m_0 - sum_i log2 A_i.
  - By (T2), (W1) and (W2), N - log2 m_0 - sum_i log2 A_i > (1 - 1/100 - 3·alpha/5) N > (3/100) N.
  - Since log2 H < 2N, (3/100) N > (1/100) log2 H, which gives (M): sum u > n + 1/100.
- Take the floors p = floor(600 n u). Each of the 3n entries loses less than 1/(600n), so s(tau) = sum p / (600n) > n + 1/200.
- Rescale: f = -(p/(600n))·(n + 1/200)/s(tau).
  - The f sum to exactly -(n + 1/200).
  - Each f lies in [-u, 0], so r = H^(-u) <= H^f.
  - The exponents depend only on the profile tau.
- The cutoff of the theorem is n^(n/eps) = n^(200n). It holds because log2 H >= 1000 n log2(2n) - log2 n = 200 n log2 n + 1000 n + (800n - 1) log2 n.
- I re-derived every link and found it valid.

**2. Bounded variation and the single-exponential count.**

- Write z_j = 2^(s_j) 3^(t_j) w_j, where:
  - s runs from 0 up to S_(k-1) <= N and never decreases;
  - t runs from D down to 0 and never increases;
  - w_j >= 1.
- So the variation of log2 z_j is at most N + alpha D + 2·sum log2 w.
  - With D <= N + d_0 and d_0 <= N/100, this is below (1139/250) N.
  - At place 3 the same argument gives below (889/250) N.
  - At place 2 the sequence N, S_0, ..., S_(k-1) varies by at most 2N.
- The gcd g only shifts every entry by the same amount. Dividing by log2 H >= 0.999 N gives variations below 4556/999, 3556/999 and 2000/999, each below 5, so below 12.
- Scaling by 600n and flooring adds less than 1 per step, so each profile row has variation at most 7201 n and first entry in [0, 2400 n].
- The number of such integer sequences is (2400n + 1) times the number of integer points in the L1 ball of radius 7201n in Z^k.
  - The proof bounds this by e^(16n), and I re-derived its binomial and Stirling chain.
  - I also computed the count exactly for n <= 600 (F4). It is at most e^(10.58n).
- So there are fewer than e^(48n) profiles. Each gives at most C(n) < e^(50n) subspaces.

**3. Independence of windows whose hops increase.**

- Let Z be the n x n matrix whose rows are z^(1), ..., z^(n), listed in increasing hop order.
- Multiply by the upper-triangular matrix of ones. This leaves det Z unchanged and turns each entry into a prefix sum Y_(r,j) = 2^(S_j^(r)) 3^(...) m_j^(r), with m_j^(r) odd.
- In the expansion of det Y over bijections pi, the 2-adic valuation of the pi-term is V(pi) = sum_r S^(r)_(pi(r)).
- Suppose r < s and pi(r) < pi(s). Exchanging the two values lowers V by sum_(pi(r) <= q < pi(s)) (K_q^(s) - K_q^(r)). This is a nonempty sum of positive terms.
- So the only minimizer is the reverse diagonal, every other term has larger valuation, and det Z != 0.
- Hence a proper subspace defined over Q holds at most n - 1 windows of the sequence. So M <= (n - 1) e^(98n) = k e^(98(k+1)), which is below e^(1000k) for every k >= 1.
  - At k = 1: e^196 < e^1000. At k = 2: 2 e^294 < e^2000. In general ln k + 98k + 98 <= 99k + 97 < 1000k.

## (d) Strongest attack and why it failed

**Main attack: make the count escape single-exponential size, or let a window escape every fixed system.**

The exponents u_(j,v) come from the window itself. A plain grid on [0, 4]^(3n) at mesh 1/(600n) has about (2400n)^(3n) cells. That would give a bound like e^(c n log n), which would break exp(1000 k) for large k. So the proof needs three things:

- every admissible window's profile lies in the counted set of bounded-variation sequences;
- that set has single-exponential size;
- every system it indexes meets every hypothesis of Theorem 3.1.

I attacked each part.

- **(i) A profile outside the counted set.** This needs a range violation (u > 1000/999) or a variation violation (more than 7201n).
  - The range at the sum form needs log2 H >= 0.999 N, which follows from (W3) through log2 n <= N/1000.
  - The variation needs the monotone 2-parts and 3-parts and the budget (C) of the weights.
  - I re-derived both. Then I tested the integer forms of (T1) to (T4), (P), the valuations, the gcd facts, the bounds on H, the exact three-place product and the three variation bounds (before division by log2 H). The test ran on 551,419 windows read off forward orbits, including 9,012 with arbitrary non-consecutive anchors whose stretches contain whole odd runs. There were no failures.
- **(ii) A system that fails a hypothesis of the theorem.** I checked s(tau) > n + 1/200, f <= 0, sum f = -n - eps with eps = 1/200 in (0, 1], the determinants, H*, D and R clause by clause (F2). All hold.
- **(iii) A cutoff failure at small n.** At n = 2, (W3) forces N >= 4000, so log2 H >= 3999, far above 200·2·log2 2 = 400. The general identity is in (c) step 1.
- **(iv) The arithmetic of the count at every n.**
  - My exact count of the bounded-variation set is at most e^(10.576n) for n <= 600. The proof's analytic bound gives at most e^(14.865n) for all n.
  - C(n) < e^(50n) for n <= 4000 with certified enclosures. The worst case is n = 2, where ln C(2) = 52.9151 (my hand computation and the program agree), against 100.
  - The proof's induction factor 4672 < e^9 and its base C(2) < 1.2·10^23 are both certified.

None of these broke.

**Second attack: the margin of (M) at the edge of (W1) and (W2).**

- At the boundary 2G_i = 3d_(i+1) - 1 with N = 100h, the extreme toll A_i <= 3^(G_i) gives N - log2 m_0 - sum_i log2 A_i >= (1 - 0.01 - 0.951) N = 0.039 N.
- The requirement is (1/100) log2 H <= 0.0162 N.
- The margin is robust. A weaker gap rule such as G_i < 2 d_(i+1) would make 2·alpha/3 > 1 and break it, so the exact constant 3/2 and alpha < 8/5 are what matter. Both are correct.
- As a boundary control, my exact test of the cycle windows confirms sum u - n = 2k/(2k - 2): the test "sum u > n + 3/2" fails there, while "sum u > n + 1/100" holds.

**Third attack: weaken the hypothesis of lemma (I).**

- In 240 chains where one hop length is equal between consecutive windows, the minimizing permutation was tied in 94, and v2(det) exceeded the minimum in those 94.
- In 231 chains with one decreasing hop length, there were 8 ties.
- So the strict hypothesis is genuinely used. It is exactly what the claim assumes. Under it, 440 chains with n = 2 to 12 (220 of them with all windows on one orbit) all gave a unique minimizer on the reverse diagonal and det != 0.

**Fourth attack: the k = 1 sentence.**

- The analytic proof is valid, and it gives the sharper bound N < 32.33 h.
- An exhaustive search over every window with x_(c_0) <= 1,000,001 found 416,677 windows obeying (W1). All satisfy log2 y_(c_1) < 16h and N < 40h exactly. The largest N/h is 2.1402 (x_(c_0) = 4539, N = 26).

**Fifth attack: the statement against itself.** The `statement:` field and the Statement section define anchor, depth, G_i, K_i, N, h and admissibility identically, with the same quantifiers over orbits and over the sequence (F1).

None of these attacks found a counterexample, a false inequality, or an unproved step that the proof needs.

## (e) Dependencies

- **Corpus claims consumed:** none.
  - The frozen `_proof.md` links only to the claim's own page and to the library page of Theorem 3.1. It cites no claim identifier.
  - `main.py` imports a repository harness module (`tools`: `Checker` and `evidence_parser`). That is test infrastructure, not a mathematical premise.
- **Outside results consumed:** one, Theorem 3.1 of Evertse and Ferretti (2013), as stated in `subject/premises/theorem_3_1.md`.
  - Its read status as copied is "claims checked; proof not verified" (page updated 2026-11-29T09:51:57Z).
  - The claim is a theorem conditional on it, and the `statement:` field exposes that.
- **Not consumed:** the proof's sentence about the source's internal proof chain and a library "qualification" is a reassurance, not a premise (F8).
- **Dependency reading used:** the frozen text. I could not read the live ledger, which is outside my read set. Because no corpus claim is consumed, (e) is satisfied under any ledger reading. The grader should confirm the library page's read status at filing.

## Findings

**F1. The `statement:` field and the Statement section agree.**

- The definitions of anchor, depth, d_i, G_i, K_i, N and h match. So do the three admissibility conditions (including strictness in (W1)), the quantifiers ("taken on the orbits of any positive integers", "for every i < k … from W_r to W_(r+1)"), the bound exp(1000k) and the k = 1 sentence.
- The Section adds glosses: "a maximal run of odd values starts", "the run … has exactly that length", and "G_i is the number of steps from the end of the run at c_i to the next anchor of the window". All are true by the odd-run fact (_proof §1).
- The one difference: only the field carries "The proof uses Evertse and Ferretti (2013), Theorem 3.1, as published." The extracted Section does not repeat the conditionality. This is not a defect of the claim, but a reader of the Section alone does not see that the result is conditional.

**F2. Theorem 3.1 is applied exactly as `subject/premises/theorem_3_1.md` and `definitions.md` state it.**

| Premise clause | What the proof supplies | Holds |
| --- | --- | --- |
| K a number field, n >= 2, S finite | K = Q, n = k + 1 >= 2, S = {inf, 2, 3} | yes |
| fixed extension of the normalized absolute value; ‖x‖_v = max_j ‖x_j‖_v | for Q, a_K(v) = 1: the ordinary absolute value and p^(-v_p); the max norm at each place | yes |
| forms of rank n at each v | identity at inf and 3; at 2 the identity with its first row replaced by ones (unit upper triangular); determinant 1 | yes |
| H*(L) <= H*, H* >= 1 | H(1, e_j) = 1 and H(1, 1, …, 1) = 1, so H* = 1 | yes |
| [K(L):K] <= D, D >= 1 | rational coefficients, D = 1 | yes |
| number of distinct forms <= R | X_0, …, X_k and X_0 + … + X_k: R = n + 1 | yes |
| d_iv <= 0 | f_(j,v)(tau) <= 0 | yes |
| sum of d_iv = -n - eps, 0 < eps <= 1 | sum exactly -(n + 1/200), eps = 1/200 | yes |
| A_v = ‖det‖_v^(1/n) | 1 at every place | yes |
| system over all v in S and all i, with the Galois maximum | σ fixes rational x, so the maximum is the single ratio; r <= H^f by (G4), for all 3n pairs | yes |
| nonzero x; H(x) the absolute sup height | positive integer vector; for primitive x, H = max x_j | yes |
| cutoff H(x) >= max{(H*)^(1/(3RD)), n^(n/eps)} | = n^(200n); proved, with strict inequality | yes |
| count with natural logarithms | C(n) = 10^9 2^(2n) n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1))) | yes |
| conclusion: the solution set lies in a union of proper subspaces defined over K | used only as "each solution lies in some member"; n linearly independent rational vectors cannot lie in a proper subspace; only the number of spaces is used | yes |

**F3. Every admissible window satisfies one fixed system, and the systems are counted correctly.**

- Every step in (R), (M), (C), (V), (G1) to (G4) and (E) is valid (re-derived in (c)).
- "The profiles" in (E) is read as the bounded set of triples allowed by (R) and (G1). (G2) counts that set. Either reading of "profiles that occur" depends only on n.
- No admissible window escapes its own profile's system.

**F4. Every numerical inequality holds, at small and large parameters.**

- Exact per-place count: at most e^(10.5759n) for n <= 600. The proof's analytic bound is e^(14.865n); the author's numeric maximum is 14.160 at n = 2.
- ln C(n)/n is at most 26.4575, at n = 2, over n <= 4000. ln C(2) is 52.915087 by certified enclosure, agreeing with my hand computation of 52.9152.
- Also certified or checked exactly:
  - the induction constants: 3^14 < 292·2^14, 4672 < e^9, C(2) < 1.2·10^23 < 2^100 < e^100, ln 1800 < 8, ln 9 < 2.2, ln 440 < 7;
  - the constants of (G2): ln 2401 < 7.79, 1 + ln 7203 < 9.9, ln 2 < 0.7, 1/e < 0.37;
  - the constants of (M), (H), (C), (V), (R), (G1) and (G3);
  - ln k + 98(k+1) < 1000k for k < 4000; it is analytic for all k.
- Every direction and strictness matches the use made of it.

**F5. Lemma (I) is correct, and its strict hypothesis is necessary to its argument.**

- The proof is in (c) step 3.
- Witness of necessity: with one equal hop length, 94 of 240 chains had tied minimizers. With one decreasing hop length, 8 of 231 did.
- With strict increase, 440 of 440 chains (n = 2 to 12) gave det != 0, v2(det) equal to the reverse-diagonal sum, and a unique minimizer.

**F6. Section 11 (no admissible window when k = 1) is correct.**

- (W1) alone gives N < (5/2)(1 + b)/(1 - 3b/2)·h ≈ 32.33h < 100h, where b = log2 3 - 1. The proof's cruder 40h also suffices.
- The exhaustive search to x_(c_0) <= 1,000,001 found no violation. The largest N/h is 2.1402.

**F7 (cosmetic). Section 12's account of where the conditions enter is incomplete.**

- §12 says (W1) "enters only through (W1')". But §11 uses (W1) directly, through G_0 < (3/2) d_1.
- §12 says (W2) enters "through the upper bound of (H) and the margin of (M)". But §6 (V) also uses d_0 <= h <= N/100 and the budget (C), which itself depends on (W2).
- The sentence carries no load, and no step depends on it.

**F8 (disclosure; nothing outside the read set is consumed). One sentence in §8 points outside the commissioned material.**

- The sentence reads: "In the source, Theorem 3.1 is deduced in Section 5 from Theorem 2.1, and Theorem 2.1 in Section 4 from Theorem 2.3 and Proposition 4.2. That chain does not pass through Theorem 2.2 or Proposition 4.4, the small-height statements on which the library card records a qualification."
- Neither premise page contains such a qualification, or the structure of that chain beyond "the proof is Section 5 … Theorem 2.1".
- I cannot verify the sentence, and the proof does not rest on it. The claim consumes Theorem 3.1 as published, and the theorem's own proof is outside my subject.
- The grader should confirm that the recorded qualification does not touch Theorem 3.1 as stated. I do not count this as a defect of the assignment, because it is not a consumed premise.

**F9 (minor). The evidence checks what it says it checks, does not overclaim, and two of its legs are weak.**

- Rerun results:
  - Full mode: 35 of 35 checks, exit 0, about 7 s.
  - Quick mode: 32 of 32 checks, exit 0.
  - Counts as stated: 400 windows (217 with the gap rule), 300 chains (127 on one orbit, 249 enumerated), cycle windows k = 50, 60, 100, 200 and 400.
- Weak leg 1: leg B "hop identity" defines the toll as 2^G·y_(c_(i+1)) - 3^o·y_e. So the identity reduces to the odd-run fact y_e = 3^d m and holds by construction. Leg B "toll odd positive" carries the real content.
- Weak leg 2: "C control" compares two identical cycle windows, so it is trivially true.
- Neither weak leg carries load. My legs replace them: the toll comes from the recursion of §2 and is tested against the orbit, and I attack equal and decreasing hop lengths.
- The pages say plainly that no window meeting all three conditions with k >= 2 is produced, and that the checks do not replace the proof.
- §12 says the finite checks cover "sections 2 to 7, 9 and 11", although part A also covers numerics of §8 and §10. That understates the coverage and is harmless.

**F10 (information; not a defect). No admissible window is known for k >= 2, so the claim may be vacuous.**

- Windows obeying (W1) that I found off the cycle {1, 2} have N/h <= 8.95 (k <= 12, sampled on 6,000 orbits).
- Exhaustively, for x_(c_0) <= 10^6, the largest N/h is 4 at k = 2 and 6 at k = 3. Both maxima occur on the cycle.
- The cycle windows satisfy (W1) and (W2) but not (W3).
- An upper bound may be vacuous and still true. This affects only what the card may say about the claim's content, which is outside my subject.

**F11 (cosmetic). Two symbols are reused.**

- x denotes both the starting integer and the primitive window vector (§§4–10).
- D denotes both the total count of odd values (§§2–6) and the degree bound of the theorem (§8, set to 1).
- The argument never confuses them.

No finding exhibits a false statement, a counterexample, or an unproved step that the proof needs.

## Independent routes

- **Author's route (frozen `main.py`).**
  - Windows are built from prescribed parity words by backward realization (the least start).
  - The toll is defined by subtraction, and z by its closed form.
  - The determinant uses Bareiss elimination. The minimum is found by enumerating permutations for n <= 6.
  - Numerics use python-flint ball arithmetic against the proof's binomial bound.
- **My route.**
  - Windows are read off forward orbits of given starts: every x <= 3000 and 3,000 random odd x of up to 400 bits. Anchors are consecutive or arbitrary subsets.
  - The toll comes from the stretch recursion of §2, and z from first differences of the prefix values Y_j.
  - The three-place product is computed form by form, from definitions.
  - The determinant uses exact Fraction Gaussian elimination. The minimum and the count of minimizers use dynamic programming over subsets of columns, for n <= 12.
  - Numerics use integer fixed-point enclosures of the atanh series with directed rounding and explicit tail bounds. They are checked against known digits of ln 2, ln 3 and ln 1800, against e, and against my hand value of ln C(2).
  - The (G2) count is computed exactly as an L1-ball lattice count, cross-checked by brute force on small cases.
- **Why one bug class cannot affect both routes the same way.**
  - A realization error cannot reach my windows, which have no realization step.
  - A toll formula that satisfies the hop identity by construction is tested independently by my recursion against the orbit.
  - A closed-form error in z is caught by my prefix differences.
  - A Bareiss division or pivot error cannot repeat in Fraction elimination.
  - Enumeration capped at n <= 6 is extended to n <= 12 by the DP.
  - Ball-comparison semantics and precision issues cannot repeat in integer directed rounding.
  - A slack binomial bound hiding a counting error is replaced by the exact count.
  - The only shared primitive is Python big-integer arithmetic.

## Programs

### `certified_numerics.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python certified_numerics.py 600 4000` (use the program's absolute path).

```python
#!/usr/bin/env python3
"""Independent certified check of the numeric inequalities of L13493.

Route: exact integer fixed-point arithmetic at scale 2^P with directed
rounding. Logarithms are enclosed by the series
ln r = 2 atanh((r-1)/(r+1)), 1 <= r <= 2, with an explicit geometric tail
bound; exponentials are bounded below by Taylor partial sums in exact
rationals. No ball-arithmetic library is used. The profile count of (G2)
is computed EXACTLY, as (2400n+1) times the number of integer points of
the L1 ball of radius 7201n in Z^(n-1), not through the proof's binomial
upper bound.

Usage: python certified_numerics.py [n_exact_max] [n_count_max]
"""

import sys
from fractions import Fraction as F
from math import comb

P = 240
SCALE = 1 << P
TERMS = 90  # 3^(-2*90) < 2^(-280)


def cdiv(a: int, b: int) -> int:
    """Ceiling division for b > 0."""
    return -((-a) // b)


def two_atanh(num: int, den: int) -> tuple[int, int]:
    """Enclose 2 atanh(num/den) * SCALE for 0 <= num/den <= 1/3."""
    assert 0 <= 3 * num <= den
    n2, d2 = num * num, den * den
    p_lo, p_hi = (num * SCALE) // den, cdiv(num * SCALE, den)
    s_lo = s_hi = 0
    for i in range(TERMS):
        q = 2 * i + 1
        s_lo += p_lo // q
        s_hi += cdiv(p_hi, q)
        p_lo = (p_lo * n2) // d2
        p_hi = cdiv(p_hi * n2, d2)
    # tail sum_{i>=TERMS} u^(2i+1)/(2i+1) <= u^(2 TERMS+1) / ((2 TERMS+1)(1-u^2))
    tail = cdiv(p_hi * d2, (2 * TERMS + 1) * (d2 - n2))
    return 2 * s_lo, 2 * (s_hi + tail)


LN2 = two_atanh(1, 3)
_L32 = two_atanh(1, 5)
LN3 = (LN2[0] + _L32[0], LN2[1] + _L32[1])


def ln_int(a: int) -> tuple[int, int]:
    """Enclose ln a * SCALE for an integer a >= 1."""
    assert a >= 1
    j = a.bit_length() - 1
    if j <= 64:
        lo, hi = two_atanh(a - (1 << j), a + (1 << j))
    else:
        top = a >> (j - 63)  # a / 2^j lies in [top, top + 1) / 2^63
        lo = two_atanh(top - (1 << 63), top + (1 << 63))[0]
        hi = two_atanh(top + 1 - (1 << 63), top + 1 + (1 << 63))[1]
    return lo + j * LN2[0], hi + j * LN2[1]


def ln_fp_hi(x: int) -> int:
    """Upper bound (scaled) of ln(x / SCALE) for a positive scaled value x."""
    return ln_int(x)[1] - P * LN2[0]


def ln_fp_lo(x: int) -> int:
    """Lower bound (scaled) of ln(x / SCALE) for a positive scaled value x."""
    return ln_int(x)[0] - P * LN2[1]


def exp_lo(q: F, terms: int = 260) -> F:
    """Lower bound for e^q, q >= 0 (Taylor partial sum, all terms positive)."""
    assert q >= 0
    s, t = F(0), F(1)
    for j in range(terms):
        s += t
        t = t * q / (j + 1)
    return s


def fl(x: int) -> float:
    """Return a scaled value as a float, for printing only."""
    return x / SCALE


def selftest() -> None:
    """Hand-derived instances must agree with the enclosures."""
    # ln 2 = 0.69314718055994530941723...
    assert LN2[0] <= 69314718055994530942 * SCALE // 10**20 + 1
    assert LN2[1] >= 69314718055994530941 * SCALE // 10**20
    assert LN2[1] - LN2[0] < 1 << 20
    # ln 3 = 1.09861228866810969139524...
    assert LN3[0] <= 109861228866810969140 * SCALE // 10**20 + 1
    assert LN3[1] >= 109861228866810969139 * SCALE // 10**20
    for a, e2, e3 in ((8, 3, 0), (1 << 1000, 1000, 0), (3**500, 0, 500), (6**77, 77, 77)):
        lo, hi = ln_int(a)
        assert lo <= e2 * LN2[1] + e3 * LN3[1] and hi >= e2 * LN2[0] + e3 * LN3[0]
    # ln 1800 = 7.49554194388..., ln 7203 = 8.88225...
    lo, hi = ln_int(1800)
    assert lo < 749554194389 * SCALE // 10**11 and hi > 749554194388 * SCALE // 10**11
    assert F(2718281828, 10**9) < exp_lo(F(1)) < F(2718281829, 10**9)


def lattice_l1_ball(k: int, radius: int) -> int:
    """Exact number of integer vectors in Z^k with sum_j |delta_j| <= radius."""
    total, ck, cv = 0, 1, 1  # C(k, j), C(radius, j)
    for j in range(k + 1):
        if j:
            ck = ck * (k - j + 1) // j
            cv = cv * (radius - j + 1) // j
        total += (1 << j) * ck * cv
    return total


def main() -> int:
    """Run every numeric check and return the exit status."""
    n_exact_max = int(sys.argv[1]) if len(sys.argv) > 1 else 600
    n_count_max = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    selftest()
    fails = []

    def check(name: str, ok: bool) -> None:
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")
        if not ok:
            fails.append(name)

    # brute-force cross-check of the lattice count on tiny cases
    def brute(k: int, radius: int) -> int:
        if k == 0:
            return 1
        return sum(brute(k - 1, radius - abs(t)) for t in range(-radius, radius + 1))
    check("L1-ball lattice count agrees with brute force (k <= 4, radius <= 9)",
          all(lattice_l1_ball(k, r) == brute(k, r) for k in range(0, 5) for r in range(0, 10)))

    # ---- (G2): exact profile count per place, against e^(16 n)
    worst, worst_n, bad = 0, 0, 0
    for n in range(2, n_exact_max + 1):
        k = n - 1
        exact = (2400 * n + 1) * lattice_l1_ball(k, 7201 * n)
        proof_bound = (2400 * n + 1) * 2 ** (n - 1) * comb(7202 * n - 1, n - 1)
        hi = ln_int(exact)[1]
        bad += not (exact <= proof_bound and hi < 16 * n * SCALE)
        if hi // n > worst:
            worst, worst_n = hi // n, n
    check(f"(G2) exact per-place count <= proof's bound (2400n+1) 2^(n-1) C(7202n-1,n-1)"
          f" and < e^(16n), n = 2..{n_exact_max}", bad == 0)
    print(f"      max over n of ln(exact count)/n <= {fl(worst):.4f} (at n = {worst_n})")
    check("(G2) C(7202n-1, n-1) * 7202 = C(7202n, n), n = 2..60",
          all(comb(7202 * n - 1, n - 1) * 7202 == comb(7202 * n, n) for n in range(2, 61)))

    # ---- (3.10): C(n) = 10^9 4^n n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1))) < e^(50 n)
    worst, worst_n, bad = 0, 0, 0
    ln10_hi, ln200_hi = ln_int(10)[1], ln_int(200)[1]
    for n in range(2, n_count_max + 1):
        l1 = ln_int(600 * (n + 1))[1]          # >= ln(600(n+1)), scaled
        l2 = ln_int(3 * (n + 1))[1]            # >= ln(3(n+1)), scaled
        l3 = ln_fp_hi(200 * l2)                # >= ln(200 ln(3(n+1))), scaled
        ln_c = (9 * ln10_hi + 2 * n * LN2[1] + 14 * ln_int(n)[1] + 3 * ln200_hi
                + ln_fp_hi(l1) + ln_fp_hi(l3))
        bad += not (ln_c < 50 * n * SCALE)
        if ln_c // n > worst:
            worst, worst_n = ln_c // n, n
    check(f"(3.10) C(n) < e^(50n), n = 2..{n_count_max} (upper enclosure)", bad == 0)
    print(f"      max over n of ln C(n)/n <= {fl(worst):.4f} (at n = {worst_n})")

    # ---- induction pieces of section 8
    check("3^14 = 4782969 < 292 * 2^14 = 4784128 and (3/2)^14 is the max of ((n+1)/n)^14 for n >= 2",
          3**14 == 4782969 and 292 * 2**14 == 4784128 and 3**14 < 292 * 2**14
          and all((n + 1) ** 14 * 2**14 <= 3**14 * n**14 for n in range(2, 200)))
    check("4 * 292 * 2 * 2 = 4672 < e^9 <= e^50", 4 * 292 * 2 * 2 == 4672 and exp_lo(F(9)) > 4672)
    check("ln 1800 < 8, ln 9 < 2.2, 200*2.2 = 440, ln 440 < 7",
          exp_lo(F(8)) > 1800 and exp_lo(F(11, 5)) > 9 and exp_lo(F(7)) > 440)
    c2_bound = 10**9 * 16 * 2**14 * 8 * 10**6 * 8 * 7
    check("10^9*16*2^14*8*10^6*8*7 < 1.2e23 < 2^100 < e^100",
          c2_bound < 12 * 10**22 < 2**100 and exp_lo(F(100)) > 2**100)
    l1 = ln_int(1800)[1]
    l3 = ln_fp_hi(200 * ln_int(9)[1])
    ln_c2 = (9 * ln10_hi + 4 * LN2[1] + 14 * ln_int(2)[1] + 3 * ln200_hi
             + ln_fp_hi(l1) + ln_fp_hi(l3))
    ln_c2_lo = (9 * ln_int(10)[0] + 4 * LN2[0] + 14 * ln_int(2)[0] + 3 * ln_int(200)[0]
                + ln_fp_lo(ln_int(1800)[0]) + ln_fp_lo(ln_fp_lo(200 * ln_int(9)[0])))
    assert ln_c2_lo <= ln_c2
    print(f"      ln C(2) in [{fl(ln_c2_lo):.6f}, {fl(ln_c2):.6f}]")
    check("C(2) < e^100 directly", ln_c2 < 100 * SCALE)
    # control: the enclosure must REFUSE a false bound just below the true value
    check("control: 'C(2) < e^52.9' is not certified, and 'C(2) > e^52.9' is",
          not ln_c2 < F(529, 10) * SCALE and ln_c2_lo > F(529, 10) * SCALE)
    check("600(n+2) <= 2*600(n+1) and 3(n+2) <= (3(n+1))^2, n = 1..10^4",
          all(600 * (n + 2) <= 1200 * (n + 1) and 3 * (n + 2) <= 9 * (n + 1) ** 2
              for n in range(1, 10**4)))
    check("ln(600(n+1)) >= ln 2 and 200 ln(3(n+1)) >= 2 at n = 2",
          ln_int(1800)[0] > LN2[1] and 200 * ln_int(9)[0] > 2 * SCALE)

    # ---- (G2) analytic constants
    check("ln 2401 < 7.79, 1 + ln 7203 < 9.9, ln 2 < 0.7, 1/e < 0.37",
          exp_lo(F(779, 100)) > 2401 and exp_lo(F(89, 10)) > 7203
          and LN2[1] < 7 * SCALE // 10 and exp_lo(F(1)) * F(37, 100) > 1)
    check("7.79 <= 3.895 * 2; 3.895 + 0.37 + 0.7 + 9.9 = 14.865 < 16",
          F(779, 100) <= F(3895, 1000) * 2
          and F(3895, 1000) + F(37, 100) + F(7, 10) + F(99, 10) == F(14865, 1000) < 16)

    # ---- final bound of section 10
    bad = sum(not (ln_int(k)[1] + 98 * (k + 1) * SCALE < 1000 * k * SCALE)
              for k in range(1, n_count_max))
    check(f"ln k + 98(k+1) < 1000k, k = 1..{n_count_max - 1}", bad == 0)

    # ---- constants of sections 1, 4-7, 11
    check("3^5 = 243 < 256 = 2^8 (alpha < 8/5, b < 3/5)", 3**5 < 2**8)
    alpha_hi = F(LN3[1], LN2[0])
    alpha_lo = F(LN3[0], LN2[1])
    check("alpha enclosure below 8/5", alpha_hi < F(8, 5))
    check("(M) 1 - 1/100 - (3/5)(8/5) = 3/100 > 2/100",
          1 - F(1, 100) - F(3, 5) * F(8, 5) == F(3, 100) > F(2, 100))
    check("(M) true margin 1 - 1/100 - 3 alpha/5 > 3/100", 1 - F(1, 100) - 3 * alpha_hi / 5 > F(3, 100))
    check("(H) (8/5)(101/100) = 202/125 < 2", F(8, 5) * F(101, 100) == F(202, 125) < 2)
    check("(C) 1/100 + 24/25 = 97/100", F(1, 100) + F(24, 25) == F(97, 100))
    check("(V) 1 + 202/125 + 97/50 = 1139/250; 202/125 + 97/50 = 889/250",
          1 + F(202, 125) + F(97, 50) == F(1139, 250) and F(202, 125) + F(97, 50) == F(889, 250))
    check("(V) times 1000/999 = 4556/999, 3556/999; 2*1000/999 = 2000/999; each < 5",
          F(1139, 250) * F(1000, 999) == F(4556, 999) and F(889, 250) * F(1000, 999) == F(3556, 999)
          and max(F(4556, 999), F(3556, 999), F(2000, 999)) < 5)
    check("(R) 600 * 1000/999 <= 2400", F(600 * 1000, 999) <= 2400)
    check("(G1) 600 n * 12 + (n - 1) = 7201 n - 1", all(600 * n * 12 + n - 1 == 7201 * n - 1
                                                       for n in range(2, 1000)))
    check("(G3) 1/100 - 3n/(600n) = 1/200", F(1, 100) - F(3, 600) == F(1, 200))
    b_hi, b_lo = alpha_hi - 1, alpha_lo - 1
    check("section 11: 1 - 3b/2 > 1/10 and 1 + b < 8/5",
          1 - 3 * b_hi / 2 > F(1, 10) and 1 + b_hi < F(8, 5))
    r_hi = (1 + b_hi) / (1 - 3 * b_hi / 2)
    r_lo = (1 + b_lo) / (1 - 3 * b_lo / 2)
    print(f"      (1+b)/(1-3b/2) in [{float(r_lo):.6f}, {float(r_hi):.6f}],"
          f" so W1 alone gives N < {2.5 * float(r_hi):.4f} h for k = 1")
    print("ALL PASS" if not fails else f"FAILURES: {fails}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 1.5 s):

```
  [ok] L1-ball lattice count agrees with brute force (k <= 4, radius <= 9)
  [ok] (G2) exact per-place count <= proof's bound (2400n+1) 2^(n-1) C(7202n-1,n-1) and < e^(16n), n = 2..600
      max over n of ln(exact count)/n <= 10.5759 (at n = 600)
  [ok] (G2) C(7202n-1, n-1) * 7202 = C(7202n, n), n = 2..60
  [ok] (3.10) C(n) < e^(50n), n = 2..4000 (upper enclosure)
      max over n of ln C(n)/n <= 26.4575 (at n = 2)
  [ok] 3^14 = 4782969 < 292 * 2^14 = 4784128 and (3/2)^14 is the max of ((n+1)/n)^14 for n >= 2
  [ok] 4 * 292 * 2 * 2 = 4672 < e^9 <= e^50
  [ok] ln 1800 < 8, ln 9 < 2.2, 200*2.2 = 440, ln 440 < 7
  [ok] 10^9*16*2^14*8*10^6*8*7 < 1.2e23 < 2^100 < e^100
      ln C(2) in [52.915087, 52.915087]
  [ok] C(2) < e^100 directly
  [ok] control: 'C(2) < e^52.9' is not certified, and 'C(2) > e^52.9' is
  [ok] 600(n+2) <= 2*600(n+1) and 3(n+2) <= (3(n+1))^2, n = 1..10^4
  [ok] ln(600(n+1)) >= ln 2 and 200 ln(3(n+1)) >= 2 at n = 2
  [ok] ln 2401 < 7.79, 1 + ln 7203 < 9.9, ln 2 < 0.7, 1/e < 0.37
  [ok] 7.79 <= 3.895 * 2; 3.895 + 0.37 + 0.7 + 9.9 = 14.865 < 16
  [ok] ln k + 98(k+1) < 1000k, k = 1..3999
  [ok] 3^5 = 243 < 256 = 2^8 (alpha < 8/5, b < 3/5)
  [ok] alpha enclosure below 8/5
  [ok] (M) 1 - 1/100 - (3/5)(8/5) = 3/100 > 2/100
  [ok] (M) true margin 1 - 1/100 - 3 alpha/5 > 3/100
  [ok] (H) (8/5)(101/100) = 202/125 < 2
  [ok] (C) 1/100 + 24/25 = 97/100
  [ok] (V) 1 + 202/125 + 97/50 = 1139/250; 202/125 + 97/50 = 889/250
  [ok] (V) times 1000/999 = 4556/999, 3556/999; 2*1000/999 = 2000/999; each < 5
  [ok] (R) 600 * 1000/999 <= 2400
  [ok] (G1) 600 n * 12 + (n - 1) = 7201 n - 1
  [ok] (G3) 1/100 - 3n/(600n) = 1/200
  [ok] section 11: 1 - 3b/2 > 1/10 and 1 + b < 8/5
      (1+b)/(1-3b/2) in [12.932531, 12.932531], so W1 alone gives N < 32.3313 h for k = 1
ALL PASS
```

### `windows_forward.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python windows_forward.py 3000` (the default seed is 20261129).

```python
#!/usr/bin/env python3
"""Independent check of sections 1-6 of L13493 on windows read off real orbits.

Route (differs from the author's): windows are not built from prescribed
parity words by backward realization; they are read off FORWARD orbits of
given starts (all x <= 3000 and random odd x of up to 400 bits), with
anchors chosen as consecutive runs AND as arbitrary sorted subsets (so the
stretches contain whole odd runs). The toll A_i is computed by the
recursion A(s+1) = A(s) + 2^s / 3 A(s) of section 2, not by subtraction;
z is computed as first differences of the prefix values
Y_j = 2^(S_j) 3^(D_(>=j)) m_j, not from the closed form; the three-place
product is computed from the forms of section 5 place by place. All
arithmetic is exact (integers and Fractions).

Usage: python windows_forward.py [n_random_starts] [seed]
"""

import math
import random
import sys
from fractions import Fraction as F
from math import gcd, prod


def v2(a: int) -> int:
    return (a & -a).bit_length() - 1


def vp(a: int, p: int) -> int:
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def out6(a: int) -> int:
    a >>= v2(a)
    while a % 3 == 0:
        a //= 3
    return a


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x: int, cap: int) -> list[int]:
    xs = [x]
    seen_one = None
    while len(xs) <= cap:
        x = T(x)
        xs.append(x)
        if x == 1 and seen_one is None:
            seen_one = len(xs)
        if seen_one is not None and len(xs) > seen_one + 8:
            break
    return xs


def anchors_of(xs: list[int]) -> list[int]:
    out = []
    for c in range(len(xs)):
        if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0):
            d = v2(xs[c] + 1)
            if c + d < len(xs):
                out.append(c)
    return out


def window(xs: list[int], cs: list[int], fault: str = "") -> dict:
    """Compute every quantity of the proof from the orbit, independently.

    fault injects a deliberate error, for the controls only.
    """
    k = len(cs) - 1
    n = k + 1
    fails = []
    d = [v2(xs[c] + 1) for c in cs]
    if fault == "depth":
        d[0] += 1
    m = [(xs[c] + 1) >> dd for c, dd in zip(cs, d)]
    for c, dd in zip(cs, d):
        # odd-run fact read off the orbit itself
        if not (all(xs[t] & 1 for t in range(c, c + dd)) and xs[c + dd] % 2 == 0):
            fails.append("odd-run")
        if not (xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)):
            fails.append("anchor")
    G, K, A, o, Dl = [], [], [], [], []
    for i in range(k):
        e = cs[i] + d[i]
        g = cs[i + 1] - e
        if g < 1:
            fails.append("G>=1")
        a, odd = 0, 0
        for s, t in enumerate(range(e, cs[i + 1])):
            if xs[t] & 1:
                a *= 3
                odd += 1
            else:
                a += 1 << s
        if fault == "toll":
            a += 2
        # the composed stretch map in y-coordinates
        if (1 << g) * (xs[cs[i + 1]] + 1) != 3**odd * (xs[e] + 1) + a:
            fails.append("stretch map")
        G.append(g)
        K.append(g + d[i + 1])
        A.append(a)
        o.append(odd)
        Dl.append(d[i] + odd)
    N = sum(K)
    S = [sum(K[:i]) for i in range(k + 1)]
    D = sum(Dl)
    Dge = [sum(Dl[i:]) for i in range(k + 1)]
    for i in range(k):
        if (1 << K[i]) * m[i + 1] != 3 ** Dl[i] * m[i] + A[i]:
            fails.append("T1")
        if not (A[i] > 0 and A[i] & 1):
            fails.append("A odd positive")
        if not (A[i] * 2 ** o[i] <= 2 ** G[i] * 3 ** o[i] and A[i] <= 3 ** G[i]):
            fails.append("T2")
    # T3: D is exactly the number of odd values at times c_0 .. c_k - 1
    if D != sum(xs[t] & 1 for t in range(cs[0], cs[k])) or D > N + d[0] - d[k]:
        fails.append("T3")
    if (1 << N) * m[k] > 3 ** (cs[k] - cs[0]) * m[0]:
        fails.append("T4")
    # window vector by first differences of the prefix values
    Y = [(1 << S[j]) * 3 ** Dge[j] * m[j] for j in range(k + 1)]
    z = [Y[0]] + [Y[j] - Y[j - 1] for j in range(1, k + 1)]
    closed = [3**D * m[0]] + [(1 << S[i]) * 3 ** Dge[i + 1] * A[i] for i in range(k)]
    if z != closed or min(z) <= 0:
        fails.append("z")
    if min(z) <= 0:
        return {"k": k, "G": G, "d": d, "fails": fails}
    if not (v2(z[0]) == 0 and all(v2(Y[j]) == S[j] for j in range(k + 1))
            and all(v2(z[i + 1]) == S[i] for i in range(k))
            and vp(z[0], 3) == D + vp(m[0], 3)
            and all(vp(z[i + 1], 3) == Dge[i + 1] + vp(A[i], 3) for i in range(k))):
        fails.append("valuations")
    g = 0
    for t in z:
        g = gcd(g, t)
    x = [t // g for t in z]
    H = max(x)
    if not (g & 1 and m[k] % g == 0 and x[0] & 1 and sum(x) == (1 << N) * (m[k] // g)):
        fails.append("gcd facts")
    if not (H * n >= 1 << N and H <= sum(z) <= 3 ** (N + d[0]) * m[0]):
        fails.append("H bounds")
    # three-place product from the forms of section 5
    mu2, mu3 = min(v2(t) for t in x), min(vp(t, 3) for t in x)
    norm2, norm3 = F(1, 2**mu2), F(1, 3**mu3)
    r_inf = [F(t, H) for t in x]
    r_3 = [F(1, 3 ** vp(t, 3)) / norm3 for t in x]
    r_2 = [F(1, 2 ** v2(sum(x))) / norm2] + [F(1, 2 ** v2(t)) / norm2 for t in x[1:]]
    if not (mu2 == 0 and mu3 == 0):
        fails.append("primitive norms")
    if not all(r * H >= 1 and r <= 1 for r in r_inf + r_3 + r_2[1:]) or r_2[0] != F(1, 2**N):
        fails.append("ranges")
    product = prod(r_inf) * prod(r_3) * prod(r_2)
    if product != F(prod(out6(t) for t in x), (1 << N) * H**n):
        fails.append("product identity")
    if product > F(m[0] * prod(A), (1 << N) * H**n):
        fails.append("product bound")
    # variation before division by log2 H
    w = [m[0]] + A
    big = prod(max(z[j], z[j + 1]) for j in range(k))
    small = prod(min(z[j], z[j + 1]) for j in range(k))
    if big > (1 << S[k - 1]) * 3**D * prod(w) ** 2 * small:
        fails.append("V_inf")
    t3 = [vp(t, 3) for t in z]
    if 3 ** sum(abs(t3[j + 1] - t3[j]) for j in range(k)) > 3**D * prod(w) ** 2:
        fails.append("V_3")
    t2 = [v2(sum(z))] + [v2(t) for t in z[1:]]
    if sum(abs(t2[j + 1] - t2[j]) for j in range(k)) != N + S[k - 1]:
        fails.append("V_2")
    return {"k": k, "n": n, "d": d, "m": m, "G": G, "K": K, "A": A, "N": N, "S": S,
            "D": D, "z": z, "x": x, "H": H, "y0": xs[cs[0]] + 1, "fails": fails,
            "out": [out6(t) for t in x]}


def w1(wd: dict) -> bool:
    return all(2 * wd["G"][i] < 3 * wd["d"][i + 1] for i in range(wd["k"]))


def w2(wd: dict) -> bool:
    # N >= 100 log2(y0)  <=>  2^N >= y0^100
    return (1 << wd["N"]) >= wd["y0"] ** 100


def main() -> int:
    n_random = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261129
    rng = random.Random(seed)
    starts = list(range(1, 3001)) + [rng.getrandbits(rng.randint(2, 400)) | 1 for _ in range(n_random)]
    total, consec, subset = 0, 0, 0
    fail_counts: dict[str, int] = {}
    n_w1 = n_w1_bad = 0
    best_ratio = {}  # k -> max N / log2 y0 among W1 windows
    for x0 in starts:
        xs = orbit(x0, 6000)
        an = anchors_of(xs)
        if len(an) < 2:
            continue
        samples = []
        for _ in range(3):
            k = rng.randint(1, min(10, len(an) - 1))
            if rng.random() < 0.5:
                i0 = rng.randint(0, len(an) - 1 - k)
                samples.append(("c", an[i0:i0 + k + 1]))
            else:
                samples.append(("s", sorted(rng.sample(an, k + 1))))
        # maximal consecutive runs of hops obeying the gap rule (adversarial for W1)
        ds = [v2(xs[c] + 1) for c in an]
        for i0 in range(len(an) - 1):
            j = i0
            while j + 1 < len(an) and 2 * (an[j + 1] - an[j] - ds[j]) < 3 * ds[j + 1]:
                j += 1
            if j - i0 >= 1 and (i0 == 0 or not (2 * (an[i0] - an[i0 - 1] - ds[i0 - 1]) < 3 * ds[i0])):
                for k in range(1, min(j - i0, 12) + 1):
                    samples.append(("g", an[i0:i0 + k + 1]))
        for kind, cs in samples:
            wd = window(xs, cs)
            total += 1
            consec += kind != "s"
            subset += kind == "s"
            for f in wd["fails"]:
                fail_counts[f] = fail_counts.get(f, 0) + 1
            if "N" in wd and w1(wd):
                n_w1 += 1
                k, N = wd["k"], wd["N"]
                ok = (5 * sum(wd["G"]) < 3 * N and prod(wd["A"]) ** 5 < 3 ** (3 * N)
                      and prod(wd["A"]) ** 25 < 2 ** (24 * N))
                n_w1_bad += not ok
                ratio = N / math.log2(wd["y0"])  # for reporting only
                if ratio > best_ratio.get(k, (0,))[0]:
                    best_ratio[k] = (ratio, wd["y0"] - 1, wd["N"], w2(wd))
    print(f"windows: {total} ({consec} consecutive-anchor, {subset} arbitrary anchor subsets)"
          f" from {len(starts)} starts")
    print(f"identity/bound failures: {fail_counts if fail_counts else 'none'}")
    print(f"windows obeying the gap rule W1: {n_w1}; toll budget failures among them: {n_w1_bad}")
    for k in sorted(best_ratio):
        r, y, N, ok2 = best_ratio[k]
        print(f"  W1 windows, k = {k:2d}: max N/h = {r:7.3f} (x_c0 = {y}, N = {N}, W2 {ok2})")
    # pure cycle windows: the only W1+W2 windows on small orbits
    xs = [1, 2] * 450  # the orbit of 1 under T
    assert all(T(xs[t]) == xs[t + 1] for t in range(len(xs) - 1))
    cyc_bad = 0
    for k in list(range(50, 81)) + [100, 150, 200]:
        wd = window(xs, [2 * i for i in range(k + 1)])
        n, N, H = wd["n"], wd["N"], wd["H"]
        ok = not wd["fails"] and w1(wd) and w2(wd)
        # (M) exactly: sum u > n + 1/100  <=>  (prod out(x_j))^100 * H < 2^(100 N)
        ok &= prod(wd["out"]) ** 100 * H < 1 << (100 * N)
        # (V) at each place: sum_j |u_(j+1) - u_j| <= 12  <=>  prod max-ratio <= H^12
        x = wd["x"]
        rows = {"inf": [F(t, H) for t in x],
                "3": [F(1, 3 ** vp(t, 3)) for t in x],
                "2": [F(1, 2 ** v2(sum(x)))] + [F(1, 2 ** v2(t)) for t in x[1:]]}
        for row in rows.values():
            ratio = prod(max(row[j] / row[j + 1], row[j + 1] / row[j]) for j in range(k))
            ok &= ratio <= H**12
        # (R) weak form: every ratio >= H^(-4)
        ok &= all(r * H**4 >= 1 for row in rows.values() for r in row)
        cyc_bad += not ok
    print(f"cycle windows k = 50..80, 100, 150, 200: W1 and W2 hold, (M), (V) <= 12, range [0,4]"
          f" exact; failures: {cyc_bad}")
    # controls: each leg has an input that makes it fail
    xs = orbit(27, 6000)
    an = anchors_of(xs)
    ctl_toll = window(xs, an[3:7], "toll")["fails"]
    ctl_depth = window(xs, an[3:7], "depth")["fails"]
    # a time inside a later odd run (odd value, odd predecessor) used as c_1
    a = next(a for a in an if a > an[0] + v2(xs[an[0]] + 1) and v2(xs[a] + 1) >= 2)
    ctl_anchor = window(xs, [an[0], a + 1])["fails"]
    # on the cycle sum u - n = N / log2 H = 2k/(2k-2), in (1, 3/2): the exact test
    # "sum u > n + 3/2", i.e. prod out * H^(3/2) < 2^N, must FAIL
    wd = window([1, 2] * 450, [2 * i for i in range(61)])
    ctl_margin = not (prod(wd["out"]) ** 2 * wd["H"] ** 3 < 1 << (2 * wd["N"]))
    controls = ("T1" in ctl_toll and "stretch map" in ctl_toll and "odd-run" in ctl_depth
                and "anchor" in ctl_anchor and ctl_margin)
    print(f"controls: injected toll error -> {sorted(set(ctl_toll))}; injected depth error ->"
          f" {sorted(set(ctl_depth))}; non-anchor time -> {sorted(set(ctl_anchor))};"
          f" cycle fails 'sum u > n + 3/2': {ctl_margin}")
    bad = bool(fail_counts) or n_w1_bad or cyc_bad or not controls
    print("ALL PASS" if not bad else "FAILURES")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 29 s):

```
windows: 551419 (542407 consecutive-anchor, 9012 arbitrary anchor subsets) from 6000 starts
identity/bound failures: none
windows obeying the gap rule W1: 535571; toll budget failures among them: 0
  W1 windows, k =  1: max N/h =   2.000 (x_c0 = 1, N = 2, W2 False)
  W1 windows, k =  2: max N/h =   4.000 (x_c0 = 1, N = 4, W2 False)
  W1 windows, k =  3: max N/h =   6.000 (x_c0 = 1, N = 6, W2 False)
  W1 windows, k =  4: max N/h =   8.000 (x_c0 = 1, N = 8, W2 False)
  W1 windows, k =  5: max N/h =  10.000 (x_c0 = 1, N = 10, W2 False)
  W1 windows, k =  6: max N/h =   4.576 (x_c0 = 27, N = 22, W2 False)
  W1 windows, k =  7: max N/h =   5.616 (x_c0 = 27, N = 27, W2 False)
  W1 windows, k =  8: max N/h =   6.240 (x_c0 = 27, N = 30, W2 False)
  W1 windows, k =  9: max N/h =   7.697 (x_c0 = 27, N = 37, W2 False)
  W1 windows, k = 10: max N/h =   8.945 (x_c0 = 27, N = 43, W2 False)
  W1 windows, k = 11: max N/h =   7.569 (x_c0 = 73, N = 47, W2 False)
  W1 windows, k = 12: max N/h =   7.408 (x_c0 = 97, N = 49, W2 False)
cycle windows k = 50..80, 100, 150, 200: W1 and W2 hold, (M), (V) <= 12, range [0,4] exact; failures: 0
controls: injected toll error -> ['T1', 'T2', 'stretch map', 'valuations', 'z']; injected depth error -> ['A odd positive', 'G>=1', 'T1', 'T3', 'odd-run', 'z']; non-anchor time -> ['anchor']; cycle fails 'sum u > n + 3/2': True
ALL PASS
```

### `chains_independence.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python chains_independence.py 40` (the default seed is 13493013).

```python
#!/usr/bin/env python3
"""Independent check of lemma (I) of L13493: windows whose hops increase.

Route (differs from the author's): chains are built constructively on
FORWARD orbits of random starts (anchors chosen greedily so that every hop
length strictly exceeds the previous window's), several on one orbit or one
per orbit; the determinant is computed by exact Fraction Gaussian
elimination with pivoting (not Bareiss); the minimum of
V(pi) = sum_r S^(r)_(pi(r)) over all bijections and the number of
minimizers are computed by dynamic programming over subsets of columns
(not by enumerating permutations), for n up to 12.

Attack legs: chains where one hop length is EQUAL between two windows, and
chains where one hop length DECREASES, to see whether the lemma's strict
hypothesis is needed (uniqueness of the minimizer, nonvanishing of det).

Usage: python chains_independence.py [chains_per_n] [seed]
"""

import random
import sys
from fractions import Fraction as F


def v2(a: int) -> int:
    a = abs(a)
    return (a & -a).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x: int, length: int) -> list[int]:
    xs = [x]
    for _ in range(length):
        x = T(x)
        xs.append(x)
    return xs


def anchors_of(xs: list[int]) -> list[int]:
    return [c for c in range(len(xs)) if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)
            and c + v2(xs[c] + 1) < len(xs)]


def window(xs: list[int], cs: list[int]) -> tuple[list[int], list[int], list[int]]:
    """Return (K, S, z) of the window, z by first differences of prefix values."""
    k = len(cs) - 1
    d = [v2(xs[c] + 1) for c in cs]
    m = [(xs[c] + 1) >> dd for c, dd in zip(cs, d)]
    K, Dl = [], []
    for i in range(k):
        e = cs[i] + d[i]
        odd = sum(xs[t] & 1 for t in range(e, cs[i + 1]))
        K.append(cs[i + 1] - e + d[i + 1])
        Dl.append(d[i] + odd)
    S = [sum(K[:j]) for j in range(k + 1)]
    Y = [(1 << S[j]) * 3 ** sum(Dl[j:]) * m[j] for j in range(k + 1)]
    z = [Y[0]] + [Y[j] - Y[j - 1] for j in range(1, k + 1)]
    assert min(z) > 0
    return K, S, z


def det_fraction(rows: list[list[int]]) -> int:
    """Exact determinant by Gaussian elimination over Q with row pivoting."""
    a = [[F(v) for v in row] for row in rows]
    n = len(a)
    det = F(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] != 0), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        for r in range(col + 1, n):
            f = a[r][col] / a[col][col]
            if f:
                for c in range(col, n):
                    a[r][c] -= f * a[col][c]
    assert det.denominator == 1
    return int(det)


def min_assignment(S_rows: list[list[int]]) -> tuple[int, int]:
    """Min over bijections rows->columns of sum S[r][pi(r)], and #minimizers (subset DP)."""
    n = len(S_rows)
    best = {0: (0, 1)}
    for r in range(n):
        nxt: dict[int, tuple[int, int]] = {}
        for mask, (val, cnt) in best.items():
            for col in range(n):
                if not mask >> col & 1:
                    key, v = mask | 1 << col, val + S_rows[r][col]
                    old = nxt.get(key)
                    if old is None or v < old[0]:
                        nxt[key] = (v, cnt)
                    elif v == old[0]:
                        nxt[key] = (v, old[1] + cnt)
        best = nxt
    return best[(1 << n) - 1]


def build_chain(rng: random.Random, n: int, mode: str, same_orbit: bool):
    """Build n windows of k = n-1 hops; mode 'strict', 'equal' or 'decrease'."""
    k = n - 1
    big = None
    if same_orbit:
        xs_big = orbit(rng.getrandbits(900) | 1, 6000)
        big = (xs_big, anchors_of(xs_big))
    # target hop-length increments: strict everywhere, except one (pair, position)
    special = (rng.randint(1, n - 1), rng.randint(0, k - 1))
    prevK = [0] * k
    out = []
    for r in range(n):
        for _attempt in range(200):
            if big is None:
                xs = orbit(rng.getrandbits(rng.randint(200, 700)) | 1, 4000)
                an = anchors_of(xs)
            else:
                xs, an = big
            if len(an) < 3 * n:
                continue
            idx = rng.randint(0, len(an) // 4)
            cs = [an[idx]]
            ok = True
            for i in range(k):
                c0, d0 = cs[-1], v2(xs[cs[-1]] + 1)
                want = prevK[i]
                cands = []
                for c in an:
                    if c <= c0:
                        continue
                    Ki = c - c0 - d0 + v2(xs[c] + 1)
                    if (r, i) == special and mode == "equal" and r > 0:
                        good = Ki == want
                    elif (r, i) == special and mode == "decrease" and r > 0:
                        good = 0 < Ki < want
                    else:
                        good = Ki > want
                    if good:
                        cands.append(c)
                        if len(cands) >= 3:
                            break
                if not cands:
                    ok = False
                    break
                cs.append(rng.choice(cands))
            if ok:
                K, S, z = window(xs, cs)
                out.append((K, S, z))
                prevK = K
                break
        else:
            return None
    return out


def main() -> int:
    per_n = int(sys.argv[1]) if len(sys.argv) > 1 else 25
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 13493013
    rng = random.Random(seed)
    strict_bad = strict_total = same_total = 0
    attack = {"equal": [0, 0, 0, 0], "decrease": [0, 0, 0, 0]}  # built, non-unique min, det==0, v2 mismatch
    for n in range(2, 13):
        for t in range(per_n):
            same = t % 2 == 0
            chain = build_chain(rng, n, "strict", same)
            if chain is None:
                continue
            strict_total += 1
            same_total += same
            Ks = [c[0] for c in chain]
            assert all(all(a < b for a, b in zip(Ks[r], Ks[r + 1])) for r in range(n - 1))
            Z = [c[2] for c in chain]
            prefix = [[sum(row[:j + 1]) for j in range(n)] for row in Z]
            det = det_fraction(Z)
            S_rows = [c[1] for c in chain]
            expect = sum(S_rows[r][n - 1 - r] for r in range(n))
            vmin, cnt = min_assignment(S_rows)
            ok = (det != 0 and det == det_fraction(prefix) and v2(det) == expect
                  and vmin == expect and cnt == 1
                  and all(v2(prefix[r][j]) == S_rows[r][j] for r in range(n) for j in range(n)))
            strict_bad += not ok
            if n <= 7:
                for mode in ("equal", "decrease"):
                    ch = build_chain(rng, n, mode, rng.random() < 0.5)
                    if ch is None:
                        continue
                    Z = [c[2] for c in ch]
                    S_rows = [c[1] for c in ch]
                    det = det_fraction(Z)
                    vmin, cnt = min_assignment(S_rows)
                    expect = sum(S_rows[r][n - 1 - r] for r in range(n))
                    st = attack[mode]
                    st[0] += 1
                    st[1] += cnt > 1
                    st[2] += det == 0
                    st[3] += det != 0 and v2(det) != vmin
    print(f"strict chains n = 2..12: {strict_total} built ({same_total} with all windows on one orbit);"
          f" det != 0, det = det(prefix), v2(det) = reverse-diagonal sum = unique DP minimum:"
          f" failures {strict_bad}")
    for mode, (b, nu, dz, mm) in attack.items():
        print(f"attack '{mode}' (one hop length {mode} between consecutive windows), n = 2..7:"
              f" {b} chains, non-unique minimizer {nu}, det = 0 {dz}, v2(det) != min {mm}")
    print("ALL PASS" if strict_bad == 0 and strict_total > 0 else "FAILURES")
    return 0 if strict_bad == 0 and strict_total > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 5 s):

```
strict chains n = 2..12: 440 built (220 with all windows on one orbit); det != 0, det = det(prefix), v2(det) = reverse-diagonal sum = unique DP minimum: failures 0
attack 'equal' (one hop length equal between consecutive windows), n = 2..7: 240 chains, non-unique minimizer 94, det = 0 0, v2(det) != min 94
attack 'decrease' (one hop length decrease between consecutive windows), n = 2..7: 231 chains, non-unique minimizer 8, det = 0 0, v2(det) != min 8
ALL PASS
```

### `short_windows_search.py`

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python short_windows_search.py 1000001`.

```python
#!/usr/bin/env python3
"""Exhaustive attack on section 11 of L13493 and a survey of short windows.

Every window has the same data as the window (x_(c_0), 0, c_1 - c_0, ...)
on the orbit of the odd number y = x_(c_0) (time 0 is always an anchor of
an odd start). So enumerating all odd y <= Y and all anchor tuples of the
orbit of y with c_0 = 0 enumerates EVERY window with x_(c_0) <= Y.

For k = 1: every window obeying the gap rule 2 G_0 < 3 d_1 is checked
exactly against section 11's two inequalities,
  x_(c_1) + 1 < (y + 1)^16      (log2 y_(c_1) < 16 h),
  2^N < (y + 1)^40             (N < 40 h),
and the largest N / h is reported (float, for information only).
For k = 2, 3 the largest N / h among windows obeying the gap rule in every
hop is reported, to show how far such windows stay from N >= 100 h.

Usage: python short_windows_search.py [Y]
"""

import math
import sys


def v2(a: int) -> int:
    return (a & -a).bit_length() - 1


def main() -> int:
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 200001
    bad = 0
    count = [0, 0, 0, 0]
    best = [(0.0, 0, 0)] * 4
    for y in range(1, top + 1, 2):
        # orbit of y until it reaches 1, then a few more steps (all later anchors
        # sit in the cycle {1, 2} with depth 1 and cannot obey the gap rule)
        xs, x, steps_after_one = [y], y, 0
        while steps_after_one < 6:
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            xs.append(x)
            if x == 1 or steps_after_one:
                steps_after_one += 1
        an = [c for c in range(len(xs)) if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)
              and c + v2(xs[c] + 1) < len(xs)]
        depth = {c: v2(xs[c] + 1) for c in an}
        h = math.log2(y + 1)
        # depth-first over windows c_0 = 0 < c_1 < ... with the gap rule in every hop
        stack = [(0, 0, 0)]  # (current anchor, hops so far, N so far)
        while stack:
            c, hops, n_tot = stack.pop()
            if hops == 3:
                continue
            for c1 in an:
                if c1 <= c:
                    continue
                g = c1 - c - depth[c]
                if g < 1 or not 2 * g < 3 * depth[c1]:
                    continue
                n_new = n_tot + g + depth[c1]
                k = hops + 1
                count[k] += 1
                if k == 1:
                    ok = (xs[c1] + 1 < (y + 1) ** 16) and (1 << n_new) < (y + 1) ** 40
                    bad += not ok
                if n_new / h > best[k][0]:
                    best[k] = (n_new / h, y, n_new)
                stack.append((c1, k, n_new))
    print(f"all odd x_(c_0) <= {top}: windows with the gap rule in every hop:"
          f" k=1: {count[1]}, k=2: {count[2]}, k=3: {count[3]}")
    print(f"k = 1: violations of log2 y_(c_1) < 16 h or N < 40 h: {bad}")
    for k in (1, 2, 3):
        r, y, n_tot = best[k]
        print(f"  k = {k}: max N/h = {r:.4f} (x_(c_0) = {y}, N = {n_tot})")
    # control: the same exact test with 40 replaced by 2 must find a violation
    control = best[1][0] > 2 and (1 << best[1][2]) >= (best[1][1] + 1) ** 2
    print(f"control: some k = 1 gap-rule window has 2^N >= (y+1)^2, i.e. N >= 2h: {control}")
    ok = bad == 0 and count[1] > 0 and control
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0, about 6 s):

```
all odd x_(c_0) <= 1000001: windows with the gap rule in every hop: k=1: 416677, k=2: 347487, k=3: 289379
k = 1: violations of log2 y_(c_1) < 16 h or N < 40 h: 0
  k = 1: max N/h = 2.1402 (x_(c_0) = 4539, N = 26)
  k = 2: max N/h = 4.0000 (x_(c_0) = 1, N = 4)
  k = 3: max N/h = 6.0000 (x_(c_0) = 1, N = 6)
control: some k = 1 gap-rule window has 2^N >= (y+1)^2, i.e. N >= 2h: True
ALL PASS
```

### Frozen evidence rerun (author's code, not mine)

Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g1_tower/L13493_increasing_hop_window_count/evidence/main.py`, with and without `--quick`.

Full mode: exit 0, 6.93 s wall time.

```
  [ok] A1 profiles at one place: exact count <= (2400n+1) 2^n C(7203n,n) < e^(16n), n = 2..4000
  [ok] A2 count of Theorem 3.1 at these parameters < e^(50n), n = 2..4000
  [ok] A2 induction step: both logarithm ratios at most 2, n = 2..4000
  [ok] A3 source's p533 comparison: Theorem 2.1 count with 6(n+1)^2 and eps/(n+eps) <= C(n), n = 2..4000
  [ok] A4 ln k + 98(k+1) < 1000 k, k = 1..3999
  [ok] A5 1000 n log2(2n) - log2 n > 200 n log2 n, n = 2..4000
  max ln(profile bound)/n = 14.160, max ln C(n)/n = 26.458, max ln(source count)/ln C(n) = 0.9976
  [ok] A2 induction: 3^14 < 292 * 2^14, 4 * 292 * 2 * 2 = 4672 < e^9, C(2) < e^100
  [ok] A2 base pieces: ln 1800 < 8, ln 9 < 2.2, ln 440 < 7
  [ok] A6 3^5 < 2^8, so log2 3 < 8/5
  [ok] A6 margin: 1 - 1/100 - 24/25 = 3/100 > 2/100, and 97/100
  [ok] A6 height: (8/5)(101/100) = 202/125 < 2
  [ok] A6 variation: 4556/999, 3556/999, 2000/999, all <= 12
  [ok] A6 range: 1000/999 <= 4
  [ok] A6 grid: 600 n 12 + (n - 1) = 7201 n - 1, loss 3n/(600n) = 1/200
  [ok] A6 profile estimate: e^8.9 > 7203, ln 2 < 0.7, ln 2401 < 7.79, 1/e < 0.37, 0.7 + 9.9 + 0.37 + 3.895 < 16
  [ok] A6 case k = 1: (1 + b)/(1 - 3b/2) < 16 with b = log2 3 - 1, so N < (5/2) 16 h = 40 h
  [ok] B anchors, on all 400 windows
  [ok] B hop identity, on all 400 windows
  [ok] B toll odd positive, on all 400 windows
  [ok] B toll bound, on all 400 windows
  [ok] B letter count, on all 400 windows
  [ok] B prefix identity, on all 400 windows
  [ok] B height bounds, on all 400 windows
  [ok] B three-place product, on all 400 windows
  [ok] B variation, on all 400 windows
  [ok] B gap rule gives 5 sum G < 3 N and the toll budget (217 windows)
  [ok] B k = 1 with the gap rule: N < 40 h (44 windows)
  [ok] B control: without the gap rule the toll budget fails (25 windows)
  [ok] C 300 chains (n = 2..7, 127 on one orbit): det = det(prefix sums) != 0, v2(det) = reverse-diagonal sum; unique minimum by enumeration on 249
  [ok] C control: two windows of the cycle {1, 2} with equal hops have the same vector
  [ok] E cycle window k = 50: gap rule, N >= 100 h, not the third condition; height bounds, (M), range, variation <= 12, grid sum
  [ok] E cycle window k = 60: gap rule, N >= 100 h, not the third condition; height bounds, (M), range, variation <= 12, grid sum
  [ok] E cycle window k = 100: gap rule, N >= 100 h, not the third condition; height bounds, (M), range, variation <= 12, grid sum
  [ok] E cycle window k = 200: gap rule, N >= 100 h, not the third condition; height bounds, (M), range, variation <= 12, grid sum
  [ok] E cycle window k = 400: gap rule, N >= 100 h, not the third condition; height bounds, (M), range, variation <= 12, grid sum
ALL CHECKS PASS (35 checks)
```

`--quick` mode: exit 0. The same checks ran over n = 2..400, with 100 windows, 80 chains (29 on one orbit, 68 enumerated) and cycle windows k = 50 and 100. It ended with `ALL CHECKS PASS (32 checks)`.

## Verdict

**refutation-failed.**

The claim survived every commissioned attack:

- the statement against itself;
- the hop identity, the toll bound and the height bound;
- the window vector, its prefix sums and their valuations;
- the height bound with the gcd;
- the three places and the product inequality with its margin;
- bounded variation and the grid count;
- the hypothesis-by-hypothesis application of Theorem 3.1;
- lemma (I) with its strictness;
- the final count at small and large k;
- the k = 1 clause;
- the evidence.

The proof is correct as a theorem conditional on Evertse and Ferretti (2013), Theorem 3.1, as stated on the premise pages. That theorem's own proof is outside this review. Its library read status is "claims checked; proof not verified", and the `statement:` field discloses the dependence. Findings F1, F7, F8, F9 and F11 are disclosures or cosmetic and carry no load. F10 notes that the claim may be vacuous, which does not affect its truth.
