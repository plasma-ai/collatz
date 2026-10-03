---
name: theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review/report
title: L30 (golden-mean conjugacy) — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L30 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the level-k bijection, the
  C-time gluing and the Markov arithmetic re-derived by hand; ten attacks
  with a standard-library leg over every residue class mod 2^k and explicit
  non-integer 2-adic points, a closed-form Haar density for nu, a
  Lucas-number periodic census and seven planted controls; verdict
  refutation-failed, four findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T13:39:38Z
updated: 2026-09-18T13:39:38Z
---

# L30 (golden-mean conjugacy) — refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Refutation charge:
  find a real defect in the frozen statement, its on-page proof, or its
  evidence.
- **Frozen subject:** the paths named below as of 2026-09-18 (the
  read-only worktree used for the review held the repository as it
  stood on that date).
- **Extraction folder read:** the frozen extraction of L30 as of
  2026-09-18, a scratch folder not filed (the subject is the paths below
  as they stood on 2026-09-18), containing exactly `statement.md`,
  `_proof.md`, `evidence/_index.md`, `evidence/main.py`,
  `standing_rows.md`. There is no `premises/` folder: the statement's
  `depends_on` is `[]` and the proof cites no claim.
- **Repository-relative paths the extraction was taken from (as the files
  name them):**
  - `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`
    — only its `statement:` field, its Conventions paragraph and its
    "Scope and wall discipline" paragraph (cut at the first blank line, as
    `statement.md` records);
  - `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_proof.md`;
  - `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/_index.md`;
  - `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/main.py`;
  - `collatz/standing.md` (the L30 row only).
  I confirmed with `diff` of each committed file of 2026-09-18 against its
  extraction file that the extracted `_proof.md`, `evidence/main.py` and
  `evidence/_index.md` are byte-identical to the frozen text, and with
  `git diff --stat` of the four L30 paths and `tools/` against the tree of
  that date (empty output) that the worktree's `tools/` is the frozen one.
  I did not open the card `_index.md` itself; the diff-stat printed
  nothing.
- **Exact claim scope and convention:** the whole statement field of L30
  with its five clauses (i)–(v), the bracketed map convention
  `[map: C on Z_2; shortcut T named in the conjugacy factorization]`, the
  Conventions paragraph (tools functions `collatz_c`, `collatz_t`,
  `class_word`, `parity_word` fix the definitions; the classical full-shift
  input is re-proved on-page, not cited) and the Scope paragraph (the
  nonatomicity argument; the measure clause may never support a pointwise
  integer claim).
- **Shared code read (definitions the evidence imports):**
  `tools/__init__.py`, `tools/constants.py`, `tools/core/__init__.py`,
  `tools/core/maps.py` (`collatz_c`, `collatz_t`, `c_step`, `t_step`),
  `tools/core/words.py` (`parity_word`, `prefix_affine`, `class_word`),
  `tools/core/harness.py` (`Checker`, `evidence_parser`), all as of
  2026-09-18.
- **Law pages read:** `wiki/verification.md` in full; `wiki/anatomy.md`
  section "Tiers" (lines 280–322) and, beyond the assignment's named
  section, its "Collatz-specific" section (lines 397–end) and the
  page's heading list. Both are law, not claim content.
- **Not read:** the L30 card body outside the extracted paragraphs (its
  Standing, Status, History, Roadmap, front-matter tier), any other claim
  card, any research page, any `evidence/verify/` folder, any review or
  grade, the ledger `collatz/lemmas.md`. No tree search was run; the only
  `grep` was over `tools/` to locate the six imported names.
- **Independent reasoning and code:** this report (mathematical
  re-derivations in (c) and the findings) and `independent_leg.py`, filed
  in this folder
  (`collatz/theory/wall/foundations/L30_golden_mean_conjugacy/evidence/verify/refutation_review/`;
  standard library only; exact integers and `Fraction`s; no `tools`
  import). Rerun: `python3 independent_leg.py` from this folder; exit 0 is
  green; ~4.4 s. Planted-control mutants of the author harness are filed
  under `planted/p1_*.py … p7_*.py` with their outputs `*.out`; each is run
  as `PYTHONPATH=<repository root> python3 <mutant> --quick`.

## Author evidence rerun

Command (as commissioned; the repository root is written by role), run
inside the extraction's `evidence/` folder:

```
PYTHONPATH=<repository root> python3 main.py --quick
PYTHONPATH=<repository root> python3 main.py
```

- `--quick`: exit 0, `ALL CHECKS PASS (7 checks)`, 0.157 s wall.
- full: exit 0, `ALL CHECKS PASS (7 checks)`, 0.646 s wall.
- `main.py` imports only `sys`, `fractions` and `tools` (`Checker`,
  `class_word`, `collatz_c`, `evidence_parser`, `parity_word`); no claim
  id appears in it. The evidence index's reproducibility sentence
  ("`--quick` ~0.15 s, full ~0.8 s", "exit 0 = green") matches the rerun.

What the seven checks establish (finite shadows only, as the index says):
(1) the level-k T-word map on residues mod 2^k is injective for every
k ≤ 14 (set size 2^k), and a stride-257 sample of residues at k = 14 keeps
its word under offsets 2^14, 3·2^14, 2^100·2^14; (2) `psi` is injective on
words of length ≤ 14 with `parse(psi(t)) = t`, and every golden-mean word
of length ≤ 22 parses with partial block in {ε, 1}, the counts matching
F(L+2); (3) the C-itinerary equals `psi` of the T-word and has no factor 11
for n ≤ 10^4 and seven large starters, 64 T-steps each; (4) mod 2^k for
k ≤ 12, `C(2y) = y` and the residue `(y−1)·3^{-1}` is odd iff y is even;
(5) exact-Fraction Markov ledger on admissible cylinders of length ≤ 16:
stationarity, total mass 1, `mu[0w]+mu[1w] = mu[w]`, `mu[1] = 1/3`,
`mu[11] = 0`, `mu[w] ≤ (1/2)^floor(m/2)`; (6) forward count mod 2^10 of
C-preimage shares of every ball mod 2^6: 3/2 on even balls, 1/2 on odd.

## Attacks run

1. **(i) preimage counts at y = 0, y = 1, y = 2 and surjectivity, by
   backward enumeration.** For every y mod 2^k (k ≤ 12) the set of
   x mod 2^{k+1} with C(x) ≡ y (mod 2^k) equals {2y} ∪ {both lifts of
   (y−1)·3^{-1}} when y is even and {2y} alone when y is odd; the odd root
   is odd iff y is even. Explicitly −1/3 = …01010101 (odd) with
   C(−1/3) = 0, 1/3 = …10101011 (odd) with C(1/3) = 2, and (1−1)/3 = 0 is
   even so 1 has the single preimage 2. Note 0 is a fixed point of C, so
   its "even preimage 2y" is 0 itself; it is still distinct from −1/3.
   Outcome: no defect.
2. **(ii) level-k bijection via the inverse map.** Built the inverse of
   the Terras map by backward recursion on the word (r = 2r′ for w_0 = 0,
   r = (2r′−1)·3^{-1} mod 2^k for w_0 = 1), then verified forward with my
   own T at precision-tracked residues, for every word of length ≤ 16,
   and that the inverse is onto residues; verified tower coherence
   (residue of w|_k equals residue of w mod 2^k) for all words of
   length 12. Outcome: no defect.
3. **(iii) unique block parsing and continuity of psi^{-1}, by counting.**
   Transfer matrix `[[1,1],[1,0]]^{L−1}`: #GM words of length L = F(L+2);
   #GM words of length L ending in 0 = F(L+1) = Σ_a C(L−a, a) =
   #{t : |psi(t)| = L}, for L ≤ 40. So psi restricted to finite words is
   a bijection onto full-block golden-mean words by count, independent of
   the author's parser. Continuity of psi^{-1}: the first m decoded
   symbols depend on at most the first 2m symbols of s. Outcome: no
   defect.
4. **(iii) C-time gluing pi = psi ∘ Q over all of Z_2 at finite
   precision.** For every residue class mod 2^k (k ≤ 14), computed the
   first k C-parities with precision tracking (an even step drops one
   bit, an odd step none) and compared with psi of the class's T-word;
   also no factor 11. This covers negative and non-integer 2-adic points,
   which the author's positive-integer sweep cannot. Also exact on
   n ∈ [−3000, −1] and two large negatives for 100 T-steps. Outcome: no
   defect.
5. **(v) stationarity, C-invariance and nu(odds) = 1/3 by an explicit
   closed form.** Derived (my own result, not on the page) that
   pi(r + 2^k Z_2) is the single cylinder [psi(class word of r)], whose
   mu_M-mass is (2/3)(1/2)^{k−1} = (4/3)2^{-k} for even r and
   (1/3)(1/2)^{k−1} = (2/3)2^{-k} for odd r. Hence nu has Haar-density
   4/3 on evens and 2/3 on odds. Verified: the closed form on all classes
   for k ≤ 12; total 1; nu(odds) = 1/3; the Perron–Frobenius fixed-point
   equation f(y) = f(2y)/2 + [y even]·f((y−1)/3); C-invariance of nu on
   every class mod 2^k (k ≤ 10) via backward preimage enumeration;
   nu ≠ Haar (nu(2Z_2) = 2/3). Outcome: no defect; the claim's (v)
   numbers are exactly right.
6. **(v) nonatomicity bounds, sharp maximum, Kolmogorov consistency.**
   Dynamic programming over the last symbol: the maximal admissible
   cylinder mass at length m equals (2/3)(1/2)^{floor(m/2)} for m ≤ 24,
   attained at an alternating word, and lies under the pairing bound
   (2/3)(1/2)^{floor((m−1)/2)}; every admissible cylinder of length ≤ 16
   obeys the pairing bound; row sums and σ^{-1}-additivity hold on all
   cylinders of length ≤ 14; (2/3, 1/3) is the unique left fixed vector
   of P. Outcome: no defect; both bounds and the parenthetical sharp
   maximum on the proof page are correct.
7. **(v) Haar defect by explicit preimage balls and T-invariance.** For
   every ball b + 2^j Z_2 (j ≤ 10), C^{-1}B = 2B ∪ (B−1)/3 with masses
   2^{-(j+1)} and 2^{-j}, disjoint (even/odd), present iff b even; ratio
   exactly 3/2 or 1/2; forward count at the minimal modulus k = j+1
   agrees. T^{-1}B = 2B ∪ (2B−1)/3, each of mass 2^{-(j+1)}: Haar is
   T-invariant on every ball. Outcome: no defect.
8. **Conjugacy invariant not tested by the author: periodic points.**
   Solved the affine cycle equations for every cyclic no-11 word of
   length n ≤ 12, kept the solutions lying in Z_2 (odd denominator; e.g.
   4/5 → 2/5 → 1/5 → 8/5 → 4/5 is a 4-cycle of C in Z_2), verified their
   2-adic parity words and periodicity, and counted: #Fix(C^n) = Lucas(n)
   = `trace([[1,1],[1,0]]^n)` = #Fix(σ^n) on Sigma_GM for all n ≤ 12.
   Outcome: no defect.
9. **Leak audit of every consequence sentence (2-adic conjugacy item).**
   Read each "hence/so/consequently" on the statement, Conventions and
   Scope text against the pointwise-integer prohibition. Outcome: no
   sentence asserts anything about an integer orbit; one interpretive
   phrase is noted in Finding 1.
10. **Planted controls against the author harness** (seven mutants, each
    run `--quick`): wrong stationary vector (1/2,1/2) → exit 1, Markov
    leg fails; substitution 1 → 01 → exit 1, three legs fail; Haar
    defect expectation swapped → exit 1; odd-preimage parity predicate
    inverted → exit 1; C replaced by T inside the C-itinerary → exit 1,
    itinerary leg fails; nonatomicity bound tightened to
    (1/2)^{ceil(m/2)} → exit 1; C-parity words substituted for T-parity
    words in the Terras leg → exit 1 (only F(k+2) < 2^k distinct words).
    Outcome: every author leg has a failing input; none is decoration.

## (a) Restatement

Work in Z_2 with C(x) = x/2 on 2Z_2 and 3x+1 on 1+2Z_2, T(x) = x/2 on 2Z_2
and (3x+1)/2 on 1+2Z_2; both are continuous. Sigma_GM is the closed
shift-invariant set of 0/1 sequences with no two adjacent 1s;
pi(x) = (C^k(x) mod 2)_{k≥0}, Q(x) = (T^i(x) mod 2)_{i≥0}.

(i) C is continuous and onto Z_2. For every even y the fibre C^{-1}(y) is
exactly {2y, (y−1)/3} with (y−1)/3 odd; for every odd y it is exactly
{2y}. (ii) For every k ≥ 0 the first k T-parities of x are a function of
x mod 2^k, and that function is a bijection from the 2^k residues onto
{0,1}^k; therefore Q is a homeomorphism Z_2 → {0,1}^N with Q∘T = σ∘Q, and
Q_*(Haar) is the (1/2,1/2)-Bernoulli measure. (iii) psi: {0,1}^N → Sigma_GM,
0 ↦ 0, 1 ↦ 10 (concatenated), is a homeomorphism, and pi = psi∘Q; so pi is
a homeomorphism Z_2 → Sigma_GM with pi∘C = σ∘pi. (iv) In Sigma_GM, s has
σ-preimages 0s and 1s when s_0 = 0 and only 0s when s_0 = 1; through pi
this is exactly (i)'s two-over-evens, one-over-odds. (v) The stationary
Markov measure mu_M with initial vector (2/3,1/3) on (0,1) and transitions
P(0→0) = P(0→1) = 1/2, P(1→0) = 1 is σ-invariant; nu := mu_M∘pi is a
C-invariant Borel probability on Z_2 with nu(1+2Z_2) = 1/3; nu has no
atoms and nu(Z+) = 0; Haar is T-invariant and not C-invariant, with
Haar(C^{-1}B)/Haar(B) = 3/2 for every ball B ⊆ 2Z_2 and 1/2 for every ball
B ⊆ 1+2Z_2; (v) is quarantined — it yields no statement about any
integer's orbit. Convention: the map is C on Z_2; T is named only in the
factorization pi = psi∘Q.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": **not present.** Clauses (i)–(iv) are
  pointwise for every point of Z_2 and proved so; (v) is explicitly a
  measure statement and stays one.
- induction that presupposes termination: **not present.** The two
  inductions (level k in (ii); T-step index i in (iii)) are on finite
  indices with no termination hypothesis.
- probabilistic or averaging heuristics presented as proofs: **not
  present.** (v)'s measure is constructed exactly; nothing in (i)–(iv)
  uses it.
- circular use of a statement equivalent to the claim: **not present.**
  No premise is cited; the classical input is re-proved on-page from the
  branch algebra.
- exceptional sets dropped from density arguments: **not applicable**
  (no density argument); the only null-set statement, nu(Z+) = 0, is
  proved (countable set, no atoms) and works against, not for, any
  integer conclusion.
- finite verification cited as more than base-case coverage: **not
  present.** The evidence index says the infinite-level statements are
  warranted by the proof and the checks pin finite shadows; the proof is
  complete without the computation.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** The conjugacy is between the actual maps.

Named patterns:

- Model-class transport instead of entailment: **not applicable** (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: **not
  present.** The constants 3/2, 1/2, 2/3, 1/3 and the cylinder bounds are
  derived for every k, j, m symbolically; the evidence's finite ranges are
  not the warrant.
- Extremal claims audited in the claim's own units: **checked, passes.**
  The proof's parenthetical sharp maximum (2/3)(1/2)^{floor(m/2)} and the
  pairing bound were recomputed as exact rationals by a different method
  (DP over last symbol) for m ≤ 24; both hold and the maximum is attained
  at alternating words. (The author's evidence checks only the weaker
  (1/2)^{floor(m/2)}; see Finding 3.)
- Consequence sentences are claim surfaces: **checked, passes.**
  "consequently Q is a homeomorphism …" (proved via towers and
  compactness), "hence pi is a homeomorphism … with pi∘C = σ∘pi" (proved),
  "so nu := … is a C-invariant Borel probability … with nu(odds) = 1/3"
  (proved and recomputed), "so nu is the natural C-reference measure and
  the natural odd-step frequency for C is 1/3, not 1/2" (see Finding 1:
  the mathematical content nu(odds) = 1/3 is proved; "natural" is
  interpretive), "No pointwise claim about integers follows from (v)"
  (true: nu(Z+) = 0 is proved, and no sentence asserts one).
- Carry hypotheses actually used: **not present.** No boundedness or
  realizability hypothesis is used or needed.
- A composition inherits its unproved premises: **not applicable.** There
  is no cited premise; every consumed fact is proved on the page.
- Reproducibility notes are claims: **checked, passes.** The verbatim
  rerun line exits 0 in both modes; timings 0.157 s / 0.646 s against
  the index's ~0.15 s / ~0.8 s; the seven check labels match the code's
  ranges (k ≤ 14, lengths ≤ 14 and ≤ 22, n ≤ 10^4 with 64 steps, k ≤ 12,
  cylinders ≤ 16, j = 6 counted mod 2^10).
- Verifier quotations are claims: **not applicable to the reviewer**; the
  card's standing text is outside my subject.
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **not applicable** (no
  numeric bracketing; exact arithmetic throughout).
- A harness leg with no failing input is decoration: **checked, passes.**
  Seven planted mutants, one per leg, each exit 1 (attack 10).
- A gate that reads caches instead of re-running: **not present.**
  `main.py` recomputes everything from scratch on each run and reads no
  files.

Collatz-specific item, 2-adic conjugacy misuse (true-for-the-shift is not
true-for-the-integers): **passes.** The statement labels (v) "shift-side
only, never pointwise", proves nu(Z+) = 0, and states that no pointwise
integer claim follows; the Scope paragraph repeats the prohibition
downstream. The only phrase that could be read heuristically is noted in
Finding 1 and is not an integer claim.

Neighbouring disciplines: no statistical inference is made (correlated
samples not applicable); each computational check's coverage is stated
honestly in the evidence index and matches the code (evidence contract
respected).

## (c) Weakest steps, re-derived

1. **Passage from level-k bijections to the homeomorphism Q ((ii)).**
   Well-definedness at every level: if x ≡ x′ (mod 2^k) then x ≡ x′
   (mod 2) puts them on one branch, and T(x) − T(x′) is (x−x′)/2 or
   3(x−x′)/2, divisible by 2^{k−1}; induct. Injectivity at level k: equal
   words give one branch and, by level k−1, T(x) ≡ T(x′) (mod 2^{k−1});
   invert the branch (×2, then ×3^{-1} on the odd branch, a unit) to get
   x ≡ x′ (mod 2^k). Coherence: the level-(k+1) residue of w|_{k+1},
   reduced mod 2^k, has word w|_k, so it is the level-k residue of w|_k.
   Hence Q is injective (equal words ⇒ congruent mod every 2^k ⇒ equal),
   surjective (a word's coherent residue tower is a point of Z_2), and
   carries the residue class of level k onto the cylinder of length k,
   which is exactly the clopen-basis correspondence: a homeomorphism. My
   attack 2 exhibits the inverse explicitly through k = 16.
2. **C-time gluing pi = psi∘Q ((iii)).** With t = Q(x) and
   c(i) = i + #{j < i : t_j = 1}: if y = T^i(x) = C^{c(i)}(x) is even, one
   C-step halves it and appends parity 0; if odd, C(y) = 3y+1 is even (mod
   2: y+1), C²(y) = (3y+1)/2 = T(y), and the appended parities are 1 then
   0. So C^{c(i+1)}(x) = T^{i+1}(x) and the itinerary's first c(i+1)
   symbols are psi(t_0…t_i). Since c(i) ≥ i, every prefix of pi(x) is a
   prefix of psi(Q(x)). This is the whole gluing; attack 4 confirms it on
   every class mod 2^k, hence on every 2-adic point at that precision.
3. **Nonatomicity and the exact Markov arithmetic ((v)).** A length-m
   cylinder's mass is π(a_0)·∏ P(a_j, a_{j+1}) over m−1 transitions;
   transitions from 1 carry 1 and cannot be adjacent (that would need a
   factor 11), transitions from 0 carry 1/2. Pairing consecutive
   transitions gives ≤ (2/3)(1/2)^{floor((m−1)/2)} → 0, so every point of
   Sigma_GM, hence (pi is a bijection) every point of Z_2, is nu-null, and
   Z+ is countable. Sharper: the mass is π(a_0)(1/2)^{#zeros among
   a_0…a_{m−2}}; minimizing zeros under no-11 gives (2/3)(1/2)^{floor(m/2)}
   for both a_0 = 0 (0101…) and, when m is even, a_0 = 1 (1010…), matching
   the proof's parenthetical (attack 6). Stationarity: (2/3)(1/2) + (1/3)(1)
   = 2/3 and (2/3)(1/2) = 1/3. σ-invariance on cylinders is
   (πP)(w_0) = π(w_0) factored out of the product; Kolmogorov consistency
   is the row sums 1/2 + 1/2 = 1 and 1 = 1; the extension to a Borel
   probability on the compact Sigma_GM is the standard theorem (attack 6
   verifies both additivities exactly on all cylinders of length ≤ 14).

## (d) Strongest attack

The strongest attack was on clause (v), the only clause a subtle error
could hide in: I tried to break C-invariance or the value nu(odds) = 1/3
by computing nu on every residue class from first principles rather than
trusting the Markov ledger. Because x ∈ r + 2^k Z_2 iff Q(x)|_k is the
class word w, and pi(x) starts with psi(w) iff Q(x)|_k = w (unique
parsing), pi(r + 2^k Z_2) is the single cylinder [psi(w)], of length
k + |w|_1, whose transitions from 0 number exactly k − 1 (every block of
psi ends in 0 and the last symbol is 0). So nu(r + 2^k Z_2) = π(r mod 2)·
(1/2)^{k−1}: (4/3)2^{-k} on even classes, (2/3)2^{-k} on odd classes —
nu has Haar-density 4/3 on evens and 2/3 on odds. That density solves the
Perron–Frobenius equation f(y) = f(2y)/2 + [y even]f((y−1)/3) (4/3 =
2/3 + 2/3; 2/3 = 2/3), reproduces nu(odds) = (2/3)(1/2) = 1/3, gives the
ball bound nu(B) ≤ (4/3)·Haar(B) → 0 (nonatomicity a second way), and
passed exhaustive C-invariance checks by backward preimage enumeration on
every class mod 2^k, k ≤ 10. Had the Markov parameters, the stationary
vector, or the identification of nu(odds) been off by anything, this
closed form would have disagreed with mu_M[psi(w)] somewhere; it agreed
on every class. The attack failed because the claim's (v) is exactly
right; as a by-product it shows nu and Haar are mutually absolutely
continuous with density between 2/3 and 4/3 (a fact the claim does not
assert and I do not certify beyond this report).

A second serious attack on the conjugacy itself — the periodic-point
census (attack 8), which would expose any failure of pi to be a bijection
intertwining C and σ — matched Lucas numbers for all n ≤ 12, including
the non-integer 2-adic cycles the count requires (e.g. 4/5, 2/5, 1/5,
8/5).

## (e) Dependencies

The frozen statement's `depends_on` is `[]`. The proof page cites no
claim id; every consumed fact ((ii)'s classical full-shift conjugacy
included) is proved on the page from the branch formulas, 3 being a
2-adic unit, compactness of Z_2 and {0,1}^N, and the standard Kolmogorov
extension for the Markov measure. `main.py` imports no claim. The
extraction carries no `premises/` folder, consistent with this. The only
standing row supplied is L30's own: `wall | proved | tier 0`
(`standing_rows.md` as of 2026-09-18), which is the subject, not a
premise. There is nothing for (e) to fail on; no tier-0 load-bearing
citation exists. The proof uses nothing beyond what it proves.

## Findings

1. **Interpretive wording in (v)'s last consequence sentence — severity:
   minor; not load-bearing.** "so nu is the natural C-reference measure
   and the natural odd-step frequency for C is 1/3, not 1/2." The word
   "natural" is not a mathematical predicate, and "odd-step frequency for
   C" could be misread as a statement about orbits. The provable content
   is nu(1+2Z_2) = 1/3 (proved and recomputed) and, if one wants a
   precise sense of "natural", that nu is the C-invariant probability
   absolutely continuous with respect to Haar (my closed form gives the
   density; uniqueness would follow from ergodicity of the irreducible
   aperiodic chain, which the page does not claim and I do not certify).
   The very next sentence and the Scope paragraph forbid the pointwise
   reading, so this is a wording note under the 2-adic conjugacy item, not
   a leak. Suggested tightening: "nu is the C-invariant measure obtained
   from mu_M, with nu(odds) = 1/3, against which pointwise odd-step
   frequencies are measured."
2. **T-invariance of Haar is asserted in (v) but not explicitly derived on
   the proof page — severity: minor; not load-bearing for (i)–(iv) or the
   rest of (v).** The proof of (v) proves only the C-defect. T-invariance
   follows in one line from (ii): Haar = (Q^{-1})_*Bernoulli, Bernoulli is
   σ-invariant (σ^{-1}[w] = [0w] ∪ [1w] has mass 2·2^{-(k+1)} = 2^{-k}),
   and Q∘T = σ∘Q; or directly, T^{-1}(b + 2^j Z_2) = 2B ∪ (2B−1)/3, two
   disjoint balls of mass 2^{-(j+1)} each (attack 7 verifies this on every
   ball, j ≤ 10). All ingredients are on the page; the deduction sentence
   is missing. Not an unproved step in substance.
3. **Evidence coverage of the nonatomicity bound is weaker than the proof's
   — severity: note; not a defect.** `main.py` checks mu[w] ≤
   (1/2)^{floor(m/2)}, which is implied by the proof's pairing bound
   (2/3)(1/2)^{floor((m−1)/2)} only for m ≥ 2 and by the sharp maximum
   (2/3)(1/2)^{floor(m/2)} always; neither bound stated on the proof page,
   nor the parenthetical claim that the maximum is attained at alternating
   words, is exercised by the author's evidence. My leg F checks all
   three exactly (m ≤ 24 for the maximum, m ≤ 16 exhaustive for the pairing
   bound) and they hold.
4. **Evidence exercises only positive integers — severity: note; not a
   defect.** The `tools` maps raise on n ≤ 0, so the Terras and itinerary
   legs never touch negative or non-integer 2-adic points, while the claim
   is about all of Z_2. The proofs are algebraic and cover Z_2; my leg D
   covers every residue class mod 2^k (k ≤ 14), which at finite precision
   is every 2-adic point, and legs B/H cover explicit non-integer points
   (−1/3, 1/3, 4/5, …). The well-definedness probe in check 1 is also a
   sparse sample (stride 257 at k = 14 only); the proof carries the
   general statement.

No finding is load-bearing. No counterexample, unproved load-bearing step,
or checklist failure was found.

## Dependency standing read

From `standing_rows.md` as of 2026-09-18: `L30 | golden mean conjugacy |
wall | proved | 0`. No premise rows exist because the statement and proof
consume no claim. Nothing is pending; the verdict does not depend on any
other claim's tier, so the current and prospective readings coincide.

## Verdict

**refutation-failed.** The frozen statement of L30 as of 2026-09-18 —
clauses (i)–(v) with the bracketed map convention, the Conventions
paragraph and the Scope paragraph — survived every attack above. The
on-page proof is complete for every load-bearing step (Finding 2 is a
missing one-line deduction whose ingredients are on the page); the author
evidence reruns green in both modes and every leg has a failing input;
the independent leg reproduces every quantitative statement by
structurally different routes and adds two conjugacy invariants (the
closed-form density of nu and the Lucas-number periodic census) that the
claim's truth requires and that hold.

## Limitations

- I did not read the L30 card body beyond the extracted statement,
  Conventions and Scope paragraphs, so I cannot speak to its Standing,
  History or Roadmap text or the front-matter tier; those are outside the
  subject by contract.
- My independent checks are finite (k ≤ 16 for the inverse Terras map,
  k ≤ 14 for the itinerary identity over all classes, k ≤ 12 for the
  nu closed form, j ≤ 10 for the Haar defect, m ≤ 24 for the cylinder
  maximum, n ≤ 12 for periodic points). The infinite statements rest on
  the re-derivations in (c), which I judge complete, not on the
  computation.
- The Kolmogorov extension of the cylinder weights to a Borel probability
  on Sigma_GM is taken as the standard theorem; the page invokes it
  implicitly ("cylinders generate the Borel sigma-algebra") without naming
  it.
- The "natural" phrase in Finding 1 is judged on wording; I did not
  certify the ergodicity/uniqueness statement that would make "natural"
  precise, since the claim does not assert it.
- The extraction carries no `premises/` folder; I relied on the
  statement's empty `depends_on`, the absence of any claim id in the proof
  and evidence, and the assignment's statement that the proof cites no
  claim. If a consumed claim exists that none of these surfaces name, it
  is not visible from the read set.

## Independence

- **Reviewer:** fresh-context session, Claude Fable 5.1. Not the author of
  L30, not a collaborator on it, and this session had built on nothing
  from the corpus before receiving the assignment.
- **Allowed material actually read:** the five files of the extraction
  folder; `wiki/verification.md` (whole), `wiki/anatomy.md` "Tiers" and
  "Collatz-specific" sections plus its heading list; the six `tools/`
  files named in the subject block. Git commands run in the read-only
  worktree: `git rev-parse HEAD`, `git status --short`,
  `git diff --stat` of the four L30 paths and `tools/` against the tree
  of 2026-09-18 (empty output), and `git show` of each of those paths as
  it stood on that date piped to `diff` for the proof, `evidence/main.py`
  and `evidence/_index.md` (no output beyond my own "matches" echo). The
  `git diff --stat` named the card `_index.md` path but displayed no
  bytes of it.
- **Frozen subject unchanged:** the worktree held the repository as it
  stood on 2026-09-18; the extracted proof and evidence files are
  byte-identical to the committed files of that date; `tools/` has no
  diff against that tree.
- **No messages** were received from or sent to any other agent or
  session; **no delegation**; no tree search; no interactive commands;
  nothing was written outside
  the review's own scratch folder (this report and its work folder).
- **Exposure:** the only material beyond the commissioned read set was
  the assignment text itself (which summarized the claim and named attack
  surfaces) and the two law sections of `wiki/anatomy.md` outside "Tiers"
  named above; no claim, research, review or grade content reached this
  context.
