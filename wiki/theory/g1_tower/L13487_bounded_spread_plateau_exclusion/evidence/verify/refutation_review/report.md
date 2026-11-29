---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/report
title: "Refutation review of L13487: bounded-spread plateau exclusion"
desc: |
  Refutation-charge whole-claim review of L13487 (exclusion of plateaus
  of bounded spread), examined 2026-11-29 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: a line-by-line
  re-derivation from L13486's statement field, with each use of it
  checked against its clause; every number of the Statement section
  recomputed by rational enclosures and thresholds built from the
  definitions; an exhaustive search for a counterexample over all plateau
  words below a proved height cap, complete at depths 7 to 13; and the
  claim read against six research pages. Findings: one observation on
  heights above the table's, one loose sentence and one overstated
  coverage sentence, none in the statement field or a step of the proof.
  Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T13:17:13Z
updated: 2026-11-29T13:17:13Z
---

# Refutation review of L13487: bounded-spread plateau exclusion

***

## Subject

- **Reviewer and role.** I am a fresh-context reviewer, not the author, and I was given only this assignment. Model: Claude Opus 5.5. This is a refutation review of a single claim, first cycle.
- **Frozen subject.** Frozen on 2026-11-29 at 12:16:19Z. It is named by these repository-relative paths:
  - `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index.md` (its `statement:` field and its Statement section only);
  - `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_proof.md`;
  - `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/_index.md`;
  - `wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py`.

  I read these through the frozen extraction in the assignment folder.

- **Consumed premise.** The `statement:` field of `wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index.md` and its row of `wiki/standing.md`, as supplied: status proved, tier 1.
- **Scope and convention.** `[map: T]`: T(x) = x/2 for even x and (3x+1)/2 for odd x, on the positive integers. `log2` is the logarithm to base 2. The subject is the one claim exactly as its `statement:` field gives it. The consequences on the Statement section are audited one by one.
- **Independent reasoning.** The review has four parts:
  1. A line-by-line re-derivation of the proof, using nothing but L13486's statement field.
  2. An exact recomputation of every number in the Statement section by my own route. Logarithms are enclosed by my own rational series. The thresholds are built from the definitions as integer arrays.
  3. An exhaustive search for a counterexample, over all plateau words and all integers below a proven height cap. It is complete at depths 7 to 13 and partial at depth 14.
  4. Reruns of the frozen evidence, quick and full.
- **Code and rerun.** Four programs, given in full at the end of this report: `exact.py`, `thresholds.py`, `search.py` and `capcheck.py`.
  - They use only the standard library (Python 3.10 or later). They must sit in one folder, because each one imports `exact.py` and `capcheck.py` imports the other two.
  - As run: `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/<program>`.
  - Once filed beside this report, run from the repository root: `PYTHONDONTWRITEBYTECODE=1 uv run --no-sync python wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/refutation_review/<program>`.

## Independence

- **Separation from authorship.** I took no part in writing the claim, its proof or its evidence. I first saw them in the extraction.
- **Material allowed and read.** I read, and read in full:
  - `assignment.md` and `contract.md`;
  - `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`;
  - `subject/premises/L13486.md`;
  - `subject/context/PATHS.txt` and the six context pages it lists.

  I opened no other file: nothing else in the repository, nothing in the frozen checkout, and nothing elsewhere on the machine. I followed none of the links inside the context pages, did no web search and used no network.

- **What ran.**
  - The frozen evidence, in the frozen checkout, by the exact command given at hand-off, once with `--quick` and once without. I did not open the checkout's files.
  - My own programs, in the reviewer's scratch folder, one at a time, at low priority.
- **Frozen subject unchanged.** I wrote nothing in the assignment folder or in the frozen checkout. What I read is the frozen text of the paths above. One disclosure: the prescribed evidence command does not turn off the interpreter's compiled cache. The interpreter may therefore have written cache files for modules that the evidence imports inside the frozen checkout. Such files cannot change any subject text, and I did not inspect them. My own programs ran with the cache turned off.
- **Excluded exposure.** At start I was shown the organization's general instruction file for agents. It covers workflow and writing conventions, contains no mathematics of this claim, and governed only how I ran commands. Nothing else outside the allowed material reached me, and no excluded communication took place.

## (a) Restatement

Let T be the shortcut map.

**Data.** Fix:

- an integer d ≥ 7, with a = ⌊d log2 3⌋ − 2, G = a − d and M = 2^(d−6);
- any word b_0, …, b_(M−1) in {0, 1}, with prefix sums s_i = b_0 + … + b_(i−1);
- any slope ρ in [0, 1];
- any real Δ that is at least max e_i − min e_i over 0 ≤ i ≤ M, where e_i = s_i − ρi.

Put g = d log2 3 − a − ρ and ht(m) = 1 + (m/2) log2 m + (m+1)Δ, with 0 log2 0 = 0.

**Thresholds at a height B.** Fix any integer B. For 0 ≤ j < M and integers m ≥ 1, let A(j, m) be

  d log2(3) m > B + g(j + 2m + 1) + Δ + ht(m) + 1/50.

- β_j is the least integer m0 ≥ 1 such that A(j, m) holds at every integer m with m0 ≤ m ≤ (M−j−1)/2. It always exists and is at most ⌊(M−j−1)/2⌋ + 1.
- Window j is admissible when β_j ≤ (M−j−5)/2. This forces M − j ≥ 7.

**Claim.** Suppose window 0 is admissible. Let J be the largest j such that windows 0, …, j are all admissible, and put p = J + ⌊(M−J)/2⌋. If

  (F)  B − 1 + gp − Δ ≥ 2 + β_0 d log2 3 + (β_0/2) log2 β_0 + β_0Δ,

then for every integer y with 2^(B−1) ≤ y < 2^B, the first aM + s_M parities of the T-orbit of y are not 1^d 0^(G+b_0) … 1^d 0^(G+b_(M−1)).

**Scope.** The statement is universal over all d, words, ρ, Δ and B that satisfy the hypotheses, and over all y in the stated range. The hypotheses depend on the word only through (ρ, Δ), so they can be decided from (d, ρ, Δ, B). Nothing is asserted where the hypotheses fail.

## (b) Checklist verdicts

| Failure mode or named pattern | Verdict | Basis |
| --- | --- | --- |
| "almost all" quietly upgraded to "all" | Not applicable; passes | There is no density or "almost all" statement anywhere. The conclusion is proved for every y, by contradiction. |
| Induction that presupposes termination | Passes | Every induction is finite: (W) runs over n ≤ M, the chain of Lemma C over j < J, and the sum of Section 7 over finitely many runs. |
| Probabilistic or averaging heuristics presented as proofs | Passes | The only averaging (Section 8: "about B = gbar M bits", "an averaging argument would give") is offered as a limitation. Nothing uses it. |
| Circular use of a statement equivalent to the claim | Passes | L13486 is a criterion about pairs of consecutive convergents in one window. It does not contain the exclusion of a plateau, which needs Lemmas D, C and G and the hypothesis (F). |
| Exceptional sets dropped from density arguments | Not applicable | There is no density argument. |
| Finite verification cited as more than base-case coverage | Passes | The table and the lists are exact finite checks of the hypotheses. Each exclusion then follows from the theorem, and each states its own scope. The evidence page says what it does not check (F12, F13). |
| Convergence of a relaxed or averaged system standing in for the actual objects | Passes | The proof works throughout with the actual integer values y_i, through the exact identities (R) and (W). |
| Model-class transport instead of entailment | Not applicable | No axiom system or certificate class appears. |
| Uniformity over an infinite family asserted from finitely many instances | Passes | The hypotheses are explicit in (d, ρ, Δ, B) and are proved for every d ≥ 7. No constant is extrapolated from the table. The sentence on spread M/4 is stated for d = 12 to 60, and Section 8 proves its content for every d ≥ 13. |
| Extremal claims audited in the claim's own units | Passes | I recomputed B_max itself: the hypotheses hold at every height from 9 to B_max and fail at B_max + 1. I also recomputed B_max/M and B_max/(gM) in their own units, as exact rational enclosures. See the observation F9. |
| Consequence sentences are claim surfaces | Passes | Every sentence of the Statement section and of Section 8 that says what follows or what does not was attacked on its own (F7 to F11). One prose sentence of Section 8 is loose but carries no weight (F11). |
| Carry hypotheses actually used by a quantified argument | Passes | The table's exclusion carries "spread at most 1 about slope 1/2". The seeds' exclusion carries "plateau words at depths 7 to d in {01,10}*" and the exact bit length of the seed. |
| A composition inherits its unproved premises | Passes | Every clause the proof consumes is asserted in L13486's statement field, at tier 1. No clause is owed or conditional; see (e). |
| Reproducibility notes are claims | Passes, with one minor wording mismatch | I reran the stated lines. Full run: 31 of 31 checks pass, in about 41.5 s. Quick run: 23 of 23 pass, in about 4.8 s. Exit status 0 both times. One sentence of the evidence page overstates the depths of one sub-check (F12). |
| Verifier quotations are claims | Not applicable to this reviewer | The card's standing text is outside the subject. |
| Verdict words spelled in full | Passes | This report writes refutation-failed in full. |
| Certified-bracket functions fail loudly | Passes | The evidence counts every undecided ball comparison, and check 9 fails if there is any. Its floor for the entering interval raises when the floor is not unique. No capped loop returns an artifact. My programs raise on any undecided comparison. |
| A harness leg with no failing input is decoration | Passes, with one weak leg | Every leg has an input that would make it fail (F12). The last leg of check 5 has negligible power. |
| A gate that reads caches instead of re-running | Passes | The evidence reads no stored results. Every check recomputes in process. |
| 2-adic conjugacy misuse (this repository's addition) | Passes | Nothing true only of the 2-adic shift or of words is transferred to integers. The integer facts used are (R), (W), y ≡ −1 mod 2^d, positivity, and the integrality of 3^(dm)·qhat(q). Forcing comes from L13486 (iii), which is stated for positive integers that follow the window. |

The two neighbouring disciplines:

- Correlated samples: not applicable, since no statistical inference is made.
- Matching checks to their coverage under the evidence contract: done in F12 and F13.

## (c) Weakest steps, re-derived

Throughout, Λ = d log2 3.

**W1. Lemma D: an admissible window forces a shadow of degree at most β_j.**

Fix an admissible window j. Write n = n_j and β = β_j. Since 1 ≤ β ≤ (n−5)/2, we have n ≥ 7.

- *Setup.* Call a convergent usable when its degree m satisfies 2m + 1 ≤ n. The pair (1, 1) is a usable convergent of degree 0.
  - List the usable convergents π_0 = (1, 1), …, π_r by degree, 0 = m_0 < … < m_r. They are pairwise consecutive, since any convergent of an intermediate degree would also be usable.
  - By (i), each π_i with i < r has contact exactly m_i + m_(i+1).
  - By the definition of β, F_j(2m+1, m) > 0 at every m with β ≤ m ≤ (n−1)/2. So any usable convergent of such a degree satisfies (A) at N = 2m + 1.
- *Case m_r ≥ β + 1.* Put m' = m_r − 1 ≥ β and N = m_(r−1) + m_r. Then 2m_(r−1) + 1 ≤ N ≤ 2m' + 1 < n, and

  F_j(N, m_(r−1)) = Λm' − ub(j+N) − ht(m_(r−1)) − 1/100 ≥ F_j(2m'+1, m') > 0.

  The inequality holds because ub increases (g > 0), ht does not decrease, and m_(r−1) ≤ m'. So π_(r−1) satisfies (A) at N and π_r satisfies it at 2m_r + 1. These two convergents are consecutive with 2m_r + 1 ≤ n, which contradicts (iv). Hence m_r ≥ β forces m_r = β, and (iii) forces π_r at N = 2β + 1.

- *Case m_r < β.* The last sentence of (i) gives contact at least min(m_r + ⌈n/2⌉, n). Since m_r ≤ (n−7)/2, the number C = m_r + ⌈n/2⌉ is at most n − 3, and C ≥ 2m_r + 1. Put x = ⌈n/2⌉ − 1 − β, an integer at least 3/2, so x ≥ 2. Then

  F_j(C, m_r) − F_j(2β+1, β) = (Λ − g)x + g(β − m_r) + ht(β) − ht(m_r) > 0,

  and the middle term is strictly positive. Since β ≤ (n−1)/2, A(j, β) holds, so (iii) forces π_r at N = C.

- *Conclusion.* In both cases a_j = m_r ≤ β, the shadow S_j is forced, and its contact is at least a_j + ⌈n/2⌉, which is at most n − 2. If a_j were 0, forcing would give y_j = −(1−u) < 0. So a_j ≥ 1.
- *Why the thresholds are defined as they are.* The first case needs A at two degrees, m_r − 1 and m_r. That is exactly why β_j is defined through a whole run of degrees ending at (n−1)/2, rather than as the least degree at which A holds.

**W2. Lemma C: shadows of consecutive admissible windows cohere.**

Let windows j and j+1 be admissible, with S_j = (Q, P) and S_(j+1) = (Q', P').

1. Contact at least 1 gives P(0) = Q(0), so P_1 = (P − Q)/(c_1 z) is a polynomial of degree at most a_j − 1.
2. The series of window j+1 is H' = (H − 1)/(c_1 z). Hence QH' − P_1 = (QH − P)/(c_1 z), which has no term below C_j − 1, where C_j = a_j + ⌈n_j/2⌉.
3. The identity QP' − Q'P_1 = Q'(QH' − P_1) − Q(Q'H' − P') holds. Its left side has degree at most a_j + a_(j+1), and it has no term below min(C_j − 1, C_(j+1)).
4. Both entries of that minimum exceed a_j + a_(j+1):
   - C_j − 1 > a_j + a_(j+1), because a_(j+1) ≤ (n_j − 6)/2 < n_j/2 − 1;
   - C_(j+1) > a_j + a_(j+1), because a_j ≤ (n_j − 5)/2 < (n_j − 1)/2 ≤ ⌈(n_j − 1)/2⌉.
5. So QP' = Q'P_1. Note Q' ≠ 0: a convergent with Q' = 0 would force P' = 0. Coprimality of Q' and P' gives Q = RQ' and P_1 = RP' with R ≠ 0. Then deg R + a_(j+1) = max(deg Q, deg P_1) ≤ a_j.

Chaining over j = 0, …, J−1 gives a_J ≤ a_0 ≤ β_0. Window J + 1 is never used: the last admissible window enters only as the right end of the chain.

**W3. Lemma G and the last step.**

Let S_J = (Q, P) be the forced shadow, of degree m = a_J ≥ 1, with contact at least C = m + ⌈n_J/2⌉.

1. Q(q) ≠ 0. Otherwise P(q) = 0 as well, and z − q would divide both Q and P.
2. For 1 ≤ t ≤ C − m, put P_t = (P − QH_(<t))/(c_t z^t). This is a polynomial of degree at most m − 1, and it equals QH_t truncated below degree m, because QH_t − P_t = (QH − P)/(c_t z^t) has no term below C − t ≥ m.
3. The coefficient ratios c_(t+i)/c_t are at most 2^i and 2q < 1/2. So |P_t(q)| < 2|Q|_q, and the same bound holds for P_0 = P.
4. The window identity y_J = −(1−u)H_(<t)(q) + c_t q^t y_(J+t) gives y_(J+t)Q(q) + (1−u)P_t(q) = 0. Hence y_(J+t) < 2|Q|_q / |Q(q)|. This ratio does not change when Q is scaled, so take Q = qhat, which (i) allows.
5. The number 3^(dm)·qhat(q) = Σ_k qhat_k 2^(ak) 3^(d(m−k)) is a nonzero integer. Its absolute value is therefore at least 2 raised to its 2-adic valuation. That valuation is at least min over k of (v2(qhat_k) + ak), which by (ii) is at least ρm² + mE−.
6. Also by (ii), |qhat|_q < 2·m^(m/2)·2^(ρm² + mE+). Together:

   log2 y_(J+t) < 2 + mΛ + (m/2) log2 m + m(E+ − E−) ≤ 2 + mΛ + (m/2) log2 m + mΔ.

   This bound increases with m. Since m ≤ β_0, it is at most the right side of (F).
7. Take t = ⌊n_J/2⌋, which is at most ⌈n_J/2⌉ = C − m. Then J + t = p, and (Lb) gives log2 y_p > B − 1 + gp − Δ.
8. With (F) this gives log2 y_p < (right side of F) ≤ (left side of F) < log2 y_p, a contradiction.

The strict inequalities come from Lemma G and from (Lb). So the non-strict inequality in (F) suffices.

## (d) Strongest attack

**The attack: build a counterexample by an exhaustive search.** It has two steps.

1. **A height cap that holds for every word, slope and spread.**
   - If the hypotheses hold, then:
     - A(0, β_0) gives (I): B < Λβ_0 − g(2β_0+1) − Δ − ht(β_0) − 1/50;
     - admissibility of window J gives (III): the same bound at degree b_J = ⌊(M−J−5)/2⌋, with j = J;
     - (F) gives (II): B ≥ 3 + β_0Λ + (β_0/2) log2 β_0 + (β_0+1)Δ − gp.
   - Eliminating B between (I) and (II) gives g(p − 2β_0 − 1) > 4 + 1/50 + β_0 log2 β_0 + (2β_0+3)Δ.
   - With 1 + f ≤ g ≤ 2 + f, where f = Λ − a − 2, and with Δ ≥ 0, this leaves finitely many feasible pairs (β_0, J). The cap is the maximum over them of the floor of min((I), (III)), evaluated at g = 1 + f and Δ = 0.
   - Results:
     - d = 7 and 8: M < 7, so window 0 is never admissible.
     - d = 9: no feasible pair exists. The only pair has β_0 = 1 and p = 4, which needs g > 4.02, while g < 3. So the hypotheses hold at no height.
     - The caps are 20, 72, 165, 359, 732, 1509 and 3016 for d = 10 to 16.
   - `capcheck.py` confirms the caps against the definitions, over 9 choices of (ρ, Δ). The cap is attained at d = 10: the hypotheses hold at B = 20 with ρ = 1 and Δ = 0, which is the word of all ones.
2. **A search over all words at once.**
   - The integers that follow the first k blocks of a word form one residue class r mod 2^(L_k), where L_k is the sum of (a + b_i) over those blocks.
   - Each node of the search keeps r and the value of the orbit after L_k steps. A child is the unique lift of r whose next block has the parities 1^d 0^(G+b).
   - Nodes with r ≥ 2^(cap+1) are dropped.
   - I validated this machinery against direct simulation: two blocks, every y below the cap at d = 9 and d = 10, with pruning active; and the whole plateau at d = 9 without pruning, all 256 words.

**Result: no counterexample.**

| d | Height cap | Searched below | Coverage | Nodes | Search dies at | Integers following a whole plateau word |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 20 | 2^21 | complete | 3 | level 1 of 16 | 0 |
| 11 | 72 | 2^73 | complete | 32 | level 5 of 32 | 0 |
| 12 | 165 | 2^166 | complete | 1025 | level 10 of 64 | 0 |
| 13 | 359 | 2^360 | complete | 1,051,762 | level 20 of 128 | 0 |
| 14 | 732 | 2^471 | partial | 13,685,702 | level 24 of 256 | 0 |

At depths 7 to 13, no integer follows any plateau word at any height where the hypotheses can hold, for any word, slope or spread. At d = 14, no integer below 2^471 follows any plateau word. That covers every height up to the table's B_max of 470, but not up to the cap of 732. I could not search depths 15 and above within the time limit.

**Why the attack fails.** A plateau word fixes its least follower modulo 2^(aM + s_M). Once L_k passes the cap, a residue class keeps an integer below 2^cap only by chance. By about cap/(a + 1/2) blocks, every class has lost its small members. The theorem asserts exactly this obstruction at heights where (F) holds.

**Mathematical attacks that also failed:**

- *Non-monotone A.* For d = 20, ρ = 1/2, Δ = 22 and B = 9, the simpler thresholds differ from the claim's (F7). But the claim defines β_j by a whole run of degrees and J by an unbroken run of windows. Those are exactly what Lemma D (degrees m_r − 1 and m_r) and Lemma C (windows j and j + 1) consume.
- *Forcing at a contact larger than n in Case 2.* Excluded, since C ≤ n − 3.
- *The last admissible window.* Window J + 1 is never needed.
- *The direction of the Liouville step.* A lower bound on the integer 3^(dm)·qhat(q) is an upper bound on y.
- *The slack 1/100 in (Ub).* It needs B ≥ 9, and B ≥ 9 is proved: 2^d divides y + 1 and admissibility forces d ≥ 9.
- *The heights of the windows.* (Ub) at index j + N ≤ M, and (Lb) at p ≤ M − 4, are both inside their range.

## (e) Dependencies

**L13486, clauses (i) to (iv), is the only premise.**

- Standing used: the row supplied with the assignment, which shows status proved, tier 1 and no `standing: stale` mark.
- I did not have the live ledger. The grader must confirm the live standing at filing.

**Use of each clause, with its own hypotheses.** The same slope ρ and the same spread bound Δ are used throughout, so ht is one function. In every window the spread of the deviations e_(j+i) − e_j is at most Δ.

| # | Site in the proof | Clause | Window | Degree | N | Hypotheses of the clause at that site |
| --- | --- | --- | --- | --- | --- | --- |
| U1 | §1, Windows | the setting | j, with n_j = M − j ≥ 1 | — | — | d ≥ 7; y_j follows window j; y_j ≥ y ≥ 511 ≥ 2^8 |
| U2 | §1, Forcing | (iii) | j | m | 2m+1 ≤ N ≤ n_j, contact ≥ N | (A) follows from F_j(N, m) > 0 and (Ub) at index j+N, with 1 ≤ j+N ≤ M |
| U3 | Lemma D, the list | (i): (1, 1) is a convergent; each degree m ≥ 1 has one convergent up to a scalar | j | 0 to m_r | — | 2m ≤ n_j |
| U4 | Lemma D | (i): exact contact m_i + m_(i+1) for consecutive convergents | j | m_i < m_(i+1) | — | consecutive, since every usable convergent is listed; 2m_(i+1) ≤ n_j |
| U5 | Lemma D, "at most one" | (iv) | j | m_i ≥ β_j, and m_(i+1) | 2m_i+1 and 2m_(i+1)+1 | consecutive; 2m_(i+1)+1 ≤ n_j; (A) at both from A(j, ·) |
| U6 | Lemma D, Case 1 | (iv) | j | m_(r−1), and m_r ≥ β_j + 1 | m_(r−1) + m_r, which lies in [2m_(r−1)+1, 2m_r−1]; and 2m_r+1 | consecutive; 2m_r+1 ≤ n_j; F_j(N, m_(r−1)) ≥ F_j(2m'+1, m') > 0; A(j, m_r) |
| U7 | Lemma D, Case 1 | (iii) | j | m_r = β_j | 2β_j+1 ≤ n_j | A(j, β_j) |
| U8 | Lemma D, Case 2 | last sentence of (i), then (iii) | j | m_r < β_j | C = m_r + ⌈n_j/2⌉, with 2m_r+1 ≤ C ≤ n_j − 3 | no convergent of degree m' > m_r has 2m'+1 ≤ n_j; F_j(C, m_r) > F_j(2β_j+1, β_j) > 0 |
| U9 | end of Lemma D; Lemma C | last sentence of (i) | j and j+1 | a_j and a_(j+1) | — | each S is the last usable convergent of its window |
| U10 | Lemma G | (i): Q is a rational multiple of qhat; (ii): bounds on qhat_k | J | a_J ≥ 1 | — | a convergent of degree ≥ 1 with 2a_J ≤ n_J; E± taken over 1 ≤ i ≤ 2a_J of window J, so E+ − E− ≤ Δ |

**Nothing else is consumed.**

- L824 is named on the Statement section only as the source of the term "logarithmic-depth family", in the consequence about seeds. Section 7 of the proof restates the definition it uses: runs j ≥ 0 of depth ⌊log2(j+1)⌋ + 6 and gap G(d_j) + b_j, with arbitrary choices b_j. That definition is well defined without any assertion of L824. It agrees with the restatement in the context page `projected_binary_selection`.
- Neither the statement field nor its proof uses L824. I found no defect in the assignment.
- The other facts used are elementary, and I checked each:
  - m ln(1 + 1/m) ≤ 1;
  - ln 2 > 2/3;
  - 13 log2 3 < 21;
  - Λ − a > 2, because 3^d is not a power of 2.

## Findings

**F1. The statement field and the Statement section say the same thing.**

- Both give the same definitions: a, G, M, the plateau word and s_i, ρ in [0, 1], e_i, Δ at least the spread over 0 ≤ i ≤ M, g, ht with 0 log2 0 = 0, B an integer, A(j, m) for 0 ≤ j < M and m ≥ 1, β_j, admissibility, J, p, the non-strict inequality (F), the range 2^(B−1) ≤ y < 2^B, and the parity word.
- I found no discrepancy. β_j is always finite, because the empty range of degrees makes ⌊(M−j−1)/2⌋ + 1 qualify. So admissibility is well defined.

**F2. Section 1 is correct.**

- (R) follows from T(x) + 1 = 3(x+1)/2 for odd x and from d + G = a.
- Since Λ − a = 2 + frac(Λ) > 2, we get y_(i+1) > 2y_i.
- (W) holds by induction, with 1 − u ≤ η_n < 2, so log2 y_n = log2(y_0 + η_n) + gn − e_n.
- B ≥ 9 holds when window 0 is admissible. Then log2(2^B + 1) ≤ B + 2^(−9)/ln 2 < B + 0.003.
- |e_n| ≤ Δ, because e_0 = 0.
- A(j, m) is equivalent to F_j(2m+1, m) > 0. The term 1/50 is 1/100 from ub plus 1/100 from (A).
- F_j strictly decreases in m and increases in N by Λ − g > 0 per unit.

**F3. Every use of L13486 matches a clause of its statement field, with that clause's hypotheses met.** See the table U1 to U10 in (e).

**F4. Lemma D is correct (W1).** One sharpening: in Case 2 the forcing contact satisfies C ≤ n_j − 3, which is stronger than the proof's n_j − 2, and x ≥ 2.

**F5. Lemma C is correct (W2).** Both lower bounds on the vanishing order exceed a_j + a_(j+1), with the stated margins.

**F6. Lemma G and the last step are correct (W3).** The constant 2 in (F) is 1 + 1: one from (1−u)|P_t(q)| < 2|Q|_q, the other from Σ_k (2^ρ q)^k < 2. The terms −1 and −Δ on the left of (F) come from (Lb). The bound of Lemma G does not depend on t.

**F7. Section 6 and the paragraph "The two thresholds" are correct.**

- I re-derived φ(m+1) − φ(m) > (log2 3 − 1/2)d − 13/4 − Δ for 1 ≤ m, m+1 ≤ (M−1)/2, so φ increases when Δ ≤ (log2 3 − 1/2)d − 4.
- Under that condition, the three bullets of Section 6 follow: β_j is the least degree at which A holds; window j is admissible exactly when n_j ≥ 7 and A holds at ⌊(n_j−5)/2⌋; and admissibility is closed downward in j.
- The sentence that monotonicity "is not true for every spread" is true. Witness: d = 20, ρ = 1/2, Δ = 22 (above the condition's bound of about 17.70), B = 9.
  - A(0, m) holds exactly for 18 ≤ m ≤ 1473, out of 1 ≤ m ≤ 8191.
  - By the claim's definitions, β_0 = 8192 and window 0 is not admissible.
  - By the simpler definitions, the least degree is 18 ≤ (M−5)/2, so window 0 would be admissible.

  So the two pairs of definitions do differ outside the condition.

- Check 8 of the evidence calls its bisection helper with spread M/4, which is outside the condition. This is sound: the helper only tests A(0, ⌊(M−5)/2⌋), and failure there excludes admissibility by definition.

**F8. The table and the sentences on spread are reproduced exactly.**

- With ρ = 1/2 and Δ = 1, d = 12 to 20, B_max is 90, 221, 470, 1041, 2057, 4442, 8647, 15991 and 36130. In each case the hypotheses hold at every height from 9 to B_max and fail at B_max + 1.
- B_max/M is 1.4062, 1.7266, 1.8359, 2.0332, 2.0088, 2.1689, 2.1111, 1.9520 and 2.2052.
- B_max/(gM) is 0.9254, 0.8204, 1.0867, 0.8939, 1.0803, 0.8873, 1.0403, 1.2092 and 1.0027.
- Every value rounds to the card's two decimals. B_max/(gM) is below 1 exactly at d = 12, 13, 15 and 17.
- With Δ = 4, d = 14 to 20, B_max is 242, 585, 1202, 2727, 5441, 10231 and 23869. Each is below gM, which is 432.5, 1164.5, 1904.0, 5006.1, 8312.1, 13224.2 and 36032.5. None of these values is vacuous.
- With Δ = M/4, A(0, ⌊(M−5)/2⌋) fails at B = 9 for every d from 12 to 60. The largest margin, at d = 12, is −114.55. And 2^(d−8) > d log2 3 holds for d = 13 to 60.
- **Why my route is independent of the evidence's.**
  - The evidence evaluates each height separately, with ball arithmetic at 256 bits and bisection on m and on j.
  - My route encloses every logarithm by its own atanh series, with a proved error bound, as exact rationals.
  - For d ≤ 20, it builds integer threshold arrays from the definitions and their prefix and suffix minima. That gives β_0(B) and J(B) for all B at once, with no monotonicity assumed.
  - For d > 20, it certifies boundary pairs, using the monotonicity I re-derived in F7.
  - The two routes agree on 6072 heights (d = 9 to 16, B = 9 to 3M + 2).
- **Bug classes this excludes.**
  - Bisection on a non-monotone predicate: the definition route assumes nothing about monotonicity.
  - A wrong enclosure of a logarithm: the series is independent, and is checked against exact comparisons of integer powers.
  - An off-by-one in scanning B: the thresholds give every B at once.

**F9 (observation, not a defect). The hypotheses hold again at isolated heights above B_max.**

- Heights up to 3M where the hypotheses hold again:
  - d = 12: at B = 102, with β_0 = 8, J = 34, p = 49 and slack in (F) of about 0.302;
  - d = 13: 6 heights, from 229;
  - d = 14: 2 heights, from 484;
  - d = 17: 6 heights, from 4453;
  - d = 18: 9 heights, from 8657;
  - d = 19: 14 heights, from 15998;
  - d = 20: 13 heights, from 36138;
  - d = 15 and 16: none.
- The mechanism at d = 12:
  - At B = 91, β_0 steps from 7 to 8, and the right side of (F) jumps by about 21.
  - The left side gains 1 per unit of B, until it catches up at B = 102.
  - At B = 103, J drops to 33 and p to 48, and (F) fails again.
- The card defines B_max as the end of the first run of heights. So the table, and the sentence "no integer below 2^(B_max) follows any such plateau word", are correct. The theorem excludes these isolated heights too.

**F10. The consequence for seeds is reproduced exactly.**

- I re-derived the interval of Section 7 by hand:
  - y_j > 2^j y;
  - the correction terms add less than 2^(2−L0)/ln 2 bits;
  - each pair plateau contributes 2^(d'−7) long gaps;
  - the choice at plateau 6 is absorbed in the left end;
  - so B lies in {⌊L0 + S_d⌋ − 1, ⌊L0 + S_d⌋, ⌊L0 + S_d⌋ + 1}.
- I confirmed the interval on 48 actual integers at d = 10 to 13, simulated step by step through plateau d.
- With these three heights, the depths from 9 to 60 at which all of them pass are exactly the card's two lists:
  - L0 = 1000: 20, 22, 25 to 30, 32 to 35, 37 to 42, 44 to 47, 49 to 52, 54 to 59;
  - L0 = 10^6: 27, 29, and the same tail from 32.
- Examples:
  - L0 = 1000, d = 20: B is 31537 to 31539, with β_0 = 1501, J = 10973 and p = 13678.
  - L0 = 10^6, d = 27: B is 4845562 to 4845564, with β_0 = 169908, J = 1506689 and p = 1801920.

**F11. Section 8 of the proof, sentence by sentence.**

- The spread of 1^(M/2) 0^(M/2) is at least max((1−ρ)M/2, ρM/2) ≥ M/4: true.
- "A(j, m) forces Δ < d log2 3 for B ≥ 0": true.
- "2^(d−8) > d log2 3 for d ≥ 13": true.
- "There is a member that the theorem never reaches from depth 13": true, given the family as Section 7 defines it.
- "λ is below 1 at d = 12, 13, 15 and 17, and the reach for spread 4 is below gM": true (F8).
- The disclaimers about every member and about seeds of every size: accurate.
- One loose sentence: "Above the reach, a shadow … can persist through a whole window." No example shows that it can. Also, the hypotheses still hold at isolated heights above the reach (F9). Read as "the argument does not exclude it there", the sentence is true. It carries no weight.

**F12. The evidence checks what it says it checks, and every leg can fail.**

- I reran the stated command: 31 of 31 checks pass in the full run (about 41.5 s), and 23 of 23 in the quick run (about 4.8 s). Both exit with status 0, consistent with "about 45 seconds" and "about 5 seconds".
- The input that would make each leg fail:
  1. the recursion and the definition disagree on some sampled window;
  2. some step of a forced rational orbit exceeds the bound of Lemma G, or the shift identity or the Liouville step fails;
  3. some admissible window has neither a pair nor a forced shadow of degree at most β_j, or two consecutive shadows do not cohere;
  4. some spread makes φ non-monotone (for example Δ = 22 at d = 20), or the definitions and the bisection disagree;
  5. a true orbit breaks a parity, (Ub) or (Lb), or a realizer's height satisfies the hypotheses;
  6. any value of the table, or B_max ≥ gM at spread 4;
  7. any depth of the lists;
  8. A(0, ⌊(M−5)/2⌋) holds at B = 9 at some depth;
  9. any ball comparison is left undecided.
- The last leg of check 5 has negligible power. Realizers have about (a + 1/2)M bits, far above B_max. The page calls it a consistency check, so it is not overclaimed.
- **Minor mismatch.** Item 5 of the evidence page says that integers at depths 12 to 16 "satisfy … the shift identity on their true values". The program checks the shift identity only at d = 12 and 13 (`if d <= 13`), as its own docstring says. This is a wording overstatement of coverage, and it carries no weight.

**F13. No finite check is presented as more than it is.**

- The Statement section confines the computed consequences to the stated seed sizes and depths.
- The evidence page says that no excluded integer is found and that "the exclusion itself rests on the proof".
- Section 8 disclaims every asymptotic reading.

**F14. The counterexample search found nothing (see (d)).** For d ≤ 9 the hypotheses hold at no height. For d = 10 to 13 the search is complete for every word, slope, spread and height at which the hypotheses can hold. For d = 14 it covers every height up to 470. For d ≥ 15 there is no search coverage.

**F15. Nothing in the context pages contradicts the claim, and none of their families is a counterexample.**

- `odd_step_refinement` §3 gives a conditional height margin for balanced windows with small starting height. It names L13486 as supplying evaluated independence "in a narrower setting". That is consistent with this claim, which is such a narrower, quantitative instance.
- `tending_controls` builds two families of words that satisfy DIV*/TENDING.
  - Their gaps are about 3/16 to 5/16 of the depth, or they contain giant shielding runs, so they are not plateau words 1^d 0^(G+b) at one depth.
  - The page asserts no integer or rational seed for them.
  - Its finding that balanced windows with negligible starting height need not exist matches Section 8's disclaimer.
- `affordable_lattice_width`, `numerator_width_interface`, `projected_binary_selection` and `j2_substitution` build lattices, spans, and families of coefficient words. These include:
  - periodic controls at d = 6;
  - a control with q = 16/81, that is, d = 4;
  - five-term, periodic-superposition, proper-span and Hankel families.

  None of them exhibits an integer that follows a plateau word of depth ≥ 7, at any height, let alone one where (F) holds. A word on its own cannot contradict the claim, whose conclusion is about integers.

## Programs

All four programs are final and are the ones the verdict relies on. Each runs in a few seconds; `search.py` with the arguments below takes about 12 s.

**exact.py**

```python
"""Exact interval arithmetic for the review of L13487.

Every real number used by the review is a rational combination of 1,
log2(3) and log2(m) for integers m. Each logarithm is enclosed in a
rational interval computed here from the series
atanh(t) = t + t^3/3 + t^5/5 + ... with integer truncation and an
explicit error bound; no floating point and no external library is used.
Intervals are pairs (lo, hi) of Fractions, rounded outward to the grid
2^-P. A comparison counts only when the interval decides it; otherwise
the routine raises.
"""

from fractions import Fraction as Fr
from math import floor

P = 320
SCALE = 1 << P


def atanh_scaled(p: int, q: int) -> tuple[int, int]:
    """Return integers lo, hi with lo <= 2^P atanh(p/q) <= hi, for 0 <= p/q <= 1/3.

    With tau_i = 2^P t^(2i+1), the truncated terms satisfy
    tau_i - 9/8 < T_i <= tau_i, since each step loses less than 1 and
    multiplies the earlier loss by t^2 <= 1/9. Each summand
    floor(T_i/(2i+1)) is at most tau_i/(2i+1) and more than
    tau_i/(2i+1) - 17/8. When T_K = 0 the tail is below 2. Hence the
    true value lies in [S, S + 17K/8 + 2] subset [S, S + 3K + 3].
    """
    if not 0 <= 3 * p <= q:
        raise ValueError("atanh argument outside [0, 1/3]")
    t = (p << P) // q
    s = 0
    i = 0
    p2, q2 = p * p, q * q
    while t:
        s += t // (2 * i + 1)
        t = t * p2 // q2
        i += 1
    return s, s + 3 * i + 3


def outward(lo: Fr, hi: Fr) -> tuple[Fr, Fr]:
    """Round an interval outward to multiples of 2^-P."""
    return Fr(floor(lo * SCALE), SCALE), Fr(-floor(-hi * SCALE), SCALE)


_A2 = atanh_scaled(1, 3)  # ln 2 = 2 atanh(1/3)
_A32 = atanh_scaled(1, 5)  # ln(3/2) = 2 atanh(1/5)
LN2 = (2 * _A2[0], 2 * _A2[1])  # 2^P ln 2, enclosed
# log2 3 = 1 + ln(3/2) / ln 2
LOG2_3 = outward(1 + Fr(2 * _A32[0], LN2[1]), 1 + Fr(2 * _A32[1], LN2[0]))
# ln 2 itself, as a rational interval
LN2_INTERVAL = outward(Fr(LN2[0], SCALE), Fr(LN2[1], SCALE))

_LOG_CACHE: dict[int, tuple[Fr, Fr]] = {}


def log2_int(m: int) -> tuple[Fr, Fr]:
    """Return an interval enclosing log2(m) for an integer m >= 1."""
    if m in _LOG_CACHE:
        return _LOG_CACHE[m]
    if m < 1:
        raise ValueError("log2 of a nonpositive integer")
    k = m.bit_length() - 1
    p, q = m - (1 << k), m + (1 << k)  # m / 2^k = (1 + t)/(1 - t), t = p/q < 1/3
    lo, hi = atanh_scaled(p, q)
    out = outward(k + Fr(2 * lo, LN2[1]), k + Fr(2 * hi, LN2[0]))
    _LOG_CACHE[m] = out
    return out


def const(c) -> tuple[Fr, Fr]:
    """Return the degenerate interval [c, c]."""
    return Fr(c), Fr(c)


def add(x, y):
    """Return x + y."""
    return x[0] + y[0], x[1] + y[1]


def sub(x, y):
    """Return x - y."""
    return x[0] - y[1], x[1] - y[0]


def scale(c, x):
    """Return c x for a rational c."""
    c = Fr(c)
    return (c * x[0], c * x[1]) if c >= 0 else (c * x[1], c * x[0])


def mlogm_half(m: int):
    """Return (m/2) log2 m, with 0 log2 0 = 0."""
    if m <= 1:
        return const(0)
    return scale(Fr(m, 2), log2_int(m))


def floor_certified(x) -> int:
    """Return floor(v) for every v in x, requiring v > floor(v) strictly."""
    f = floor(x[0])
    if floor(x[1]) != f or x[0] == f:
        raise ArithmeticError(f"floor not certified: [{float(x[0])}, {float(x[1])}]")
    return f


def sign_certified(x) -> bool:
    """Return True if x >= 0 certainly, False if x < 0 certainly; raise otherwise."""
    if x[0] >= 0:
        return True
    if x[1] < 0:
        return False
    raise ArithmeticError("sign not certified")


def positive_certified(x) -> bool:
    """Return True if x > 0 certainly, False if x <= 0 certainly; raise otherwise."""
    if x[0] > 0:
        return True
    if x[1] <= 0:
        return False
    raise ArithmeticError("positivity not certified")


def self_test() -> None:
    """Hand-checked enclosures: 2^1.5849 < 3 < 2^1.585, and log2 of powers of 2."""
    assert Fr(15849, 10000) < LOG2_3[0] and LOG2_3[1] < Fr(1585, 1000)
    assert 3**10000 > 2**15849 and 3**1000 < 2**1585  # the same bounds, exactly
    for k in (1, 7, 53):
        lo, hi = log2_int(1 << k)
        assert lo <= k <= hi and hi - lo < Fr(1, 1 << 200)
    # log2(3) from log2_int agrees with LOG2_3 to the grid
    lo, hi = log2_int(3)
    assert max(lo, LOG2_3[0]) <= min(hi, LOG2_3[1])
    # 13 log2 3 < 21 (proof, Section 8)
    assert scale(13, LOG2_3)[1] < 21
    # ln 2 in (2/3, 0.6932)
    assert Fr(2, 3) < LN2_INTERVAL[0] and LN2_INTERVAL[1] < Fr(6932, 10000)
    assert LOG2_3[1] - LOG2_3[0] < Fr(1, 1 << 300)
```

`exact.py` is a module and is not run on its own. Its `self_test` runs at the start of every program below.

**thresholds.py**

```python
#!/usr/bin/env python3
"""Independent recomputation of the numbers on the L13487 card.

Route. Every inequality A(j, m) is rewritten as B < psi_j(m) with
psi_j(m) = d log2(3) m - g (j + 2m + 1) - Delta - ht(m) - 1/50, and
psi_j(m) is enclosed by the exact rational intervals of exact.py (own
atanh series, no floating point, no ball library). Since psi_j(m) is
irrational, A(j, m) holds at an integer B exactly when
B <= floor(psi_j(m)).

Definition route (depths up to 20): for window 0 the integer
thresholds floor(psi_0(m)), m = 1..floor((M-1)/2), and their suffix
minima give beta_0(B) for every B at once: beta_0(B) is the least m0
with B <= min over m0 <= m <= floor((M-1)/2) of floor(psi_0(m)).
Window j is admissible exactly when beta_j <= floor((n_j - 5)/2),
that is when A(j, m) holds for every m from floor((n_j-5)/2) to
floor((n_j-1)/2) (three degrees); its threshold is the minimum of three
floors, and the prefix minima of these thresholds give J(B) for every
B at once. Nothing here assumes that A(j, m) is monotone in m.

Certified-boundary route (all depths, used for d > 20): with Delta = 1
the function phi(m) = psi_0(m) + const increases (proof, Section 6,
re-derived by the reviewer), so beta_0 is certified by exhibiting m*
with A(0, m*) and not A(0, m* - 1), and J by exhibiting j* with window
j* admissible and window j* + 1 not. Candidates come from
floating-point iterations (Newton for beta_0, regula falsi for J);
only the exact certificates count. The two routes are compared at
every height 9..3M+2 for d = 9..16 and at every listed seed height
for d <= 20.

Parts: table (the card's table and the spread-4 sentence), control
(spread M/4), lists (the two depth lists), section7 (the entering
height interval on actual integers), cross (the two routes), reentry
(heights above B_max at d = 12), section6 (a spread where the simpler
thresholds differ). Add --verbose to print every depth of the lists.
"""

import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Fr
from math import log, log2

from exact import (
    LOG2_3,
    add,
    const,
    floor_certified,
    mlogm_half,
    positive_certified,
    scale,
    self_test,
    sign_certified,
    sub,
)

HALF = Fr(1, 2)
VERBOSE = "--verbose" in sys.argv


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 1 - 2


class Setting:
    """Depth d, slope rho and spread bound Delta, with exact enclosures."""

    def __init__(self, d: int, rho: Fr, delta: Fr) -> None:
        """Bind the parameters."""
        self.d, self.rho, self.delta = d, Fr(rho), Fr(delta)
        self.big_m = 1 << (d - 6)
        self.a = a_of(d)
        self.lam = scale(d, LOG2_3)  # d log2 3
        self.g = sub(self.lam, const(self.a + self.rho))

    def ht(self, m: int):
        """Return ht(m) = 1 + (m/2) log2 m + (m+1) Delta."""
        return add(const(1 + (m + 1) * self.delta), mlogm_half(m))

    def psi(self, j: int, m: int):
        """Return psi_j(m); A(j, m) at integer B is B < psi_j(m)."""
        left = scale(m, self.lam)
        right = add(scale(j + 2 * m + 1, self.g), self.ht(m))
        return sub(left, add(right, const(self.delta + Fr(1, 50))))

    def cond_a(self, bp: int, j: int, m: int) -> bool:
        """Return whether A(j, m) holds at entering height bp (certified)."""
        return positive_certified(sub(self.psi(j, m), const(bp)))

    def cond_f(self, bp: int, beta0: int, p: int) -> bool:
        """Return whether (F) holds (certified)."""
        left = add(const(bp - 1 - self.delta), scale(p, self.g))
        right = add(
            add(const(2 + beta0 * self.delta), scale(beta0, self.lam)), mlogm_half(beta0)
        )
        return sign_certified(sub(left, right))


class DefinitionRoute:
    """Thresholds of every window from the definitions, for all B at once."""

    def __init__(self, st: Setting) -> None:
        """Compute the integer thresholds and their prefix and suffix minima."""
        self.st = st
        big_m = st.big_m
        self.top0 = (big_m - 1) // 2
        psi0 = [None] + [st.psi(0, m) for m in range(1, self.top0 + 1)]
        self.psi0 = psi0
        t0 = [None] + [floor_certified(psi0[m]) for m in range(1, self.top0 + 1)]
        # suffix minima: sm[m0] = min of t0[m0..top0]; sm[top0 + 1] = +infinity
        inf = float("inf")
        sm = [inf] * (self.top0 + 2)
        for m in range(self.top0, 0, -1):
            sm[m] = min(t0[m], sm[m + 1])
        self.sm = sm
        # window thresholds and prefix minima
        adm = []
        for j in range(big_m):
            n = big_m - j
            top, low = (n - 1) // 2, (n - 5) // 2
            if low < 1:
                break
            shift = scale(j, st.g)
            adm.append(min(floor_certified(sub(psi0[m], shift)) for m in range(low, top + 1)))
        prefix, run = [], inf
        for thr in adm:
            run = min(run, thr)
            prefix.append(run)
        self.prefix = prefix
        self.adm = adm
        # for bisect on a nonincreasing list
        self.neg_prefix = [-x for x in prefix]
        self.sm_list = sm[1:]

    def hypotheses(self, bp: int):
        """Return (holds, beta0, J, p) at entering height bp."""
        if not self.prefix or bp > self.prefix[0]:
            return False, None, None, None
        # beta0: least m0 >= 1 with bp <= sm[m0]; sm is nondecreasing in m0
        beta0 = bisect_left(self.sm_list, bp) + 1
        # J: largest j with bp <= prefix[j]; prefix is nonincreasing in j
        big_j = bisect_right(self.neg_prefix, -bp) - 1
        p = big_j + (self.st.big_m - big_j) // 2
        return self.st.cond_f(bp, beta0, p), beta0, big_j, p

    def b_max(self) -> int | None:
        """Return the largest B with the hypotheses at every B from 9 to B."""
        bp = 9
        while self.hypotheses(bp)[0]:
            bp += 1
        return None if bp == 9 else bp - 1


class BoundaryRoute:
    """Certified thresholds under the monotonicity proved for this spread."""

    def __init__(self, st: Setting) -> None:
        """Bind the setting and its floating-point model for candidates."""
        self.st = st
        self.lam_f = st.d * log2(3)
        self.g_f = self.lam_f - st.a - float(st.rho)
        self.delta_f = float(st.delta)

    def psi_f(self, j: float, m: float) -> float:
        """Return a floating-point model of psi_j(m) (candidates only)."""
        hl = 1 + (m / 2) * log2(m) + (m + 1) * self.delta_f if m > 0 else 1 + self.delta_f
        return self.lam_f * m - self.g_f * (j + 2 * m + 1) - self.delta_f - hl - 0.02

    def admissible(self, bp: int, j: int) -> bool:
        """Return admissibility of window j (valid when phi increases)."""
        low = (self.st.big_m - j - 5) // 2
        return low >= 1 and self.st.cond_a(bp, j, low)

    def beta0(self, bp: int) -> int:
        """Return beta_0, certified by its boundary pair."""
        top = (self.st.big_m - 1) // 2
        x = 2.0
        for _ in range(200):
            dpsi = (
                self.lam_f - 2 * self.g_f - 0.5 * log2(x) - 0.5 / log(2) - self.delta_f
            )
            x = min(max(x - (self.psi_f(0, x) - bp) / dpsi, 1.0), float(top))
        m = max(1, min(top, int(x)))
        steps = 0
        while m <= top and not self.st.cond_a(bp, 0, m):
            m += 1
            steps += 1
        while m > 1 and self.st.cond_a(bp, 0, m - 1):
            m -= 1
            steps += 1
        if steps > 10000:
            raise RuntimeError("candidate far from the boundary")
        return m  # top + 1 when A(0, top) fails

    def big_j(self, bp: int) -> int:
        """Return J, certified by its boundary pair (window 0 must be admissible)."""
        big_m = self.st.big_m
        last = big_m - 7

        def h(j: float) -> float:
            return self.psi_f(j, (big_m - j - 5) / 2) - bp

        lo_f, hi_f = 0.0, float(last)
        f_lo, f_hi = h(lo_f), h(hi_f)
        if f_hi > 0:
            cand = last
        elif f_lo <= 0:
            cand = 0
        else:
            side = 0
            for _ in range(500):  # Illinois regula falsi on the float model
                mid = (lo_f * f_hi - hi_f * f_lo) / (f_hi - f_lo)
                f_mid = h(mid)
                if f_mid > 0:
                    lo_f, f_lo = mid, f_mid
                    if side == 1:
                        f_hi /= 2
                    side = 1
                else:
                    hi_f, f_hi = mid, f_mid
                    if side == -1:
                        f_lo /= 2
                    side = -1
                if hi_f - lo_f < 0.5 or f_mid == 0:
                    break
            cand = int(mid)
        j = max(0, min(last, cand))
        steps = 0
        while j + 1 <= last and self.admissible(bp, j + 1):
            j += 1
            steps += 1
        while j > 0 and not self.admissible(bp, j):
            j -= 1
            steps += 1
        if steps > 10000:
            raise RuntimeError("candidate far from the boundary")
        if not self.admissible(bp, j):
            raise RuntimeError("window 0 not admissible")
        return j

    def hypotheses(self, bp: int):
        """Return (holds, beta0, J, p) at entering height bp."""
        if not self.admissible(bp, 0):
            return False, None, None, None
        beta0 = self.beta0(bp)
        big_j = self.big_j(bp)
        p = big_j + (self.st.big_m - big_j) // 2
        return self.st.cond_f(bp, beta0, p), beta0, big_j, p


TABLE = {
    12: (90, "1.41", "0.93"),
    13: (221, "1.73", "0.82"),
    14: (470, "1.84", "1.09"),
    15: (1041, "2.03", "0.89"),
    16: (2057, "2.01", "1.08"),
    17: (4442, "2.17", "0.89"),
    18: (8647, "2.11", "1.04"),
    19: (15991, "1.95", "1.21"),
    20: (36130, "2.21", "1.00"),
}
LISTS = {
    1000: [20, 22] + list(range(25, 31)),
    10**6: [27, 29],
}
TAIL = list(range(32, 36)) + list(range(37, 43)) + list(range(44, 48))
TAIL += list(range(49, 53)) + list(range(54, 60))
for key in LISTS:
    LISTS[key] = LISTS[key] + TAIL


_ROUTES: dict[tuple, DefinitionRoute] = {}


def definition_route(d: int, rho: Fr, delta: Fr) -> DefinitionRoute:
    """Return the (cached) definition route of a setting."""
    key = (d, Fr(rho), Fr(delta))
    if key not in _ROUTES:
        _ROUTES[key] = DefinitionRoute(Setting(d, rho, delta))
    return _ROUTES[key]


def fmt(x, digits: int = 4) -> str:
    """Return the midpoint of an interval to a few decimals."""
    mid = (x[0] + x[1]) / 2
    return f"{float(mid):.{digits}f}"


def rounds_to(x, shown: str) -> bool:
    """Return whether every value of x rounds to the two-decimal display."""
    target = Fr(shown)
    return target - Fr(1, 200) <= x[0] and x[1] < target + Fr(1, 200)


def part_table() -> bool:
    """Recompute the table (Delta = 1) and the Delta = 4 sentence."""
    ok = True
    print("Table, rho = 1/2, Delta = 1 (definition route)")
    lam_below = []
    for d, (shown, ratio_text, lam_text) in TABLE.items():
        route = definition_route(d, HALF, Fr(1))
        st = route.st
        b_max = route.b_max()
        holds_at = [route.hypotheses(bp)[0] for bp in range(9, b_max + 1)]
        fails_next = not route.hypotheses(b_max + 1)[0]
        ratio = (Fr(b_max, st.big_m), Fr(b_max, st.big_m))
        gm = scale(st.big_m, st.g)
        lam = (Fr(b_max) / gm[1], Fr(b_max) / gm[0])
        if lam[1] < 1:
            lam_below.append(d)
        # where else do the hypotheses hold, up to 3M?
        again = [
            bp for bp in range(b_max + 2, 3 * st.big_m + 1) if route.hypotheses(bp)[0]
        ]
        _, beta0, big_j, p = route.hypotheses(b_max)
        good = (
            b_max == shown
            and all(holds_at)
            and fails_next
            and rounds_to(ratio, ratio_text)
            and rounds_to(lam, lam_text)
        )
        ok &= good
        print(
            f"  d={d} M={st.big_m} B_max={b_max} (card {shown})"
            f" B_max/M={fmt(ratio)} (card {ratio_text})"
            f" B_max/(gM)={fmt(lam)} (card {lam_text})"
            f" at B_max: beta0={beta0} J={big_j} p={p};"
            f" hold again in (B_max+1, 3M]: {len(again)} heights"
            f"{' from ' + str(again[0]) if again else ''} -> {'ok' if good else 'MISMATCH'}"
        )
    print(f"  depths with B_max/(gM) < 1: {lam_below}")
    ok &= lam_below == [12, 13, 15, 17]
    print("Delta = 4, rho = 1/2 (definition route)")
    for d in range(14, 21):
        route = definition_route(d, HALF, Fr(4))
        st = route.st
        b_max = route.b_max()
        gm = scale(st.big_m, st.g)
        below = b_max is not None and Fr(b_max) < gm[0]
        ok &= below
        print(f"  d={d} B_max={b_max} gM={fmt(gm, 1)} below: {below}")
    return ok


def part_control() -> bool:
    """Spread M/4: A(0, floor((M-5)/2)) fails at B = 9, d = 12..60."""
    ok = True
    worst = None
    for d in range(12, 61):
        big_m = 1 << (d - 6)
        st = Setting(d, HALF, Fr(big_m, 4))
        low = (big_m - 5) // 2
        fails = not st.cond_a(9, 0, low)
        ok &= fails
        margin = sub(st.psi(0, low), const(9))
        if worst is None or margin[1] > worst[1][1]:
            worst = (d, margin)
        if d >= 13:
            ok &= Fr(1 << (d - 8)) > scale(d, LOG2_3)[1]
    print(
        f"Control Delta = M/4: A(0, floor((M-5)/2)) fails at B = 9 for d = 12..60: {ok};"
        f" largest psi - 9 at d = {worst[0]}: {fmt(worst[1], 2)};"
        f" 2^(d-8) > d log2 3 for d = 13..60 checked"
    )
    return ok


def entering_heights(l0: int, d: int) -> list[int]:
    """Return every B a seed of l0 bits can have entering plateau d (Section 7)."""
    c3 = Fr(6)
    rat = Fr(-a_of(6))
    for dd in range(7, d):
        c3 += (1 << (dd - 6)) * dd
        rat -= (1 << (dd - 6)) * (a_of(dd) + HALF)
    s_d = add(scale(c3, LOG2_3), const(rat))
    total = add(s_d, const(l0))
    f = floor_certified(total)
    # 2^(2-l0)/ln 2 < 6 * 2^-l0 <= 2^-900 for l0 >= 1000
    if not total[1] + Fr(1, 1 << 900) < f + 1:
        raise ArithmeticError("upper end of the entering interval not certified")
    return list(range(f - 1, f + 2))


def part_lists() -> bool:
    """Recompute the two depth lists, d = 9..60."""
    ok = True
    for l0, card in LISTS.items():
        good = []
        cross = 0
        for d in range(9, 61):
            st = Setting(d, HALF, Fr(1))
            heights = entering_heights(l0, d)
            boundary = BoundaryRoute(st)
            results = [boundary.hypotheses(bp) for bp in heights]
            if d <= 20:
                definition = definition_route(d, HALF, Fr(1))
                for bp, res in zip(heights, results):
                    other = definition.hypotheses(bp)
                    if other[:4] != res[:4]:
                        raise RuntimeError(f"routes disagree at d={d}, B={bp}")
                    cross += 1
            if all(r[0] for r in results):
                good.append(d)
            if VERBOSE:
                shown = ", ".join(
                    f"B={bp}: {'holds' if r[0] else 'fails'}"
                    + (
                        f" (beta0={r[1]}, J={r[2]}, p={r[3]})"
                        if r[1] is not None
                        else " (window 0 not admissible)"
                    )
                    for bp, r in zip(heights, results)
                )
                print(f"  L0={l0} d={d}: {shown}")
        same = good == card
        ok &= same
        print(
            f"Seeds of {l0} bits: passing depths {good}; card list matches: {same};"
            f" {cross} (d, B) pairs cross-checked against the definition route"
        )
    return ok


def member_runs(d: int, rng) -> list[tuple[int, int]]:
    """Return (depth, letter) of runs 0 .. 2^(d-5)-2 of a member with pair plateau words 7..d."""
    runs = [(6, rng.randint(0, 1))]
    for dd in range(7, d + 1):
        for _ in range(1 << (dd - 7)):
            runs += [(dd, 1), (dd, 0)] if rng.randint(0, 1) else [(dd, 0), (dd, 1)]
    return runs


def least_follower(runs: list[tuple[int, int]]) -> tuple[int, int]:
    """Return (r, L): the integers whose T-orbit begins with the runs are r mod 2^L."""
    r, length, x, odd = 0, 0, 0, 0
    for dd, b in runs:
        a = a_of(dd)
        w = a + b
        mod = 1 << w
        target = (pow(3, -dd, 1 << (a - dd + b)) << dd) - 1
        t = ((target - x) * pow(3, -odd, mod)) % mod
        r += t << length
        x2 = x + t * 3**odd
        num = 3**dd * x2 + 3**dd - 2**dd
        if num % mod:
            raise AssertionError("block identity failed")
        x, length, odd = num >> w, length + w, odd + dd
    return r, length


def part_section7() -> bool:
    """Check the entering-height interval of Section 7 on actual integers."""
    import random

    rng = random.Random(13487)
    ok = True
    cases = 0
    for d in (10, 11, 12, 13):
        for _ in range(4):
            runs = member_runs(d, rng)
            r, length = least_follower(runs)
            for extra in (1000, 1500, 4000):
                y = r + (rng.getrandbits(extra) | (1 << extra)) * (1 << length)
                l0 = y.bit_length()
                # simulate T step by step through plateaus 6 .. d
                v = y
                entering = None
                first_of_d = (1 << (d - 6)) - 1
                for j, (dd, b) in enumerate(runs):
                    if j == first_of_d:
                        entering = v
                    for step in range(a_of(dd) + b):
                        if (v % 2 == 1) != (step < dd):
                            raise AssertionError("orbit does not follow the member")
                        v = (3 * v + 1) // 2 if v % 2 else v // 2
                bp = entering.bit_length()
                heights = entering_heights(l0, d)
                cases += 1
                ok &= heights[0] <= bp <= heights[-1]
    print(f"Section 7: entering heights of {cases} actual integers lie in the computed range: {ok}")
    return ok and cases > 0


def part_cross() -> bool:
    """Compare the two routes at every height 9..3M+2 for d = 9..16 (Delta = 1)."""
    pairs = bad = 0
    for d in range(9, 17):
        definition = definition_route(d, HALF, Fr(1))
        boundary = BoundaryRoute(definition.st)
        for bp in range(9, 3 * definition.st.big_m + 3):
            pairs += 1
            bad += definition.hypotheses(bp) != boundary.hypotheses(bp)
    print(f"Cross-check of the two routes, d = 9..16, B = 9..3M+2: {pairs} heights, {bad} differ")
    return pairs > 0 and bad == 0


def part_reentry() -> bool:
    """Show why the hypotheses hold again above B_max at d = 12 (Delta = 1)."""
    route = definition_route(12, HALF, Fr(1))
    st = route.st
    for bp in range(88, 105):
        holds, beta0, big_j, p = route.hypotheses(bp)
        if beta0 is None:
            print(f"  d=12 B={bp}: window 0 not admissible")
            continue
        left = add(const(bp - 1 - st.delta), scale(p, st.g))
        right = add(add(const(2 + beta0 * st.delta), scale(beta0, st.lam)), mlogm_half(beta0))
        print(
            f"  d=12 B={bp}: beta0={beta0} J={big_j} p={p}"
            f" (F) slack={fmt(sub(left, right), 3)} -> {'holds' if holds else 'fails'}"
        )
    return True


def part_section6() -> bool:
    """Exhibit a spread where A(0, m) is not monotone and the simpler thresholds differ."""
    d, delta, bp = 20, Fr(22), 9
    route = definition_route(d, HALF, delta)
    st = route.st
    top = route.top0
    holds = [st.cond_a(bp, 0, m) for m in range(1, top + 1)]
    first = holds.index(True) + 1 if True in holds else None
    last = top - holds[::-1].index(True) if True in holds else None
    beta_def = bisect_left(route.sm_list, bp) + 1
    adm_def = bool(route.prefix) and bp <= route.prefix[0]
    simple_adm = first is not None and 2 * first <= st.big_m - 5
    print(
        f"Section 6: d={d}, rho=1/2, Delta={delta}, B={bp}: A(0, m) holds exactly for"
        f" m in [{first}, {last}] of [1, {top}]; least m with A(0, m) = {first};"
        f" window 0 admissible by the definition: {adm_def} (beta_0 = {beta_def});"
        f" by the simpler definition: {simple_adm}"
    )
    # the stated sufficient condition is false here, as it must be
    bound = add(scale(d, LOG2_3), const(-Fr(d, 2) - 4))
    return (not adm_def) and simple_adm and delta > bound[1]


def main() -> int:
    """Run every part and return the exit status."""
    self_test()
    parts = {
        "table": part_table,
        "control": part_control,
        "lists": part_lists,
        "section7": part_section7,
        "cross": part_cross,
        "reentry": part_reentry,
        "section6": part_section6,
    }
    chosen = [x for x in sys.argv[1:] if x != "--verbose"] or list(parts)
    ok = True
    for name in chosen:
        res = parts[name]()
        print(f"[{'ok' if res else 'FAIL'}] {name}")
        ok &= res
    print("ALL PARTS PASS" if ok else "SOME PART FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command: `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/thresholds.py`. It exits with status 0. The output I rely on:

```text
Table, rho = 1/2, Delta = 1 (definition route)
  d=12 M=64 B_max=90 (card 90) B_max/M=1.4062 (card 1.41) B_max/(gM)=0.9254 (card 0.93) at B_max: beta0=7 J=35 p=49; hold again in (B_max+1, 3M]: 1 heights from 102 -> ok
  d=13 M=128 B_max=221 (card 221) B_max/M=1.7266 (card 1.73) B_max/(gM)=0.8204 (card 0.82) at B_max: beta0=17 J=65 p=96; hold again in (B_max+1, 3M]: 6 heights from 229 -> ok
  d=14 M=256 B_max=470 (card 470) B_max/M=1.8359 (card 1.84) B_max/(gM)=1.0867 (card 1.09) at B_max: beta0=31 J=153 p=204; hold again in (B_max+1, 3M]: 2 heights from 484 -> ok
  d=15 M=512 B_max=1041 (card 1041) B_max/M=2.0332 (card 2.03) B_max/(gM)=0.8939 (card 0.89) at B_max: beta0=69 J=279 p=395; hold again in (B_max+1, 3M]: 0 heights -> ok
  d=16 M=1024 B_max=2057 (card 2057) B_max/M=2.0088 (card 2.01) B_max/(gM)=1.0803 (card 1.08) at B_max: beta0=120 J=633 p=828; hold again in (B_max+1, 3M]: 0 heights -> ok
  d=17 M=2048 B_max=4442 (card 4442) B_max/M=2.1689 (card 2.17) B_max/(gM)=0.8873 (card 0.89) at B_max: beta0=261 J=1167 p=1607; hold again in (B_max+1, 3M]: 6 heights from 4453 -> ok
  d=18 M=4096 B_max=8647 (card 8647) B_max/M=2.1111 (card 2.11) B_max/(gM)=1.0403 (card 1.04) at B_max: beta0=454 J=2601 p=3348; hold again in (B_max+1, 3M]: 9 heights from 8657 -> ok
  d=19 M=8192 B_max=15991 (card 15991) B_max/M=1.9520 (card 1.95) B_max/(gM)=1.2092 (card 1.21) at B_max: beta0=758 J=5751 p=6971; hold again in (B_max+1, 3M]: 14 heights from 15998 -> ok
  d=20 M=16384 B_max=36130 (card 36130) B_max/M=2.2052 (card 2.21) B_max/(gM)=1.0027 (card 1.00) at B_max: beta0=1727 J=10594 p=13489; hold again in (B_max+1, 3M]: 13 heights from 36138 -> ok
  depths with B_max/(gM) < 1: [12, 13, 15, 17]
Delta = 4, rho = 1/2 (definition route)
  d=14 B_max=242 gM=432.5 below: True
  d=15 B_max=585 gM=1164.5 below: True
  d=16 B_max=1202 gM=1904.0 below: True
  d=17 B_max=2727 gM=5006.1 below: True
  d=18 B_max=5441 gM=8312.1 below: True
  d=19 B_max=10231 gM=13224.2 below: True
  d=20 B_max=23869 gM=36032.5 below: True
[ok] table
Control Delta = M/4: A(0, floor((M-5)/2)) fails at B = 9 for d = 12..60: True; largest psi - 9 at d = 12: -114.55; 2^(d-8) > d log2 3 for d = 13..60 checked
[ok] control
Seeds of 1000 bits: passing depths [20, 22, 25, 26, 27, 28, 29, 30, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59]; card list matches: True; 36 (d, B) pairs cross-checked against the definition route
Seeds of 1000000 bits: passing depths [27, 29, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 54, 55, 56, 57, 58, 59]; card list matches: True; 36 (d, B) pairs cross-checked against the definition route
[ok] lists
Section 7: entering heights of 48 actual integers lie in the computed range: True
[ok] section7
Cross-check of the two routes, d = 9..16, B = 9..3M+2: 6072 heights, 0 differ
[ok] cross
  d=12 B=88: beta0=7 J=35 p=49 (F) slack=8.495 -> holds
  d=12 B=89: beta0=7 J=35 p=49 (F) slack=9.495 -> holds
  d=12 B=90: beta0=7 J=35 p=49 (F) slack=10.495 -> holds
  d=12 B=91: beta0=8 J=35 p=49 (F) slack=-10.698 -> fails
  d=12 B=92: beta0=8 J=35 p=49 (F) slack=-9.698 -> fails
  d=12 B=93: beta0=8 J=35 p=49 (F) slack=-8.698 -> fails
  d=12 B=94: beta0=8 J=35 p=49 (F) slack=-7.698 -> fails
  d=12 B=95: beta0=8 J=35 p=49 (F) slack=-6.698 -> fails
  d=12 B=96: beta0=8 J=35 p=49 (F) slack=-5.698 -> fails
  d=12 B=97: beta0=8 J=35 p=49 (F) slack=-4.698 -> fails
  d=12 B=98: beta0=8 J=35 p=49 (F) slack=-3.698 -> fails
  d=12 B=99: beta0=8 J=35 p=49 (F) slack=-2.698 -> fails
  d=12 B=100: beta0=8 J=35 p=49 (F) slack=-1.698 -> fails
  d=12 B=101: beta0=8 J=34 p=49 (F) slack=-0.698 -> fails
  d=12 B=102: beta0=8 J=34 p=49 (F) slack=0.302 -> holds
  d=12 B=103: beta0=8 J=33 p=48 (F) slack=-0.218 -> fails
  d=12 B=104: beta0=9 J=33 p=48 (F) slack=-21.502 -> fails
[ok] reentry
Section 6: d=20, rho=1/2, Delta=22, B=9: A(0, m) holds exactly for m in [18, 1473] of [1, 8191]; least m with A(0, m) = 18; window 0 admissible by the definition: False (beta_0 = 8192); by the simpler definition: True
[ok] section6
ALL PARTS PASS
```

With `--verbose`, the program also prints the three heights and (β_0, J, p) for every depth of the lists. The two examples quoted in F10 come from that output.

**search.py**

```python
#!/usr/bin/env python3
"""Exhaustive counterexample search for L13487 at small depths.

1. A height cap. If the hypotheses hold at (d, word, rho, Delta, B), then
   with beta = beta_0 and the window J,
     (I)   B < d log2(3) beta - g (2 beta + 1) - Delta - ht(beta) - 1/50,
     (III) B < d log2(3) b - g (J + 2b + 1) - Delta - ht(b) - 1/50,
           b = floor((M - J - 5)/2)  (window J admissible),
     (II)  B >= 3 + beta d log2(3) + (beta/2) log2 beta + (beta + 1) Delta - g p,
   with p = J + floor((M - J)/2). Eliminating B between (I) and (II) gives
     g (p - 2 beta - 1) > 4 + 1/50 + beta log2 beta + (2 beta + 3) Delta.
   With 1 + f <= g <= 2 + f (f = d log2 3 - a - 2, rho in [0, 1]) and
   Delta >= 0 every pair (beta, J) that can occur satisfies
     (2 + f)(p - 2 beta - 1) > 4 + beta log2 beta,
   and then B <= floor of min((I), (III)) with g = 1 + f and Delta = 0.
   The cap is the maximum over all such pairs; it bounds B for every
   word, slope and spread at once. When M < 7 window 0 is never
   admissible and no B is possible.

2. A tree search over all plateau words at once. The integers whose
   T-orbit begins with the first k blocks of a word form one residue
   class r mod 2^(L_k), L_k = sum of (a + b_i); a node keeps r and
   x = T^(L_k)(r), and a child for the letter b is the unique lift
   r + t 2^(L_k) whose value x + t 3^(dk) has the parities 1^d 0^(G+b).
   A node with r >= 2^cap is dropped, since every integer of its class
   is at least r. A node that survives M blocks is an integer below
   2^cap that follows a whole plateau word; none can exist unless the
   claim is false or the height is outside the hypotheses.

3. Validation of the tree search against brute force: for d = 9 (and
   10), every y < 2^25 (2^27) with y = -1 mod 2^d is simulated directly,
   and the least follower of each two-block word found that way is
   compared with the tree search stopped after two blocks, with pruning
   active. At d = 9 the unpruned search over a whole plateau returns all
   256 words, and each least follower is simulated through its word.

Run with depths as arguments: "d" searches completely below the cap,
"d:h" only below 2^h (partial); "caps" prints the caps for d = 9..16.
"""

import sys
from fractions import Fraction as Fr
from math import floor

from exact import LOG2_3, add, const, mlogm_half, scale, self_test, sub


def a_of(d: int) -> int:
    """Return floor(d log2 3) - 2, exactly."""
    return (3**d).bit_length() - 1 - 2


def height_cap(d: int) -> int | None:
    """Return an integer bound on every B at which the hypotheses can hold."""
    big_m = 1 << (d - 6)
    if big_m < 7:
        return None
    a = a_of(d)
    lam = scale(d, LOG2_3)
    frac = sub(lam, const(a + 2))
    g_max = add(frac, const(2))
    g_min = add(frac, const(1))

    def bound(j: int, m: int):
        """Return an upper end of d log2(3) m - g_min (j + 2m + 1) - ht(m) - 1/50 at Delta = 0."""
        val = sub(scale(m, lam), scale(j + 2 * m + 1, g_min))
        return sub(val, add(const(1 + Fr(1, 50)), mlogm_half(m)))[1]

    top_beta = (big_m - 5) // 2
    ub_beta = {beta: bound(0, beta) for beta in range(1, top_beta + 1)}
    best = None
    for big_j in range(0, big_m - 6):
        low = (big_m - big_j - 5) // 2
        if low < 1:
            break
        ub_j = bound(big_j, low)
        if ub_j < 9:
            continue
        p = big_j + (big_m - big_j) // 2
        for beta in range(1, top_beta + 1):
            if p - 2 * beta - 1 <= 0:
                break
            need = add(const(4), scale(2, mlogm_half(beta)))
            if scale(p - 2 * beta - 1, g_max)[1] <= need[0]:
                continue  # (I) and (II) cannot both hold
            cap = floor(min(ub_beta[beta], ub_j))
            if best is None or cap > best:
                best = cap
    return best


def block_residues(d: int) -> list[int]:
    """Return X_b, the residue mod 2^(a+b) with T-parities 1^d 0^(G+b), b = 0, 1."""
    a = a_of(d)
    big_g = a - d
    out = []
    for b in (0, 1):
        mod = 1 << (big_g + b)
        k = pow(3, -d, mod)
        x = (k << d) - 1
        # check by direct simulation
        v = x
        for step in range(a + b):
            if (v % 2 == 1) != (step < d):
                raise AssertionError("block residue has the wrong parities")
            v = (3 * v + 1) // 2 if v % 2 else v // 2
        out.append(x)
    return out


def tree_search(d: int, cap: int, blocks: int | None = None) -> tuple[list, int, list]:
    """Return (followers below 2^cap, node count, nodes per level) over all words."""
    a = a_of(d)
    big_m = 1 << (d - 6) if blocks is None else blocks
    c = 3**d - 2**d
    xs = block_residues(d)
    full = 1 << (a + 1)
    inv = [pow(3, -d * k, full) for k in range(big_m)]
    pow3 = [3 ** (d * k) for k in range(big_m)]
    limit = 1 << cap
    stack = [(0, 0, 0, 0, ())]
    found, nodes = [], 0
    per_level = [0] * (big_m + 1)
    while stack:
        k, r, length, x, word = stack.pop()
        nodes += 1
        per_level[k] += 1
        if k == big_m:
            found.append((r, word))
            continue
        for b in (0, 1):
            w = a + b
            mod = 1 << w
            t = ((xs[b] - x) * inv[k]) % mod
            r2 = r + (t << length)
            if r2 >= limit:
                continue
            x2 = x + t * pow3[k]
            num = 3**d * x2 + c
            if num % mod:
                raise AssertionError("block identity (R) failed")
            stack.append((k + 1, r2, length + w, num >> w, word + (b,)))
    return found, nodes, per_level


def words_followed(y: int, d: int, blocks: int) -> set:
    """Return every word of the given length whose parity word begins y's T-orbit."""
    big_g = a_of(d) - d
    prefix = []
    v = y
    for i in range(blocks):
        for _ in range(d):
            if v % 2 == 0:
                return set()
            v = (3 * v + 1) // 2
        zeros = 0
        while v % 2 == 0:
            v //= 2
            zeros += 1
        if i < blocks - 1:
            # the next block begins with an odd step, so the gap is exact
            if zeros not in (big_g, big_g + 1):
                return set()
            prefix.append(zeros - big_g)
        else:
            # the word ends here: the orbit only needs G + b zeros
            if zeros < big_g:
                return set()
            out = {tuple(prefix + [0])}
            if zeros >= big_g + 1:
                out.add(tuple(prefix + [1]))
            return out
    return set()


def validate() -> bool:
    """Check the tree search against direct simulation."""
    ok = True
    # two blocks, every y below the cap, with pruning active
    for d, cap in ((9, 25), (10, 27)):
        least = {}
        for y in range((1 << d) - 1, 1 << cap, 1 << d):
            for w in words_followed(y, d, 2):
                least[w] = min(least.get(w, y), y)
        found, _, _ = tree_search(d, cap, blocks=2)
        same = {(y, w) for w, y in least.items()} == set(found)
        ok &= same and len(found) > 0
        print(
            f"  validation d={d}, two blocks, y < 2^{cap}: {len(found)} words have a"
            f" follower below the cap; tree search = direct simulation: {same}"
        )
    # a whole plateau at d = 9 without pruning: all 256 words, each least
    # residue simulated through its whole parity word
    d = 9
    found, _, _ = tree_search(d, 400)
    good = len(found) == 256
    for r, w in found:
        good &= w in words_followed(r, d, len(w))
        good &= r % (1 << d) == (1 << d) - 1
    ok &= good
    print(f"  validation d=9, whole plateau, no pruning: {len(found)} words, every least follower simulated: {good}")
    return ok


def main() -> int:
    """Run the caps and the searches."""
    self_test()
    if sys.argv[1:2] == ["caps"]:
        for d in range(9, 17):
            print(f"  d={d}: height cap {height_cap(d)}")
        return 0
    ok = validate()
    for d in (7, 8):
        print(f"  d={d}: M = {1 << (d - 6)} < 7, window 0 is never admissible; no height is possible")
        ok &= height_cap(d) is None
    # an argument d searches below 2^(cap + 1) with the full height cap; an
    # argument d:h searches only below 2^h (partial coverage)
    depths = sys.argv[1:] or ["9", "10", "11", "12", "13"]
    for arg in depths:
        d, _, partial = arg.partition(":")
        d = int(d)
        cap = height_cap(d)
        if cap is None or cap < 9:
            print(f"  d={d}: no pair (beta_0, J) satisfies the necessary conditions; the hypotheses hold at no height")
            continue
        bits = int(partial) if partial else cap + 1
        found, nodes, per_level = tree_search(d, bits)
        widest = max(per_level)
        scope = "complete" if bits > cap else f"PARTIAL, cap is {cap}"
        print(
            f"  d={d}: height cap {cap} (any word, rho, Delta); tree search below 2^{bits} ({scope}):"
            f" {nodes} nodes, widest level {widest} nodes at {per_level.index(widest)} blocks,"
            f" last nonempty level {max(k for k, n in enumerate(per_level) if n)} of {1 << (d - 6)};"
            f" integers following a whole plateau word: {len(found)}"
        )
        ok &= not found
    print("NO COUNTEREXAMPLE" if ok else "CHECK FAILED OR CANDIDATE FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command: `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/search.py 9 10 11 12 13 14:471`. It exits with status 0. The output I rely on:

```text
  validation d=9, two blocks, y < 2^25: 4 words have a follower below the cap; tree search = direct simulation: True
  validation d=10, two blocks, y < 2^27: 3 words have a follower below the cap; tree search = direct simulation: True
  validation d=9, whole plateau, no pruning: 256 words, every least follower simulated: True
  d=7: M = 2 < 7, window 0 is never admissible; no height is possible
  d=8: M = 4 < 7, window 0 is never admissible; no height is possible
  d=9: no pair (beta_0, J) satisfies the necessary conditions; the hypotheses hold at no height
  d=10: height cap 20 (any word, rho, Delta); tree search below 2^21 (complete): 3 nodes, widest level 2 nodes at 1 blocks, last nonempty level 1 of 16; integers following a whole plateau word: 0
  d=11: height cap 72 (any word, rho, Delta); tree search below 2^73 (complete): 32 nodes, widest level 16 nodes at 4 blocks, last nonempty level 5 of 32; integers following a whole plateau word: 0
  d=12: height cap 165 (any word, rho, Delta); tree search below 2^166 (complete): 1025 nodes, widest level 512 nodes at 9 blocks, last nonempty level 10 of 64; integers following a whole plateau word: 0
  d=13: height cap 359 (any word, rho, Delta); tree search below 2^360 (complete): 1051762 nodes, widest level 524287 nodes at 19 blocks, last nonempty level 20 of 128; integers following a whole plateau word: 0
  d=14: height cap 732 (any word, rho, Delta); tree search below 2^471 (PARTIAL, cap is 732): 13685702 nodes, widest level 5297068 nodes at 23 blocks, last nonempty level 24 of 256; integers following a whole plateau word: 0
NO COUNTEREXAMPLE
```

The same program with the argument `caps` prints the caps 20, 72, 165, 359, 732, 1509 and 3016 for d = 10 to 16, and "None" for d = 9.

**capcheck.py**

```python
#!/usr/bin/env python3
"""Consistency of the height cap of search.py with the definition route.

For d = 10..16 and several (rho, Delta), every height B in 9..3M+2 at
which the hypotheses hold (computed from the definitions by
thresholds.py) must be at most the cap that search.py derives for all
words, slopes and spreads at once.
"""

import sys
from fractions import Fraction as Fr

from search import height_cap
from thresholds import definition_route


def main() -> int:
    """Compare the largest height where the hypotheses hold with the cap."""
    ok = True
    for d in range(10, 17):
        cap = height_cap(d)
        top = None
        for rho in (Fr(0), Fr(1, 2), Fr(1)):
            for delta in (Fr(0), Fr(1, 2), Fr(1)):
                route = definition_route(d, rho, delta)
                held = [
                    bp
                    for bp in range(9, 3 * route.st.big_m + 3)
                    if route.hypotheses(bp)[0]
                ]
                if held and (top is None or held[-1] > top[0]):
                    top = (held[-1], rho, delta)
        within = top is None or top[0] <= cap
        ok &= within
        print(
            f"  d={d}: cap {cap}; largest B with the hypotheses over rho in {{0, 1/2, 1}},"
            f" Delta in {{0, 1/2, 1}}: {top[0] if top else None}"
            f"{f' (rho={top[1]}, Delta={top[2]})' if top else ''}; within the cap: {within}"
        )
    print("CAP CONSISTENT" if ok else "CAP VIOLATED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Command: `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/capcheck.py`. It exits with status 0. The output I rely on:

```text
  d=10: cap 20; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 20 (rho=1, Delta=0); within the cap: True
  d=11: cap 72; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 59 (rho=1/2, Delta=0); within the cap: True
  d=12: cap 165; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 142 (rho=0, Delta=0); within the cap: True
  d=13: cap 359; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 298 (rho=0, Delta=0); within the cap: True
  d=14: cap 732; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 631 (rho=0, Delta=0); within the cap: True
  d=15: cap 1509; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 1287 (rho=0, Delta=0); within the cap: True
  d=16: cap 3016; largest B with the hypotheses over rho in {0, 1/2, 1}, Delta in {0, 1/2, 1}: 2615 (rho=0, Delta=0); within the cap: True
CAP CONSISTENT
```

**Frozen evidence, rerun.** Command: `nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py`, with and without `--quick`.

- Full run: `ALL CHECKS PASS (31 checks)`, about 41.5 s, exit status 0.
- Quick run: `ALL CHECKS PASS (23 checks)`, about 4.8 s, exit status 0.
- Every table value, list and control line printed agrees with my independent values above.

## Verdict

**refutation-failed.**

- The proof holds line by line, given L13486 clauses (i) to (iv) as their statement field asserts them, with each clause's hypotheses met.
- Every number in the Statement section was reproduced exactly by a structurally different exact route.
- No counterexample exists at any parameter I could reach.
- Nothing in the context pages contradicts the claim.
- F9 is an observation only. The two minor findings, F11 (one loose sentence in Section 8) and F12 (one coverage sentence on the evidence page), carry no weight and need no change to the `statement:` field.
