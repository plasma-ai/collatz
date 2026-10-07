---
name: theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/report
title: L63 second refutation review
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of L63 by a
  fresh-context reviewer (Opus 5.5), blind to earlier cycles. Attacks: the
  identity, the packing cap and its log form re-derived by another route, the
  cap's sharpness, every consequence sentence, the mirror boundary, and integer
  legs over all starts up to 20000. Verdict: refutation-failed; two minor
  findings, both outside the statement field and the proof.
tags: []
sources: []
created: 2026-10-07T21:28:13Z
updated: 2026-10-07T21:28:13Z
---

# L63 second refutation review

***

## Subject

- **Reviewer.** A fresh-context reviewer session (model: Opus 5.5), not the
  author of L63 and not a collaborator on it, given only its assignment. It
  holds no grading role for this report.
- **Frozen subject, frozen 2026-10-07.** The `statement:` field of
  `wiki/theory/wall/drift/L63_quantified_drift_floor/_index.md` with its
  Conventions and Scope paragraphs;
  `wiki/theory/wall/drift/L63_quantified_drift_floor/_proof.md`; the evidence
  program `wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/main.py`;
  premises consumed: none; library sources: none. Read through the
  commissioner's extraction of exactly this cut,
  `tmp/review_L63/subject.md`. Examined 2026-10-07 (UTC).
- **Claim scope and convention.** The whole statement, clauses (i) to (v), for
  the charter map C (n/2 on even n, 3n + 1 on odd n; the definition in
  `tools/core/maps.py`), with step counts and discrepancies taken C-side and
  natural logarithms as exact reals; clause (v) concerns the mirror map
  (3n - 1 on odd n, n/2 on even n).
- **Independent code.**
  `wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/check.py`,
  stdlib only, importing nothing from the author's program or the corpus
  tools. Rerun from the repository root with
  `uv run --no-sync python wiki/theory/wall/drift/L63_quantified_drift_floor/evidence/verify/refutation_review_2/check.py`
  (about 8 s; `--quick` takes under 1 s); it exits 0 iff every leg passes. The
  output of the full run on 2026-10-07 is kept beside it as `output.txt` for
  reading only; the verdict rests on re-execution, not on that file.

## Independence

- **Separation from authorship.** The reviewer did not write, edit or discuss
  L63 or its evidence before this assignment, and received no author
  explanation, plan or prior verdict.
- **Material read.** The assignment; `tmp/review_L63/subject.md` whole;
  `_proof.md` (compared with the extraction: identical apart from one trailing
  blank line); `evidence/main.py` whole; `docs/verification.md` whole;
  `docs/anatomy.md` section "Tiers"; `tools/core/maps.py` (the charter map
  definition that the statement names); and, for part (e), the header of
  `wiki/standing.md` and its rows for L10, L29, L31 and L44, the claims the
  subject names as terrain. The repository's agent instruction files were
  loaded by the environment; they hold no L63 content.
- **Not read.** The card file `_index.md` (its statement field was read only
  through the extraction), `evidence/_index.md`, anything under
  `evidence/verify/` other than this record folder, the L63 rows of
  `wiki/standing.md` and `wiki/lemmas.md`, the statement fields of L10, L29,
  L31 and L44, and every earlier review or grade. No broad search was run.
- **Subject unchanged.** No file of the subject was modified. The reviewer
  wrote only `check.py` and `output.txt` in this record folder, and a draft
  of this report outside the repository.
- **Exposure.** A directory listing of `evidence/verify/` showed the file name
  `_index.md` and the folder name `refutation_review` (an earlier cycle);
  neither was opened. No excluded communication was received. No exposure
  bears on any attack or verdict here.

## (a) Restatement

Fix a start n_0 >= 1 and its C-orbit (n_j). For a cut p >= 0, let k_p be the
number of odd steps (j < p with n_j odd) and e_p = p - k_p the number of
halvings. Put alpha = log 2 / log 6, D_p = k_p - alpha p,
M_p = 3^{k_p} / 2^{e_p}, and P_p the exact rational product of
1 + 1/(3 n_j) over the odd steps j < p (P_p = 1 when k_p = 0), with
E_p = log P_p.

- **(i)** On every positive orbit and at every p, n_p = n_0 M_p P_p exactly,
  and M_p = 6^{D_p}. Since n_p >= 1, M_p >= 1/(n_0 P_p), that is
  D_p >= -(log n_0 + E_p) / log 6.
- **(ii)** For any p at which the odd-step values n_j (j < p, n_j odd) are
  pairwise distinct (true at every p when the orbit never repeats a value, in
  particular when it diverges): P_p <= C(k_p), the product of
  1 + 1/(3(2i - 1)) for i = 1..k_p; and E_p <= 1/2 + (1/6) log k_p when
  k_p >= 1, E_p = 0 when k_p = 0.
- **(iii)** For such p with k_p >= 1,
  k_p >= alpha p - (log n_0 + 1/2 + (1/6) log k_p) / log 6, so
  k_p / p >= alpha - O(log p / p) with the displayed n_0-dependent constants;
  letting p grow gives liminf k_p / p >= alpha.
- **(iv)** For such p, D_p >= -(log n_0 + 1/2 + (1/6) log k_p) / log 6 when
  k_p >= 1, and D_p >= -(log n_0) / log 6 when k_p = 0. Hence no divergent
  positive orbit follows a parity word whose prefix discrepancy decays
  linearly. In particular (100)^inf, whose prefix discrepancy is
  D_{3m} = m(1 - 3 alpha) < 0 (certificate 8 > 6), has every finite prefix
  realized by positive integers but is the itinerary of no divergent positive
  orbit.
- **(v)** For the mirror map, the same telescope gives n_p = n_0 M_p P_p^-
  with P_p^- the product of 1 - 1/(3 n_j) over odd steps; P_p^- <= 1 always,
  with P_p^- < 1 exactly when k_p >= 1. So M_p >= 1/(n_0 P_p^-) >= 1/n_0,
  the second inequality strict once k_p >= 1, and the bound 1/n_0 is attained
  (the orbit of 8: M_3 = 1/8). The 3n + 1 system can fall below 1/n_0 only
  by the budget of (ii) on distinct-value windows; the mirror cannot fall
  below it.

The card body adds: (i) needs no divergence hypothesis; (ii) to (iv) consume
only distinctness and so hold for every non-eventually-periodic positive
orbit; the squeeze is a lower bound only; (100)^inf is the itinerary of
n_0 = 1, and n_0 = 2^25 + 1 follows (100)^12 exactly; the cap is floored at
the smallest odd integers and nothing finer is claimed.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all": not present.** Every quantifier is over
  every positive orbit, or every cut p meeting an explicit window hypothesis.
  No density or measure statement is upgraded.
- **Induction that presupposes termination: not present.** (i) multiplies p
  exact one-step identities over a finite window; nothing assumes the orbit
  reaches 1 or any cycle.
- **Probabilistic or averaging heuristics as proofs: not present.** All
  arguments are deterministic inequalities.
- **Circular use of an equivalent statement: not present.** The liminf density
  edge is derived from (i) and (ii), not assumed; the L31 mention is a pointer
  to the result derived. The exclusion of divergent (100)^inf realizations
  uses only the floor and the cap.
- **Exceptional sets dropped from density arguments: not present.** (iii) is
  stated for k_p >= 1; the k_p = 0 cuts are covered in (iv) by the bound with
  E_p = 0 (and directly: k_p = 0 forces 2^p | n_0, so 2^p <= n_0). The n_0
  dependence of the error term is displayed, not dropped.
- **Finite verification cited as more than base-case coverage: not present in
  the statement or the proof.** Every clause has a complete general argument.
  The proof's phrase "machine-checked termwise (see the evidence)" refers to a
  check of a <= 10^4 only, but the inequality is proved for all a by the
  one-line termwise comparison, so nothing rests on the finite range. One
  overreach of this kind sits in the evidence program's prose: finding F1.
- **Convergence of a relaxed or averaged system for the actual objects: not
  present.** The integer orbits are the objects throughout; word germs are
  kept separate from integer orbits (see the 2-adic item below).

Named patterns:

- **Model-class transport instead of entailment: inapplicable.** No axiom
  system or certificate class is classified.
- **Uniformity over an infinite family from finitely many instances: pass for
  the statement and proof; fails in evidence prose (F1).** The cap and its log
  form are proved for every k_p; the constants of (iii) and (iv) depend on n_0
  and the display shows that dependence. The evidence docstring's
  "the unconditional cap is unimprovable" rests on the single instance k = 3.
- **Extremal claims audited in the claim's own units: pass for the statement
  and proof; F1 in evidence prose.** Computed in the claim's units as exact
  rationals: the orbit of 3 gives P_8 = C(3) = 128/81 at odd values
  {3, 5, 1}; the mirror orbit of 8 gives M_3 = 1/8 = 1/n_0 with k_3 = 0. The
  proof's "equality exactly when the odd values are the k_p smallest odd
  integers" is right (the map m -> 1 + 1/(3m) is strictly decreasing). The
  equality set itself was computed: equality P_p = C(k_p) occurs only for
  k_p in {1, 3} (proof in (d)), and for k_p = 2 the largest realized value is
  64/45 < C(2) = 40/27.
- **Consequence sentences are claim surfaces: pass, each attacked
  separately.** "Hence M_p >= 1/(n_0 P_p)": from n_p >= 1. "Hence k_p/p >=
  alpha - O(log p / p)" at every p: at p = 1 the term log p vanishes, but then
  k_1 = 1 (k_p >= 1 is required) and 1 > alpha, and for p >= 2 log p >= log 2
  absorbs the constants, so the bound holds at every admissible p with an
  n_0-dependent constant. "Deriving the liminf edge": the error tends to 0.
  "Consequently no divergent positive orbit realizes a word whose prefix
  discrepancy decays linearly": re-derived in (c), also under the weaker
  reading where the decay holds along a subsequence only. "(100)^inf ... is
  the itinerary of no divergent positive orbit": follows, and is also
  confirmed directly, since that word maps n to (3n + 1)/4 < n for n > 1.
  "Realized by positive integers at every finite depth": n_0 = 1 realizes all
  of it, and n_0 = 1 + 2^{2m+1} realizes (100)^m (leg E checks m <= 300;
  2^25 + 1 is m = 12 and first leaves the word at step 38, so "exactly" is
  right). "The -1 system cannot dip at all": P_p^- <= 1. Scope "(ii)-(iv)
  hold verbatim for any non-eventually-periodic positive orbit": such an orbit
  repeats no value. Scope "nothing bounds D_p from above": literally false,
  finding F2.
- **Carry hypotheses actually used: pass.** The only hypothesis (ii) to (iv)
  use is pairwise distinctness of the window's odd-step values, and each
  clause carries it ("on such an orbit"). Whether "such an orbit" is read as
  the per-window hypothesis or as an orbit repeating no value, the conclusion
  at p uses only the window-p hypothesis, so both readings are proved. The
  cap provably fails without it (leg G: the 1-4-2 cycle at p = 9).
- **A composition inherits its unproved premises: pass.** The proof leans on
  three outside facts, each re-derived here: M_p = 6^{D_p} (6^alpha = 2, so
  6^{D_p} = 6^{k_p} / 2^{k_p + e_p} = 3^{k_p} / 2^{e_p}); a positive orbit
  that repeats a value is eventually periodic, and a divergent orbit is
  unbounded, so it repeats no value; and H_m <= 1 + log m, replaced in (c) by
  a direct integral comparison that does not need it.
- **Reproducibility notes are claims: pass.** `evidence/main.py` was rerun
  verbatim on 2026-10-07: default (full) mode prints 41 `[ok]` lines and
  "ALL CHECKS PASS (41 checks)" in 1.3 s; `--quick` prints 30 checks in
  0.17 s. Its stated runtimes (about 2 s and 0.1 s) and starts (27, 703, and
  in full mode 871 and 63728127) match.
- **Verifier quotations are claims: inapplicable to the reviewer.** The
  subject quotes no verifier; the card's standing text is outside the subject
  and is the grader's check.
- **Verdict words spelled in full: pass.** This report writes
  refutation-failed in full.
- **Certified-bracket functions fail loudly: pass.** The only numeric bound in
  the author's program is LB(e^3), the cube of the exact partial sum of
  1/i! for i <= 12, a strict lower bound of e^3 with no iteration cap; hand
  check: the partial sum is 2.71828182... and its cube 20.0855..., below e^3.
  Every comparison uses it on the safe side (a check passing with LB(e^3)
  implies the true inequality).
- **A harness leg with no failing input is decoration: pass, with notes.** For
  each author leg a failing input exists: the identity fails on corrupted
  valuation data (the author's leg 7); the cap and the headline shape fail on
  cycle windows with repeated odd values; the density certificate fails on
  the orbit of 1 at p = 9 (leg G here); the mirror legs fail for 3n + 1. The
  odd-harmonic leg checks an inequality proved for all a, and the "8 > 6"
  leg is a constant certificate; neither carries the proof. The tightness leg
  checks one instance, which is all the proof claims.
- **A gate that reads caches instead of re-running: pass.** Both programs
  recompute every quantity; neither reads stored output.

Collatz-specific:

- **2-adic conjugacy misuse: not present.** The claim keeps word-germ
  realizability (a statement about residue classes of finite prefixes) apart
  from integer orbits: it states that every finite prefix of (100)^inf is
  realized and excludes only divergent integer realizations, by an argument
  on the integer orbit itself.

The neighbouring disciplines: no statistical inference is made, so correlated
samples do not arise; each evidence leg's coverage is a finite illustration
of a clause with a complete proof, and the program says so.

## (c) Weakest steps, re-derived

1. **The packing cap and its log form (ii).** Sort the window's k = k_p
   distinct odd values as m_1 < ... < m_k. The odd positive integers below
   2i - 1 number i - 1, so m_i >= 2i - 1. Since f(m) = 1 + 1/(3m) decreases,
   P_p = prod f(m_i) <= prod f(2i - 1) = C(k). For the log form, use
   log(1 + x) <= x: E_p <= (1/3) S_k, S_k = sum 1/(2i - 1). By a route
   different from the proof's: for i >= 2, 1/(2x - 1) >= 1/(2i - 1) on
   [i - 1, i], so sum_{i=2..k} 1/(2i - 1) <= integral from 1 to k of
   dx/(2x - 1) = (1/2) log(2k - 1). Hence S_k <= 1 + (1/2) log(2k - 1) and
   E_p <= 1/3 + (1/6) log 2 + (1/6) log k < 0.449 + (1/6) log k, which is
   inside the claimed 1/2 + (1/6) log k for every k >= 1 (k = 1 directly:
   log(4/3) = 0.288). This route does not use H_m <= 1 + log m. Leg C
   confirms log C(k) <= 1/2 + (1/6) log k for all k <= 10^5 with smallest
   margin 0.212 at k = 1; leg B confirms the matching lemma and the cap in
   exact integer form on 1,914,634 distinct-value windows.
2. **The crash consequence of (iv).** Let an orbit be divergent. It is
   unbounded, so it never repeats a value (a repeat makes it eventually
   periodic, hence bounded), so every window has distinct odd values and (iv)
   gives D_p >= -(log n_0 + 1/2 + (1/6) log p) / log 6 for every p (with
   k_p <= p, and the k_p = 0 form otherwise). If its parity word had
   D_p <= -c p for some c > 0 at infinitely many p, the two bounds would
   conflict once c p log 6 > log n_0 + 1/2 + (1/6) log p. For (100)^inf at
   p = 3m, k = m, so D_{3m} = m(1 - 3 alpha), and 1 - 3 alpha < 0 because
   3 log 2 > log 6, that is 8 > 6. So no divergent orbit follows it. Germs:
   if n is congruent to 1 mod 2^s with s >= 3, then n is odd, 3n + 1 is
   divisible by 4, and (3n + 1)/4 = 1 + 3(n - 1)/4 is congruent to 1 mod
   2^{s-2}; so n_0 = 1 + 2^{2m+1} follows (100)^m. Leg D checks the (iii)
   and (iv) display in the stronger integer form
   20 k 3^{6k} n_0^6 >= 2^{6e} (20 < e^3) on every distinct-value window
   with k_p >= 1, and n_0 >= 2^{e_p} at k_p = 0, for all starts up to 20000.
3. **Identity (i) and the mirror (v).** Each odd step is
   n_{j+1} = 3 n_j (1 + 1/(3 n_j)) and each even step halves, so the product
   over p steps is n_p = n_0 3^{k_p} 2^{-e_p} P_p, exact over the rationals
   (leg A checks the integer form n_p 2^{e_p} prod n_j = n_0 prod(3 n_j + 1)
   at 1,914,634 cuts). Under 3n - 1 the factor is 1 - 1/(3 n_j), which lies
   in [2/3, 1) for n_j >= 1, so 0 < P_p^- <= 1, with equality iff k_p = 0.
   Then M_p = n_p / (n_0 P_p^-) >= 1/(n_0 P_p^-) >= 1/n_0. The second
   inequality is strict iff k_p >= 1; the first is equality iff n_p = 1. So
   M_p = 1/n_0 exactly when k_p = 0 and n_p = 1, that is n_0 = 2^p; leg F
   finds exactly these 15 equality cuts among all n_0 <= 20000, p <= 200, the
   orbit of 8 at p = 3 among them.

## (d) Strongest attack

The strongest attack aimed at the cap (ii), the only place where the claim
goes beyond algebra, and at the sharpness language around it.

First, against the bound itself: a window could carry a large P_p only by
packing many small odd values. The matching lemma makes this impossible to
exceed C(k_p), and repeated values are the only way past it (the 1-4-2 cycle
at p = 9 has P = 64/27 > C(3) = 128/81, leg G), which the hypothesis excludes.
An exhaustive integer check over every distinct-value window of every start up
to 20000 found no violation. The attack on the log form at the small-k edge,
where the proof's log(k - 1) degenerates, also failed: k = 1 gives 0.288 and
k = 2 gives log(40/27) = 0.393, against 0.5 and 0.616.

Second, against sharpness: the statement claims no sharpness ("nothing finer is
claimed"), and the proof claims only that equality holds exactly when the odd
values are the k_p smallest odd integers, attained at the orbit of 3. Both
survive. The evidence program's docstring goes further and calls the cap
"unimprovable". That fails for every k_p outside {1, 3}. Equality needs the
odd values {1, 3, ..., 2k - 1}. For k >= 2 this set contains 1 and 3. The
value 3 has only even C-preimages (3n + 1 = 3 has no integer solution), so a
window containing 3 starts inside the orbit of 3 * 2^a, whose odd values are
3, 5, 1 only; hence k = 2 is impossible ({1, 3} misses 5), and k >= 4 is
impossible (7 is not among them). For k = 2 the largest realized value is
exactly 64/45: if 1 is among the two values it comes last, so the other value
b satisfies 3b + 1 = 2^s, the best being b = 5, giving (16/15)(4/3) = 64/45;
otherwise both values are at least 3 and distinct, giving at most
(10/9)(16/15) = 32/27. Both are below C(2) = 40/27. Leg B reproduces both
facts on all starts up to 20000. This defeats a sentence of the evidence
prose, not the statement or the proof (finding F1).

Third, against the -1 floor: an attempt to find a mirror cut with
n_0 3^{k_p} < 2^{e_p}, or equality with k_p >= 1, over all n_0 <= 20000 and
p <= 200, including orbits that enter the mirror's cycles. None exists, as the
proof in (c) predicts.

## (e) Dependencies

The premises consumed by the frozen statement and proof, derived again from
the frozen bytes: **none**, agreeing with the commissioner's list. No ledger
row is consumed. The named claims are terrain pointers, each handled without
relying on its assertions:

- **L44** (standing read at filing: proved, tier 0) is cited for
  M_p = 6^{D_p}. That identity is part of the statement's own definitions and
  follows in one line from 6^alpha = 2 (see (b), composition item). It is
  definitional material, well defined without L44, so it is not an (e)
  citation. The proof would be cleaner with that line in place of the
  citation.
- **L29** (proved, tier 1) is cited for "a positive orbit that repeats a value
  is eventually periodic". This is immediate for a deterministic map and was
  re-derived in (c).
- **L31** (proved, tier 1) is the liminf edge that (iii) derives; it is a
  target, not a premise.
- **L10** (proved, tier 1) is named as an improvement the claim does not use.
- The classical bound H_m <= 1 + log m is not a ledger row; (c) gives a route
  that avoids it.

Dependency reading used: `wiki/standing.md` as it stood on 2026-10-07 at
filing. With no consumed rows, (e) is satisfied. If a grader instead ruled
L44 consumed, its tier-0 standing would fail (e); this report's reading is
that the in-statement definition and the one-line derivation remove it.

## Findings

- **F1 (minor; evidence program prose; extremal overreach).** The docstring of
  `evidence/main.py`, item 2, says the orbit of 3 attaining C(3) means "the
  unconditional cap is unimprovable". As a statement about the cap function
  k -> C(k) this is false: equality P_p = C(k_p) is possible only at
  k_p = 1 and k_p = 3, and for k_p = 2 the largest realized value is
  64/45 < C(2) = 40/27 (argument in (d), leg B). Repair: say the cap is
  attained at k_p = 3 (and k_p = 1), so no smaller value works there. Nothing
  in the statement or proof uses this sentence.
- **F2 (minor; Scope paragraph wording).** The Scope paragraph says "nothing
  bounds D_p from above". Read literally this is false: on every C-orbit an
  odd step is always followed by a halving, so k_p <= (p + 1)/2 and
  D_p <= (1/2 - alpha) p + 1/2. The intended sense, that this claim gives no
  upper bound, should be stated as such ("and the claim gives no upper bound
  on D_p"). The statement field does not contain the sentence.

Advisory notes, not findings: the proof's phrase "machine-checked termwise"
overstates a finite check of a fully proved inequality; and the Conventions
claim that every inequality carries a rational or integer certificate form is
loose for the cited classical bound H_m <= 1 + log m, which the evidence
correctly leaves unchecked. Neither affects any clause.

## Verdict

**refutation-failed.** Clauses (i) to (v) of the frozen statement, with its
convention, survive every attack, and the proof is complete once its three
outside facts are supplied as above. The two findings lie outside the
statement field and the proof (the evidence program's docstring and the Scope
paragraph) and can be corrected without changing the reviewed statement.
