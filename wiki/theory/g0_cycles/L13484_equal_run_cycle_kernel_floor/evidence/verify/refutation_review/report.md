---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/report
title: "Refutation review of L13484 (equal-run cycle kernel floor), cycle 1"
desc: |
  Refutation-charge whole-claim review of L13484 (equal-run cycle kernel
  floor), examined 2026-11-29 by a fresh-context reviewer (Claude Opus 5.5),
  not the author. Attacks: the passage between the integers and the 2-adic
  numbers, the size bound and valuation floor, no carry, rigidity with short
  denominators, the pigeonhole lemma, and two independent programs. Seven
  findings, all on the evidence and on prose outside the statement field.
  Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:20:00Z
---

# Refutation review of L13484 (equal-run cycle kernel floor), cycle 1

***

## Subject

- **Reviewer role.** I am a fresh-context reviewer, not the author, and I was given only this assignment. Model: Claude Opus 5.5. I had no part in building the claim, its proof or its evidence.
- **Frozen subject.** Frozen on 2026-11-29 at 07:20:36Z. Repository-relative paths:
  - `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index.md`: its `statement:` field and its Statement section only;
  - `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof.md`;
  - `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/_index.md`;
  - `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py`.

  I read them through the frozen extraction in `subject/`.

- **Claim scope and convention.** The scope is the whole `statement:` field: claims (i) and (ii) and its closing sentence. The consequence sentences of the card's Statement section and of the proof's last sections are audited as claim surfaces. Convention: `[map: T]`, with T(x) = x/2 for even x and T(x) = (3x+1)/2 for odd x, on the positive integers. log2 is the logarithm to base 2, and v2(2) = 1. Ledger rows consumed: none.
- **Independent reasoning.** I re-derived every step of the proof by hand (attack log, parts (c) and (d)). I also wrote two programs whose routes differ structurally from the author's (see Independent routes).
- **Code location and rerun.** The programs are `l13484_chain_independent.py` and `l13484_census_rigidity.py`, filed beside this report in `wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/`. The exact commands, the code and the outputs relied on are in the Programs section. Exit status 0 means that no failure was found.

## Independence

- **Separation from authorship.** I am an agent started with only the assignment message. I saw none of the author's notes, conversation, card standing text or roadmap. I had no contact with the author.
- **Material allowed and read.** I read in full: `assignment.md`, `contract.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`. To find them, I listed the folder `subject/` and nothing else.
- **What I ran.**
  - The frozen evidence, in the named checkout at the frozen revision, in full and `--quick` modes, with `nice -n 19 uv run --no-sync --directory <checkout> python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py [--quick]`. For those two commands the shell's working directory was the checkout. I opened, listed and searched no file there.
  - Running `main.py` imports the repository's helper module `tools` (`Checker`, `evidence_parser`). I did not read that module. So I have not audited by reading how the exit status is set on failure.
  - My own programs, from a private scratch folder, one at a time, with the checkout's interpreter at `nice -n 19`.
  - One throwaway exploration script, a smaller blind scan. Leg A1 supersedes it, and nothing relies on it.
- **Exposure outside the allowed material.**
  - The agent harness showed me, on its own, the organization's general agent-instruction file (coding, git and writing conventions). It says nothing about this claim's mathematics, and I did not use it for the mathematics.
  - The task message named the checkout path.
  - I did no web search. I read no other claim and no other repository file.
- **Frozen subject unchanged.** What I read is the extraction, which the assignment identifies as the frozen text. I did not compare it with repository bytes, because that is not permitted. The checkout's `main.py` printed exactly the 14 check names and scopes that the extracted `main.py` defines: full mode "k = 6..9, m = 3..13" and "periods 2..14"; quick mode "k = 6..7, m = 3..10" and "periods 2..10". My independent census also reproduced its counts 51146, 32474 and 136.

## Verdict

**refutation-failed.**

Every step of the proof survives a hand re-derivation and the commissioned attacks. I found no counterexample, no unproved load-bearing step and no failure of the audit checklist in the statement or the proof. Findings F1 to F7 concern descriptions in the evidence page, in the Statement section's "Size of the bound" paragraph and in the proof's Section 10. None of them touches the `statement:` field or the validity of the proof. I recommend corrections, listed under each finding.

## (a) Restatement

Fix an integer k >= 2. Put lam = floor(k log2 3), l = lam - k and eps = k log2 3 - lam. Then 0 < eps < 1, 3^k = 2^(lam+eps) and l >= 1.

Consider any cycle of T made of positive integers, if one exists, whose parity sequence over one least period is a concatenation of m blocks. Each block is k odd steps followed by either l even steps (a short gap) or l+1 even steps (a long gap). Let m1 be the number of long gaps and put M = m/gcd(m, m1), with gcd(m, 0) = m.

Choose any block start x_0. Let zeta_i = 1 if the i-th block counted from x_0 (i = 0 is x_0's own block) has a long gap and 0 otherwise, extended with period m, and let z_j = zeta_0 + ... + zeta_(j-1).

For each integer r >= 1, Lam_r is the set of integer vectors q = (q_0, ..., q_(2r)) that solve the r equations

    sum_{i=0}^{2r} q_i 2^(z_(n-i)) = 0,    n = 2r+1, ..., 3r.

For q in Lam_r and n >= 0, put gamma_n(q) = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i) - z_(n+r+1)), Gamma(q) = max_n |gamma_n(q)| and |q|_1 = sum_i |q_i|.

- **(i)** For every such cycle, every block start x_0, every r >= 1 with 2r < M, and every nonzero q in Lam_r with Gamma(q) < 2^lam:

      3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))) > 2^(lam(3r+1) + z_(r+1)).

- **(ii)** For every such cycle and every r >= 1 with (2r+1)^2 16^r <= 2^lam and 2r < M, the least element x_min of the cycle satisfies

      log2(x_min + (2r+1) 4^r) > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

Nothing is assumed about the order of the gaps, and m is not bounded. The claim says nothing about whether such cycles exist, and none is known. It is vacuous when M <= 2. Claim (ii) is vacuous for k <= 5, because r = 1 needs lam >= 8.

## Attack log: the attacks the assignment commissions

1. **From the integers to the 2-adic numbers and back; what exactly is an integer.** The attack failed.
   - The integers are x_i, c, q_i, p_n, g_n, gamma_n and I_0. Y_0, Q(Y_0) and P(Y_0) are rationals. F(Y_0) and G(Y_0) are 2-adic numbers.
   - I_0 is defined as a rational number and is an integer, because 3^(2rk) Y_0^i is in Z for i <= 2r. This uses x_0 in Z, which the proof's Section 3 leaves implicit; see F3.
   - The identity (V) holds in Q_2 for the image of that rational. Q embeds in Q_2, and v2 on Q is the restriction of v2 on Q_2. So "I_0 != 0" and "v2(I_0) >= ..." transfer back exactly.
2. **Convergence, and evaluating a polynomial times a power series.** The attack failed.
   - Y_0 = 2^lam 3^(-k) lies in 2^lam Z_2. Evaluation at any point of 2 Z_2 is a continuous ring homomorphism from `Z_2[[Y]]` to Z_2.
   - So the formal identity Q F = P + Y^(3r+1) G in `Z[[Y]]` gives Q(Y_0) F(Y_0) = P(Y_0) + Y_0^(3r+1) G(Y_0) in Q_2.
   - For a positive cycle, F(Y_0) and G(Y_0) diverge in R. The terms are 2^(z_j - j eps), and z_j/j tends to m1/m > eps, because positivity forces 2^(m lam + m1) > 3^(km). The proof never evaluates them in R: the real side uses only the polynomials Q and P at Y_0 = 2^(-eps).
3. **The size bound and the valuation floor, each inequality and its direction.** The attack failed.
   - (A) is an upper bound. |Q(Y_0)| <= |q|_1 because 0 < Y_0 < 1. |p_n| <= |q|_1 2^(z_n) <= |q|_1 2^(z_(2r)). Strictness comes from c < 3^k together with (2r+1)|q|_1 2^(z_(2r)) > 0. The bound uses x_0 >= 0.
   - (F) is a lower bound. It comes from v2(term_n) >= z_(r+1) and from c and 3 being odd.
   - The two compose correctly: 2^floor <= 2^(v2 I_0) <= |I_0| < size.
4. **The no-carry step.** The attack failed. The re-derivation is in (c)3. My leg B checked exact equality of v2(I_0) with the first term's valuation in 262610 instances.
5. **Rigidity: the factorization over Q_2, the reduction to lowest terms, and the case with no long gap.** The attack failed. The re-derivation is in (c)1.
   - Lowest terms matter. The reduced denominator degree can be below m: 12 necklaces with period up to 14 do this, for example 00010111 with m1 = 4 and deg D = 6. The claim's threshold uses M, which is a proven lower bound for deg D.
   - When m1 = 0, B = 1 - Y^m and M = 1, so 2r < 1 is impossible and the claim is vacuous. No positive cycle has m1 = 0 anyway, since m1 > m eps > 0.
   - When m1 = m, M = 1, which is also vacuous.
6. **The pigeonhole lemma and its application.** The attack failed.
   - (H+1)^(N-R) > (NB)^R follows from H + 1 > (NB)^(R/(N-R)).
   - The values of one equation lie in an interval of length H sum|a_j| <= NBH.
   - (H+1)^N > (NB(H+1))^R >= (NBH+1)^R.
   - H >= 1 follows automatically, since H = 0 would give 1 > (NB)^R >= 1.
   - Application: dividing equation n by 2^(z_(n-2r)) leaves coefficients 2^(z_(n-i) - z_(n-2r)) in [1, 4^r], with R = r, N = 2r+1 and exponent r/(r+1) < 1. So every |q_i| <= ((2r+1)4^r)^(r/(r+1)) < (2r+1)4^r, and (K) follows by (G).
   - For r = 1 my exhaustive box search found that the lemma's own bound H = floor(sqrt 12) = 3 is met in 509 of 509 (cycle, start) pairs.
7. **Boundary cases of the parameters.**
   - k = 2 gives lam = 3; claim (ii) needs lam >= 8, that is k >= 6.
   - Equality (2r+1)^2 16^r = 2^lam would need 2r+1 = 1, so it never occurs for r >= 1.
   - M <= 2 leaves no admissible r.
   - The least element lies in a cycle with k >= 2, so it is never the trivial 1.

   No defect.
8. **Consequence sentences, each on its own.** See (b), "Consequence sentences", and findings F2, F3 and F4.
9. **Does the evidence check what it says, and could it fail?** The core legs (V), (F), (N), (Rg) and the seed identity have concrete failing inputs. The claim-form legs cannot fail on their testbed (F1). Several descriptions are inexact (F5, F6, F7).
10. **Are finite checks presented as more than they are?** No proof step rests on a finite check. The evidence page's Scope paragraph is accurate. The proof's last sentence overstates what the evidence covers (F4).

## (b) Checklist verdicts

### Canonical failure modes

- **"almost all" quietly upgraded to "all".** Inapplicable. There is no density or almost-all statement; both claims are universal and are proved universally.
- **Induction that presupposes termination.** Passes. The inductions (the partial seed identity in N, and the t_N identity in Section 10) are finite inductions for each fixed N. The limit is taken separately, by a proved 2-adic estimate: the remainder has valuation at least lam N.
- **Probabilistic or averaging heuristics presented as proofs.** Inapplicable. There are none.
- **Circular use of a statement equivalent to the claim.** Passes. Claim (ii) is derived from (i) and the in-text pigeonhole lemma. Claim (i) uses only (S), (G), (A), (F), (N) and (Rg), each proved in the text.
- **Exceptional sets dropped from density arguments.** Inapplicable.
- **Finite verification cited as more than base-case coverage.** Passes. The proof uses no finite verification. The evidence's Scope paragraph says the checks "do not prove the claim". The proof's last sentence overstates the evidence's coverage (F4), but nothing rests on it.
- **Convergence of a relaxed or averaged system standing in for the actual objects.** Passes. (S) is an exact identity for the actual integer cycle, not a relaxation. The 3x+d cycles stand in only for the evidence, and the text labels them as such.
- **Repository addition: 2-adic conjugacy misuse.** Passes. No conjugacy to the 2-adic shift is used. Every 2-adic statement is derived from the integer recurrence (R), and the conclusion returns through the integer I_0.

### Named patterns

- **Model-class transport instead of entailment.** Inapplicable. There are no axiom systems or certificate classes.
- **Uniformity over an infinite family asserted from finitely many instances.** Passes. Every constant is explicit (2^lam, (2r+1)^2 16^r, (2r+1)4^r) and is proved for all k >= 2, r >= 1, m and gap orders. The O(.) terms of the "Size" sentences follow analytically. My leg F only measures them.
- **Extremal claims audited in the claim's own units.** There is no sharpness or inf/sup sentence. The nearest is the asymptotic "Size of the bound", which I audited in its own units.
  - The largest admissible r satisfies r >= lam/4 - 1 - (1/2) log2(lam/2 + 3).
  - Hence (lam - 4) r - 1 - 2 log2(2r+1) <= RHS <= lam r <= lam^2/4.
  - Leg F computes r exactly and finds (lam^2/4 - RHS)/(lam log2 lam) in [0.500, 0.726] for k = 6..4000.
  - It passes, with the scope remark in F2.
- **Consequence sentences are claim surfaces.** Each sentence was audited separately.
  - The statement field's "order ... arbitrary and m is unbounded" is true: no step uses the order of the gaps or a bound on m.
  - In the Statement section, "exponents are nonnegative ... integer ... periodic ... maximum exists" is true.
  - The Statement section's "Size of the bound" is true as worded, but drops a hypothesis (F2).
  - The proof's Section 1 sentence "least element is a circuit start" is true for positive cycles.
  - Section 9 "Size" has the same scope gap as the Statement section's paragraph (F2).
  - Section 10, sentence by sentence:
    - "I_0 = 0 exactly when G(Y_0) = 0" is true.
    - The identity 3^(k(N-1)) sum_{n<N} g_n Y_0^n = 2^(lam N + z_(N+r+1)) t_N is true; I re-derived it by induction.
    - "G(Y_0) = 0 forces integral t_N, and conversely" is true.
    - "Gamma < 2^lam leaves only t = 0" is true.
    - "Integrality enters once" and "the sign is used only in the size bound" are inaccurate (F3).
    - The formulas of the 3x+d paragraph are true; I re-derived them.
    - "The evidence checks every step" is an overstatement (F4).
- **Carry hypotheses actually used by a quantified argument.** One gap: the "Size of the bound" sentence drops the second hypothesis 2r < m/gcd(m, m1) (F2). Otherwise every hypothesis is carried: positivity in (A) and in the least-element step, and integrality in I_0 and the floor.
- **A composition inherits its unproved premises.** Passes. The proof composes only its own proved lemmas. No external clause is consumed.
- **Reproducibility notes are claims.** Passes, with notes.
  - I reran the stated command, in full and `--quick` modes. Both exited 0 with 14 of 14 checks passing.
  - My independent census reproduced the counts 51146, 32474 and 136 exactly.
  - The stated runtimes ("about 20 s" and "about 5 s") compare with 11.3 s and 2.2 s measured here. The run is faster, which is immaterial.
  - The meaning of the counts is overstated (F7), and one description does not match the code (F6).
- **Verifier quotations are claims.** Inapplicable to this review. The subject contains no verifier quotation, and this check belongs to the grader.
- **Verdict words spelled in full.** Complied with throughout.
- **Certified-bracket functions fail loudly.** Inapplicable. The evidence uses only exact integer, rational and lattice arithmetic. My own two logarithm legs are cross-checks; the verdict does not rest on them.
- **A harness leg with no failing input is decoration.** This is finding F1. The legs "claim (i)" and "claim (ii) in exact form" are decided on every input by the additive d-term alone. The other legs have failing inputs:
  - the seed identity: a wrong cycle;
  - membership: a non-kernel vector;
  - integrality: a non-integral x_0;
  - (A): an understated bound;
  - (F): an overstated floor;
  - (N): a carry;
  - (Rg): a vector with every gamma_n = 0 and 2r < M;
  - the pigeonhole leg: a basis with no short vector;
  - check 3: a word whose denominator degree is not a multiple of M;
  - the control: a testbed with no carries.

  My leg B shows that (F) is tight: one instance has |I_0| < 2^(floor+1).

- **A gate that reads caches instead of re-running is defective.** Passes. `main.py` reads no file. Every check recomputes from constants and a fixed seed, and I reran both modes. The `tools.Checker` code is outside my read set.

### The two neighbouring disciplines

- **Correlated samples.** Inapplicable: there is no statistical inference.
- **Coverage of each check.** Addressed in F1, F4 and F7.

## (c) Weakest steps, re-derived

**1. Rigidity, Section 6.**

- Suppose q != 0 and every gamma_n(q) = 0. Then every coefficient of Q F with index >= 2r+1 vanishes, so Q F = P with deg P <= 2r.
- F = A/B, where B = 1 - 2^(m1) Y^m and deg A <= m-1, because z_(j+m) = z_j + m1.
- Reduce to F = U/D with gcd(U, D) = 1 and D | B. Then D(0) != 0, and deg U < deg D, since both A and B are divided by the same factor.
- F has infinitely many nonzero coefficients, so deg D >= 1. From Q U = P D, D divides Q, so deg D <= 2r.
- Every root a of B has v(a) = -m1/m under the extension of v2. Let E be a Q_2-irreducible factor of B of degree d, and K = Q_2(a) for a root a of E. The value group of K is (1/e)Z, where e is the ramification index, and e divides d. So -m1/m lies in (1/e)Z, which gives M | e | d.
- D's Q_2-factors are among B's, so deg D is a positive multiple of M. Hence 2r >= deg D >= M. This is the contrapositive of what claim (i) needs.
- The author's route through the product of the roots of E is equivalent.
- Leg D confirms on all 2536 necklaces with period 2..14 that the Hankel rank equals the sympy gcd degree and is a positive multiple of M. It also confirms, in 18324 systems written in the claim's own coordinates, that "q in Lam_r and every gamma_n = 0" has rank min(2r+1, deg D).

**2. From the 2-adic identity to the integer I_0, Sections 2 and 3.**

- (R): 2^(lam+zeta_i) x_(i+1) = 3^k x_i + c. I re-derived it from x = 2^t a - 1, with T^s(x) = 3^s 2^(t-s) a - 1 for s <= t. Leg B also checks it directly on 1691 iterated orbit steps.
- Iterating (R) gives x_0 = -(c/3^k) sum_{j<N} 2^(z_j) Y_0^j + 2^(z_N) Y_0^N x_N. The remainder has valuation >= lam N, so (S) holds in Q_2.
- I_0 = x_0 sum_i q_i 3^(k(2r+1-i)) 2^(lam i) + c sum_n p_n 3^(k(2r-n)) 2^(lam n). This is visibly an integer for integer x_0.
- In Q_2, by (S) and the evaluation homomorphism, I_0 = -c 3^(2rk) Y_0^(3r+1) G(Y_0).
- Leg B checks (S) as a congruence through the series itself, modulo 2^400 (509 checks). It checks (V) modulo 2^(bits+64) (316002 checks). Mutation controls (x_0 + 2, and I_0 + 2^floor) are rejected every time.

**3. The valuation floor and the no-carry step, Section 5.**

- The n-th term of G(Y_0) has valuation lam n + z_(n+r+1) + v2(gamma_n) >= z_(r+1). By the ultrametric inequality, v2(I_0) >= lam(3r+1) + z_(r+1) whenever I_0 != 0.
- Let n0 be the first index with gamma_(n0) != 0. If |gamma_(n0)| < 2^lam, then v2(gamma_(n0)) <= lam - 1. The n0-th term then has valuation <= lam n0 + z_(n0+r+1) + lam - 1. Every later term has valuation >= lam(n0+1) + z_(n0+r+1), which is strictly larger, because z is nondecreasing.
- So G(Y_0) has exactly the n0-th term's valuation and is not zero.
- With (Rg), (V), (F) and (A), claim (i) follows. With the pigeonhole vector, z_(2r) <= 2r, z_(r+1) >= 0 and 3^k = 2^(lam+eps), claim (ii) follows. I re-derived the closing line exactly:

      lam r - (2r+1) eps - 2 log2(2r+1) - 2r = (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

## (d) Strongest attack

(A) and (F) hold unconditionally, so claim (i) can fail only if I_0 = 0 for some nonzero q in Lam_r with Gamma(q) < 2^lam and 2r < M. I attacked both ways I_0 can vanish.

**Route 1: annihilate the whole tail (every gamma_n = 0) with 2r < M.**

- The opening is the reduction to lowest terms. Whenever the reduced denominator has degree below m, a short annihilator exists.
- This really happens: 12 necklaces with period up to 14, for example 00010111 (m = 8, m1 = 4, deg D = 6).
- Leg E builds q from D's coefficients in all 76 such cases with deg D <= 2r < m. Each such q lies in Lam_r, has every gamma_n = 0, and gives I_0 = 0. In those cases the proof yields nothing.
- But every such case has 2r >= deg D >= M. That puts it outside the claim's hypothesis, because deg D is a positive multiple of M by the ramification argument in (c)1, confirmed by leg D.
- The attack fails exactly at the claim's threshold.

**Route 2: a carry, where some gamma_n != 0 but G(Y_0) = 0.**

- Section 10 shows that this is equivalent to an integral orbit t_N of t -> (3^k t + gamma)/2^(lam+zeta) starting from t_0 = 0.
- When |gamma| < 2^lam, the first nonzero gamma makes t_(N+1) non-integral. So no such orbit exists.
- The computational search found none either. In 262610 instances with Gamma < 2^lam, v2(I_0) equalled the first term's valuation exactly.
- The attack works once the hypothesis is dropped. Among 45228 evaluations with Gamma >= 2^lam, 1036 deviate (820 above, 216 below). So the hypothesis Gamma < 2^lam is exactly what defeats the attack, and it is not idle.

**Summary.** No witness exists for claim (i) inside its hypotheses. Claim (ii) inherits (i) through a proved lemma.

## (e) Dependencies

- **Reading used.** The frozen text of the statement and the proof, as extracted. No ledger was needed, because nothing is cited.
- **Corpus claims consumed.** None. The proof cites no claim of the corpus and no published result, so the assignment's derivation ("none") is correct.
- **Standard facts used.** These are standard textbook facts, not corpus claims, and I re-derived or checked each where it carries weight:
  - completeness of Q_2 and the ultrametric inequality;
  - evaluation of Z_2-power series on 2 Z_2;
  - existence of the extension of v2 to finite extensions of Q_2, with the ramification index dividing the degree (or, equivalently, a root-product argument);
  - unique factorization in Q[Y] and Q_2[Y].
- **Conditional structure.** The claim is universally quantified over cycles in a family that may be empty. It presents no conditional conclusion as unconditional.

## Findings

None of these findings affects the `statement:` field or the validity of the proof.

**F1. The evidence's claim-form legs are decoration on their testbed.**

- On the maps 3x+d, the additive term d(2r+1)2^(z_(2r)) (or d(2r+1)4^r) decides every case. So the legs "claim (i)" (check 1) and "claim (ii) in exact form" (check 2) cannot fail on their inputs.
- Exact witness on the frozen census itself (leg C: k = 6..9, m = 3..13, every r the claim allows): 4296 of 4296 cycle cases, which are the evidence's 51146 word cases, hold with x_min replaced by 0. The least margin is 29.05 bits, at k = 6, word 011, r = 1, d = 149450423, x_min = 950269705.
- Witness for claim (i), on my own testbed (leg B: 256 cycles, 2 generation routes), not on the author's sampled words: 224484 of 224484 instances hold with x_0 replaced by 0. The least margin is 7 bits.
- Reason. For an equal-run word, d is about 2^(m lam + m1) divided by a cofactor, far above 2^(lam r) for r < m/2. The smallest-d cycles with M >= 3 that a blind scan of d <= 2001 finds (d = 59, 1319, 1631) have k = 2, where 2^lam = 8 < d.
- What the evidence does test. The informative legs are (V), (F), (N) and (Rg). They have failing inputs and are tight.
- Correction: say on the evidence page that the claim-form legs are consistency checks whose outcome the d-term fixes. Alternatively, replace them with legs that can fail.

**F2. The "Size of the bound" paragraph (Statement section) and the proof's Section 9 "Size" omit the second hypothesis.**

- The paragraphs say the condition (2r+1)^2 16^r <= 2^lam allows r up to lam/4 - O(log lam), and that the right side of (ii) is then lam^2/4 - O(lam log lam). Both statements are true about that condition and about the right side.
- But claim (ii) also needs 2r < m/gcd(m, m1). The quadratic size is therefore available only for cycles with m/gcd(m, m1) > 2 r_max, which is about lam/2.
- Witness. When m1/m = 1/2, which positivity allows whenever eps < 1/2 (k = 2, 4, 7, ...), we get M = 2. Then no r >= 1 is admissible, and claim (ii) says nothing. Realized shapes: blind-scan d = 47, k = 2, m = 2, m1 = 1; and the word 00010111.
- Correction: add "for cycles with m/gcd(m, m1) > 2r" in budget phrasing.

**F3. Section 10 "What is used" contains two inaccurate sentences.**

- "Integrality enters once" is inaccurate. The integrality of x_0 is also used, silently, in Section 3 to make I_0 an integer: 3^(2rk) 3^k x_0 Q(Y_0) is in Z only because x_0 is. For a rational cycle with odd denominator d, only d I_0 is an integer, as the 3x+d paragraph itself shows.
- "The sign of the cycle is used only in the size bound" is inaccurate. The sign is also used in Section 1's least-element step, on which claim (ii) rests: T(x) = x/2 < x needs x > 0, and T(y) > y needs y > -1.
- Correction: rewrite both sentences.

**F4. The proof's last sentence overstates the evidence.**

- The sentence: "the evidence checks every step, and this form of the claim, on them".
- The evidence does not check:
  - the pigeonhole lemma (it checks that some LLL basis vector meets the conclusion's bound; the evidence page correctly says that this is not the proof's vector);
  - the least-element step (check 2 takes the minimum over circuit starts only);
  - the 2-adic convergence in (S) (it checks only the closed rational form).
- Its claim-form checks are decided by d (F1).
- Correction: list what is checked.

**F5. Evidence check 3 overstates what the 136 words show.**

- The sentence: "In 136 of them the degree is below m, so the factor gcd(m, m1) in the claim is needed".
- It shows only that (Rg) cannot be strengthened to 2r >= m. It does not show that claims (i) or (ii) would fail with 2r < m.
- Witness (leg E): in all 76 cases with deg D <= 2r < m, the proof yields nothing (I_0 = 0), yet the 3x+d inequality of claim (i) still holds in 76 of 76.
- Correction: "needed by the rigidity step".

**F6. Evidence check 4's description does not match the code.**

- The description says some evaluations have v2(I_0) "above" the first term's valuation.
- The code counts `(i0 == 0) or (v2(i0) != predicted)` (main.py line 281).
- Leg B, over 45228 control evaluations: 820 above, 216 below, 0 zero, 44192 equal.
- The control's purpose is met either way. Correction: "different from".

**F7. The evidence's case counts include every rotation of a word.**

- Each check depends only on the cycle: x_min, d and gcd(m, m1) for check 2, and deg D, which is rotation-invariant, for check 3.
- So the 51146 cases are 4296 distinct cycle cases, the 32474 words are 2536 necklaces, and the 136 words are 12 necklaces.
- The wording "every primitive gap word" is literally accurate. But the counts overstate distinct coverage about twelvefold.
- Correction: report counts per necklace, or state the multiplicity.

## Independent routes

| What is computed | Author's route | My route (independent) |
|---|---|---|
| Cycles | Closed-form beta/gcd formula, once per rotation | A1: blind forward iteration of the actual 3x+d map for every odd d <= 2001. A2: composition of (R) with exact Fractions, one Lyndon word per necklace, every cycle confirmed by iterating the map for one full period. A1 and A2 agree on all 12 primitive blind cycles. |
| Kernel vectors | LLL on a weighted embedding (flint) | Box enumeration over the free coordinates of the exact row-reduced system, including non-reduced vectors. Exhaustive for r = 1. |
| I_0 | Fractions | Its defining integer formula |
| (S) | Closed rational form | 2-adic congruence through the series |
| (V) | Not checked directly | 2-adic congruence through the series |
| v2 | Bit trick | Trailing-zero count of the binary string |
| lam | Bit length of 3^k | Comparison of powers |
| Rigidity | flint polynomial gcd | Hankel rank (Kronecker) by Fraction elimination, plus sympy gcd, plus the rank formula of the (Rg) system in the claim's coordinates |

Why a shared bug cannot hide in both routes:

- A wrong closed-form cycle would fail the iteration check, and the blind scan uses no formula.
- A coverage bias from lattice reduction is absent from box enumeration.
- An error in the closed-form seed identity cannot reproduce a congruence computed from the series.
- A defect in flint's gcd cannot reproduce a Fraction-elimination rank or a sympy gcd.

As the contract says, agreement between these calculations is evidence, not proof. The verdict rests on the derivations in (c) and (d).

## Programs

### l13484_chain_independent.py

Rerun from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/l13484_chain_independent.py

As run for this review (about 25 s):

    nice -n 19 uv run --no-sync --directory <checkout at the frozen revision> python <path>/l13484_chain_independent.py

```python
#!/usr/bin/env python3
"""Independent reproduction legs A and B for the L13484 refutation review.

Leg A, cycle generation by two routes that differ from the frozen evidence:
  A1. blind forward iteration of x -> (3x+d)/2 (x odd), x/2 (x even) from every
      odd start x <= XF*d + 200, for every odd d <= DMAX, keeping each
      primitive cycle (gcd(d, x_min) = 1) whose parity word is a
      concatenation of circuits O^k E^l or O^k E^(l+1), k >= 2;
  A2. composition of the circuit recurrence (R) with exact Fractions for each
      Lyndon gap word (one word per necklace), clearing the odd denominator d,
      then confirming the cycle by iterating the actual 3x+d map for one full
      period.
Leg B, every step of the proof on those cycles, with kernel vectors found by
  box enumeration over the free coordinates of the exact row-reduced kernel
  system (not lattice reduction), the integer I_0 built from its defining
  integer formula, and the 2-adic identities (S) and (V) checked as
  congruences modulo 2^PREC through the series themselves (not the closed
  rational form).

All arithmetic is exact. Exit status 0 means no failure was found.
"""

import sys
from fractions import Fraction
from itertools import product
from math import gcd

DMAX = 2001
XF = 60
CAP = 1 << 80
CENSUS_K = range(2, 11)
CENSUS_M = range(3, 9)
BOX = {1: 12, 2: 4, 3: 2, 4: 1, 5: 1}
RMAX = 5


def lam_of(k: int) -> int:
    """Largest lam with 2^lam < 3^k, found by comparison of powers."""
    lam = 0
    while 2 ** (lam + 1) < 3**k:
        lam += 1
    assert 2**lam < 3**k < 2 ** (lam + 1)
    return lam


def v2(n: int) -> int:
    """2-adic valuation of a nonzero integer, by trailing zero count."""
    s = bin(abs(n))
    return len(s) - len(s.rstrip("0"))


def step(d: int, y: int) -> int:
    return (y >> 1) if y % 2 == 0 else (3 * y + d) >> 1


def circuit_data(d: int, cycle: list[int]):
    """Return (k, zeta, starts) if the cycle (from its least element) is an
    equal-run cycle with k >= 2, else None."""
    bits = [v & 1 for v in cycle]
    if bits[0] != 1 or bits[-1] != 0:
        return None
    runs, i, P = [], 0, len(bits)
    while i < P:
        j = i
        while j < P and bits[j] == bits[i]:
            j += 1
        runs.append((bits[i], j - i, i))
        i = j
    odd = [L for b, L, _ in runs if b == 1]
    even = [L for b, L, _ in runs if b == 0]
    if len(set(odd)) != 1 or odd[0] < 2:
        return None
    k = odd[0]
    lam = lam_of(k)
    l = lam - k
    if not all(e in (l, l + 1) for e in even):
        return None
    zeta = [e - l for e in even]
    starts = [cycle[s] for b, _, s in runs if b == 1]
    return k, zeta, starts


def blind_scan() -> list[tuple[int, int, list[int], list[int]]]:
    found = []
    for d in range(1, DMAX + 1, 2):
        seen = set()
        for x in range(1, XF * d + 201, 2):
            if x in seen:
                continue
            pos, path, y = {}, [], x
            while y not in seen and y not in pos and y < CAP:
                pos[y] = len(path)
                path.append(y)
                y = step(d, y)
            if y in pos:
                cyc = path[pos[y]:]
                j = cyc.index(min(cyc))
                cyc = cyc[j:] + cyc[:j]
                if gcd(d, cyc[0]) == 1:
                    data = circuit_data(d, cyc)
                    if data:
                        k, zeta, starts = data
                        found.append((d, k, zeta, starts))
            seen.update(path)
    return found


def lyndon_words(m: int):
    for code in range(1, (1 << m) - 1):
        w = [(code >> (m - 1 - i)) & 1 for i in range(m)]
        if all(w < w[s:] + w[:s] for s in range(1, m)):
            yield w


def compose_cycle(k: int, zeta: list[int]):
    """Circuit starts by composing (R) with Fractions; None if not positive."""
    lam = lam_of(k)
    c = 3**k - 2**k
    A, B, E = 1, 0, 0
    for zt in zeta:
        A, B, E = 3**k * A, 3**k * B + c * 2**E, E + lam + zt
    if 2**E <= A:
        return None
    x = [Fraction(B, 2**E - A)]
    for zt in zeta[:-1]:
        x.append((3**k * x[-1] + c) / 2 ** (lam + zt))
    assert (3**k * x[-1] + c) / 2 ** (lam + zeta[-1]) == x[0]
    d = 1
    for xi in x:
        d = d * xi.denominator // gcd(d, xi.denominator)
    X = [int(xi * d) for xi in x]
    # confirm by iterating the actual 3x+d map over one full period
    l = lam - k
    y = X[0]
    for i, zt in enumerate(zeta):
        if y != X[i] or y <= 0:
            return "iteration mismatch"
        for _ in range(k):
            if y % 2 != 1:
                return "iteration mismatch"
            y = step(d, y)
        for _ in range(l + zt):
            if y % 2 != 0:
                return "iteration mismatch"
            y = step(d, y)
        if y % 2 != 1:
            return "iteration mismatch"
    if y != X[0]:
        return "iteration mismatch"
    return d, X


def rref(rows: list[list[int]]):
    M = [[Fraction(v) for v in row] for row in rows]
    nrows, ncols = len(M), len(M[0])
    pivots, rk = [], 0
    for col in range(ncols):
        piv = next((i for i in range(rk, nrows) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][col]
        M[rk] = [v / pv for v in M[rk]]
        for i in range(nrows):
            if i != rk and M[i][col] != 0:
                f = M[i][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        pivots.append(col)
        rk += 1
        if rk == nrows:
            break
    return M[:rk], pivots


def kernel_vectors(rows: list[list[int]], n: int, h: int):
    R, pivots = rref(rows)
    free = [j for j in range(n) if j not in pivots]
    # each pivot value is -sum(row[j] v_j); put each row over one denominator
    scaled = []
    for row, p in zip(R, pivots):
        den = 1
        for j in free:
            den = den * row[j].denominator // gcd(den, row[j].denominator)
        scaled.append((p, den, [int(row[j] * den) for j in free]))
    out = []
    for vals in product(range(-h, h + 1), repeat=len(free)):
        if not any(vals):
            continue
        q = [0] * n
        for j, v in zip(free, vals):
            q[j] = v
        ok = True
        for p, den, nums in scaled:
            num = -sum(a * v for a, v in zip(nums, vals))
            if num % den:
                ok = False
                break
            q[p] = num // den
        if ok:
            out.append(q)
    return out


class Tally:
    def __init__(self):
        self.seen, self.bad, self.notes = {}, {}, {}

    def rec(self, name: str, ok: bool, note: str = ""):
        self.seen[name] = self.seen.get(name, 0) + 1
        if not ok:
            self.bad[name] = self.bad.get(name, 0) + 1
            self.notes.setdefault(name, note)


def run_chain(t: Tally, stats: dict, d: int, k: int, zeta: list[int],
              starts: list[int], which: list[int]):
    lam = lam_of(k)
    c = 3**k - 2**k
    m, m1 = len(zeta), sum(zeta)
    Mq = m // gcd(m, m1)
    # (R) on the actual orbit values
    for i in range(m):
        t.rec("(R) on the iterated orbit",
              2 ** (lam + zeta[i]) * starts[(i + 1) % m] == 3**k * starts[i] + d * c)
    for s in which:
        x0 = starts[s]
        zt = zeta[s:] + zeta[:s]
        pre = [0]
        for b in zt:
            pre.append(pre[-1] + b)

        def z(j: int) -> int:
            return (j // m) * m1 + pre[j % m]

        # (S) as a congruence through the series itself
        prec = 400
        mod = 1 << prec
        inv3k = pow(3**k, -1, mod)
        y0 = (2**lam * inv3k) % mod
        ser, yp = 0, 1
        for j in range(prec // lam + 2):
            ser = (ser + (1 << z(j)) * yp) % mod
            yp = yp * y0 % mod
        t.rec("(S) seed series congruence mod 2^400",
              (x0 - (-d * c * inv3k * ser)) % mod == 0)
        t.rec("mutation: (S) congruence rejects x0 + 2",
              (x0 + 2 - (-d * c * inv3k * ser)) % mod != 0)
        for r in range(1, RMAX + 1):
            n = 2 * r + 1
            rows = [[1 << z(nn - i) for i in range(n)] for nn in range(2 * r + 1, 3 * r + 1)]
            qs = kernel_vectors(rows, n, BOX[r])
            short = [q for q in qs if max(abs(e) for e in q) < n * 4**r]
            if r == 1:
                # the box covers every vector with max |q_i| <= 12 = (2r+1) 4^r;
                # the lemma's own bound is H = floor(sqrt(12)) = 3 for r = 1
                t.rec("pigeonhole: a nonzero kernel vector with max|q_i| < (2r+1)4^r (r=1, exhaustive)",
                      len(short) > 0)
                t.rec("pigeonhole lemma's bound: a nonzero kernel vector with max|q_i| <= 3 (r=1, exhaustive)",
                      any(max(abs(e) for e in q) <= 3 for q in qs))
            for q in qs:
                stats["vectors"] += 1
                t.rec("kernel equations hold",
                      all(sum(q[i] << z(nn - i) for i in range(n)) == 0
                          for nn in range(2 * r + 1, 3 * r + 1)))
                norm = sum(abs(e) for e in q)
                g = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) for nn in range(m)]
                t.rec("g_n divisible by 2^z(n+r+1)",
                      all(g[nn] % (1 << z(nn + r + 1)) == 0 for nn in range(m)))
                gam = [g[nn] >> z(nn + r + 1) for nn in range(m)]
                # periodicity of gamma: compare with a second period
                gam2 = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) >> z(nn + r + 1)
                        for nn in range(m, 2 * m)]
                t.rec("gamma_n periodic with period m", gam2 == gam)
                Gam = max(abs(e) for e in gam)
                t.rec("(G) Gamma <= |q|_1 4^r", Gam <= norm * 4**r)
                p = [sum(q[i] << z(nn - i) for i in range(nn + 1)) for nn in range(n)]
                i0 = (x0 * sum(q[i] * 3 ** (k * (n - i)) * 2 ** (lam * i) for i in range(n))
                      + d * c * sum(p[j] * 3 ** (k * (2 * r - j)) * 2 ** (lam * j) for j in range(n)))
                # (V) as a congruence, G(Y_0) summed from its coefficients
                pv = max(abs(i0).bit_length(), lam * (3 * r + 1)) + 64
                modv = 1 << pv
                inv = pow(3**k, -1, modv)
                yv = (2**lam * inv) % modv
                gs, yp = 0, 1
                for nn in range(pv // lam + 2):
                    gn = (gam[nn % m] << z(nn + r + 1))
                    gs = (gs + gn * yp) % modv
                    yp = yp * yv % modv
                rhs = -d * c * pow(3, 2 * r * k, modv) * pow(yv, 3 * r + 1, modv) * gs
                t.rec("(V) I_0 = -dc 3^(2rk) Y0^(3r+1) G(Y0) mod 2^(bits+64)", (i0 - rhs) % modv == 0)
                size = 3 ** (n * k) * norm * (x0 + d * n * (1 << z(2 * r)))
                t.rec("(A) |I_0| < size", abs(i0) < size)
                floor = lam * (3 * r + 1) + z(r + 1)
                t.rec("mutation: (V) congruence rejects I_0 + 2^floor",
                      (i0 + (1 << floor) - rhs) % modv != 0)
                if i0 != 0:
                    t.rec("(F) v2(I_0) >= lam(3r+1) + z(r+1)", v2(i0) >= floor)
                if not any(gam):
                    stats["all_gamma_zero"] += 1
                    t.rec("(Rg) all gamma_n = 0 => I_0 = 0 and 2r >= m/gcd(m,m1)",
                          i0 == 0 and 2 * r >= Mq, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                    continue
                first = next(nn for nn in range(m) if gam[nn])
                pred = lam * (3 * r + 1) + lam * first + z(first + r + 1) + v2(gam[first])
                if Gam < 2**lam:
                    t.rec("(N) Gamma < 2^lam, some gamma != 0 => I_0 != 0, v2 = first term",
                          i0 != 0 and v2(i0) == pred, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                    if 2 * r < Mq:
                        ok = size > (1 << floor)
                        t.rec("claim (i), 3x+d form", ok, f"d={d} k={k} zeta={zeta} r={r} q={q}")
                        stats["claim_i"] += 1
                        stats["claim_i_small_d"] += d <= DMAX
                        margin = size.bit_length() - floor
                        stats["min_margin_bits"] = min(stats["min_margin_bits"], margin)
                        dterm = 3 ** (n * k) * norm * d * n * (1 << z(2 * r))
                        if dterm > (1 << floor):
                            stats["claim_i_dterm_alone"] += 1
                        # tightness of the chain: |I_0| against the floor
                        stats["min_I0_over_floor_bits"] = min(
                            stats["min_I0_over_floor_bits"], abs(i0).bit_length() - 1 - floor)
                else:
                    if i0 == 0:
                        stats["control_zero"] += 1
                    elif v2(i0) > pred:
                        stats["control_above"] += 1
                    elif v2(i0) < pred:
                        stats["control_below"] += 1
                    else:
                        stats["control_equal"] += 1


def main() -> int:
    t = Tally()
    stats = dict(vectors=0, all_gamma_zero=0, claim_i=0, claim_i_small_d=0, claim_i_dterm_alone=0,
                 min_margin_bits=10**9, min_I0_over_floor_bits=10**9,
                 control_zero=0, control_above=0, control_below=0, control_equal=0)
    blind = blind_scan()
    print(f"A1 blind scan: {len(blind)} primitive equal-run cycles (d <= {DMAX})")
    for d, k, zeta, starts in blind:
        m, m1 = len(zeta), sum(zeta)
        print(f"   d={d} k={k} m={m} m1={m1} M={m // gcd(m, m1)} x_min={starts[0]}")
        # cross-check: route A2 reproduces the blind cycle
        rot = min(range(m), key=lambda s: zeta[s:] + zeta[:s])
        lw = zeta[rot:] + zeta[:rot]
        res = compose_cycle(k, lw)
        t.rec("A1 cycle reproduced by A2 composition",
              isinstance(res, tuple) and res[0] == d and sorted(res[1]) == sorted(starts))
        run_chain(t, stats, d, k, zeta, starts, list(range(m)))
    ncyc = 0
    for k in CENSUS_K:
        for m in CENSUS_M:
            for w in lyndon_words(m):
                res = compose_cycle(k, w)
                if res is None:
                    continue
                t.rec("A2 composed cycle confirmed by iteration", res != "iteration mismatch")
                if res == "iteration mismatch":
                    continue
                d, X = res
                m1 = sum(w)
                if m // gcd(m, m1) < 3:
                    continue
                ncyc += 1
                smin = X.index(min(X))
                run_chain(t, stats, d, k, w, X, sorted({smin, m // 2}))
    print(f"A2 composed census: {ncyc} cycles with m/gcd(m,m1) >= 3, k = 2..10, m = 3..8")
    fails = 0
    for name in t.seen:
        b = t.bad.get(name, 0)
        fails += b
        line = f"  [{'ok' if b == 0 else 'FAIL'}] {name}: {t.seen[name] - b}/{t.seen[name]}"
        if b:
            line += f"  first failure: {t.notes[name]}"
        print(line)
    for key, val in stats.items():
        print(f"  {key} = {val}")
    print("NO FAILURE FOUND" if fails == 0 else f"{fails} FAILURES")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit status 0):

```
A1 blind scan: 12 primitive equal-run cycles (d <= 2001)
   d=5 k=3 m=1 m1=1 M=1 x_min=19
   d=7 k=2 m=1 m1=1 M=1 x_min=5
   d=13 k=5 m=1 m1=1 M=1 x_min=211
   d=47 k=4 m=1 m1=1 M=1 x_min=65
   d=47 k=2 m=2 m1=1 M=2 x_min=85
   d=59 k=6 m=1 m1=1 M=1 x_min=133
   d=59 k=2 m=3 m1=1 M=3 x_min=217
   d=1319 k=2 m=3 m1=2 M=3 x_min=1405
   d=1631 k=8 m=1 m1=1 M=1 x_min=6305
   d=1631 k=4 m=2 m1=1 M=2 x_min=9425
   d=1631 k=2 m=4 m1=1 M=4 x_min=12325
   d=1909 k=7 m=1 m1=1 M=1 x_min=2059
A2 composed census: 244 cycles with m/gcd(m,m1) >= 3, k = 2..10, m = 3..8
  [ok] A1 cycle reproduced by A2 composition: 12/12
  [ok] (R) on the iterated orbit: 1691/1691
  [ok] (S) seed series congruence mod 2^400: 509/509
  [ok] mutation: (S) congruence rejects x0 + 2: 509/509
  [ok] pigeonhole: a nonzero kernel vector with max|q_i| < (2r+1)4^r (r=1, exhaustive): 509/509
  [ok] pigeonhole lemma's bound: a nonzero kernel vector with max|q_i| <= 3 (r=1, exhaustive): 509/509
  [ok] kernel equations hold: 316002/316002
  [ok] g_n divisible by 2^z(n+r+1): 316002/316002
  [ok] gamma_n periodic with period m: 316002/316002
  [ok] (G) Gamma <= |q|_1 4^r: 316002/316002
  [ok] (V) I_0 = -dc 3^(2rk) Y0^(3r+1) G(Y0) mod 2^(bits+64): 316002/316002
  [ok] (A) |I_0| < size: 316002/316002
  [ok] mutation: (V) congruence rejects I_0 + 2^floor: 316002/316002
  [ok] (Rg) all gamma_n = 0 => I_0 = 0 and 2r >= m/gcd(m,m1): 8164/8164
  [ok] (F) v2(I_0) >= lam(3r+1) + z(r+1): 307838/307838
  [ok] (N) Gamma < 2^lam, some gamma != 0 => I_0 != 0, v2 = first term: 262610/262610
  [ok] claim (i), 3x+d form: 224484/224484
  [ok] A2 composed cycle confirmed by iteration: 292/292
  vectors = 316002
  all_gamma_zero = 8164
  claim_i = 224484
  claim_i_small_d = 2630
  claim_i_dterm_alone = 224484
  min_margin_bits = 7
  min_I0_over_floor_bits = 0
  control_zero = 0
  control_above = 820
  control_below = 216
  control_equal = 44192
NO FAILURE FOUND
```

### l13484_census_rigidity.py

Rerun from the repository root (it needs sympy and mpmath):

    uv run --no-sync python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/refutation_review/l13484_census_rigidity.py

As run for this review (about 80 s):

    nice -n 19 uv run --no-sync --directory <checkout at the frozen revision> python <path>/l13484_census_rigidity.py

```python
#!/usr/bin/env python3
"""Independent legs C, D, E and F for the L13484 refutation review.

Leg C, claim (ii) in its 3x+d integer form on the census range of the frozen
  evidence (k = 6..9, m = 3..13). Cycles come from composing the circuit
  recurrence (R) with exact Fractions, one Lyndon word per necklace, and are
  confirmed by iterating the actual 3x+d map for one period. The leg counts
  cases per word (with rotations, the frozen evidence's unit) and per cycle,
  and measures whether the additive d-term alone decides each case.
Leg D, rigidity of F = A / (1 - 2^m1 Y^m) on every Lyndon word of period
  2..14, by two primitives other than flint's polynomial gcd: the rank of the
  Hankel matrix of the coefficients 2^z_j (Kronecker), and sympy's polynomial
  gcd. It also checks, in the claim's own coordinates, that the system
  "q in Lam_r and every gamma_n(q) = 0" has rank min(2r+1, deg D), so that it
  has no nonzero solution exactly when 2r+1 <= deg D.
Leg E, the words with deg D < m: a kernel vector with every gamma_n = 0 and
  2r < m exists, so I_0 = 0; records whether claim (i)'s 3x+d inequality
  holds there anyway.
Leg F, the "Size of the bound" sentence in its own units, k = 6..4000.

All arithmetic is exact except the logarithms of legs C and F, which are
cross-checks at 400 and 200 bits. Exit status 0 means no failure was found.
"""

import sys
from fractions import Fraction
from math import gcd

import mpmath
import sympy

CENSUS_K = range(6, 10)
CENSUS_M = range(3, 14)
PERIODS = range(2, 15)


def lam_of(k: int) -> int:
    lam = 0
    while 2 ** (lam + 1) < 3**k:
        lam += 1
    return lam


def lyndon_words(m: int):
    for code in range(1, (1 << m) - 1):
        w = [(code >> (m - 1 - i)) & 1 for i in range(m)]
        if all(w < w[s:] + w[:s] for s in range(1, m)):
            yield w


def step(d: int, y: int) -> int:
    return (y >> 1) if y % 2 == 0 else (3 * y + d) >> 1


def compose_cycle(k: int, zeta: list[int]):
    lam = lam_of(k)
    c = 3**k - 2**k
    A, B, E = 1, 0, 0
    for zt in zeta:
        A, B, E = 3**k * A, 3**k * B + c * 2**E, E + lam + zt
    if 2**E <= A:
        return None
    x = [Fraction(B, 2**E - A)]
    for zt in zeta[:-1]:
        x.append((3**k * x[-1] + c) / 2 ** (lam + zt))
    d = 1
    for xi in x:
        d = d * xi.denominator // gcd(d, xi.denominator)
    X = [int(xi * d) for xi in x]
    l = lam - k
    y = X[0]
    for i, zt in enumerate(zeta):
        if y != X[i] or y <= 0:
            return "mismatch"
        for _ in range(k):
            if y % 2 != 1:
                return "mismatch"
            y = step(d, y)
        for _ in range(l + zt):
            if y % 2 != 0:
                return "mismatch"
            y = step(d, y)
    if y != X[0]:
        return "mismatch"
    return d, X


def rank(rows: list[list[int]]) -> int:
    M = [[Fraction(v) for v in row] for row in rows]
    rk, ncols = 0, len(M[0])
    for col in range(ncols):
        piv = next((i for i in range(rk, len(M)) if M[i][col] != 0), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(rk + 1, len(M)):
            if M[i][col] != 0:
                f = M[i][col] / M[rk][col]
                M[i] = [a - f * b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def leg_c() -> int:
    bad = mismatch = 0
    word_cases = cycle_cases = dterm_alone = xmin_alone = 0
    log_form_bad = 0
    mpmath.mp.prec = 400
    worst = None
    for k in CENSUS_K:
        lam = lam_of(k)
        eps = mpmath.mpf(k) * mpmath.log(3, 2) - lam
        for m in CENSUS_M:
            for w in lyndon_words(m):
                res = compose_cycle(k, w)
                if res is None:
                    continue
                if res == "mismatch":
                    mismatch += 1
                    continue
                d, X = res
                g = gcd(m, sum(w))
                xmin = min(X)
                r = 1
                while (2 * r + 1) ** 2 * 16**r <= 2**lam:
                    if 2 * r * g < m:
                        n = 2 * r + 1
                        rhs = 2 ** (lam * (3 * r + 1))
                        fac = 3 ** (n * k) * n**2 * 4**r
                        left = (xmin + d * n * 4**r) * fac
                        cycle_cases += 1
                        word_cases += m
                        bad += left <= rhs
                        dterm_alone += d * n * 4**r * fac > rhs
                        xmin_alone += xmin * fac > rhs
                        # the logarithmic form of (ii), d-scaled, at 400 bits
                        lhs_log = mpmath.log(xmin + d * n * 4**r, 2)
                        rhs_log = (lam - 2 - 2 * eps) * r - eps - 2 * mpmath.log(n, 2)
                        log_form_bad += not (lhs_log > rhs_log)
                        ratio = mpmath.log(left, 2) - mpmath.log(rhs, 2)
                        if worst is None or ratio < worst[0]:
                            worst = (ratio, k, w, r, d, xmin)
                    r += 1
    print(f"C: census k=6..9, m=3..13: {cycle_cases} cases over cycles, {word_cases} over words")
    print(f"   composed cycles failing the iteration check: {mismatch}")
    print(f"   claim (ii) integer form failures: {bad}; log form failures: {log_form_bad}")
    print(f"   cases decided by the d-term alone (x_min set to 0): {dterm_alone} of {cycle_cases}")
    print(f"   cases decided by the x_min term alone (d-term dropped): {xmin_alone} of {cycle_cases}")
    print(f"   least margin log2(left/right) = {mpmath.nstr(worst[0], 8)} at k={worst[1]} "
          f"word={worst[2]} r={worst[3]} d={worst[4]} x_min={worst[5]}")
    return bad + mismatch + log_form_bad


def leg_d() -> int:
    y = sympy.symbols("y")
    fails = 0
    lyndon = words = below_lyndon = below_words = attained = 0
    examples = []
    rank_checks = 0
    for m in PERIODS:
        for w in lyndon_words(m):
            m1 = sum(w)
            Mq = m // gcd(m, m1)
            pre = [0]
            for b in w:
                pre.append(pre[-1] + b)

            def z(j: int) -> int:
                return (j // m) * m1 + pre[j % m]

            # Kronecker: rank of the (m+1) x (m+1) Hankel section
            hank = rank([[2 ** z(i + j) for j in range(m + 1)] for i in range(m + 1)])
            A = sympy.Poly([2 ** pre[j] for j in reversed(range(m))], y, domain="QQ")
            B = sympy.Poly([-(2**m1)] + [0] * (m - 1) + [1], y, domain="QQ")
            degD = m - sympy.gcd(A, B).degree()
            lyndon += 1
            words += m
            if hank != degD:
                fails += 1
                print(f"   Hankel/gcd disagree on {w}: {hank} vs {degD}")
            if degD < 1 or degD % Mq:
                fails += 1
                print(f"   rigidity fails on {w}: deg D = {degD}, M = {Mq}")
            if degD < m:
                below_lyndon += 1
                below_words += m
                if len(examples) < 4:
                    examples.append((w, m, m1, Mq, degD))
            attained += degD == Mq
            # the system of (Rg) in the claim's own coordinates
            for r in range(1, m // 2 + 2):
                rows = [[2 ** z(nn - i) for i in range(2 * r + 1)]
                        for nn in range(2 * r + 1, 2 * r + 1 + m)]
                rank_checks += 1
                if rank(rows) != min(2 * r + 1, degD):
                    fails += 1
                    print(f"   kernel rank formula fails on {w} at r={r}")
    print(f"D: {lyndon} Lyndon words ({words} words with rotations), periods 2..14")
    print(f"   Hankel rank = reduced denominator degree, a positive multiple of m/gcd(m,m1): "
          f"{'all' if fails == 0 else 'NOT all'}")
    print(f"   (Rg) system rank = min(2r+1, deg D): {rank_checks} checks")
    print(f"   degree below m: {below_lyndon} Lyndon words ({below_words} with rotations)")
    print(f"   degree equal to m/gcd(m,m1): {attained} Lyndon words")
    for ex in examples:
        print(f"   example word={ex[0]} m={ex[1]} m1={ex[2]} M={ex[3]} deg D={ex[4]}")
    return fails


def leg_e() -> int:
    """Words whose reduced denominator D has degree below m: with 2r between
    deg D and m - 1 the vector of D's coefficients lies in Lam_r with every
    gamma_n = 0, so I_0 = 0 and the proof gives nothing; record whether the
    3x+d form of claim (i)'s inequality holds there anyway."""
    y = sympy.symbols("y")
    fails = cases = holds = 0
    for m in PERIODS:
        for w in lyndon_words(m):
            m1 = sum(w)
            pre = [0]
            for b in w:
                pre.append(pre[-1] + b)
            A = sympy.Poly([2 ** pre[j] for j in reversed(range(m))], y, domain="QQ")
            B = sympy.Poly([-(2**m1)] + [0] * (m - 1) + [1], y, domain="QQ")
            D = sympy.Poly(sympy.quo(B, sympy.gcd(A, B)), y, domain="QQ")
            if D.degree() >= m:
                continue
            coeffs = list(reversed(D.all_coeffs()))  # constant term first
            den = 1
            for cf in coeffs:
                den = den * int(sympy.fraction(cf)[1]) // gcd(den, int(sympy.fraction(cf)[1]))
            base = [int(cf * den) for cf in coeffs]
            for k in range(2, 13):
                res = compose_cycle(k, w)
                if res is None or res == "mismatch":
                    continue
                d, X = res
                lam = lam_of(k)
                c = 3**k - 2**k

                def z(j: int) -> int:
                    return (j // m) * m1 + pre[j % m]

                for r in range(1, m):
                    if not (D.degree() <= 2 * r < m):
                        continue
                    n = 2 * r + 1
                    q = base + [0] * (n - len(base))
                    in_lam = all(sum(q[i] << z(nn - i) for i in range(n)) == 0
                                 for nn in range(2 * r + 1, 3 * r + 1))
                    gam = [sum(q[i] << z(3 * r + 1 + nn - i) for i in range(n)) for nn in range(m)]
                    p = [sum(q[i] << z(nn - i) for i in range(nn + 1)) for nn in range(n)]
                    x0 = X[0]
                    i0 = (x0 * sum(q[i] * 3 ** (k * (n - i)) * 2 ** (lam * i) for i in range(n))
                          + d * c * sum(p[j] * 3 ** (k * (2 * r - j)) * 2 ** (lam * j) for j in range(n)))
                    cases += 1
                    if not (in_lam and not any(gam) and i0 == 0):
                        fails += 1
                        print(f"   E: expected I_0 = 0 on {w} k={k} r={r}")
                    norm = sum(abs(e) for e in q)
                    size = 3 ** (n * k) * norm * (x0 + d * n * 2 ** z(2 * r))
                    holds += size > 2 ** (lam * (3 * r + 1) + z(r + 1))
    print(f"E: {cases} cases with deg D <= 2r < m: q from D lies in Lam_r, every gamma_n = 0, "
          f"I_0 = 0 ({'all' if fails == 0 else 'NOT all'})")
    print(f"   claim (i)'s inequality (3x+d form) holds anyway in {holds} of {cases}")
    return fails


def leg_f() -> int:
    """The 'Size of the bound' sentence in its own units: for each k, the
    largest r with (2r+1)^2 16^r <= 2^lam (exact integers) and the right side
    of (ii) there; report (lam^2/4 - RHS) / (lam log2 lam)."""
    mpmath.mp.prec = 200
    lo = hi = None
    fails = 0
    for k in range(6, 4001):
        lam = lam_of(k)
        eps = mpmath.mpf(k) * mpmath.log(3, 2) - lam
        r = 0
        while (2 * r + 3) ** 2 * 16 ** (r + 1) <= 2**lam:
            r += 1
        if r == 0:
            continue
        rhs = (lam - 2 - 2 * eps) * r - eps - 2 * mpmath.log(2 * r + 1, 2)
        dev = (mpmath.mpf(lam) ** 2 / 4 - rhs) / (lam * mpmath.log(lam, 2))
        fails += not (rhs < mpmath.mpf(lam) ** 2 / 4)
        lo = dev if lo is None else min(lo, dev)
        hi = dev if hi is None else max(hi, dev)
    print(f"F: k = 6..4000: (lam^2/4 - RHS at largest r) / (lam log2 lam) lies in "
          f"[{mpmath.nstr(lo, 6)}, {mpmath.nstr(hi, 6)}]; RHS < lam^2/4 throughout: {fails == 0}")
    return fails


def main() -> int:
    fails = leg_c() + leg_d() + leg_e() + leg_f()
    print("NO FAILURE FOUND" if fails == 0 else f"{fails} FAILURES")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit status 0):

```
C: census k=6..9, m=3..13: 4296 cases over cycles, 51146 over words
   composed cycles failing the iteration check: 0
   claim (ii) integer form failures: 0; log form failures: 0
   cases decided by the d-term alone (x_min set to 0): 4296 of 4296
   cases decided by the x_min term alone (d-term dropped): 4296 of 4296
   least margin log2(left/right) = 29.052712 at k=6 word=[0, 1, 1] r=1 d=149450423 x_min=950269705
D: 2536 Lyndon words (32474 words with rotations), periods 2..14
   Hankel rank = reduced denominator degree, a positive multiple of m/gcd(m,m1): all
   (Rg) system rank = min(2r+1, deg D): 18324 checks
   degree below m: 12 Lyndon words (136 with rotations)
   degree equal to m/gcd(m,m1): 1401 Lyndon words
   example word=[0, 0, 0, 1, 0, 1, 1, 1] m=8 m1=4 M=2 deg D=6
   example word=[0, 0, 1, 0, 1, 1, 0, 1] m=8 m1=4 M=2 deg D=6
   example word=[0, 0, 0, 0, 1, 0, 0, 1, 1, 0, 0, 1] m=12 m1=4 M=3 deg D=9
   example word=[0, 0, 0, 0, 1, 1, 0, 0, 1, 1, 1, 1] m=12 m1=6 M=2 deg D=10
E: 76 cases with deg D <= 2r < m: q from D lies in Lam_r, every gamma_n = 0, I_0 = 0 (all)
   claim (i)'s inequality (3x+d form) holds anyway in 76 of 76
F: k = 6..4000: (lam^2/4 - RHS at largest r) / (lam log2 lam) lies in [0.500259, 0.725461]; RHS < lam^2/4 throughout: True
NO FAILURE FOUND
```

### Frozen evidence, rerun verbatim

Command, run in the checkout at the frozen revision:

    nice -n 19 uv run --no-sync --directory <checkout> python wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py

Exit 0, 11.3 s:

```
  [ok] seed identity (861 cases)
  [ok] kernel vectors solve the kernel equations (57008 cases)
  [ok] kernel lattice has rank at least r + 1 (8610 cases)
  [ok] gamma_n integral, |gamma_n| <= |q|_1 4^r (57008 cases)
  [ok] I_0 is an integer (57008 cases)
  [ok] size bound (A) (57008 cases)
  [ok] valuation floor (F) (48308 cases)
  [ok] rigidity: all gamma_n = 0 forces I_0 = 0 and 2r >= m/gcd(m, m1) (8700 cases)
  [ok] no carry: I_0 != 0 with the first-term valuation (36947 cases)
  [ok] claim (i) (16661 cases)
  [ok] a kernel vector meets the pigeonhole bound (8610 cases)
  [ok] control: outside no carry the first-term valuation can fail (90 cases)
  [ok] claim (ii) in exact form (51146 cases, k = 6..9, m = 3..13)
  [ok] rigidity: reduced denominator degree is a positive multiple of m/gcd(m, m1) (32474 words, periods 2..14, 136 with degree below m)
ALL CHECKS PASS (14 checks)
```

The same command with `--quick` exited 0 in 2.2 s:

```
  [ok] seed identity (228 cases)
  [ok] kernel vectors solve the kernel equations (14969 cases)
  [ok] kernel lattice has rank at least r + 1 (2280 cases)
  [ok] gamma_n integral, |gamma_n| <= |q|_1 4^r (14969 cases)
  [ok] I_0 is an integer (14969 cases)
  [ok] size bound (A) (14969 cases)
  [ok] valuation floor (F) (11142 cases)
  [ok] rigidity: all gamma_n = 0 forces I_0 = 0 and 2r >= m/gcd(m, m1) (3827 cases)
  [ok] no carry: I_0 != 0 with the first-term valuation (7898 cases)
  [ok] claim (i) (2190 cases)
  [ok] a kernel vector meets the pigeonhole bound (2280 cases)
  [ok] control: outside no carry the first-term valuation can fail (22 cases)
  [ok] claim (ii) in exact form (2439 cases, k = 6..7, m = 3..10)
  [ok] rigidity: reduced denominator degree is a positive multiple of m/gcd(m, m1) (1964 words, periods 2..10, 16 with degree below m)
ALL CHECKS PASS (14 checks)
```

## Verdict, restated

**refutation-failed.** The statement and proof of L13484 survive every commissioned attack. Findings F1 to F7 ask for corrections to text outside the `statement:` field: the evidence page, the Statement section's "Size of the bound" paragraph, and the proof's Sections 9 and 10.
