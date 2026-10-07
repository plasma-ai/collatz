---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/report
title: L289 refutation review 2
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of L289 by a
  fresh-context reviewer (Claude Opus 5.5). Attacks: closed forms proved for
  all k by generating functions, the valuation induction, sharpness, the
  operator band and identity, and every consequence sentence. The core
  mathematics survives, but the sentence "no finite set of Mahler coefficients
  constrains" the level is false. Verdict: refuted-as-stated.
tags: []
sources: []
created: 2026-10-07T23:03:58Z
updated: 2026-10-07T23:25:17Z
---

# L289 refutation review 2

***

## Subject

- **Reviewer.** Independent reviewer, a fresh-context session of Claude Opus
  5.5. The reviewer is not the author of L289, did not help construct it, and
  had no prior context on it. The review was commissioned as a single-claim,
  fresh blind cycle on a repaired statement; no earlier cycle's attacks were
  supplied.
- **Frozen subject (2026-10-07).** The `statement:` field, with its
  Conventions and Scope paragraphs, of
  `wiki/theory/wall/foundations/L289_exact_mahler_data/_index.md`; the proof
  `wiki/theory/wall/foundations/L289_exact_mahler_data/_proof.md`; the
  evidence program
  `wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`; the
  statement field and standing row of the one consumed premise, L30. No
  library sources. Read through the commissioner's extraction of that cut.
- **Claim scope and convention.** Statements (1)-(4) about Mahler
  coefficients of continuous functions Z_2 -> Q_2, with C the charter map on
  Z_2 (x/2 on 2Z_2, 3x + 1 on 1 + 2Z_2, so C(0) = 0). Mahler's and Kummer's
  theorems are cited background. The page makes no claim about which integers
  an orbit visits.
- **Code.** `review_legs.py` in this folder: standard library only, exact
  integers and Fractions, five legs (A-E) described in its docstring. Rerun
  from the repository root with
  `python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/review_legs.py`;
  it exits 0 iff every leg prints `[ok]` (about 0.8 s). The reviewer's run is
  kept as `review_legs_output.txt` beside it. The author's program was also
  rerun, as
  `PYTHONPATH=. python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`
  from the repository root: 24 checks, all pass, exit 0.

## Independence

- **Separation.** The reviewer was given only the assignment. No author
  plans, notes, earlier reviews or grades were received.
- **Read.** The extraction of the frozen subject; `docs/verification.md`
  whole; `docs/anatomy.md` section "Tiers"; the evidence program
  `evidence/main.py`; the docstring of `collatz_c` in `tools/core/maps.py` and
  the opening of `tools/README.md`, to confirm the shared map definition; the
  L30 rows of `wiki/standing.md` and `wiki/lemmas.md`, and the header of
  `wiki/standing.md`.
- **Not read.** The L289 card `_index.md` itself, `evidence/_index.md`, and
  everything under `evidence/verify/` other than this folder. A directory
  listing of `evidence/verify/` showed the names of two entries there (an
  `_index.md` and a folder `refutation_review`). Their contents were not
  opened. A one-line search of `wiki/standing.md` printed only the first 20
  characters of the L289 row (its id and part of its name), not its status or
  tier.
- **Subject unchanged.** The reviewer edited no subject path. Writes went
  only to this record folder and to ignored `tmp/review_L289/`. Running
  `uv run` once created the git-ignored `.venv/` in the worktree. That touches
  no subject path.
- **Exposure.** None beyond the two entry names above. They carry no
  mathematical content, and no attack depended on them.

## (a) Restatement

C is the charter map on Z_2; it is continuous because each branch is affine on
a clopen residue class. Every continuous f : Z_2 -> Q_2 has a unique Mahler
expansion f = sum_k c_k(f) binom(x, k). The coefficients tend to 0 and equal
the k-th forward difference of f at 0.

1. pi_1, the indicator of the odd 2-adic integers, has c_0 = 0 and
   c_k = (-1)^(k-1) 2^(k-1) for every k >= 1. So v_2(c_k) = k - 1 exactly, and
   the decay slope is 1.
2. C(x) = x/2 + (5x/2 + 1) pi_1(x) on all of Z_2. C has c_0 = 0, c_1 = 4 and,
   for every k >= 2, c_k = (-1)^(k-1) 2^(k-3) (5k + 4). Hence
   v_2(c_k) = k - 3 + v_2(5k + 4), and v_2(c_k) = k - 3 at every odd k, so the
   decay slope is exactly 1.
3. For every m >= 1 and 0 <= r < 2^m, the cylinder indicator
   f = 1_{r + 2^m Z_2} has:
   - integer coefficients;
   - generating function T^r (1+T)^(2^m - r - 1) / ((1+T)^(2^m) - T^(2^m));
   - v_2(c_k) >= ceil((k - 2^m + 1)/2^(m-1)) at every nonzero c_k, so the
     tail has slope at least 1/2^(m-1).

   The statement adds two consequence sentences. First, the level of a
   locally constant function is "therefore" an invariant of the coefficient
   tail. Second, "no finite set of Mahler coefficients constrains it". A
   parenthesis says that only the lower bound is proved and load-bearing.
   Exact slope 1/2^(m-1) is proved for m = 1 by (1). For m <= 4 it is
   machine-attested, with equality at >= 140 of the first 200 coefficients of
   the r = 0 cylinder. The general argument is only sketched and is
   load-bearing nowhere. The Scope paragraph says the load-bearing content of
   (3) is the lower bound "together with the realization that natural level-m
   observables attain it". The same paragraph says that sharpness is
   load-bearing nowhere.
4. The operator (Uf)(x) = f(C(x)) acts on coefficients by the integer matrix
   U_{k,m} = sum_{j<=k} (-1)^(k-j) binom(k,j) binom(C(j), m):
   - (4a) Band: U_{k,m} = 0 for m > 3k + 1. So c_0..c_K of f o C depend only
     on c_0..c_{3K+1} of f.
   - (4b) Iterates: c_0..c_K of f o C^n depend only on c_0..c_{g^n(K)} of f,
     where g(K) = 3K + 1 and g^n(K) = 3^n K + (3^n - 1)/2. The statement adds
     the consequence sentence that one C-step triples the window and "no
     finite window is U-stable".
   - (4c) Columns: for each fixed m, U_{k,m} -> 0 as k -> infinity.
   - (4d) Two branches: f o C = (1 - pi_1)(f o h) + pi_1 (f o g), with
     h(x) = x/2 and g(x) = 3x + 1. This rests on two exact binomial transforms,
     one for binom(2y, m) and one for binom(3y + 1, m), as displayed.

**Consumed rows, derived from the frozen bytes.** L30 is cited in the
Conventions paragraph for the 2-adic extension of C and its continuity. L290
appears in the Scope paragraph only as a downstream consumer, so it is not a
premise. The proof cites no ledger row, only Mahler's and Kummer's theorems.
The `[map: ...]` tag names the shared `tools` package, which is not a ledger
row. The derived list is {L30}. It matches the commissioner's list, so no
consumed row was omitted.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all":** not applicable. No density or
  almost-all statement appears.
- **Induction presupposing termination:** pass. The valuation induction in
  (3) is strong induction on k with base k <= 2^m - 1. The (4b) induction
  runs on n. Both are well founded.
- **Probabilistic or averaging heuristics as proofs:** not applicable. None
  are used.
- **Circular use of a statement equivalent to the claim:** pass. The proof
  uses only Mahler, Kummer and exact algebra.
- **Exceptional sets dropped from density arguments:** not applicable.
- **Finite verification cited as more than base-case coverage:** finding F4.
  The statement's parenthesis labels exact slope for m <= 4 correctly, as
  machine-attested and not load-bearing. The Scope paragraph, however, calls
  "the realization that natural level-m observables attain it" load-bearing.
  On the page that realization rests only on m = 1, a finite computation for
  m <= 4, and a sketch. The content is true in general (re-derived in (c)), so
  this is a support gap, not a falsity.
- **Convergence of a relaxed or averaged system standing in for the actual
  objects:** pass. U is the exact coefficient action of composition with C.
  Its rows are finite by (4a), so no truncation stands in for the operator.
- **Collatz-specific: 2-adic conjugacy misuse:** pass. The page states no
  claim about integer orbits, and integers enter only as evaluation points.
  The integrator should note, though, that the false gloss F1 is the sentence
  the Scope paragraph says L290 cites.

Named patterns:

- **Model-class transport instead of entailment:** not applicable. No axiom
  or certificate classes appear.
- **Uniformity over an infinite family from finitely many instances:** the
  lower bound in (3) is proved uniformly in m and r, with explicit constants
  depending on m (pass). Sharpness for all m is the F4 gap.
- **Extremal claims audited in their own units:** pass. The attainment counts
  were recomputed as exact equalities between v_2(c_k) and the ceiling bound,
  in three readings of "the first 200 coefficients" (Leg B). The counts are
  199/149/148/148 for k <= 199, 199/148/145/140 for 2^m <= k <= 200, and
  200/150/149/148 for k <= 200. The claimed ">= 140" holds in every reading.
  The author's program counts over 2^m <= k <= 200 but labels the count "of
  the first 200 coefficients" (finding F6, cosmetic).
- **Consequence sentences are claim surfaces:** failed. F1: the sentence "no
  finite set of Mahler coefficients constrains it" is false. F2: "therefore
  an invariant of the coefficient TAIL" is true, but it does not follow from
  the proved bound and is not proved on the proof page. F3: "no finite window
  is U-stable" is false for the window {c_0} and unproved for the others.
  "Hence" in (2) and "so ... depend only on" in (4a) were attacked separately
  and hold.
- **Carry hypotheses actually used:** pass, with a minor note. (4) needs f
  continuous Z_2 -> Q_2, which the Mahler sentence carries. On (4d), see F5.
- **A composition inherits its unproved premises:** pass. The only consumed
  row, L30, is used for continuity of C, which the statement also proves
  in-line. Mahler's and Kummer's theorems are classical citations.
- **Reproducibility notes are claims:** pass. The author's program reran
  from committed bytes: 24 checks pass, the per-m counts 199, 148, 145, 140
  were reproduced exactly, and the runtime is under a second. Under
  `uv run --no-sync`, a fresh worktree without a synced environment cannot
  import `tools`. That is an environment matter. The evidence index, which
  carries the rerun instructions, is outside this subject.
- **Verifier quotations are claims:** not applicable to the reviewer. The
  card's standing text is outside the subject; the grader checks this.
- **Verdict words spelled in full:** complied with throughout.
- **Certified-bracket functions fail loudly:** not applicable. All
  arithmetic is exact, with no enclosures.
- **A harness leg with no failing input is decoration:** pass. Each author
  leg compares an exact computation with a closed form or count, and a wrong
  closed form, bound, count or band would fail it. This review's legs fail as
  follows:
  - Leg A fails on any wrong closed form.
  - Leg B fails on any coefficient below the bound, or a count below 140.
  - Leg C fails on a nonzero entry outside the band, or on an operator
    mismatch.
  - Leg D fails if C(0) != 0, or if some U_{k,3k+1} with k odd vanishes.
  - Leg E fails on a head-matching function of level below m.
- **A gate that reads caches instead of re-running:** pass. Both programs
  recompute everything, and no cached summary is read.

## (c) Weakest steps re-derived

**1. The valuation induction in (3).** Write M = 2^m and
phi(k) = ceil((k - M + 1) * 2/M). The generating function is the expansion of
sum_j f(j) T^j/(1+T)^(j+1). For the cylinder, set z = T/(1+T). The sum
becomes z^r / ((1+T)(1 - z^M)), which clears to the displayed quotient.
Its denominator is

    D(T) = sum_{i<M} binom(M, i) T^i,

so D(0) = 1 and both D and the numerator have degree M - 1. For k >= M this
gives the recurrence c_k = -sum_{i=1}^{M-1} binom(M, i) c_{k-i}.

For k <= M - 1 the bound holds because phi(k) <= 0 and c_k is an integer.
For k >= M the induction needs m - v_2(i) + phi(k - i) >= phi(k) for each i.
Subadditivity of the ceiling, ceil(a + b) <= ceil(a) + ceil(b), reduces this
to m - v_2(i) >= ceil(2i/M). Since 2i/M < 2, two cases cover all i:

- i <= M/2: v_2(i) <= m - 1, so the left side is at least 1.
- M/2 < i < M: i is not a power of 2, so v_2(i) <= m - 2, and the left side
  is at least 2.

The reviewer checked this inequality exhaustively for m <= 16, and the bound
itself for m <= 6, all r and k <= 400. The coefficients came from iterated
differences, not from the recurrence (Leg B). The step is sound.

**2. Sharpness, which the Scope paragraph calls load-bearing.** A complete
proof for every m and r follows, so F4 is a support gap only. Use the formal
identity

    sum_{j == r (mod M)} z^j = (1/M) sum_{zeta^M = 1} zeta^(-r) / (1 - zeta z).

Each term satisfies (1/(1+T)) / (1 - zeta T/(1+T)) = 1/(1 - (zeta - 1)T).
Therefore

    c_k = (1/M) sum_zeta zeta^(-r) (zeta - 1)^k.

As a check, expanding (zeta - 1)^k gives back the finite-difference formula.
For k >= 1 the zeta = 1 term vanishes. That leaves N = M - 1 distinct values
lambda_zeta = zeta - 1, each with a nonzero weight a_zeta = zeta^(-r)/M.

The vector (c_k, ..., c_{k+N-1}) is an invertible Vandermonde matrix in the
lambda's applied to (a_zeta lambda_zeta^k). Hence, for every k,

    max_{i<N} |c_{k+i}| >= kappa * max_zeta |lambda_zeta|^k,

with kappa > 0 independent of k. The largest |lambda| comes from zeta of exact
order 2^m, where v_2(zeta - 1) = 1/2^(m-1). So every window of N consecutive
indices contains some k' with v_2(c_k') <= k'/2^(m-1) + O_m(1). With the
lower bound, the slope of every level-m cylinder is exactly 1/2^(m-1).

The same argument applies to any Q_2-valued locally constant f of exact
level m. Its weights are the discrete Fourier coefficients of f, and some
weight at a root of order 2^m is nonzero exactly when f is not
2^(m-1)-periodic. So the slope of such an f is exactly 1/2^(m-1).

**3. The consequence sentences of (3).** Two claims are re-derived here.

*Tail invariance (true; F2).* Suppose locally constant f and g agree in c_k
for every k > K. Then f - g is a polynomial of degree <= K that is locally
constant. Such a polynomial is constant on some ball, hence takes one value
at infinitely many integers, hence is constant. So f and g differ by a
constant and have the same level. This argument, or the sharpness of step 2,
is what the "therefore" needs. The proved lower bound alone gives only
level >= 1 - log_2(slope). The proof page contains neither argument.

*Finite heads (false as stated; F1).* The coefficients c_0..c_K determine the
values f(0), ..., f(K). A finite head therefore can force a lower bound on the
level. Any c_1 != 0 forces f(1) != f(0), so the level is at least 1.

More strongly, suppose c_k = (-1)^k for 0 <= k < 2^m. These are exactly the
first 2^m coefficients of 1_{2^m Z_2}, and they force f(0) = 1 and
f(j) = 0 for 0 < j < 2^m. If f had level m' < m, then f(2^m') = f(0) = 1,
which contradicts f(2^m') = 0. So that finite set of coefficients forces
level >= m, for every m, and the bound is attained by 1_{2^m Z_2}. Leg E
confirms this exhaustively over all {0,1}-valued functions of level <= 4.

What is true is the weaker statement: no finite head bounds the level from
above, so no finite head determines it. Leg E's upper-side check exhibits
this. Take f = 1_{2Z_2} and add 1_{(2^m' - 1) + 2^m' Z_2} with 2^m' > K + 1.
The head c_0..c_K is unchanged and the level becomes m'.

## (d) Strongest attack

The strongest attack read every consequence sentence of the statement as its
own claim. It **succeeded** on the gloss in (3), which reads in full: "The
level of a locally constant function is therefore an invariant of the
coefficient TAIL; no finite set of Mahler coefficients constrains it." Two
witnesses refute the second clause:

- **Simplest:** the one-element index set {1}. Every locally constant f with
  c_1(f) != 0 has level >= 1.
- **Unbounded family:** for every m, the index set {0, ..., 2^m - 1} with
  values c_k = (-1)^k. These are the coefficients of 1_{2^m Z_2}. Every
  locally constant f sharing them has level >= m, and 1_{2^m Z_2} attains m.
  Leg E checks this over all 2^16 {0,1}-valued functions of level <= 4, which
  fall into 16384, 4096, 256 and 1 head-matching functions for m = 1..4.

The charitable reading "no finite set determines it" is true, but it is not
what the sentence says. "Constrains" means "restricts", and a forced lower
bound is a restriction. The clause matters downstream because the Scope
paragraph says L290 cites "the (3) gloss in prose". A level-blindness
argument that reads this clause as "finite windows carry no level
information" would be using a false premise.

The attack also succeeded, in a degenerate case, on "no finite window is
U-stable" in (4b). The window {c_0} is U-stable, because
c_0(f o C) = f(C(0)) = f(0) = c_0(f): C fixes 0, and U_{0,m} = [m = 0]. For
every window {c_0..c_W} with W >= 1 the sentence is true. Take k as the
largest odd number <= W. Then U_{k,3k+1} = 1, since only j = k reaches
binom(3k+1, 3k+1), and 3k + 1 > W. The proof page gives no argument for that
nonvanishing; the band (4a) is only an upper bound (Leg D).

Attacks on the mathematical core all failed:

- **Closed forms (1) and (2) for every k.** These were proved by a second
  route. The generating function of f = pi_1 and of f = C was assembled in
  closed form from sums over z = T/(1+T) and compared, as a cross-multiplied
  identity of rational functions, with the closed-form series (Leg A, all k).
  The comparison was repeated termwise against iterated differences to
  k = 300.
- **Base cases and the ceiling step of (3).** See (c) step 1.
- **The band and operator identity of (4).** These were tested against
  f(x) = (-3)^x, whose Mahler expansion c_m = (-4)^m is infinite, and against
  all eight level-3 cylinders, for k <= 30 (Leg C).
- **The column decay (4c).** For m <= 5 the minimum v_2 over
  128 <= k <= 256 is between 119 and 126.
- **The window recursion (4b).** Checked by iteration (Leg C).
- **The two binomial transforms (4d).** Both were re-derived by hand from
  (1+T)^(2y) = (1 + 2T + T^2)^y and
  (1+T)^(3y+1) = (1+T)(1 + 3T + 3T^2 + T^3)^y.
- **Interchange of sums in (4).** This is trivial: for integer j >= 0,
  f(C(j)) is a finite sum, because binom(C(j), m) = 0 for m > C(j).

## (e) Dependencies

| Premise | Use                         | Standing at filing, 2026-10-07 |
| ------- | --------------------------- | ------------------------------ |
| L30     | 2-adic extension of C       | proved, tier 1, not stale      |

The standing was read from `wiki/standing.md`, and the matching row in
`wiki/lemmas.md` was also read. The use is light: the statement proves the
continuity of C in-line. (e) is satisfied.

## Findings

- **F1 (refuting).** In (3), "no finite set of Mahler coefficients constrains
  it [the level]" is false. Witnesses: c_1 != 0 forces level >= 1, and
  c_k = (-1)^k for k < 2^m forces level >= m (proof in (c) step 3, Leg E). A
  repair would say instead: "no finite set of coefficients determines it; a
  finite head bounds the level only from below". The repaired statement would
  need a fresh blind review.
- **F2 (unproved inference).** In (3), "the level ... is therefore an
  invariant of the coefficient TAIL" is true. It does not follow from the
  proved lower bound, though, and the proof page has no argument for it. The
  polynomial argument in (c) step 3 closes it.
- **F3 (false in the degenerate case, otherwise unproved).** In (4b), "no
  finite window is U-stable" fails for {c_0}, since U_{0,m} = [m = 0]. It
  holds for W >= 1 by U_{k,3k+1} = 1 at odd k (Leg D), which the proof page
  does not state.
- **F4 (support gap).** The Scope paragraph calls attainment ("natural
  level-m observables attain it") load-bearing, and in the same paragraph
  calls sharpness load-bearing nowhere. Attainment is proved on the page only
  for m = 1. The content is true for every m and r by the Vandermonde argument
  in (c) step 2.
- **F5 (minor, presentation).** In (4d), f o h is undefined at odd x when f
  is defined only on Z_2, because h(x) = x/2 leaves Z_2 there. The identity
  holds once (1 - pi_1)(f o h) is read as f(x/2) on 2Z_2 and 0 on 1 + 2Z_2.
- **F6 (cosmetic, evidence label).** The author's attainment leg counts over
  2^m <= k <= 200 but labels the count "of the first 200 coefficients". The
  ">= 140" claim holds in every reading (Leg B).

Surviving content: (1) and (2) in full; (3) integrality, the generating
function and the valuation lower bound; (4a), (4c), the window formula of
(4b), and the transforms of (4d). Each was attacked and none fell.

## Verdict

**refuted-as-stated.** The frozen statement contains a false sentence, F1, in
its (3) gloss, with explicit witnesses: a finite set of Mahler coefficients
can force the level of a locally constant function to be at least any
prescribed m. A second literal falsity, F3, occurs in the degenerate window
{c_0}. The mathematical core survives every attack in this report, and
findings F2-F6 are repairable without changing that core. A repaired
statement is a new frozen subject and needs a fresh blind review.
