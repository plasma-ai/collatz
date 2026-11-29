---
name: theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/report
title: "Refutation review of L13486, the consecutive convergent criterion (cycle 1)"
desc: |
  Refutation-charge whole-claim review of L13486 (consecutive convergent
  criterion), examined 2026-11-29 by a fresh-context reviewer (Claude Opus
  5.5), not the author. Attacks: a counterexample to clause (iv) by four
  routes, the degenerate cases of the convergents, an enumeration of
  convergents that does not use the rank the claim asserts, exact orbit
  checks of clause (iii), and an exact recomputation of the card's table.
  Two defects outside the statement field: a consequence sentence of the
  card without its limit on the degrees, and an evidence leg that cannot
  fail. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T11:27:52Z
updated: 2026-11-29T11:27:52Z
---

# Refutation review of L13486, the consecutive convergent criterion (cycle 1)

***

## Subject

- **Reviewer and role.** I am a fresh-context reviewer, not the author, given only this assignment; model Claude Opus 5.5. I had no part in constructing the claim, its proof or its evidence.
- **Frozen subject.** The subject was frozen on 2026-11-29 at 10:02:13Z. Its repository-relative paths are:
  - `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md` (its `statement:` field and its Statement section only);
  - `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_proof.md`;
  - `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/_index.md`;
  - `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py`.

  I read them through the frozen extraction `subject/` in the assignment folder.

- **Claim scope.** The scope is clauses (i) to (iv) of the `statement:` field. Separately, I attacked the Statement section's restatement, its two sentences after the clauses, and its paragraph "Size of the condition" with the table. The card's standing, significance, roadmap and tier are outside the subject.
- **Convention.** `[map: T]`: T(x) = x/2 for even x and T(x) = (3x+1)/2 for odd x, on the positive integers. log2 is the logarithm to base 2, and v2 is the 2-adic valuation.
- **Independent reasoning.** I re-derived every step of the proof by hand (parts (c) and (d), and "Attacks by surface"). I also wrote four programs of my own. Each is given in full under "Programs" with its rerun command and its output. I wrote and ran them in my scratch folder `<the reviewer's scratch folder>/`. They are filed beside this report. From the repository root, each one reruns as `nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/<file>`. `orbits_independent.py` imports `convergents_independent.py` from the same folder.

## Independence

- **Separation from authorship.** I began in a fresh context with only the hand-off message and the assignment folder. I did not author, edit or discuss the claim, and I started no helper agents.
- **Allowed material, and what I read.** I read these files in full: `assignment.md`, `contract.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`. I read no other file. I did not open or list any file of the checkout `<the frozen checkout>`. I did not use git and did not search the web.
- **What I ran.**
  - In the checkout, I ran the frozen evidence with and without `--quick`. I used the command line of `subject/evidence/_index.md`, with `--directory` as the hand-off message says.
  - I ran my four programs with the checkout's interpreter, one at a time, under `nice -n 19`.
  - `mutate_evidence.py` loads the extraction's copy of `main.py`, which is an allowed file, as a module. Its `from tools import ...` line resolves in the checkout's environment, which I did not open.
- **Frozen subject unchanged.** What I read is the extraction built for this review. I could not byte-compare it with the checkout without opening the checkout. As a consistency check, the checkout's `main.py --quick` and the extraction's `main.py` (run M0 of `mutate_evidence.py`) gave identical output. Both reported 25 checks, the same case counts (81 orbits, 925 consecutive pairs, 1,107 cleared-integer cases) and the same largest margin of −101.089.
- **One side effect, reverted.** My first run of `mutate_evidence.py` let Python write a bytecode cache, `subject/evidence/__pycache__/main.cpython-314.pyc`, beside the extraction's `main.py`. I found it in a listing of the assignment folder and deleted that directory, which I had created. I then set `sys.dont_write_bytecode = True` in the program and reran it. After that, the listing showed only `_index.md` and `main.py`, with their original 03:02 timestamps. No frozen byte changed. Running the frozen evidence in the checkout may also have written bytecode caches there for imported modules. I could not check this without listing the checkout.
- **Exposure outside the allowed material.**
  1. The harness showed me an org-wide instruction file without my asking. It gives general guidance on git workflow, workspace layout, plan files, code consistency, writing style and testing. It carries no mathematics and nothing about this claim.
  2. I also saw environment metadata (the commissioner's working directory and the checkout's folder name), lists of available tools and skills, and a commit-attribution reminder. None of these carries mathematics or anything about this claim.
  3. The listing I made for the side-effect check showed that the assignment folder also holds a file `independence.md`. The assignment does not list it as given material, and I did not open it.

  No other communication or search exposure occurred.

## (a) Restatement

Fix an integer d ≥ 7. Put a = ⌊d log2 3⌋ − 2, G = a − d, D = 3^d, q = 2^a/D and u = 2^d/D. The claim asserts that 1/8 < q < 1/4.

Take any n ≥ 1 and any word b_0, …, b_{n−1} in {0,1}. Put s_i = b_0 + … + b_{i−1} for 0 ≤ i ≤ n, c_i = 2^{s_i}, and H(z) = Σ_{i=0}^{n} c_i z^i. A positive integer y *follows* the word when its T-orbit begins with the parity string 1^d 0^{G+b_0} 1^d 0^{G+b_1} … 1^d 0^{G+b_{n−1}}. Then y_i is the orbit value after the first i blocks, and y_0 = y.

A *pair* is (Q, P) with Q and P rational polynomials, not both zero. Its degree is max(deg Q, deg P). For N ≤ n+1, the pair has *contact at least N* when QH − P has no term of degree below N. For 2m ≤ n, a *convergent of degree m* is a pair of degree exactly m whose two polynomials are coprime and whose contact is at least 2m+1. Two convergents of degrees m < m' are *consecutive* when no convergent has a degree strictly between them.

Fix one slope ρ in [0,1]. Put e_i = s_i − ρi, take any Δ at least max e_i − min e_i over 0 ≤ i ≤ n, and put ht(m) = 1 + (m/2) log2 m + (m+1)Δ, with 0·log2 0 = 0.

- **(i)** (1,1) is a convergent of degree 0.
  - For every convergent (Q,P) of degree m ≥ 1:
    - every pair of degree at most m with contact at least 2m+1 is a nonzero rational multiple of (Q,P);
    - the m × (m+1) matrix T_m = (c_{r−k}), with rows r = m+1..2m and columns k = 0..m, has rank m;
    - Q is a rational multiple of q̂, where q̂_k = (−1)^k det(T_m without column k).
  - For every convergent (Q,P) of degree m ≥ 0 and every consecutive convergent (Q',P') of degree m' > m with 2m' ≤ n:
    - (Q,P) has contact at least m+m' but not at least m+m'+1;
    - QP' − Q'P = κ z^{m+m'} with κ ≠ 0.
  - Take any convergent of degree m with 2m+1 ≤ n such that no convergent has a degree m' > m with 2m'+1 ≤ n. Its contact is at least min(m + ⌈n/2⌉, n).
- **(ii)** Take any convergent of degree m ≥ 1, and let E+ and E− be the largest and least e_i over 1 ≤ i ≤ 2m. For every k in 0..m:
  - |q̂_k| ≤ m^{m/2} 2^{ρ(m²+k) + mE+};
  - v2(q̂_k) ≥ ρ(m²+k) + mE− whenever q̂_k ≠ 0.
- **(iii)** Take any integer y ≥ 2^8 that follows the word, any convergent (Q,P) of degree m ≥ 0, and any integer N with 2m+1 ≤ N ≤ n at which (Q,P) has contact at least N. Suppose the strict inequality (A), d log2(3)·(N − m − 1) > log2(y_N) + ht(m) + 1/100, holds. Then yQ(q) + (1−u)P(q) = 0.
- **(iv)** Take any such y and any consecutive convergents of degrees m < m' with 2m'+1 ≤ n. They do not both satisfy (A), each at some N admissible for it in (iii).

All four clauses use the one fixed pair (ρ, Δ). Nothing else is assumed about the word.

The Statement section restates the same definitions and clauses and adds three things:

- The consequence: no integer y ≥ 2^8 follows a window in which two consecutive convergents both pass (A) for that y.
- The remark that no nonvanishing hypothesis is made.
- "Size of the condition":
  - (A) at N = 2m+1 needs Δ < d log2 3.
  - Take a plateau of n = M = 2^{d−6} blocks with spread at most 1 about slope 1/2 and an entering value below 2^{3M+2}. For it, proof Section 7 gives a sufficient condition for (A) at N = 2m+1 in d and m alone.
  - For d = 10 to 16 and d = 20, the table gives the least m with 2m+3 ≤ M from which that condition holds at every degree up to (M−1)/2. It fails at the degree just below.
  - Hence no such integer follows such a plateau whose convergents include two consecutive degrees from the tabulated value on.

## (b) Checklist verdicts

**Canonical failure modes**

1. *"almost all" quietly upgraded to "all".* **Inapplicable.** The subject makes no density or almost-all statement.
2. *Induction that presupposes termination.* **Pass.** The only induction is (W), over N = 0..n, a finite range. No orbit is assumed to terminate.
3. *Probabilistic or averaging heuristics presented as proofs.* **Pass.** There are none in the proof. My remark in (d) on why (A) is rare is a heuristic, and the verdict does not use it.
4. *Circular use of a statement equivalent to the claim.* **Pass.**
   - (i) is proved from the definitions.
   - (ii) is proved from Hadamard's inequality (proved in the text) and the Leibniz expansion.
   - (iii) is proved from (i), (ii) and (W).
   - (iv) is proved from (i) and (iii).
   - No step uses (iv) or anything equivalent to it.
5. *Exceptional sets dropped from density arguments.* **Inapplicable.**
6. *Finite verification cited as more than base-case coverage.* **Pass.** The evidence page says the run proves no general statement and that the clauses rest on the proof. The table is stated only for its eight depths. F1 and F3 cover coverage statements inside the evidence.
7. *Convergence of a relaxed or averaged system standing in for the actual objects.* **Inapplicable.** There is no relaxed system. Convergents are exact algebraic objects of the actual word, and (iii) is applied to actual integer orbits.
8. *(This repository) 2-adic conjugacy misuse.* **Pass.** There is no conjugacy or shift-space argument. Valuations are taken of rationals with odd (3-power) denominators built from an actual integer orbit. (R) is derived for integers in Lemma 1, and v2(y_N) ≥ 0 uses that y_N is an integer.

**Named patterns**

1. *Model-class transport instead of entailment.* **Inapplicable.** No axiom systems or certificate classes appear.
2. *Uniformity over an infinite family asserted from finitely many instances.* **Pass.**
   - The constant 1/100 holds for every d ≥ 7 because u ≤ (2/3)^7 < 1/17. This is proved, not sampled; the evidence's d = 7..60 check is described as only that.
   - ht(m) depends only on m and Δ.
   - Hadamard's inequality and the valuation bound hold for all m, n and ρ in [0,1].
   - The table's numbers are given and claimed per depth only.
3. *Extremal claims audited in the claim's own units.* **Pass.** I recomputed the table's "least degree" exactly, in degrees, by exact integer comparison (`table_exact.py`). This includes "fails at the degree just below" and "none" at d = 10. I did not re-read the author's margins. The exact contact m+m' was checked as an exact integer.
4. *Consequence sentences are claim surfaces.* **One finding (F2).** Every sentence is attacked on its own under "Attacks by surface", items 9 and 10.
5. *Carry hypotheses actually used.* **Pass.**
   - The proof uses:
     - y > 0, in (S) and in ε;
     - y ≥ 2^8, only for ε < 1/100;
     - ρ ≤ 1, so that 2^ρ q < 1/2;
     - Δ at least the spread over all of 0..n, because N runs up to n;
     - contact at least N, in (V); the author's control (b) shows it is needed;
     - 2m'+1 ≤ n, in (iv);
     - d ≥ 7, so that u < 1/17.
   - All of these appear in the statement.
   - The table carries M, Δ = 1, ρ = 1/2, B = 3M+2, and y ≥ 2^d − 1 ≥ 2^8.
   - ρ ≥ 0 is assumed but never used. This is harmless.
6. *A composition inherits its unproved premises.* **Pass.** There is no external component, and every internal component is proved in `_proof.md`.
7. *Reproducibility notes are claims.* **Pass.**
   - I reran the stated line verbatim, with `--directory`. The quick run took 0.85 s (claimed "a few seconds") and the full run 21.8 s (claimed "about 25 seconds"). Both exited with status 0 and every check `[ok]`.
   - Mutations M1 and M2 give exit status 1, which is consistent with "Exit status 0 means every check passed".
   - The docstring's description of quick mode (depths 7, 10, 14; lengths up to 48; table to d = 16) matches the code.
8. *Verifier quotations are claims.* **Inapplicable for this reviewer.** The subject quotes no verifier ruling, and the card's standing text is excluded.
9. *Verdict words spelled in full.* **Pass** in this report.
10. *Certified-bracket functions fail loudly.* **Pass.**
    - In `check_table`, an uncertain ball comparison returns None, which fails the check.
    - In `check_instances`, an uncertain (A) counts as "not holding" for the (iii) and (iv) legs. However, the observation leg requires a certainly negative margin, so an uncertain case still fails the run.
    - Hand-derived instance: at d = 11, a = 15 and B = 98, so the table's margin is 12.5654·m − 102.9546 − (m/2) log2 m. This is about −4.13 at m = 9 and +6.09 at m = 10, which matches both the author's code and mine.
11. *A harness leg with no failing input is decoration.* **One finding (F1).** The leg "(i) rank m at every convergent degree" cannot fail. Every other frozen leg has a failing input:
    - the orbit leg fails on a wrong residue;
    - the contact and determinant legs fail if an intermediate convergent is missed;
    - the (iii) and (iv) legs fail when (A) holds with I ≠ 0 (shown by M2);
    - the table check fails on a wrong entry (shown by M1).

    My own legs are covered under "Independent reproduction routes".
12. *A gate that reads caches instead of re-running is defective.* **Pass.** `main.py` reads no files and recomputes everything on each run, and so do my programs.

**Disciplines.**

- Correlated samples: **not applicable**. Neither the claim nor this verdict draws a statistical inference from samples.
- Evidence-contract coverage: F1 covers a leg described as checking clause (i)'s rank that checks nothing. F3 covers the (iii) and (iv) legs, which never meet the case in which (A) holds.

## (c) Weakest steps, re-derived

**W1. Exact contact m+m' and the monomial cross determinant (clause (i), proof Section 3).**

Let π (degree m) and π' (degree m') be consecutive, with 2m' ≤ n. Let w be the exact contact of π, so w ≥ 2m+1. Suppose w < m+m'. Then w < 2m' ≤ n, so QH − P has a nonzero term of degree w.

Put k = w − m. Then m < k < m', and 2k+1 ≤ n. V_k corresponds to the kernel of T_k (k rows, k+1 columns), so it contains a pair ψ ≠ 0. Both coordinates of ψ are nonzero.

Divide ψ by the monic gcd of its coordinates, γ = z^e γ_0 with γ_0(0) ≠ 0. The quotient χ is coprime, and deg χ = deg ψ − deg γ. Multiplying by γ shifts the lowest term of χH − P_χ up by exactly e. So χ has contact at least 2k+1−e, which is at least 2·deg χ + 1, because e ≤ deg γ. Hence χ is a convergent of some degree j ≤ k < m'. Consecutiveness forces j ≤ m.

- *Case j = m.* Then χ is a multiple of π. Uniqueness, which is proved for m ≥ 0, is what is used here. So ψ = Rπ with deg R ≤ k − m. Write R = z^f R_0 with R_0(0) ≠ 0. Then R(QH − P) has its lowest term at f + w ≤ (k − m) + w = 2k. That contradicts contact at least 2k+1.
- *Case j < m.* Here det(χ, π) ≠ 0, because coprime pairs with Q ≠ 0 and different degrees are not proportional. It has degree at most j + m. By the identity QP' − Q'P = Q'(QH − P) − Q(Q'H − P'), it has no term below the smaller of contact(χ) and 2m+1. Since 2m+1 > j+m, this forces contact(χ) ≤ j + m < n. Then ψ = γχ has a nonzero term at degree at most (k − j) + (j + m) = k + m < 2k. That is again a contradiction.

So w ≥ m+m'. Now det(π, π') has degree at most m+m' and no term below min(m+m', 2m'+1) = m+m'. So it is κz^{m+m'}, with κ ≠ 0 by non-proportionality. Contact at least m+m'+1 (which is ≤ n+1) would make it vanish, so w = m+m' exactly.

The last-convergent clause repeats this argument. There the absence of any convergent with degree in (m, k] comes from 2k+1 ≤ n, and the conclusion is w > n or w ≥ m + ⌈n/2⌉.

I find this step correct. Its weak points are bookkeeping ones, and I checked each: w ≤ n, e ≤ deg γ, and j + m < 2m+1.

**W2. The cleared integer, its 2-adic valuation and size, and the change to the coordinates of (A) (Section 5).**

Take Q = q̂, or Q = 1 when m = 0, and P = QH mod z^{m+1}. Both have integer coefficients. Then I = D^{m+1}(yQ(q) + (1−u)P(q)) = Dy·Σ Q_k 2^{ak} 3^{d(m−k)} + c·Σ P_k 2^{ak} 3^{d(m−k)}, which is an integer.

Iterating (R) gives y = −(1−u)H_N(q) + c_N q^N y_N. Hence yQ(q) + (1−u)P(q) = c_N q^N y_N Q(q) − (1−u)(QH_N − P)(q).

QH_N − P has no term below degree N, because there it agrees with QH − P and the contact is at least N. Its degree is at most m + N − 1, because deg P ≤ m < N. Its coefficient at degree t is Σ_{t−N<k≤m} Q_k c_{t−k}.

All denominators are powers of 3, so v2 adds over each monomial:

- v2(Q_k c_{t−k} q^t) = v2 Q_k + s_{t−k} + at, which is at least v2 Q_k + s_{N−k} + aN, because s is nondecreasing and t ≥ N.
- v2(Q_k q^k c_N q^N y_N) = v2 Q_k + ak + s_N + aN + v2 y_N, which is at least the same bound, because ak ≥ 0, s_N ≥ s_{N−k} and y_N is an integer.

D and c are odd. So either I = 0 or v2(I) ≥ aN + μ_N.

For the size: |Q(q)| ≤ |Q|_q, and |P(q)| < 2|Q|_q because Σ c_i q^i ≤ Σ (2q)^i < 2. Since 0 < 1−u < 1 and y > 0, |I| < D^{m+1}(y+2)|Q|_q.

A nonzero integer is at least its 2-part. So I ≠ 0 gives aN + μ_N < (m+1)·d log2 3 + log2(y+2) + log2|Q|_q. By (W), log2(y+2) = log2 y_N + aN + s_N − dN log2 3 + ε. Substituting gives d log2 3·(N−m−1) < log2 y_N + h_N + ε, which is strict. That is more than enough to negate the strict inequality (A).

The bound on ε: ε ≤ log2(1 + (1+u)/(y+1−u)). Here u ≤ (2/3)^7 < 1/17, since 17·128 = 2176 < 2187, and y ≥ 256. So ε < (18/17)/(256·ln 2) ≈ 0.0060 < 1/100.

`orbits_independent.py` checks every inequality of this chain exactly.

**W3. The height bound (Hb): the slope cancels and the spread enters twice.**

From (ii), |q̂_k| q^k ≤ m^{m/2} 2^{ρm²+mE+} (2^ρ q)^k. Since 2^ρ q ≤ 2q < 1/2 (this is the only use of ρ ≤ 1), |q̂|_q < 2·m^{m/2} 2^{ρm²+mE+}.

From (ii) and s_{N−k} = ρ(N−k) + e_{N−k}, v2 q̂_k + s_{N−k} ≥ ρm² + ρN + mE− + min_{N−m≤i≤N} e_i. With s_N = ρN + e_N, the ρ terms cancel in h_N, giving

h_N < 1 + (m/2) log2 m + m(E+ − E−) + (e_N − min e_i) ≤ ht(m).

Both spread terms need Δ to bound the spread over index sets inside 0..n.

The two bounds of (ii) themselves come from two places:

- Hadamard's inequality applied to the m × m matrix (2^{e_{r−k'}}), whose entries are at most 2^{E+} because r − k' lies in [1, 2m]. This is after removing 2^{ρr} from each row and 2^{−ρk'} from each column, and Σr − Σk' = m(3m+1)/2 − (m(m+1)/2 − k) = m² + k.
- The 2-adic bound. Each Leibniz term is ± a power of 2 with exponent ρ(m²+k) + Σe ≥ ρ(m²+k) + mE−.

`convergents_independent.py` checks all of this exactly at every N.

## (d) Strongest attack: building a counterexample to (iv)

**Target.** A word, two consecutive convergents π and π' of degrees m < m' with 2m'+1 ≤ n, admissible N and N', and an integer y ≥ 2^8 following the word with (A) holding at (π, N) and at (π', N').

1. **(A) with I ≠ 0.** W2 and W3 exclude this. I tested the sharp inequality d log2 3·(N−m−1) < log2 y_N + h_N + ε exactly, as a rational comparison, at every admissible N on 675 true orbits. All 18,639 cases held. Every one of the 55,917 exact decisions of (A) came out false, so "(A) implies I = 0" held in every case.
2. **I = 0 for both convergents.** This needs det(π, π')(q) = 0. I attacked the monomial property where it is most fragile: degenerate Padé tables, where consecutive degrees skip.
   - Exhaustively, over all 8,190 words with n ≤ 12, plus 63 constant, periodic, Thue–Morse, Fibonacci, run, defect, iid and pair words up to n = 64.
   - Across 29,043 consecutive pairs, including 8,181 degenerate degrees, every exact contact equals m+m' and every determinant is κz^{m+m'} with κ ≠ 0.
   - The property genuinely fails for non-consecutive pairs: 20,792 of my control cases have contact below m+m''. So the consecutiveness hypothesis carries weight. Since q ≠ 0 and κ ≠ 0, this route fails.
3. **Escaping through the hypotheses.**
   - (a) m' = n/2: (iv) requires 2m'+1 ≤ n, and (iii) has no admissible N at degree n/2.
   - (b) N above the contact: N is then not admissible. The valuation bound really fails there; the author's control (b) has 4,565 cases.
   - (c) Q(q) = 0, which happens if 3^d z − 2^a divides Q: then P(q) ≠ 0 by coprimality, so I = cD^m P(q) ≠ 0, and (A) must fail. There is no loophole.
   - (d) Different (ρ, Δ) for the two convergents: (iii) holds for each admissible (ρ, Δ) separately, so both give I = 0 regardless, and (iv) survives even under this reading.
   - (e) Small or negative y: excluded by hypothesis. Positivity is used in (S) and in ε.
4. **Producing (A) at all.**
   - For m = 0, the only admissible N is 1, because (1,1) has contact exactly 1 (c_1 ≠ 0). There (A) reads 0 > (positive), which is false.
   - For m = 1, the convergent is proportional to (c_1 − c_2 z, c_1 + (c_1² − c_2)z). Both Q(q) and P(q) are positive for c_1 ∈ {1, 2}, c_2 ∈ {c_1, 2c_1} and q < 1/4. So I ≠ 0 for every y > 0, and by (iii), (A) fails for every degree-1 convergent. This is a hand-derived instance consistent with all runs.
   - In general, for a fixed word, y_N runs over a residue class modulo 3^{dN}, by (W). (A) asks that y_N < 3^{dN}·2^{−d log2 3·(m+1) − ht(m) − 1/100}. This is a rare event, below 2^{−23} for d = 7 and m = 1. *(This last point is a heuristic, explaining why sampling never meets the forcing case. It is not used for the verdict.)*

**Result.** The attack failed at every route. (iv) rests only on (i)'s monomial determinant and on (iii) applied twice, and both survive.

## Attacks by surface

1. **The `statement:` field against the Statement section.** They match clause by clause. The section omits "n ≥ 1". This is harmless: for n = 0, (1,1) has contact 1 = n+1, and no degree m ≥ 1, no admissible N and no m' exists. The section's "unique up to a rational factor among all pairs …" means the same as the field's wording. I found no discrepancy of substance.
2. **Degree 0.** The degree-0 convergents are exactly (λ, λ) with λ ≠ 0. (1,1) has contact exactly 1 when n ≥ 1. The next convergent is always of degree 1 when n ≥ 2: T_1 = (c_2, c_1) has rank 1, and P(c_1/c_2) = c_1³/c_2 ≠ 0, so the degree-1 pair is coprime. This is consistent with "contact exactly 0 + m'".
3. **2m = n.** A convergent of degree n/2 has contact n+1. Clause (i) admits it as m', with predecessor contact m + n/2 ≤ n. (iii) and (iv) exclude it correctly.
4. **2m+1 = n.** The last-convergent bound becomes min(m + (n+1)/2, n) = n = 2m+1, which holds trivially.
5. **Contact n+1.** The definition caps exact contact at n+1. Step 2 uses m+m'+1 ≤ n+1, and the last-convergent proof handles w = n+1 through "w > n".
6. **A window of one block.** Only degree 0 exists, the last-convergent bound reads 1 ≥ 1, and (iii) and (iv) are vacuous.
7. **A denominator that vanishes at 0.** A convergent has Q(0) = P(0) ≠ 0, by contact at least 1 and coprimality. Elements of V_k may vanish at 0. The proof handles this with z^e in (C4) and z^f in Step 1.
8. **Uniqueness, rank and the minor vector.** The proof is correct (see W1 and C3). The minor vector lies in the kernel by Laplace expansion of a determinant with a repeated row, and it is nonzero at rank m. My independent leg confirms rank m at all 29,043 convergents, Q ∝ q̂ in all of them, and a certified absence of convergents at all 8,181 degenerate degrees.
9. **The sentences after the clauses.**
   - "So no integer y ≥ 2^8 follows a window in which two consecutive convergents both pass (A) for that y." This is clause (iv) restated, provided "pass (A)" means at an N admissible in (iii). That reading also forces 2m'+1 ≤ n. I accept it as a restatement.
   - "Nothing is assumed about the word beyond its spread": true.
   - "the determinant in (i) is a nonzero monomial, so it does not vanish at q": true, since q ≠ 0.
10. **"Size of the condition", sentence by sentence.**
    - "(A) at N = 2m+1 can hold only when Δ < d log2 3": true. Since y_N ≥ 1, (A) gives d log2 3·m > (m+1)Δ, so in fact Δ < d log2 3·m/(m+1).
    - The example {01,10}^* has spread at most 1 about slope 1/2: true, because e_i ∈ {−1/2, 0, 1/2}.
    - Section 7's reduction: true. (Ub) holds with B = 3M+2 ≥ 9 and Δ = 1, and y ≥ 2^d − 1 ≥ 2^8.
    - The table, with "least m with 2m+3 ≤ M" and "fails just below": recomputed exactly, and all eight rows agree.
    - The final sentence: **F2**.
11. **Does the evidence check what it says it checks, and could it fail?** It does so for every leg but one (F1). The (iii) and (iv) legs can fail (M2) but never meet the forcing case (F3).
12. **Are finite checks presented as more than they are?** No. The evidence page says it "proves no general statement". The ε check is labelled d = 7..60, and the proof covers every d separately.

## (e) Dependencies

- **Consumed premises: none.**
- **Reading used.** I read the frozen text of `_proof.md` and of the Statement section.
  - The proof says it uses no other claim and no published result, and this is true. Every fact it uses is either proved in the text (Lemma 1, (W), (E), (C1)–(C4), uniqueness, Hadamard's inequality, (ii), (Hb), (V), (S)) or elementary algebra (Laplace expansion, rank–nullity, unique factorisation in Q[z], Gram–Schmidt).
  - L13487 is named once, in proof Section 2, as a later user of (Ub). (Ub) serves here only for the table and is proved in the same section, so L13487 is a mention, not a premise.
  - "Plateau of the logarithmic-depth family" in "Size of the condition" is terminology only. The table's hypotheses are restated in full there (n = M = 2^{d−6}, spread at most 1 about slope 1/2, entering value below 2^{3M+2}), so no definition is imported.
- **Ledger.** I did not consult the claim ledger. It is outside the allowed read set, and there is no dependency whose standing could matter.
- **Result.** Part (e) passes. The assignment's list "none" is correct, so this is not a defect of the assignment.

## Findings

**F1. An evidence leg with no failing input, and an inexact description of how convergents are enumerated.** *(This is an evidence defect. It does not touch the proof.)*

- **Witness.**
  - In `main.py`, `convergents()` contains `if fmpz_mat(rows).rank() < m: continue`. So a degree m is admitted only when T_m has rank m.
  - `check_instances()` then runs `rank = fmpz_mat(matrix(c, cv["m"])).rank()` and records `rank == cv["m"]` as "(i) rank m at every convergent degree". This recomputes the rank of the same matrix, for the admitted degrees only. The leg passes on every input, whether or not clause (i)'s rank statement is true.
  - The evidence page lists "the rank of T_m at each convergent degree" under "What is checked". It also says "The convergents are computed from their definition, by the rank of the matrix T_m and its vector of minors". In fact the enumeration presupposes the direction of clause (i) that says a convergent of degree m forces rank m. The docstring of `main.py` says so; the page does not.
- **Reusable form.** A check of a property over a set selected by that same property is tautological.
- **Consequence.** The frozen evidence gives no test of the rank statement. It would also silently skip a convergent at a rank-deficient degree. The proof does not rest on the evidence, so it is unaffected.
- **My independent test.** My leg tests rank and uniqueness without presupposing them: rank m held at all 29,043 convergents, and 0 of 8,181 degenerate degrees failed the exclusion certificate. A self-test shows the certificate can fail.
- **Repair.** This is confined to the evidence files and the evidence page, outside the `statement:` field. Either drop the leg, or replace the enumeration with one that does not use the rank (for example the joint nullspace and certificate of `convergents_independent.py`). Then change the page's sentence to say that the enumeration presupposes clause (i)'s rank statement.

**F2. The last sentence of "Size of the condition" has no upper limit on the degrees.**

- **Text.** "So no such integer follows a plateau whose convergents include two consecutive degrees from the tabulated value on."
- **The gap.**
  - (iv) applies only when the larger degree m' satisfies 2m'+1 ≤ n = M, that is, m' ≤ (M−1)/2.
  - The definition of a convergent allows m' = M/2, and (iii) admits no N at degree M/2.
  - The table itself speaks of degrees "up to (M−1)/2", and proof Section 7 states the conclusion only "in that range".
- **Where the literal reading goes too far.** Read literally, the sentence also covers a plateau whose only convergents of degree at least the tabulated value m_0 are one degree k ≤ (M−1)/2 and the degree M/2. For example: d = 11, M = 32, m_0 = 10, consecutive convergents of degrees k in [10, 15] and 16, and no other convergent degree in [10, 15]. For such a plateau, (iii) forces only one vanishing, and (iv) says nothing. The exclusion is unproved there, though not disproved. In every other case, two or more convergent degrees lie in [m_0, (M−1)/2], and the two least of them are consecutive and covered by (iv).
- **Reusable form.** A consequence must keep the index bound (here 2m'+1 ≤ n) under which the clause it cites applies.
- **Repair.** This is outside the `statement:` field: "… whose convergents include two consecutive degrees m < m' with m at least the tabulated value and m' at most (M−1)/2". That matches proof Section 7.

**F3. Informational: the evidence never meets the case in which (A) holds.**

- (A) held in no sampled case. The author's largest margin is −60.66 in the full run and −101.09 in the quick run. My exact decisions, at every admissible N, at three slopes, on 675 orbits, found no case either; the largest margin was −33.73.
- The page states this under "What is not checked", and M2 shows the (iii) and (iv) legs do fail when (A) holds with I ≠ 0. So they are not decoration.
- One coverage detail: item 4 of the page does not say that (A) is evaluated only at N = 2m+1 and N = min(contact, n). The docstring of `main.py` does say this.

**F4. Informational.** The field and the section agree; the section's omission of n ≥ 1 is harmless. The hypothesis ρ ≥ 0 is never used. (iv) survives even if each convergent uses its own (ρ, Δ).

## Independent reproduction routes

- **R1, the table.**
  - *Author's route:* ball arithmetic at 256 bits of the Section 7 margin at every degree, taking the least pair (m, m+1) that holds and then requiring all later pairs to hold.
  - *My route:* I rearranged the margin myself into the integer comparison 3^{100d(m+1)}·m^{50m} < 2^X, decided by a bit length with no logarithm. I added a concavity argument (the margin is concave in m, so its positive set is an interval of degrees and three exact decisions per depth settle it). I also brute-forced every degree for d ≤ 16.
  - *Why the bug classes differ:* rounding or uncertain balls, an off-by-one in the pair logic, and a transcription error in the inequality cannot affect both routes in the same way. Mine has no floating point, uses a different selection logic, and uses my own algebra. The common starting point is Section 7's inequality, and I verified its derivation by hand.
- **R2, convergents.**
  - *Author's route:* the rank of T_m and the minor vector, which presupposes the clause.
  - *My route:* an exact integer nullspace of the joint (Q, P) contact system, a coprimality and degree test, and an exact exclusion certificate at degenerate degrees. All of clause (i) and clause (ii), and (Hb) at every N, are then tested on that independent enumeration.
  - *Why the bug classes differ:* F1's bug class, an enumeration that presupposes the tested property, cannot affect my route.
  - *Failing inputs of my legs:* a degenerate V_m that is not made of multiples of the last convergent fails the certificate (the self-test shows it can fail). A missed or spurious convergent fails the contact and determinant legs.
- **R3, orbits, (iii) and (iv).**
  - *Author's route:* the least y ≥ 2^8 from composed block maps and a modular inverse; I from an integer formula; (A) in ball arithmetic at two values of N.
  - *My route:* bit-by-bit 2-adic lifting of the parity vector, with three members of each residue class; I computed rationally and asserted to be an integer; (A) decided by exact integer comparison at every admissible N and at three slopes; the proof's sharp inequality decided as an exact rational comparison.
  - *Why the bug classes differ:* no bug class (a wrong residue, a missed N, ball uncertainty, a transcription error in the formula) is shared by both routes.
  - *Failing inputs of my legs:* the (iii) leg fails if (A) holds with I ≠ 0, and the sharp leg fails if the derived inequality is false on a true orbit.

## Programs

### Frozen evidence reruns

Command (timed with `/usr/bin/time -p`):

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py --quick

Output (real 0.85 s, exit status 0):

```
  [ok] literal T-orbit follows the window (81 cases)
  [ok] window identity with 1-u <= eta_N < 2 (81 cases)
  [ok] (i) rank m at every convergent degree (925 cases)
  [ok] (i) consecutive convergents: exact contact m+m' (925 cases)
  [ok] (i) consecutive convergents: cross determinant kappa z^(m+m') (925 cases)
  [ok] (i) last convergent: contact >= min(m + ceil(n/2), n) (81 cases)
  [ok] (ii) size bound on minor coordinates (3460 cases)
  [ok] (ii) 2-adic bound on minor coordinates (3460 cases)
  [ok] (ii) consequence h_N < ht(m) (4104 cases)
  [ok] (iii) valuation bound v2(I) >= aN + mu_N (1107 cases)
  [ok] (iii) size bound |I| < 3^(d(m+1)) (y_0+2) |Q|_q (1107 cases)
  [ok] (iii) (A) never holds while I != 0 (1107 cases)
  [ok] (iv) no two consecutive convergents both satisfy (A) (81 cases)
  [ok] observation: I != 0 and (A) fails on every case of these orbits (1107 cases)
  largest margin of (A) on these orbits: -101.089
  [ok] control (a): the height bound without its spread term fails (10 cases)
  [ok] control (b): the valuation bound fails one past the exact contact (932 cases)
  [ok] control (c): non-consecutive convergents, non-monomial determinant (737 cases)
  [ok] log2((y+2)/(y+1-u)) < 1/100 for y >= 2^8, d = 7..60
  [ok] table: d = 10, least degree None, then every degree to (M-1)/2
  [ok] table: d = 11, least degree 10, then every degree to (M-1)/2
  [ok] table: d = 12, least degree 16, then every degree to (M-1)/2
  [ok] table: d = 13, least degree 31, then every degree to (M-1)/2
  [ok] table: d = 14, least degree 52, then every degree to (M-1)/2
  [ok] table: d = 15, least degree 104, then every degree to (M-1)/2
  [ok] table: d = 16, least degree 183, then every degree to (M-1)/2
ALL CHECKS PASS (25 checks)
```

Command:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py

Output (real 21.77 s, exit status 0):

```
  [ok] literal T-orbit follows the window (270 cases)
  [ok] window identity with 1-u <= eta_N < 2 (270 cases)
  [ok] (i) rank m at every convergent degree (4525 cases)
  [ok] (i) consecutive convergents: exact contact m+m' (4525 cases)
  [ok] (i) consecutive convergents: cross determinant kappa z^(m+m') (4525 cases)
  [ok] (i) last convergent: contact >= min(m + ceil(n/2), n) (270 cases)
  [ok] (ii) size bound on minor coordinates (17272 cases)
  [ok] (ii) 2-adic bound on minor coordinates (17272 cases)
  [ok] (ii) consequence h_N < ht(m) (19436 cases)
  [ok] (iii) valuation bound v2(I) >= aN + mu_N (5129 cases)
  [ok] (iii) size bound |I| < 3^(d(m+1)) (y_0+2) |Q|_q (5129 cases)
  [ok] (iii) (A) never holds while I != 0 (5129 cases)
  [ok] (iv) no two consecutive convergents both satisfy (A) (270 cases)
  [ok] observation: I != 0 and (A) fails on every case of these orbits (5129 cases)
  largest margin of (A) on these orbits: -60.6573
  [ok] control (a): the height bound without its spread term fails (226 cases)
  [ok] control (b): the valuation bound fails one past the exact contact (4565 cases)
  [ok] control (c): non-consecutive convergents, non-monomial determinant (3914 cases)
  [ok] log2((y+2)/(y+1-u)) < 1/100 for y >= 2^8, d = 7..60
  [ok] table: d = 10, least degree None, then every degree to (M-1)/2
  [ok] table: d = 11, least degree 10, then every degree to (M-1)/2
  [ok] table: d = 12, least degree 16, then every degree to (M-1)/2
  [ok] table: d = 13, least degree 31, then every degree to (M-1)/2
  [ok] table: d = 14, least degree 52, then every degree to (M-1)/2
  [ok] table: d = 15, least degree 104, then every degree to (M-1)/2
  [ok] table: d = 16, least degree 183, then every degree to (M-1)/2
  [ok] table: d = 20, least degree 2376, then every degree to (M-1)/2
ALL CHECKS PASS (26 checks)
```

### table_exact.py

Command as run:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/table_exact.py

From the repository root after filing:

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/table_exact.py

```python
"""Independent exact recomputation of the 'Size of the condition' table of L13486.

Route: exact integer comparison (no logarithms, no ball arithmetic) plus a
concavity argument, instead of evaluating every degree in ball arithmetic.

Section 7 of the proof reduces (A) at N = 2m+1, for a plateau of M = 2^(d-6)
blocks with Delta = 1, rho = 1/2 and entering value below 2^B, B = 3M + 2, to

    d log2(3) m > B + g (2m+1) + 1 + 1/100 + ht(m) + 1/100,
    g = d log2 3 - a - 1/2,  ht(m) = 1 + (m/2) log2 m + (m+1).

Expanding, margin(m) = (a + 1/2)(2m+1) - B - m - 151/50 - d (m+1) log2 3
- (m/2) log2 m, and margin(m) > 0 exactly when

    3^(100 d (m+1)) * m^(50 m) < 2^X,
    X = 50 (2a+1)(2m+1) - 100 B - 100 m - 302   (an integer),

which is decided by a bit length. margin is concave in m (second derivative
-1/(2 m ln 2) < 0), so its positive set is an interval of degrees. Hence
'holds at every degree from m0 up to top = floor((M-1)/2), fails at m0 - 1'
follows from exact decisions at m0 - 1, m0 and top alone; for d <= 16 every
degree is also decided exactly, as a cross-check of the concavity shortcut.
"""

from flint import fmpz

CARD = {10: None, 11: 10, 12: 16, 13: 31, 14: 52, 15: 104, 16: 183, 20: 2376}


def depth_params(d):
    """Return a = floor(d log2 3) - 2, decided exactly from 3^d."""
    return (3**d).bit_length() - 1 - 2


def holds(d, m):
    """Decide exactly whether margin(m) > 0 (it is never 0)."""
    a = depth_params(d)
    big_m = 1 << (d - 6)
    big_b = 3 * big_m + 2
    x = 50 * (2 * a + 1) * (2 * m + 1) - 100 * big_b - 100 * m - 302
    if x <= 0:
        return False
    y = fmpz(3) ** (100 * d * (m + 1)) * fmpz(m) ** (50 * m)
    # y is never a power of 2 (it has the factor 3), so y < 2^x iff bits <= x
    return y.bit_length() <= x


def least_degree_bruteforce(d):
    """Least m with 2m+3 <= M such that every degree m..top holds, or None."""
    big_m = 1 << (d - 6)
    top = (big_m - 1) // 2
    status = {m: holds(d, m) for m in range(1, top + 1)}
    best = None
    for m in range(top - 1, 0, -1):  # 2m + 3 <= M  <=>  m <= top - 1 for even M
        if all(status[j] for j in range(m, top + 1)):
            best = m
        else:
            break
    return best, status


def main():
    bad = 0
    for d, card in CARD.items():
        big_m = 1 << (d - 6)
        top = (big_m - 1) // 2
        if card is None:
            # 'none': the degree top - 1 (the largest allowed start) already fails
            # or the top fails; either way no admissible start exists
            verdict = (not holds(d, top - 1)) or (not holds(d, top))
            shortcut = None if verdict else "?"
            print(f"d={d} M={big_m} top={top}: margin(top-1)>0? {holds(d, top - 1)}, "
                  f"margin(top)>0? {holds(d, top)} -> least degree {shortcut}")
            ok = verdict
        else:
            m0 = card
            h_below, h_m0, h_top = holds(d, m0 - 1), holds(d, m0), holds(d, top)
            admissible = 2 * m0 + 3 <= big_m
            ok = admissible and (not h_below) and h_m0 and h_top
            print(f"d={d} M={big_m} top={top}: card {m0}; 2m0+3<=M {admissible}; "
                  f"holds(m0-1)={h_below} holds(m0)={h_m0} holds(top)={h_top}")
        if d <= 16:
            brute, status = least_degree_bruteforce(d)
            positive = [m for m, s in status.items() if s]
            interval = positive == list(range(positive[0], positive[-1] + 1)) if positive else True
            print(f"    brute force over all {top} degrees: least degree {brute}; "
                  f"positive set is an interval: {interval}")
            ok = ok and brute == card and interval
        print(f"    agrees with the card: {ok}")
        bad += not ok
    print("TABLE AGREES" if bad == 0 else f"TABLE DISAGREES in {bad} rows")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output relied on (real 0.68 s, exit status 0):

```
d=10 M=16 top=7: margin(top-1)>0? False, margin(top)>0? True -> least degree None
    brute force over all 7 degrees: least degree None; positive set is an interval: True
    agrees with the card: True
d=11 M=32 top=15: card 10; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 15 degrees: least degree 10; positive set is an interval: True
    agrees with the card: True
d=12 M=64 top=31: card 16; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 31 degrees: least degree 16; positive set is an interval: True
    agrees with the card: True
d=13 M=128 top=63: card 31; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 63 degrees: least degree 31; positive set is an interval: True
    agrees with the card: True
d=14 M=256 top=127: card 52; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 127 degrees: least degree 52; positive set is an interval: True
    agrees with the card: True
d=15 M=512 top=255: card 104; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 255 degrees: least degree 104; positive set is an interval: True
    agrees with the card: True
d=16 M=1024 top=511: card 183; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    brute force over all 511 degrees: least degree 183; positive set is an interval: True
    agrees with the card: True
d=20 M=16384 top=8191: card 2376; 2m0+3<=M True; holds(m0-1)=False holds(m0)=True holds(top)=True
    agrees with the card: True
TABLE AGREES
```

### convergents_independent.py

Command as run:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/convergents_independent.py

From the repository root after filing:

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/convergents_independent.py

```python
"""Independent exact checks of clauses (i) and (ii) of L13486 and of the bound (Hb).

Route (differs from the author's): convergents are found WITHOUT using the
rank of T_m or the minor vector. For each m with 2m <= n the joint linear
system on (Q_0..Q_m, P_0..P_m) expressing 'contact at least 2m+1' is solved
by an exact integer nullspace, giving the whole space V_m. Then
  - dim V_m = 1: a convergent of degree m exists iff the generator is a
    coprime pair of degree exactly m (any convergent lies in V_m);
  - dim V_m >= 2: an exact certificate that no convergent of degree m exists
    is required: every basis vector beta has det(beta, pi_k) = 0 with the last
    convergent pi_k found (k < m), so every element of V_m is R pi_k
    (Q_k divides Q_beta since gcd(Q_k, P_k) = 1), coprime only for constant
    R, of degree k < m. If this certificate fails the case is reported.
The uniqueness assertion of clause (i) is the leg 'every dim V_m >= 2
certified free of convergents' (it fails exactly when a degenerate V_m is not
made of multiples of the last convergent, as it would be if it held a
convergent of degree m; a self-test shows the certificate can fail). Then
the other clause-(i) assertions are tested: rank T_m = m, Q proportional to
the signed minor vector,
exact contact m+m' and monomial cross determinant for consecutive
convergents, contact of the last convergent. Clause (ii) and (Hb) are tested
exactly (integer powers, no logarithms) at several slopes and at EVERY N
with m <= N <= n.

Windows: every word of length n = 1..12 (exhaustive), and structured or
random words of length 24, 40, 64 (constant, periodic, Thue-Morse,
Fibonacci, runs, periodic with defects, iid, pair words).
"""

import random
from fractions import Fraction

from flint import fmpq_poly, fmpz_mat


def prefix(word):
    s = [0]
    for b in word:
        s.append(s[-1] + b)
    return s


def joint_space(c, m):
    """Integer basis of V_m: pairs (Q, P), deg <= m, Q H - P = O(z^(2m+1))."""
    rows = []
    for t in range(2 * m + 1):
        row = [0] * (2 * m + 2)
        for k in range(min(t, m) + 1):
            row[k] = c[t - k]
        if t <= m:
            row[m + 1 + t] = -1
        rows.append(row)
    a_mat = fmpz_mat(rows)
    x_mat, nullity = a_mat.nullspace()
    basis = []
    for j in range(nullity):
        v = [int(x_mat[i, j]) for i in range(2 * m + 2)]
        # verify the solution exactly (do not trust the routine)
        for row in rows:
            assert sum(r * x for r, x in zip(row, v)) == 0
        basis.append((v[: m + 1], v[m + 1 :]))
    assert nullity == (2 * m + 2) - a_mat.rank()
    return basis


def deg(p):
    for k in range(len(p) - 1, -1, -1):
        if p[k]:
            return k
    return -1


def poly_mul(p, r):
    out = [0] * (len(p) + len(r) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(r):
                out[i + j] += x * y
    return out


def poly_sub(p, r):
    n = max(len(p), len(r))
    return [(p[i] if i < len(p) else 0) - (r[i] if i < len(r) else 0) for i in range(n)]


def cross(pi1, pi2):
    return poly_sub(poly_mul(pi1[0], pi2[1]), poly_mul(pi2[0], pi1[1]))


def exact_contact(pi, c, n):
    """Largest N <= n+1 such that Q H - P has no term below N (definition)."""
    q, p = pi
    for t in range(n + 1):
        coeff = sum(q[k] * c[t - k] for k in range(min(t, len(q) - 1) + 1))
        coeff -= p[t] if t < len(p) else 0
        if coeff:
            return t
    return n + 1


def coprime(q, p):
    g = fmpq_poly(q).gcd(fmpq_poly(p))
    return g.degree() == 0


def find_convergents(c, n, stats):
    """Return [(m, (Q, P), dimV)] for every convergent, from the definition."""
    found = []
    for m in range(n // 2 + 1):
        basis = joint_space(c, m)
        if len(basis) == 1:
            q, p = basis[0]
            if coprime(q, p) and max(deg(q), deg(p)) == m:
                assert exact_contact((q, p), c, n) >= 2 * m + 1
                found.append((m, (q, p), 1))
        else:
            stats["degenerate"] += 1
            prev = found[-1][1]
            assert deg(prev[0]) >= 0 and deg(prev[1]) >= 0
            certified = all(deg(cross(beta, prev)) < 0 for beta in basis)
            # uniqueness leg: it fails exactly when a degenerate V_m is not made of
            # multiples of the last convergent, e.g. when it holds a convergent of degree m
            stats["rec"]("uniqueness: every dim V_m >= 2 certified free of convergents", certified)
            if certified:
                stats["certified_absent"] += 1
            else:
                stats["UNCERTIFIED"] += 1
                stats["uncertified_cases"].append((list(c), m))
    return found


def minor_vector(c, m):
    rows = [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]
    out = []
    for k in range(m + 1):
        minor = [[row[j] for j in range(m + 1) if j != k] for row in rows]
        out.append((-1) ** k * int(fmpz_mat(minor).det()))
    return rows, out


def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1


def below_pow(lhs, m, expo, strict):
    """Decide lhs < m^(m/2) 2^expo (or <=) exactly; lhs >= 0 rational."""
    lhs = Fraction(lhs)
    r = Fraction(expo).denominator
    left = lhs ** (2 * r)
    right = Fraction(m) ** (m * r)
    shift = 2 * r * Fraction(expo)
    assert shift.denominator == 1
    shift = int(shift)
    if shift >= 0:
        right *= 2**shift
    else:
        left *= 2 ** (-shift)
    return left < right if strict else left <= right


def check_window(word, stats, slopes, depths):
    n = len(word)
    s = prefix(word)
    c = [2**x for x in s]
    convs = find_convergents(c, n, stats)
    rec = stats["rec"]
    # (1,1) is a convergent of degree 0
    m0, pi0, _ = convs[0]
    rec("(1,1) convergent of degree 0", m0 == 0 and pi0[0][0] == pi0[1][0] != 0)
    for m, (q, p), dim in convs[1:]:
        rows, qhat = minor_vector(c, m)
        rec("rank T_m = m at convergent degree", fmpz_mat(rows).rank() == m)
        prop = any(qhat) and all(
            q[i] * qhat[j] == q[j] * qhat[i] for i in range(m + 1) for j in range(m + 1)
        )
        rec("Q proportional to qhat (nonzero)", prop)
    contacts = [exact_contact(pi, c, n) for _, pi, _ in convs]
    for i in range(len(convs) - 1):
        m, pi, _ = convs[i]
        m2, pi2, _ = convs[i + 1]
        rec("consecutive: exact contact m+m'", contacts[i] == m + m2)
        det = cross(pi, pi2)
        mono = deg(det) == m + m2 and not any(det[: m + m2])
        rec("consecutive: det = kappa z^(m+m'), kappa != 0", mono)
    for i in range(len(convs) - 2):
        # control: a non-consecutive pair has contact below m+m'' (strictly)
        stats["ctrl_nonconsec_contact_lt"] += contacts[i] < convs[i][0] + convs[i + 2][0]
    usable = [j for j, (m, _, _) in enumerate(convs) if 2 * m + 1 <= n]
    if usable:
        j = usable[-1]
        m = convs[j][0]
        rec("last convergent: contact >= min(m+ceil(n/2), n)", contacts[j] >= min(m + (n + 1) // 2, n))
    # clause (ii) and (Hb)
    for m, (q, p), _ in convs[1:]:
        _, qhat = minor_vector(c, m)
        for rho in slopes(n, s):
            e = [s[i] - rho * i for i in range(n + 1)]
            spread = max(e) - min(e)
            e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
            size_ok = val_ok = True
            for k in range(m + 1):
                if qhat[k]:
                    size_ok &= below_pow(abs(qhat[k]), m, rho * (m * m + k) + m * e_hi, False)
                    val_ok &= v2(qhat[k]) >= rho * (m * m + k) + m * e_lo
            rec("(ii) size bound", size_ok)
            rec("(ii) 2-adic bound", val_ok)
            if rho.denominator > 3 and n > 12:
                continue  # (Hb) at every N only for slopes of small denominator on long words
            for d in depths:
                a = (3**d).bit_length() - 1 - 2
                qv = Fraction(2**a, 3**d)
                norm = sum(abs(qhat[k]) * qv**k for k in range(m + 1))
                for big_n in range(m, n + 1):
                    mu = min(v2(qhat[k]) + s[big_n - k] for k in range(m + 1) if qhat[k])
                    loc = min(e[big_n - m : big_n + 1])
                    mid = 1 + m * (e_hi - e_lo) + e[big_n] - loc
                    # h_N < 1 + (m/2) log2 m + m(E+ - E-) + e_N - min e  (sharp form)
                    rec("(Hb) sharp form, every N", below_pow(norm, m, mid - s[big_n] + mu, True))
                    # h_N < ht(m) with Delta = spread
                    rec("(Hb) h_N < ht(m), every N", below_pow(norm, m, 1 + (m + 1) * spread - s[big_n] + mu, True))


def fibonacci(n):
    w = "0"
    v = "01"
    while len(v) < n:
        w, v = v, v + w
    return [int(x) for x in v[:n]]


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(degenerate=0, certified_absent=0, UNCERTIFIED=0, uncertified_cases=[],
                 ctrl_nonconsec_contact_lt=0, rec=rec)

    # self-test: the certificate can fail. For the all-zero word of 12 blocks,
    # V_3 (dim >= 2) consists of multiples of the degree-1 convergent (1-z, 1);
    # tested against the wrong pair (1, 1) the certificate must fail.
    zero_c = [1] * 13
    v3 = joint_space(zero_c, 3)
    wrong = all(deg(cross(beta, ([1], [1]))) < 0 for beta in v3)
    right = all(deg(cross(beta, ([1, -1], [1]))) < 0 for beta in v3)
    print(f"self-test: dim V_3 = {len(v3)}; certificate vs (1,1): {wrong}; vs (1-z,1): {right}")
    assert len(v3) >= 2 and not wrong and right

    def small_slopes(n, s):
        out = {Fraction(0), Fraction(1, 2), Fraction(1)}
        if n:
            out.add(Fraction(s[n], n))
        return sorted(out)

    # exhaustive over all words with n <= 12
    for n in range(1, 13):
        for x in range(2**n):
            word = [(x >> i) & 1 for i in range(n)]
            check_window(word, stats, small_slopes, depths=(7,))
    print(f"exhaustive n<=12 done: degenerate degrees {stats['degenerate']}, "
          f"certified absent {stats['certified_absent']}, uncertified {stats['UNCERTIFIED']}")

    rng = random.Random(20261129)

    def big_slopes(n, s):
        out = set(small_slopes(n, s))
        out.update({Fraction(1, 3), Fraction(2, 3), Fraction(rng.randint(0, 97), 97)})
        return sorted(out)

    for n in (24, 40, 64):
        words = {
            "zeros": [0] * n,
            "ones": [1] * n,
            "(01)*": [i % 2 for i in range(n)],
            "(10)*": [(i + 1) % 2 for i in range(n)],
            "(001)*": [int(i % 3 == 2) for i in range(n)],
            "(011)*": [int(i % 3 != 0) for i in range(n)],
            "(00101)*": [[0, 0, 1, 0, 1][i % 5] for i in range(n)],
            "thue_morse": [bin(i).count("1") % 2 for i in range(n)],
            "fibonacci": fibonacci(n),
            "run_then_switch": [int(i >= n // 3) for i in range(n)],
            "periodic_then_tail": [int(i % 4 == 0) if i < 2 * n // 3 else rng.randint(0, 1) for i in range(n)],
        }
        for j in range(4):
            words[f"iid{j}"] = [rng.randint(0, 1) for _ in range(n)]
            eps = [rng.randint(0, 1) for _ in range(n // 2)]
            words[f"pairs{j}"] = [x for e in eps for x in ((1, 0) if e else (0, 1))]
        for j in range(2):
            per = [rng.randint(0, 1) for _ in range(rng.randint(2, 6))]
            w = [per[i % len(per)] for i in range(n)]
            for _ in range(2):
                w[rng.randrange(n)] ^= 1
            words[f"periodic_defects{j}"] = w
        for name, word in words.items():
            check_window(word, stats, big_slopes, depths=(7, 12, 20))
    print(f"all windows done: degenerate degrees {stats['degenerate']}, "
          f"certified absent {stats['certified_absent']}, uncertified {stats['UNCERTIFIED']}")
    print(f"control: non-consecutive pairs with contact < m+m'': {stats['ctrl_nonconsec_contact_lt']}")
    failed = stats["UNCERTIFIED"]
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output relied on (about 22 s, exit status 0):

```
self-test: dim V_3 = 3; certificate vs (1,1): False; vs (1-z,1): True
exhaustive n<=12 done: degenerate degrees 7516, certified absent 7516, uncertified 0
all windows done: degenerate degrees 8181, certified absent 8181, uncertified 0
control: non-consecutive pairs with contact < m+m'': 20792
  (1,1) convergent of degree 0: 8253/8253 hold
  last convergent: contact >= min(m+ceil(n/2), n): 8253/8253 hold
  rank T_m = m at convergent degree: 29043/29043 hold
  Q proportional to qhat (nonzero): 29043/29043 hold
  consecutive: exact contact m+m': 29043/29043 hold
  consecutive: det = kappa z^(m+m'), kappa != 0: 29043/29043 hold
  (ii) size bound: 112474/112474 hold
  (ii) 2-adic bound: 112474/112474 hold
  (Hb) sharp form, every N: 1334080/1334080 hold
  (Hb) h_N < ht(m), every N: 1334080/1334080 hold
  uniqueness: every dim V_m >= 2 certified free of convergents: 8181/8181 hold
ALL HOLD
```

### orbits_independent.py

This program needs `convergents_independent.py` in the same folder.

Command as run:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/orbits_independent.py

From the repository root after filing:

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/orbits_independent.py

```python
"""Independent orbit-level checks of clauses (iii) and (iv) of L13486.

Route (differs from the author's):
  - integers that follow a window are built by 2-adic lifting of the parity
    vector one bit at a time (keeping x = T^j(r) and the odd-step count),
    not by composing the block maps and inverting 3^(dn) modulo 2^L; three
    members of the residue class are used per window, not only the least;
  - convergents come from convergents_independent.find_convergents (joint
    nullspace of the contact system, no use of rank T_m);
  - the cleared integer I is computed in rational arithmetic as
    D^(m+1) (y Q(q) + (1-u) P(q)) and asserted to be an integer;
  - (A) is decided exactly, with no logarithm, as the integer comparison
        3^(K d (N-m-1)) > y_N^K m^(K m/2) 2^(K + K (m+1) Delta + K/100),
    K = 200 * denominator(Delta), at slopes rho = 0, 1/2, 1 with Delta the
    exact spread, at EVERY N with 2m+1 <= N <= min(contact, n);
  - the sharp inequality the proof derives when I != 0,
        d log2 3 (N-m-1) < log2 y_N + h_N(qhat) + eps,
    is decided exactly as a rational comparison
        3^(d(N-m-1)) < y_N |qhat|_q 2^(s_N - mu_N) (y+2)/(y+eta_N).
"""

import math
import random
from fractions import Fraction

from convergents_independent import exact_contact, fibonacci, find_convergents, minor_vector, prefix, v2


def depth(d):
    a = (3**d).bit_length() - 1 - 2
    return a, a - d


def lift(v):
    """Least residue r mod 2^len(v) whose T-orbit has parity vector v."""
    r, x, odd = 0, 0, 0  # x = T^j(r); T^j(r + 2^j k) = x + 3^odd k
    for j, bit in enumerate(v):
        if x % 2 != bit:
            r += 1 << j
            x += 3**odd
        if x % 2:
            x, odd = (3 * x + 1) // 2, odd + 1
        else:
            x //= 2
    return r


def block_values(d, word, y):
    """Iterate T literally; return y_0..y_n or None if a parity disagrees."""
    a, big_g = depth(d)
    out, x = [y], y
    for b in word:
        for _ in range(d):
            if x % 2 == 0:
                return None
            x = (3 * x + 1) // 2
        for _ in range(big_g + b):
            if x % 2:
                return None
            x //= 2
        out.append(x)
    return out


def a_holds(d, big_n, m, y_n, delta):
    """Decide (A) exactly: d log2 3 (N-m-1) > log2 y_N + ht(m) + 1/100."""
    k = 200 * delta.denominator
    lhs = 3 ** (k * d * (big_n - m - 1))
    expo = k + k * (m + 1) * delta + k // 100
    assert expo.denominator == 1
    rhs = y_n**k * m ** (k * m // 2) * 2 ** int(expo)
    return lhs > rhs


def a_margin(d, big_n, m, y_n, delta):
    """Floating value of the margin of (A), for reporting only."""
    ht = 1 + (m / 2 * math.log2(m) if m > 1 else 0) + (m + 1) * float(delta)
    return d * math.log2(3) * (big_n - m - 1) - math.log2(y_n) - ht - 0.01


def main():
    counts, bad = {}, {}

    def rec(name, ok):
        counts[name] = counts.get(name, 0) + 1
        bad[name] = bad.get(name, 0) + (not ok)

    stats = dict(degenerate=0, certified_absent=0, UNCERTIFIED=0, uncertified_cases=[],
                 ctrl_nonconsec_contact_lt=0, rec=rec)
    rng = random.Random(486)
    best = -1e9
    a_true = 0
    vanish = 0
    instances = 0
    for d in (7, 9, 11, 13, 16):
        a, big_g = depth(d)
        big_d = 3**d
        q = Fraction(2**a, big_d)
        one_u = Fraction(big_d - 2**d, big_d)
        for n in (12, 20, 32, 50, 80):
            words = {
                "zeros": [0] * n,
                "ones": [1] * n,
                "(01)*": [i % 2 for i in range(n)],
                "(001)*": [int(i % 3 == 2) for i in range(n)],
                "thue_morse": [bin(i).count("1") % 2 for i in range(n)],
                "fibonacci": fibonacci(n),
                "run_then_switch": [int(i >= n // 2) for i in range(n)],
                "iid": [rng.randint(0, 1) for _ in range(n)],
                "pairs": [x for e in (rng.randint(0, 1) for _ in range(n // 2)) for x in ((1, 0) if e else (0, 1))],
            }
            for name, word in words.items():
                n_w = len(word)
                s = prefix(word)
                c = [2**x for x in s]
                convs = find_convergents(c, n_w, stats)
                usable = [(m, pi) for m, pi, _ in convs if 2 * m + 1 <= n_w]
                v = []
                for b in word:
                    v += [1] * d + [0] * (big_g + b)
                r = lift(v)
                mod = 1 << len(v)
                for t in (0, 1, 5):
                    y = r + t * mod
                    if y < 256:
                        continue
                    ys = block_values(d, word, y)
                    rec("lifted integer follows the window (literal T-orbit)", ys is not None)
                    if ys is None:
                        continue
                    instances += 1
                    # window identity (W)
                    eta = Fraction(0)
                    w_ok = True
                    for big_n in range(1, n_w + 1):
                        eta += one_u * c[big_n - 1] * q ** (big_n - 1)
                        w_ok &= (y + eta == c[big_n] * q**big_n * ys[big_n]) and (one_u <= eta < 2)
                    rec("window identity (W) and 1-u <= eta_N < 2", w_ok)
                    flags = {rho: [] for rho in (Fraction(0), Fraction(1, 2), Fraction(1))}
                    for m, (q_gen, p_gen) in usable:
                        if m == 0:
                            qhat = [1]
                        else:
                            _, qhat = minor_vector(c, m)
                        phat = [sum(qhat[k] * c[j - k] for k in range(min(j, m) + 1)) for j in range(m + 1)]
                        contact = exact_contact((qhat, phat), c, n_w)
                        rec("qhat pair has the generator's contact", contact == exact_contact((q_gen, p_gen), c, n_w))
                        val_q = sum(qhat[k] * q**k for k in range(m + 1))
                        val_p = sum(phat[k] * q**k for k in range(m + 1))
                        big_i = big_d ** (m + 1) * (y * val_q + one_u * val_p)
                        rec("I is an integer", big_i.denominator == 1)
                        big_i = int(big_i)
                        gen_i = big_d ** (m + 1) * (
                            y * sum(q_gen[k] * q**k for k in range(m + 1))
                            + one_u * sum(p_gen[k] * q**k for k in range(m + 1))
                        )
                        vanish += big_i == 0
                        rec("I = 0 iff the generator's I = 0", (big_i == 0) == (gen_i == 0))
                        norm = sum(abs(qhat[k]) * q**k for k in range(m + 1))
                        rec("(S) |I| < D^(m+1) (y+2) |Q|_q", abs(big_i) < big_d ** (m + 1) * (y + 2) * norm)
                        top = min(contact, n_w)
                        holds_any = {rho: False for rho in flags}
                        for big_n in range(2 * m + 1, top + 1):
                            mu = min(v2(qhat[k]) + s[big_n - k] for k in range(m + 1) if qhat[k])
                            if big_i:
                                rec("(V) v2(I) >= aN + mu_N", v2(big_i) >= a * big_n + mu)
                                eta_n = one_u * sum(c[i] * q**i for i in range(big_n))
                                sharp = Fraction(3 ** (d * (big_n - m - 1))) < (
                                    ys[big_n] * norm * Fraction(2) ** (s[big_n] - mu) * (y + 2) / (y + eta_n)
                                )
                                rec("sharp inequality d log2 3 (N-m-1) < log2 y_N + h_N + eps when I != 0", sharp)
                            for rho in flags:
                                e = [s[i] - rho * i for i in range(n_w + 1)]
                                delta = max(e) - min(e)
                                holds = a_holds(d, big_n, m, ys[big_n], delta)
                                a_true += holds
                                holds_any[rho] |= holds
                                rec("(iii) (A) implies I = 0", (not holds) or big_i == 0)
                                if rho == Fraction(1, 2):
                                    best = max(best, a_margin(d, big_n, m, ys[big_n], delta))
                        for rho in flags:
                            flags[rho].append(holds_any[rho])
                    for rho, fl in flags.items():
                        rec("(iv) no two consecutive convergents both satisfy (A)",
                            not any(x and z for x, z in zip(fl, fl[1:])))
    print(f"orbit instances: {instances}; degenerate degrees certified absent "
          f"{stats['certified_absent']}/{stats['degenerate']}; uncertified {stats['UNCERTIFIED']}")
    print(f"(A) held in {a_true} (convergent, N, slope) cases; I = 0 in {vanish} cases")
    print(f"largest margin of (A) at slope 1/2 over all N: {best:.4f}")
    failed = stats["UNCERTIFIED"]
    for name in counts:
        print(f"  {name}: {counts[name] - bad[name]}/{counts[name]} hold")
        failed += bad[name]
    print("ALL HOLD" if failed == 0 else f"FAILURES: {failed}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output relied on (real 164.7 s, exit status 0):

```
orbit instances: 675; degenerate degrees certified absent 2435/2435; uncertified 0
(A) held in 0 (convergent, N, slope) cases; I = 0 in 0 cases
largest margin of (A) at slope 1/2 over all N: -33.7301
  uniqueness: every dim V_m >= 2 certified free of convergents: 2435/2435 hold
  lifted integer follows the window (literal T-orbit): 675/675 hold
  window identity (W) and 1-u <= eta_N < 2: 675/675 hold
  qhat pair has the generator's contact: 5568/5568 hold
  I is an integer: 5568/5568 hold
  I = 0 iff the generator's I = 0: 5568/5568 hold
  (S) |I| < D^(m+1) (y+2) |Q|_q: 5568/5568 hold
  (V) v2(I) >= aN + mu_N: 18639/18639 hold
  sharp inequality d log2 3 (N-m-1) < log2 y_N + h_N + eps when I != 0: 18639/18639 hold
  (iii) (A) implies I = 0: 55917/55917 hold
  (iv) no two consecutive convergents both satisfy (A): 2025/2025 hold
ALL HOLD
```

### mutate_evidence.py

Command as run, with the extraction's copy as the argument:

    nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/mutate_evidence.py <the assignment folder>/subject/evidence/main.py

From the repository root after filing, with no argument (the default loads the frozen `main.py` from the root):

    nice -n 19 uv run --no-sync python wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/verify/refutation_review/mutate_evidence.py

The program reports the exit status of each mutated run. Its own exit status is always 0.

```python
"""Mutation runs of the frozen evidence (subject copy), to see that legs can fail.

Loads the frozen main.py as a module (path in argv[1]; default: the
repository path, read from the repository root), applies one mutation per
run, runs main() with --quick and reports the exit status. Its 'tools'
import resolves in the checkout's environment.
  M0: no mutation (control; expect 0)
  M1: the card's table entry for d = 11 changed from 10 to 11 (expect != 0)
  M2: ht(m) lowered by 10^4, so that (A) holds widely (expect the (iii) and
      (iv) legs and the observation to fail, != 0)
"""

import importlib.util
import io
import sys
from contextlib import redirect_stdout

sys.dont_write_bytecode = True  # write no __pycache__ beside the frozen file

SUBJECT = "wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/evidence/main.py"


def load():
    spec = importlib.util.spec_from_file_location("l13486_main", SUBJECT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(label, mutate):
    mod = load()
    mutate(mod)
    sys.argv = ["main.py", "--quick"]
    buf = io.StringIO()
    with redirect_stdout(buf):
        status = mod.main()
    failing = [line.strip() for line in buf.getvalue().splitlines() if "[ok]" not in line and line.strip()]
    print(f"{label}: exit status {status}")
    for line in failing:
        print(f"    {line}")


def m1(mod):
    mod.QUICK_TABLE[11] = 11


def m2(mod):
    original = mod.ht
    mod.ht = lambda m, spread: original(m, spread) - 10**4


def main():
    global SUBJECT
    if len(sys.argv) > 1:
        SUBJECT = sys.argv[1]
    print(f"loading {SUBJECT}")
    run("M0 (none)", lambda mod: None)
    run("M1 (table d=11 -> 11)", m1)
    run("M2 (ht lowered by 10^4)", m2)


if __name__ == "__main__":
    main()
```

Output relied on (this is the rerun with `sys.dont_write_bytecode`; afterwards the extraction folder held only `_index.md` and `main.py`):

```
loading <the assignment folder>/subject/evidence/main.py
M0 (none): exit status 0
    largest margin of (A) on these orbits: -101.089
    ALL CHECKS PASS (25 checks)
M1 (table d=11 -> 11): exit status 1
    largest margin of (A) on these orbits: -101.089
    [FAIL] table: d = 11, least degree 11, then every degree to (M-1)/2 -- computed 10; all later hold: True; uncertain: False
    FAILURES (1 of 25 checks): table: d = 11, least degree 11, then every degree to (M-1)/2
M2 (ht lowered by 10^4): exit status 1
    [FAIL] (iii) (A) never holds while I != 0 (1107 cases) -- 1107 of 1107 failed
    [FAIL] (iv) no two consecutive convergents both satisfy (A) (81 cases) -- 81 of 81 failed
    [FAIL] observation: I != 0 and (A) fails on every case of these orbits (1107 cases) -- 1107 of 1107 failed
    largest margin of (A) on these orbits: 9898.91
    [FAIL] table: d = 10, least degree None, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 11, least degree 10, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 12, least degree 16, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 13, least degree 31, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 14, least degree 52, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 15, least degree 104, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    [FAIL] table: d = 16, least degree 183, then every degree to (M-1)/2 -- computed 1; all later hold: True; uncertain: False
    FAILURES (10 of 25 checks): (iii) (A) never holds while I != 0 (1107 cases), (iv) no two consecutive convergents both satisfy (A) (81 cases), observation: I != 0 and (A) fails on every case of these orbits (1107 cases), table: d = 10, least degree None, then every degree to (M-1)/2, table: d = 11, least degree 10, then every degree to (M-1)/2, table: d = 12, least degree 16, then every degree to (M-1)/2, table: d = 13, least degree 31, then every degree to (M-1)/2, table: d = 14, least degree 52, then every degree to (M-1)/2, table: d = 15, least degree 104, then every degree to (M-1)/2, table: d = 16, least degree 183, then every degree to (M-1)/2
```

## Verdict

**refutation-failed**

The proof of clauses (i) to (iv) of the frozen `statement:` field survived every attack the assignment named and every other attack I made. I found no counterexample, no unproved step that the proof rests on, no consumed premise, and no failure among the canonical failure modes. The table's eight rows are exactly right.

There are two corrections, both outside the `statement:` field, which I recommend the grade name as conditions:

- **F2:** bound the last sentence of "Size of the condition" to degrees at most (M−1)/2, as proof Section 7 already does.
- **F1:** remove or replace the evidence leg "(i) rank m at every convergent degree", which cannot fail, and correct the evidence page's description of how convergents are enumerated.

F3 and F4 are informational.
