---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review/report
title: 'Review report: L289 (exact Mahler data), refutation-charge whole-claim review'
desc: |
  Refutation-charge whole-claim review of L289 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the parity and C-step closed
  forms, the cylinder generating function and valuation-bound induction,
  the operator band and the two-branch transforms re-derived by hand and
  recomputed by structurally different exact routes; eleven attacks, eleven
  planted controls; verdict refutation-failed, six findings, none
  load-bearing, two of them wording defects in consequence glosses.
tags: []
sources: []
created: 2026-09-18T21:07:25Z
updated: 2026-09-18T21:07:25Z
---

# Review report: L289 (exact Mahler data), refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Not the author, not
  a collaborator; no prior contact with L289 or its consumers.
- **Frozen subject:** the paths named below as of 2026-09-18.
- **Extraction folder read:** a frozen extraction folder in scratch (not
  filed; the subject is the paths below as they stood on 2026-09-18),
  holding exactly `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L30_statement.md`, `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves): `collatz/theory/wall/foundations/L289_exact_mahler_data/`
  `_index.md` (statement field with its Conventions and Scope paragraphs, given
  to me as `statement.md`; the card itself was not opened), `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`; premise
  `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`
  (statement field only, given as `premises/L30_statement.md`; not opened);
  `collatz/standing.md` rows as of 2026-09-18 (given as `standing_rows.md`).
- **Frozen-subject check:** `_proof.md`, `evidence/main.py` and
  `evidence/_index.md` in the extraction are byte-identical to the
  committed files of 2026-09-18 (compared with `cmp -s`, no content
  printed). Both card paths resolve as of 2026-09-18. The read-only review
  worktree held the repository as it stood on that date with a clean
  status.
- **Also read (allowed law and shared code):** `wiki/verification.md` (whole),
  `wiki/anatomy.md` section "Tiers", and in `tools/`: `__init__.py`,
  `core/harness.py` (`Checker`, `evidence_parser`), `core/dyadic.py` (`v2`),
  `core/maps.py` (`collatz_c`, `c_step`).
- **Not read:** the L289 card file, the L30 card file, any other card, any
  research page, any `evidence/verify/` folder, any review or grade,
  `collatz/lemmas.md`, `collatz/standing.md` beyond the supplied rows, and no
  tree search was run.
- **Exact claim scope and convention:** as restated in (a) below. Map bracket:
  C on Z_2 by the residue-branch formula; the shared `tools` package fixes the
  map on Z+ (`collatz_c` = `c_step` with m = 3, b = 1, domain positive
  integers); the 2-adic extension is continuous per L30 (i).
- **Reviewer code and rerun instructions:** `independent_checks.py` in this
  folder (in the reviewer's scratch `work/` folder at review time; from the
  repository root,
  `python3 collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review/independent_checks.py`;
  standard library only; exit 0 = all reviewer checks pass; about 3.6 s)
  and `planted_controls.py` beside it (from the repository root,
  `uv run --no-sync python collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review/planted_controls.py`;
  its paths resolve from its own location; applies eleven single mutations
  to a copy of the author's `main.py`, runs each in quick and full mode,
  prints exit codes and failing check names; cleans up its copies). Neither
  script touches the extraction or the worktree.
- **Author evidence rerun:** from the extraction's `evidence/` folder,
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<worktree> python3 main.py --quick`
  (`<worktree>` the read-only review worktree of the repository as it stood
  on 2026-09-18, whose `tools/` the program imports; the same program is
  committed at
  `collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`)
  exited 0 with `ALL CHECKS PASS (18 checks)` in 0.24 s; without `--quick`
  it exited 0 with `ALL CHECKS PASS (24 checks)` in 0.43 s.

## Independence

Fresh context: this session received only the assignment text, the extraction
folder, the two law pages and the `tools/` package. No messages were exchanged
with any other agent; no delegation; no search of the tree. No excluded
material (card standing text, other cards, research pages, `evidence/verify/`,
reviews, grades) reached this context. The assignment text itself contained
the preparer's clause-by-clause scope summary and a list of suggested attack
surfaces; I treated those as the commission and attacked the frozen bytes
directly, adding attacks the list did not name (rational-point transform
checks, level-3 and Q-valued composition tests, bound search to m = 7 and
k = 600, the K = 0 window, the prefix witness). The frozen subject stayed
unchanged during the review (byte comparison above).

## (a) Restatement

Setting. C : Z_2 -> Z_2 is x/2 on 2Z_2 and 3x + 1 on 1 + 2Z_2; it is continuous
because each branch is affine on a clopen class. Mahler's theorem, cited: every
continuous f : Z_2 -> Q_2 equals a unique uniformly convergent series
sum_k c_k(f) binom(x, k) with c_k(f) -> 0 in Q_2, and c_k(f) =
sum_{j<=k} (-1)^(k-j) binom(k, j) f(j). Kummer's theorem, cited:
v_2(binom(2^m, i)) = m - v_2(i) for 0 < i < 2^m.

(1) pi_1 = indicator of the odd class has c_0 = 0, c_k = (-1)^(k-1) 2^(k-1)
for every k >= 1, so v_2(c_k) = k - 1 for every k >= 1.

(2) Pointwise on Z_2, C(x) = x/2 + (5x/2 + 1) pi_1(x). Its Mahler coefficients
are c_0 = 0, c_1 = 4, and for every k >= 2, c_k = (-1)^(k-1) 2^(k-3) (5k + 4);
hence for k >= 2, v_2(c_k) = k - 3 + v_2(5k + 4), which equals k - 3 at every
odd k >= 3, so lim v_2(c_k)/k = 1 and the Newton-polygon slope is exactly 1.

(3) For every m >= 1 and every 0 <= r < 2^m, the indicator f of r + 2^m Z_2 has
integer Mahler coefficients whose ordinary generating function is the exact
rational function T^r (1+T)^(2^m - r - 1) / ((1+T)^(2^m) - T^(2^m)); and for
every k with c_k(f) != 0, v_2(c_k(f)) >= ceil((k - 2^m + 1)/2^(m-1)). Gloss:
the level of a locally constant function is an invariant of the coefficient
tail and no finite set of Mahler coefficients constrains it. Parenthetical:
only the lower bound is claimed proved; that the slope is exactly 1/2^(m-1) is
proved for m = 1 (by (1)), machine-attested for m <= 4 (equality at >= 140 of
the first 200 coefficients of the r = 0 cylinder), and otherwise only sketched.

(4) For continuous f, (Uf)(x) = f(C(x)) has c_k(Uf) = sum_{m<=3k+1} U_{k,m}
c_m(f) with the integer matrix U_{k,m} = sum_{j<=k} (-1)^(k-j) binom(k, j)
binom(C(j), m). (4a) U_{k,m} = 0 for m > 3k + 1, so c_0..c_K of f o C depend
only on c_0..c_{3K+1} of f. (4b) c_0..c_K of f o C^n depend only on
c_0..c_{g^n(K)} of f with g(K) = 3K + 1, g^n(K) = 3^n K + (3^n - 1)/2; gloss:
one step triples the window and no finite window is U-stable. (4c) For each
fixed m, U_{k,m} -> 0 2-adically as k -> infinity. (4d) f o C =
(1 - pi_1)(f o h) + pi_1 (f o g) with h(x) = x/2, g(x) = 3x + 1, and the two
exact finite identities binom(2y, m) = sum_{j=ceil(m/2)}^{m} binom(j, m-j)
2^(2j-m) binom(y, j) and binom(3y+1, m) = sum_j binom(y, j)
(t_j(m-j) + t_j(m-1-j)), t_j(n) = [T^n](3 + 3T + T^2)^j.

Conventions: functions on Z_2, integers as dense evaluation points; Mahler and
Kummer cited; everything else claimed proved by exact algebra on `_proof.md`.
Scope: only the lower bound of (3) (plus its attainment by natural level-m
observables) is load-bearing; sharpness is load-bearing nowhere; nothing is
claimed across the shift/integer wall.

## Attacks run (each named, with outcome)

**A1. (1) via u^x and via the direct finite-difference sum.** Re-derived: for
u in 1 + 2Z_2 the k-th term binom(x,k)(u-1)^k has |.|_2 <= 2^(-k) because
binom(x,k) in Z_2 for x in Z_2 (checked as integrality at 0..300, k <= 60, and
true in general by density); the series is a uniform limit of polynomials,
hence continuous, and agrees with u^x on the dense set Z_{>=0}, so it is the
unique continuous extension. With u = -1 (which lies in 1 + 2Z_2 since
-1 = 1 - 2), (-1)^x is 1 on 2Z_2 and -1 on 1 + 2Z_2 by density, so
pi_1 = (1 - (-1)^x)/2 and, by uniqueness of the Mahler expansion, c_k(pi_1) =
-(-2)^k/2 for k >= 1. Direct route: c_k(pi_1) = (-1)^k sum_{odd j}(-1)^j
binom(k,j) = (-1)^(k-1) 2^(k-1) using sum_{odd j} binom(k,j) = 2^(k-1) (k >= 1;
checked to k = 200). Difference-table recomputation matches the closed form to
k = 120. Outcome: holds.

**A2. (2) multiplication rule, bookkeeping, hand values, k = 1 edge.** The rule
x binom(x,k) = (k+1) binom(x,k+1) + k binom(x,k) follows from
(k+1) binom(x,k+1) = (x-k) binom(x,k); checked at 76 rational x for k <= 30.
The coefficient of binom(x,k) in x pi_1 is k(a_{k-1} + a_k); the regrouping of
the series is legitimate either by uniform convergence (both regrouped series
have coefficients -> 0, then uniqueness) or, more simply, because c_k depends
only on f(0..k) and on {0..k} the series for pi_1 is the finite sum to m = k.
a_{k-1} + a_k = (-1)^(k-1) 2^(k-2) for k >= 2 re-derived. Hand values from
C(0..3) = 0, 4, 1, 10: c_2 = 1 - 8 + 0 = -7 = -(2^(-1))(14), c_3 = 10 - 3 + 12
= 19 = 2^0 (19). Difference table matches the closed form to k = 120;
valuation law holds for 2 <= k <= 120 and equals k - 3 at every odd k in
3..119. Edge: at k = 1 the law would read -2 while v_2(4) = 2; the statement's
"hence" inherits "k >= 2" from its antecedent, and the evidence tests exactly
k >= 2 and odd k >= 3. v_2(5k+4) is unbounded (k = 12 gives 64), so "slope
exactly 1" is correct as a rate lim v_2(c_k)/k = 1 with the lower support line
k - 3 attained at all odd k; it is not v_2(c_k) = k + O(1) from above, and the
statement does not say that. Outcome: holds; cosmetic scoping note (F3).

**A3. (3) generating function.** Re-derived sum_{k>=j} (-1)^(k-j) binom(k,j) T^k
= T^j/(1+T)^(j+1); with z = T/(1+T) the cylinder sum is (1+T)^(-1) z^r/(1 -
z^(2^m)), which clears to T^r (1+T)^(2^m - r - 1)/((1+T)^(2^m) - T^(2^m));
2^m - r - 1 >= 0 since r <= 2^m - 1. Denominator D has degree 2^m - 1 (top
coefficient 2^m), D(0) = 1; numerator has degree r + 2^m - r - 1 = 2^m - 1, so
N_k = 0 for k >= 2^m and the integer recurrence (*) holds exactly for k >= 2^m.
Independent computation by a structurally different route -- c_k(1_{r mod M})
= [x^r] of (x - 1)^k reduced mod (x^M - 1), by repeated polynomial
multiplication -- agrees with a difference table for m <= 4 and, for m = 1..7,
all r, k <= 200, the series times D equals N (verification by multiplication,
not division). Outcome: holds.

**A4. (3) valuation bound induction.** Base: for k <= 2^m - 1, phi(k) =
ceil((k - 2^m + 1)/2^(m-1)) <= 0 and c_k is an integer. Step: for k >= 2^m the
recurrence gives v_2(c_k) >= min over terms with c_{k-i} != 0 of
(m - v_2(i)) + phi(k - i) (terms with c_{k-i} = 0 have infinite valuation and
only raise the minimum, so the displayed inequality over all i is a valid lower
bound). Subadditivity ceil(a + b) <= ceil(a) + ceil(b) gives phi(k) - phi(k-i)
<= ceil(i/2^(m-1)); this is 1 for 1 <= i <= 2^(m-1) and 2 for 2^(m-1) < i <
2^m. Case 1: v_2(i) <= m - 1. Case 2: i is not a power of 2, so its odd part is
>= 3 and 2^(v_2(i)) <= i/3 < 2^m/3 < 2^(m-1), so v_2(i) <= m - 2. Kummer as
stated is the standard v_2(binom(2^m, i)) = m - v_2(i) (equivalently
binom(2^m, i) = (2^m/i) binom(2^m - 1, i - 1) with the second factor odd by
Lucas); numerically checked to m = 12. The step inequality m - v_2(i) >=
ceil(i/2^(m-1)) checked for all 0 < i < 2^m, m <= 14, and the subadditivity
inequality for m <= 8, k <= 400. Every residue r is covered because the
recurrence and base case never use r. Counterexample search: no violation of
the bound for m <= 6, all r, k <= 600, and none for m = 7, k <= 200. Outcome:
holds; the bound is proved for every m, r, k.

**A5. (3) consequence sentence.** Decided: "no finite set of Mahler
coefficients constrains [the level]" does NOT follow from the displayed lower
bound alone, and under its literal reading it is false. Witness: the prefix
(c_0, c_1, c_2) = (0, 1, -1) is realized by the level-2 function with values
0, 1, 1, 0 on 0..3 but by no level-1 function, because level 1 means f(0) =
f(2), i.e. c_2 = -2 c_1; indeed the m = 1 case of the claim's own bound
(v_2(c_2) >= 1) rejects level 1 in contrapositive. So a finite set of
coefficients does constrain the level from below, and the section's own bound
is exactly such a constraint. Under the natural reading ("no finite set of
coefficients determines the level, or bounds it above") the sentence is true,
but by a separate one-line construction absent from `_proof.md`: given locally
constant f and K, choose L with L > level(f) and 2^L - 1 > K; then
f + 1_{(2^L - 1) + 2^L Z_2} has the same c_0..c_K (the added indicator
vanishes on 0..K) and level exactly L (constant on 2^L-classes, not on
2^(L-1)-classes since f is). Checked numerically for f = pi_1, K = 5,
L = 3..6. The first half, "the
level is an invariant of the tail", is also true, but by a different trivial
argument (two locally constant functions with equal tails from index K differ
by a polynomial that is locally constant, hence constant, so they share every
c_k with k >= 1 and the same level), not by the lower bound, which is
one-directional without the disclaimed sharpness. Outcome: defect in a
non-load-bearing gloss (F1).

**A6. Sharpness parenthetical and ramification.** Attainment counts recomputed
by the cyclotomic route: for k in [2^m, 200], r = 0: 199, 148, 145, 140 for
m = 1..4 (author's convention), and for k in [0, 200): 199, 149, 148, 148. The
statement's ">= 140 of the first 200 coefficients" holds under both index
conventions; the exact counts live only in the evidence and match. "Exact for
m = 1 by (1)": for r = 1 this is (1); for r = 0, 1_{2Z_2} = 1 - pi_1 shares
every valuation for k >= 1. The ramification claim v_2(zeta - 1) = 1/2^(j-1)
is standard (zeta - 1 is a uniformizer of the totally ramified Q_2(zeta_{2^j}),
degree 2^(j-1)); it appears only in the Scope paragraph and the proof's
sharpness sketch, both marked sketch and load-bearing nowhere, and the
statement field does not assert it as proved. No clause of (1)-(4) consumes
sharpness. Outcome: as advertised; cosmetic index-convention note (F5).

**A7. (4) sum exchange, band, iterates, columns, two-branch bookkeeping.**
Exchange: for each integer j >= 0, C(j) is a nonnegative integer, so
binom(C(j), m) = 0 for m > C(j) and the inner Mahler series is a finite sum;
the exchange with the finite outer sum is trivial (the proof's uniform
convergence argument is correct but unnecessary). (4a): C(0) = 0 <= 1, even j
gives j/2 <= 3j + 1, odd j gives 3j + 1; so C(j) <= 3j + 1 <= 3k + 1 for j <=
k, and U_{k,m} = 0 for m > 3k + 1. Difference-table computation confirms
U_{k,m} = 0 for 3k + 1 < m <= 3k + 40, k <= 60, and U_{k,3k+1} = 1 for odd k, 0
for even k (only the j = k term survives at m = 3k + 1). (4b): g^n by
induction, checked K <= 20, n <= 15. (4c): x -> binom(C(x), m) is continuous
Z_2 -> Z_2, so its Mahler coefficients, which are the column entries, tend to
0; numerically v_2(U_{k,m}) >= 8 for all nonzero entries with 40 <= k <= 60,
1 <= m <= 6. Composition identity c(f o C) = U c(f) checked at k <= 30 for
functions the author did not use: all eight level-3 cylinders, binom(x,5), C
itself (so f o C = C^2), and a Q-valued level-2 function. (4d): both transforms
re-derived from (1+T)^(2y) = (1 + (2T + T^2))^y and (1+T)^(3y+1) = (1+T)(1 +
(3T + 3T^2 + T^3))^y with the shift bookkeeping t_j(m-j) + t_j(m-1-j); both
checked as polynomial identities in y at 60 rational points including negative
and non-integer y, m <= 25 (the author checks only nonnegative integers, which
for degree m polynomials and y <= 40 is already a proof for m <= 12). Ranges:
binom(j, m-j) vanishes for j < ceil(m/2); t_j(m-j) + t_j(m-1-j) vanishes for
j < ceil((m-1)/3). "Halving compresses (j down to ~m/2), odd branch stretches
(j down to ~m/3)" is consistent with the band. Outcome: holds; the (4b) gloss
has an edge defect (F2) and a domain note on f o h (F4).

**A8. (4b) gloss "no finite window is U-stable".** Literal counterexample:
K = 0. U_{0,m} = binom(C(0), m) = binom(0, m) = [m = 0], so c_0(f o C) =
f(C(0)) = f(0) = c_0(f): the window {c_0} is U-stable under either reading
(coefficient dependence, or U preserving the span of binom(x,k), k <= K, since
U fixes constants). For K >= 1 the gloss is true, but `_proof.md` gives no
argument for it; the witness is U_{k,3k+1} = 1 at odd k (take k = K if K odd,
k = K - 1 if K even; then 3k + 1 > K), checked for 1 <= K <= 60; alternatively
U_{k,1} = c_k(C) != 0 for all k >= 1 by (2). Outcome: defect in a
non-load-bearing gloss (F2).

**A9. Mahler's theorem version.** The cited version (continuous f : Z_2 -> Q_2,
coefficients -> 0, uniqueness, coefficients = iterated differences at 0) is the
standard theorem and covers every use: pi_1 and cylinder indicators
(locally constant, {0,1}-valued), C (Z_2-valued), binom(C(x), m) (Z_2-valued),
and general continuous Q_2-valued f in (4). No stronger version (Banach-valued,
Lipschitz, analytic) is needed anywhere. Outcome: holds.

**A10. Premise use.** The proof consumes from L30 only "C is continuous on Z_2"
(setting sentence and (i), first clause) and even re-derives it inline ("each
branch is affine on its clopen residue class"). L30 (ii)-(v) are not used. The
proof uses nothing beyond what L30's statement states. Undeclared ledger
citations: none; Mahler and Kummer are classical theorems, not ledger rows.
Outcome: holds.

**A11. Evidence: what it checks, whether it could pass while the claim is
false, planted controls.** Reruns above (exit 0 in both modes). The program
checks closed forms against finite differences (k <= 60), exact valuations,
generating functions against finite differences for all r (m <= 4, k <= 200),
the lower bound, exact attainment counts, the band (k <= 40), the operator
identity for parity and level-2 cylinders using coefficients from legs 1 and 3,
both transforms (y <= 40, m <= 12), and window growth. Quick mode drops m = 3,
4 and halves the band range; nothing in quick mode is weaker in kind. The
evidence is finite; every infinite clause rests on the proof, which is the
correct division of labour, and the statement cites the machine only for
sharpness (explicitly finite). Eleven planted mutations on a copy: 5k+4 ->
5k+2; bound tightened by one; numerator exponent 2^m - r - 1 -> 2^m - r; band
asserted one column wider; odd branch 3n-1; transform shift m-1-j -> m-2-j;
attainment 148 -> 147; window (3^n+1)/2; parity 2^k; C(0) -> 7: all ten
detected in both modes (exit 1, with the failing check named). The eleventh,
loosening the bound to k - 2^m, passes as it must (a lower-bound check has
one-sided teeth; the claim's bound is the sharper one and the tightened
mutation shows it is attained). Outcome: evidence has teeth against every
displayed formula; it cannot certify the infinite clauses and does not claim
to.

## Findings

**F1. (3) consequence sentence -- misattributed and overstated.** Severity:
minor. Load-bearing: no (the Scope paragraph confines downstream use to the
lower bound). "The level ... is therefore an invariant of the coefficient TAIL;
no finite set of Mahler coefficients constrains it." (i) Neither half follows
from the displayed lower bound: the bound is one-directional (level <= m gives
slope >= 1/2^(m-1)); the converse needs the disclaimed sharpness. (ii) Read
literally, "constrains" is false: the prefix (c_0, c_1, c_2) = (0, 1, -1)
forces level >= 2, and the section's own m = 1 bound is that constraint in
contrapositive. (iii) Under the intended reading (no finite prefix determines
or bounds above the level) it is true, by the elementary construction in A5,
which `_proof.md` omits. Repair: reword to "no finite set of Mahler
coefficients determines the level (any prefix is shared by functions of
arbitrarily high level)" and add the two-line construction to the proof; or
delete the gloss.

**F2. (4b) gloss "no finite window is U-stable" -- false at K = 0, unproved
for K >= 1.** Severity: minor (degenerate edge). Load-bearing: no. The window
{c_0} is U-stable because U fixes constants (U_{0,m} = [m = 0]). For K >= 1 the
sentence is true by U_{k,3k+1} = 1 at odd k (or U_{k,1} = c_k(C) != 0), which
the proof does not state; (4a) is an upper bound on the support and cannot by
itself show non-stability. Repair: "no finite window with K >= 1 is U-stable",
with the one-line witness. Related gloss "one C-step triples the coefficient
window" is approximate (3K + 2, not 3K + 3); the displayed g^n(K) is exact.

**F3. (2) valuation law scoping.** Severity: cosmetic. Load-bearing: no.
"hence v_2(c_k(C)) = k - 3 + v_2(5k + 4)" and "5k + 4 is odd for odd k" inherit
"k >= 2" from the antecedent; at k = 1 the law would give -2 while v_2(c_1) =
v_2(4) = 2. A reader applying the "odd k" sentence at k = 1 gets a false value.
Repair: write "for k >= 2" and "odd k >= 3" explicitly (the evidence already
tests exactly those ranges).

**F4. (4d) domain of f o h.** Severity: cosmetic. Load-bearing: no. h(x) = x/2
maps Z_2 into (1/2)Z_2 while f is defined on Z_2, so f o h is defined only on
2Z_2 and the identity f o C = (1 - pi_1)(f o h) + pi_1 (f o g) reads "0 times
undefined" on the odd class. Any extension of f to (1/2)Z_2 (Z_2 is clopen in
it) makes the identity literally true and independent of the extension. The
proof's "well-defined continuous map into (1/2)Z_2" is true of h but does not
address f's domain. Repair: one clause ("with f o h read on 2Z_2").

**F5. Sharpness count convention.** Severity: cosmetic. Load-bearing: no. "At
>= 140 of the first 200 coefficients" is computed by the evidence over indices
2^m <= k <= 200 (201 - 2^m indices), not over c_0..c_199. The claim ">= 140"
holds under both conventions (my counts: 199/148/145/140 and 199/149/148/148),
so nothing false is asserted; the exact counts 199, 148, 145, 140 are stated
only in the evidence, where their convention is visible in code.

**F6. Undefined term "level" and the Conventions sentence.** Severity:
cosmetic. Load-bearing: no. "Level of a locally constant function" is not
defined in the frozen statement (I used the standard minimal m). The
Conventions paragraph's "Everything else stated as proved is proved on
`_proof.md`" is slightly too broad given F1 and F2: the two glosses are stated
without proof there.

No finding touches a displayed formula, bound, band, transform, closed form, or
the proof of any of them. No canonical failure mode was found.

## (b) Checklist verdicts

- "almost all" upgraded to "all": **not present.** Every "for all k" clause is
  proved for all k; the finite attainment claim is stated as finite.
- induction that presupposes termination: **not present.** The (3) induction is
  strong induction on k with a proper base; (4b) is induction on n through an
  explicit formula.
- probabilistic or averaging heuristics presented as proofs: **inapplicable.**
- circular use of a statement equivalent to the claim: **not present.** Only
  Mahler, Kummer and L30 (i) continuity are used, none equivalent to any clause.
- exceptional sets dropped from density arguments: **not present.** Density is
  used only for the continuous extension in (1), with the full dense set
  Z_{>=0} and its two residue classes.
- finite verification cited as more than base-case coverage: **not present.**
  The evidence supports only the sharpness attestation, which the statement
  labels finite and non-load-bearing; every infinite clause has a proof.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **inapplicable.**
- Model-class transport instead of entailment: **inapplicable** (no axiom
  system or certificate class).
- Uniformity over an infinite family from finitely many instances: **not
  present.** The bound's constants are explicit in m; sharpness is not claimed
  uniform.
- Extremal claims audited in the claim's own units: **checked.** The
  sharpness/attainment sentence was recomputed in exactly its units (equality
  of v_2(c_k) with the ceiling, r = 0 cylinder, index range as the evidence
  defines it, and also under the literal "first 200" convention); the
  ">= 140" claim holds under both.
- Consequence sentences are claim surfaces: **attacked separately; two defects
  found (F1, F2),** both in non-load-bearing glosses; the displayed
  consequences (4a) "depend only on the first 3K+2" and (4b) g^n(K) hold.
- Carry hypotheses actually used by a quantified argument: **not present.** No
  boundedness or realizability hypothesis is used.
- Disciplines referenced after the list (Lean fidelity; shift/integer wall):
  no Lean declaration is involved; the statement makes no claim across the
  wall and I found none implied.

## (c) Weakest steps, re-derived

1. **The (3) induction's second case.** For 2^(m-1) < i < 2^m, i is not a power
   of two, so i = 2^a u with u >= 3 odd; then 2^a <= i/3 < 2^m/3 < 2^(m-1),
   giving a <= m - 2 and m - a >= 2 = ceil(i/2^(m-1)). With the ceiling
   subadditivity phi(k) <= phi(k - i) + ceil(i/2^(m-1)) and Kummer, each term
   of the recurrence has v_2 >= phi(k). Sound. Checked exhaustively to m = 14.
2. **The (2) series regrouping.** x pi_1(x) = sum_m a_m x binom(x,m) with
   a_m -> 0; regrouping into binom(x,k) coefficients k(a_{k-1} + a_k) is valid
   because (as the proof does not say) the k-th Mahler coefficient depends only
   on values at 0..k, where the series is the finite sum to m = k, or because
   both regrouped series converge uniformly and Mahler expansions are unique.
   Sound; a one-clause omission.
3. **The (4) exchange of sums.** Finite outer sum; inner series finite at each
   integer j because binom(C(j), m) = 0 for m > C(j). Sound; the proof's
   uniform-convergence justification is correct and stronger than needed.

## (d) Strongest attack

Refuting the valuation bound of (3), the only load-bearing content, by
counterexample: I recomputed every cylinder coefficient by a route that shares
no primitive with the author's (polynomial powering modulo x^(2^m) - 1 instead
of alternating binomial sums; series-times-denominator instead of division),
for all residues with m <= 6 to k = 600 and m = 7 to k = 200, and searched
every nonzero coefficient against the ceiling. No violation exists in that
range, and the induction re-derived in A4 shows none can exist: the step
inequality m - v_2(i) >= ceil(i/2^(m-1)) holds for every 0 < i < 2^m (the only
delicate case, 2^(m-1) < i < 2^m, is closed by the odd part being >= 3), and
ceiling subadditivity transfers the bound across the recurrence. The tightened
control (bound raised by one) fails the author's check at every m <= 4,
confirming the bound is attained and the check has teeth. The attack failed
because the bound is proved for every m, r and k.

The strongest successful attacks (A5, A8) landed only on two informal
consequence glosses, both explicitly non-load-bearing, both true under their
intended readings with one-line arguments supplied above, and both fixable by
a qualifier.

## (e) Dependencies

Cited premise: **L30** (golden mean conjugacy), consumed only for "C is
continuous on Z_2" (setting sentence and (i), first clause). Standing read from
`standing_rows.md` as of 2026-09-18: **status proved, tier 1, no stale mark.**
Requirement (tier >= 1, not stale) satisfied on the frozen reading. The proof
uses no more than L30's statement states, and re-derives the consumed fact
inline, so L289's validity would survive even a demotion of L30. Mahler's and
Kummer's theorems are classical citations, not ledger rows. No undeclared
ledger citation appears in the frozen statement or proof. The live ledger at
verdict filing was outside my read set (see Limitations); the grader should
confirm L30's live standing.

## Verdict

**refutation-failed.**

Every displayed formula, closed form, valuation, generating function, lower
bound, band, iterate formula, decay statement and binomial transform in (1)-(4)
was re-derived by hand and recomputed by structurally independent exact code;
none fails. The single load-bearing clause (the level-m valuation lower bound)
is proved for all m, r, k. The premise stands at tier 1 and is used within its
statement. The evidence reruns green and detects every planted formula
mutation. The defects found (F1, F2) are in two informal consequence glosses
that the Scope paragraph and the proof both mark as not load-bearing; each is
true under its evident intended reading with an argument I supply, and each is
repaired by a qualifier. I record for the grader that F2 is, read as a strict
universal clause, a literal counterexample (K = 0) to the words "no finite
window is U-stable", and F1's literal wording is contradicted by the section's
own bound; I judge both to be imprecise glosses of true content rather than a
disproof of the frozen mathematical statement. If the grader treats either
gloss as a strict clause, the correct disposition is a wording repair (K >= 1;
"determines" for "constrains"), not a change to any displayed result.

## Limitations

- The live claim ledger and live standing table at verdict filing were outside
  my read set; the dependency reading is the frozen `standing_rows.md` as of
  2026-09-18.
- The consumer named in the Scope paragraph (L290, "level-blindness kill") was
  not read; I take the Scope's statement that downstream uses only the lower
  bound as given and did not check what L290 actually consumes.
- "Level of a locally constant function" is undefined in the extraction; I
  used the standard definition (least m with f constant on 2^m-classes). F1 and
  F2 are stated relative to that reading.
- Sharpness beyond m = 4 (the general slope-exactly-1/2^(m-1) claim) was not
  proved by me either; my counts for m = 5, 6, 7 (129, 105, 64 over
  [2^m, 200]) show attainment continuing but are not a proof. The statement
  does not claim it proved.
- The ramification fact v_2(zeta - 1) = 1/2^(j-1) was accepted as standard,
  not re-derived; it is load-bearing nowhere.
- The `statement.md` in the extraction is a preparer-assembled file (statement
  field plus two card-body paragraphs); I could not byte-compare it to the
  commit without opening the card, which the assignment forbids. The proof and
  evidence files were byte-compared and are identical to their text of
  2026-09-18.
- Reviewer code lived in scratch at review time, not in `evidence/verify/`;
  filing it durably is the integrator's step.

## Independence facts

Fresh context; role and model only (fresh-context session, Claude Fable 5.1).
Read only the extraction folder, `tools/` and the two law pages named above; no
card, research page, review, grade or `evidence/verify/` folder; no tree
search. No messages received from or sent to any other agent; no delegation.
The proof and evidence bytes read are those of 2026-09-18. No excluded
communication or search exposure occurred.
