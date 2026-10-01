---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_715492558/report
title: 'Review report: L335 (circle pinning and the subadditive run-count law)'
desc: |
  Refutation-charge whole-claim review of L335 at revision 715492558 by a
  fresh-context session (Claude Fable 5.1): thirteen attacks with exact
  arithmetic (the itinerary count by forward refinement on the whole
  stated census range, an exhaustive dwell census to j = 20 for (c), (d)
  and (e), the comparison grid to j, L <= 400, the (f) certificates, six
  convergent orbits, five planted controls); eight findings, none
  load-bearing; verdict refutation-failed.
tags: []
sources: []
created: 2026-09-19T01:30:00Z
updated: 2026-09-19T01:30:00Z
---

# Review report: L335 (circle pinning and the subadditive run-count law)

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Refutation-charge
  whole-claim review under the Collatz corpus verification contract.
- **Frozen subject revision:** 715492558 (a read-only worktree at that
  revision resolves `HEAD` to
  `7154925586b017329fe7fa3012c1be9f63845c3d`).
- **Extraction folder read:** a frozen extraction folder in scratch, not
  filed, containing `statement.md`, `_proof.md`, `evidence/_index.md`,
  `evidence/main.py`, `premises/L325_statement.md`,
  `premises/L329_statement.md`, `premises/L330_statement.md`,
  `standing_rows.md`.
- **Repository-relative paths the extraction was taken from** (as the files
  name them), all under
  `collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/`:
  `_index.md` (the `statement:` field and the body's "What this claim does
  NOT assert" scope paragraph; no Conventions paragraph exists, the
  statement's opening "Setting as in L329" sentence and closing map bracket
  carry the conventions), `_proof.md` (whole file), `evidence/_index.md`
  (with the standard extraction cut), `evidence/main.py` (whole file).
  Premises: the `statement:` fields of
  `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`,
  `collatz/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`,
  `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`,
  and their rows in `collatz/standing.md`. `depends_on` at this revision is
  `[L325, L329, L330]`.
- **Exact claim scope and convention:** map T (T(x) = (3x+1)/2 for odd x,
  x/2 for even x); odd points in Syracuse form; j >= 2; B_j = [2^j, 2^{j+1});
  b_j = floor((2^{j+2}-2)/3); runs, dwell, internal words, E_min, W, L* per
  L329's setting; gamma_j = (2^{j+2}-1)/3; dwell_j(x) the number of odd points
  (x included) the T-orbit of x produces in B_j before first leaving it.
  Clauses (a)-(f) are about all odd integers of a block; orbit corollaries
  assume distinct values (L325(a)). Clause (g) is labelled EXPLORATORY by the
  statement itself.
- **Read set (everything read):** the eight extraction files above; in the
  read-only worktree: `wiki/verification.md` (whole), `wiki/anatomy.md`
  section "Tiers", `tools/__init__.py`, `tools/core/harness.py` (whole),
  `tools/core/maps.py` lines 100-160 (`t_step`, `syr_step`),
  `tools/core/dyadic.py` lines 15-40 (`v2`), and directory listings of
  `tools/`, `tools/core/`, `tools/cli/`. A `grep` for the three imported
  names was run inside `tools/` only.
- **Not read:** the claim's card file `_index.md` itself, any other card, any
  research page, any `evidence/verify/` folder, any review or grade,
  `collatz/lemmas.md`, `collatz/standing.md` beyond the rows supplied, L327
  and L93 (their statement fields were quoted in the assignment note, marked
  undeclared; I did not open them). No tree search was performed.
- **Independent reasoning and code:** re-derivations are in this report; the
  reviewer's runnable legs, written in a scratch folder outside the
  repository at review time, are filed beside this report in
  `collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_715492558/`:
  `leg_ab.py` (clauses (a), (b); exact rationals; forward-refinement route
  for (b)), `leg_cdef.py` (clauses (c)-(f); exhaustive census to j = 20;
  comparison grid to j, L <= 400; exact certificates), their outputs
  `leg_ab.out`, `leg_cdef.out`, and five planted-defect copies of the author
  harness under `planted/` with outputs (filed as unified diffs
  `p<n>.patch` against the frozen `evidence/main.py`, each with its output
  `p<n>.out`). Rerun: `python3 leg_ab.py` (about 3 s) and
  `python3 -u leg_cdef.py 20` (about 3 s); both are pure Python 3 with no
  imports beyond the standard library and need no PYTHONPATH.
- **Author evidence rerun:** from the extraction copy with `PYTHONPATH`
  naming the read-only worktree root (as filed, from the repository root:
  `PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=. python3 collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py --quick`)
  -> exit 0, `ALL CHECKS PASS (20 checks)`; full mode (no `--quick`) ->
  exit 0, `ALL CHECKS PASS (20 checks)`, 0.41 s wall. Interpreter Python
  3.13.12 with typer 0.27.0 importable (the `tools` package import pulls in
  `tools.cli`, which imports `typer`; the evidence page does not name this
  dependency).

## Independence

- Fresh context: this session had no part in authoring L335, its proof, its
  evidence, or its premises, and built nothing on it before the review.
- Allowed material: the extraction folder, the two law pages, and the
  `tools/` package for the definitions the evidence imports. Only that
  material was read (list above). The assignment note, supplied by the
  commissioning script, quoted the statement fields of L327 and L93 marked
  as undeclared citations; I record that as received text. Nothing in this
  report depends on those quotations beyond noting that L327 is cited and
  undeclared (Finding 4), which is visible from the frozen statement and
  proof alone.
- The frozen subject stayed unchanged: the worktree `HEAD` resolves to
  715492558 and the extraction's file headers name that revision.
- No messages were received from any other agent during the review; no
  delegation; no interactive commands; no searches of the repository tree
  outside `tools/`.
- Nothing was written outside the review folder and scratch.

## (a) Restatement

Fix j >= 2. On B_j define f(x) = (3x+1)/2 for x in [2^j, gamma_j) and
f(x) = (3x+1)/4 for x in [gamma_j, 2^{j+1}), where gamma_j = (2^{j+2}-1)/3 is
the real point with 3x+1 = 2^{j+2}.

(a) Both branches are strictly increasing with images [(3 2^j+1)/2, 2^{j+1})
and [2^j, (6 2^j+1)/4), both inside B_j; the images are disjoint with exactly
the gap [3 2^{j-1}+1/4, 3 2^{j-1}+1/2) between them, so f is injective; the
left limit of the low branch at gamma_j is 2^{j+1} and the high branch's
value there is 2^j, so after gluing 2^{j+1} to 2^j the map is an injective,
orientation-preserving circle map with a single discontinuity at the seam, and
the seam point's only preimage is gamma_j. For odd integers x != gamma_j,
x <= b_j iff x < gamma_j; gamma_j is an integer iff j is even, then odd with
v_2(3 gamma_j+1) = j+2 and next odd point 1, so dwell_j(gamma_j) = 1. As long
as the next odd point stays in B_j, the Syracuse step of an odd x equals f(x)
and its valuation equals the region letter (1 below gamma_j, 2 at or above).

(b) With p_j(m) the number of distinct length-m letter itineraries under f of
real points of the circle, the itinerary is constant on each arc cut by
S_m = {seam} u {f^{-k}(gamma_j) : 0 <= k <= m-1}, |S_m| <= m+1, cut points take
their right arc's itinerary, so p_j(m) <= m+1 for all m >= 1, j >= 2. The
sharpness sentence is explicitly a measured datum on j = 2..16, m <= 20 (and
m = L*(j)-1), not a theorem; at j = 2 the chain dies at level 1 and
p_2(m) = 3 for m >= 2.

(c) For every j >= 2 and L >= 2, the number of odd x in B_j whose forward
orbit stays in B_j for at least L odd points is at most 2^{j-E_min(L)} + L.
On any orbit with pairwise distinct values (every divergent orbit, L325(a)),
the number of j-runs of dwell >= L obeys the same bound. Compared with
L329(c)'s W(L-1) max(1, 2^{j+1-E_min(L)}), the new bound is strictly smaller
for every L >= 6 at every j, and the old bound is strictly smaller at exactly
the seven points (2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (5,5).

(d) At L = L*(j), the count of block integers with dwell >= L*(j) is at most
L*(j) <= (2/3)(j+1) + 3.

(e) With tail(L_0) = sum_{L > L_0} 2^{-E_min(L)} in the stated closed forms and
delta'(L_0) = L_0 2^{-E_min(L_0)} + tail(L_0): for every j >= 2 and
2 <= L_0 < L*(j), the block-normalised dwell mass of odd x with
L_0 <= dwell_j(x) < L*(j) is at most delta'(L_0) + Q_j(L_0) 2^{-j}, with
Q_j(L_0) = L_0^2 + sum_{L_0 < L < L*(j)} L <= L_0^2 + L*(j)^2/2; the four
display values are exact.

(f) If a divergent orbit's hover runs (dwell >= L*(j)) in B_j for j >= j_1
have dwell <= D_j, its total hover mass is at most
sum_{j >= j_1} L*(j) D_j 2^{-j} plus a finite prefix; any D_j making that sum
finite closes the hover channel; D_j = 2^j/(j+1)^3 works with total
sum_{j >= 2} L*(j)/(j+1)^3 <= 13/12, and D_j = 2^{beta j} works for every
beta < 1 (L330(e) had beta < 18/25); the trivial capacity-order cap gives
linearly growing terms.

(g) Exploratory route bookkeeping, declared "not theorem content".

GUARD and FENCES: no consumption of sub-L3 strip-language results; real-arc
counting bounds integers from above only; no dwell cap is proved; (c) is
per-block counting; census legs cover only their scanned ranges.

## Attacks run (name -> outcome)

1. **Exact recomputation of (a)(i)-(iv), j = 2..200** (`leg_ab.py`): branch
   image endpoints, gap endpoints (6 2^j+1)/4 and (6 2^j+2)/4, length 1/4,
   both seam identities, the low-branch seam-preimage candidate
   (2^{j+1}-1)/3 < 2^j, b_j < gamma_j <= b_j+1 with equality iff j even,
   integrality and oddness of gamma_j for even j, v_2(3 gamma_j+1) = j+2,
   odd successor 1; brute-force "x <= b_j iff x < gamma_j" for every odd
   x != gamma_j, j <= 14. Outcome: all hold. Hand re-derivation agrees (see
   weakest steps).
2. **Integer interface (a)(iv), exhaustive and full run length, j = 2..14**:
   for every odd x in B_j and every continuing step of its run, the integer
   step equals f(x) and the valuation equals the region letter. Outcome:
   holds for all 16,382 odd x with no cap on the run length (the author
   harness caps at m <= 6, j <= 8).
3. **Forward-refinement leg for (b), structurally different from the
   author's backward preimage chain**: cells of the m-step coding partition
   are tracked with their affine f^m and exact image interval and split
   where the image straddles gamma_j. Outcome: over the whole census range
   the statement quotes (j = 2..16, m <= 20) the cell count and the distinct
   itinerary count are both <= m+1; equality p_j(m) = m+1 holds at every
   (j, m) with 3 <= j <= 16, m <= 20 and at m = L*(j)-1 for j = 2..16
   (j = 2: m = 2, p = 3). The split points coincide with the backward chain
   f^{-k}(gamma_j) at every (j, m). The j = 2 exception is exact: f^{-1}(5)
   = 19/3 in [25/4, 13/2), no further preimage, p_2(m) = 3 for m >= 2.
4. **Periodicity and chain-death scan for (b)**, j = 2..60, 400 pullbacks:
   gamma_j is never f-periodic; the chain dies (a pullback lands in the gap)
   at j = 2 (level 1), 3 (level 49), 4 (92), 5 (45), 6 (81), and for no other
   j <= 60 within 400 levels. Consequence: p_3(m) = 51 for all m >= 50 and
   p_5(m) = 47 for m >= 46, i.e. p_j(m) < m+1 does occur beyond the quoted
   range, confirming the statement's own "never a for-all-m claim" fence and
   refuting nothing.
5. **Exhaustive dwell census for (c), (d), (e), j = 2..20** (`leg_cdef.py`,
   own dwell implementation, no `tools` import): N_j(L) <= 2^{j-E_min(L)} + L
   for every L at every block; H_j <= L*(j); the (e) mass bound for EVERY
   2 <= L_0 < L*(j) (the author checks only L_0 <= 5, j <= 12). Outcome: all
   hold. Tightest ratio N/bound = 0.444 at (j, L) = (20, 3) (58253 vs
   2^17 + 3); tightest mass ratio 0.42 at (20, 3). Zero hovers at every
   j <= 20 (max dwell 14 at j = 20 against L*(20) = 15).
6. **Comparison grid, j, L <= 400**, plus the algebraic argument for all j
   (re-derived below): new < old for every L >= 6, no ties anywhere (t is a
   power of 2, so the tie equations t = 2/3, 3/5, 4/7, 5/9 have no solution),
   old < new at exactly the seven listed points, all in the hover regime
   E_min(L) >= j+1. W(m) recomputed by brute-force enumeration for m <= 16
   and by the recurrence; W(m+1) - W(m) = W(m-4) for m = 5..60;
   W(L-1) >= L+1 for L = 6..200.
7. **(d) display bound**: exact L*(j) for j <= 10^5 satisfies
   L*(j) <= (2/3)(j+1) + 5/3 (max excess exactly 5/3), hence both the proof's
   +2 and the statement's +3.
8. **(e) tails and displays**: closed forms bracket brute-force partial sums
   for L_0 = 2..40; E_min(5, 10, 15, 20) = 6, 13, 21, 28; the four display
   values are exactly 5/56, 73/57344, 55/7340032, 143/1879048192, and the
   three decimal comparisons hold in exact rationals.
9. **(f) certificates**: exact partial sum of L*(j)/(j+1)^3 over j = 2..300
   is 0.35289...; plus the tail bracket 1/301 gives 0.35621... <= 13/12
   (the certificate is true and very loose). Term lemma
   (2/3)/n^2 + 3/n^3 <= 1/n^2 iff n >= 9 verified for n < 2000, and
   L*(j)/(j+1)^3 <= 1/(j+1)^2 for 8 <= j <= 5000. Trivial-cap terms
   L*(j)(2^j/3 + 3)2^{-j} at j = 10, 100, 1000 are 3.03, 23, 223 (linear).
   sum L*(j)/j^{2.1} converges (5.47 to 2 10^5) while sum L*(j)/j^2 grows
   like (2/3) ln j (9.07 at 2 10^5 against (2/3) ln(2 10^5) = 8.14). The
   L330(e) exponent bookkeeping 7/25 + beta - 1 < 0 iff beta < 18/25 holds.
   The coprime-to-3 odd count in B_j exceeds 2^j/3 by at most 2/3 for
   j <= 22, so the proof's uncited "every dwell <= 2^j/3 + 3" is safe on that
   range and in any case immaterial (any constant-times-2^j cap gives linear
   terms).
10. **Orbit corollary on six convergent (hence distinct-values) orbits**
    (27, 703, 837799, 2^30 - 1, 2^40 + 1, 10^15 + 3): every run's dwell
    equals dwell_j(entry) and R_j(L) obeys the new law. Outcome: holds.
11. **Author harness rerun and planted controls** (`planted/`): quick and
    full modes exit 0. Planted 1, law without the additive +L: still exits 0
    on the author's census range (the +L is never exercised, see Finding 6).
    Planted 2, |S_m| <= m: fails check (b) as it should. Planted 3,
    gamma = (2^{j+2}-2)/3: crashes with a `ValueError` from `syr_step` on an
    even argument rather than reporting a FAIL (nonzero exit either way).
    Planted 4, H_j <= L*(j) - 1000: fails only because the bound went
    negative; with zero hovers in range, any nonnegative bound passes
    (Finding 6). Planted 5, even tail doubled: fails the recurrence and
    display checks as it should.
12. **Definition attacks**: dwell_j(x) as a function of x alone equals the
    dwell of any run entering at x (the run's odd points are the forward
    Syracuse successors of the entry while in B_j); distinct runs on a
    distinct-values orbit have distinct entries because entries are orbit
    values at distinct positions. Edge: dwell_j(x) is +infinity exactly when
    the forward orbit of x never leaves B_j, which requires a cycle inside
    B_j (open for j beyond the verified range, impossible for small j); all
    clauses remain meaningful under the extended-value reading (Finding 5).
13. **Premise-use audit**: every step of `_proof.md` was matched against the
    supplied premise statements to check nothing more than the statement is
    consumed (see (e) Dependencies).

## Findings (numbered; severity; load-bearing?)

1. **Sharpness census not re-runnable within the subject** (low; not
   load-bearing). The statement's SHARPNESS sentence asserts equality
   p_j(m) = m+1 on j = 2..16 (m = L*(j)-1) and on 3 <= j <= 16, m <= 20 as a
   measured datum, but `evidence/main.py` measures only j = 3..8, m <= 8
   (quick) or j = 3..12, m <= 12 (full) and quotes the rest "as recorded" from
   an unnamed "source estate" (docstring, check label). The evidence page in
   the subject therefore does not certify the sentence as written. My
   forward-refinement leg (attack 3) verifies the entire quoted range: the
   datum is TRUE. This is an evidence-coverage gap, not a mathematical
   defect, and the sentence is fenced as not part of the theorem. Repair
   suggestion for the author: extend the fresh scan to j = 16, m = 20 (cost
   is seconds) or name the recorded census's home.
2. **(g) contains an unproved quantitative sentence inside the statement
   field** (low-to-medium as a claim-surface matter; not load-bearing). The
   sentence "mass mu_j forces non-hover dwells <= c log(1/mu_j) with
   c = (2/3)(1+o(1))" has no proof in `_proof.md` and no fixed quantifiers
   (which mass, at which dwell level, with what dependence on the
   Q_j 2^{-j} correction). Read as the inversion of (e) it is a plausible
   heuristic; as written it is not a verified statement. The statement
   labels all of (g) "EXPLORATORY -- program bookkeeping at framing grade,
   not theorem content", and I read the verdict below as covering the
   theorem content (a)-(f) with (g) carried under its own label. The other
   sentences of (g) are restatements of (c), (d), (f) and of the arithmetic
   2^{j-1} + 2 = 2^{j-E_min(2)} + 2, E_min(1) = 0, all correct. The grader
   should rule whether exploratory text inside a `statement:` field is
   acceptable under the corpus law; if not, the repair is to move (g) to the
   card body.
3. **The word "exactly" in (b)'s "cut exactly by S_m" is stronger than what
   the proof shows** (low; not load-bearing). The proof establishes that
   every itinerary boundary lies in S_m (containment), which is all the
   bound p_j(m) <= |S_m| <= m+1 needs. That every point of S_m is a genuine
   boundary holds whenever gamma_j is not f-periodic (my re-derivation: a
   non-genuine pullback would force f^i(c) = seam for some i < k, hence
   gamma_j periodic); attack 4 found no period for j <= 60 within 400
   pullbacks, but the general statement is not proved on the page.
4. **Undeclared citation of L327** (low; not load-bearing). The FENCES clause
   "(the L327(c) ceiling applies)" and the proof's closing Remark cite L327,
   and the proof of (f) Display 2 uses "every dwell <= 2^j/3 + 3" without
   citation. All three uses are limitation or comparison text, not inputs to
   any proved inequality: the linear-growth sentence holds for any cap of
   the form c 2^j, and the +3 figure is safe on its own (attack 9). No tier
   consequence; `depends_on` bookkeeping only. Conversely L330 is declared
   but only compared, never consumed.
5. **dwell_j(x) may be +infinity** (low; definitional). "The number of odd
   points ... before first leaving it" is undefined as a finite number if
   the orbit never leaves B_j, which would require a T-cycle inside a single
   block (open for large j). Clauses (c), (d) count such x as dwell >= L,
   (e) excludes them by its upper limit L*(j), and (f) concerns divergent
   orbits, whose runs are finite; the proofs go through under the
   extended-value reading. The author harness's `dwell_of` would not
   terminate on such an x, but it scans only j <= 12 where none exist.
6. **Two author census legs have no failing input on their range** (low;
   evidence quality). With zero hovers at every j <= 12 (indeed j <= 20),
   the "hover linearization (d): H_j <= L*(j) on census" leg passes for any
   nonnegative bound (planted 4), and the law leg passes even with the
   additive +L removed (planted 1): the census never approaches the bound
   (max ratio 0.44). Both legs are honest checks of true inequalities but
   cannot distinguish the claimed bound from stronger ones on their range;
   (c) and (d) are warranted by the proof, not by these legs. Planted 3
   shows a wrong gamma crashes the harness instead of printing FAIL (still
   nonzero exit).
7. **Notation overload H_j** (cosmetic). L329(e) defines H_j as the number
   of hover runs of an orbit; L335(d) redefines H_j as the block-integer
   count #{odd x in B_j : dwell_j(x) >= L*(j)}. On a distinct-values orbit
   L335's H_j bounds L329's from above, which is how (f) uses it; no error
   results.
8. **Undeclared third-party import** (cosmetic; reproducibility note).
   Importing `tools` executes `tools/__init__.py`, which imports `tools.cli`
   and hence `typer`. The evidence page names no dependency; the rerun
   works only when `typer` is installed.

No finding is a defect in a load-bearing step of (a)-(f). No counterexample
to any quantified clause was found.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present.** (c) is proved for
  every odd x of every block by a counting argument; the sharpness census
  and the 0-hovers fence are explicitly fenced as scanned-range data.
- induction that presupposes termination: **not present.** The only
  induction is the continuity of f^k on complementary arcs, which is finite
  and terminates by construction.
- probabilistic or averaging heuristics presented as proofs: **not present
  in (a)-(f).** (g) contains a heuristic sentence, labelled exploratory
  (Finding 2).
- circular use of a statement equivalent to the claim: **not present.**
  Imports are L329(a), (b), (c) and L325(a), none equivalent to L335.
- exceptional sets dropped from density arguments: **not present.** The
  boundary exception gamma_j is handled (dwell 1); cut points are assigned
  to right arcs; the +L term pays for every arc.
- finite verification cited as more than base-case coverage: **not present
  as a defect**; the SHARPNESS and 0-hover data are fenced as measured
  ranges. Finding 1 records that the evidence quotes rather than reruns the
  quoted census; my leg reruns it.
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** The real circle map f is used only to bound
  integer counts from above; integers are then pinned by Lemma T.

Named patterns:

- Model-class transport instead of entailment: **inapplicable** (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family asserted from finitely many instances:
  **not present.** Every for-all-j clause ((a), (b) bound, (c), (d), (e),
  (f)) is proved by argument; constants (1/4 gap, +L, 13/12) are explicit
  and j-independent where stated.
- Extremal claims audited in the claim's own units: **done.** p_j(m) = m+1
  equality recomputed as an exact count of distinct itineraries (attack 3);
  the seven-point comparison set recomputed as exact rational inequalities
  with ties excluded (attack 6); delta' displays recomputed as exact
  fractions (attack 8).
- Consequence sentences are claim surfaces: **checked separately.**
  "p_j(m) = m+1 wins from m = 5 on (W(5) = 7 > 6)": m+1 <= W(m) for all m
  with strict inequality from m = 5 (W(1..4) = 2, 3, 4, 5 tie). "Both stand;
  a consumer cites the minimum": true. "Q_j 2^{-j} is summable over j":
  Q_j = O(j^2). "terms growing linearly" for the trivial cap: verified.
  "one factor of j^{2+eps} below capacity": sufficiency verified for
  eps > 0 and failure at eps = 0; the statement's wording is sufficiency
  (the proof's "exactly" is loose but not a claim sentence).
  "supersedes-by-improvement L330(e), which remains true": L335(f) with
  D_j = 2^{beta j}, beta < 1, implies L330(e)'s conclusion; L330(e) is a
  tier-1 conditional and remains true. (g)'s heuristic sentence: Finding 2.
- Carry hypotheses actually used by a quantified argument: **satisfied.**
  (c)'s orbit form and (f) carry the distinct-values / divergent hypothesis
  explicitly; (f) carries the cap hypothesis as an explicit antecedent.
- A composition inherits its unproved premises: **checked.** The consumed
  premises L329(a), (b), (c) and L325(a) are stated as proved at tier 1 in
  the supplied standing rows; nothing consumed is owed.
- Reproducibility notes are claims: **rerun verbatim**; exit 0 and
  "ALL CHECKS PASS (20 checks)" in both modes match the preparer's line.
  The docstring's coverage statements match the code, except that the
  sharpness label quotes an unscanned range (Finding 1).
- Verifier quotations are claims: **inapplicable to the reviewer's subject**
  (card standing text excluded).
- Verdict words spelled in full: **complied with** below.
- Certified-bracket functions fail loudly: **inapplicable** (no iterative
  bracket routine; `dwell_of` has no cap, see Finding 5).
- A harness leg with no failing input is decoration: **Finding 6** (two
  census legs on a range where the bound is never approached; the proof, not
  the legs, warrants (c) and (d)).
- A gate that reads caches instead of re-running is defective: **not
  present.** `main.py` recomputes everything from scratch at each run; the
  only quoted-not-recomputed item is the census range of Finding 1.
- Collatz-specific: 2-adic conjugacy misuse (true-for-the-shift is not
  true-for-the-integers): **not present.** Lemma T is used only in its
  integer form (agreement mod 2^E of integers sharing a parity vector) and
  then combined with an interval count; no shift-space fact is transported.

Neighbouring disciplines: no statistical inference is made (correlated
samples inapplicable); each computational check's coverage is stated and
matched above (evidence contract), with the one mismatch in Finding 1.

## (c) Weakest steps re-derived

1. **(b): itineraries are constant on complementary arcs.** Let A be an open
   arc between consecutive points of S_m. For k < m, f^k(A) avoids {seam,
   gamma_j}: otherwise some x in A lies in f^{-k}(seam) = f^{-(k-1)}(gamma_j)
   (k >= 1) or in f^{-k}(gamma_j), both inside S_m. By induction f^k is
   continuous on A: f^{k-1}(A) avoids the seam, and f is continuous on the
   circle at every non-seam point (at gamma_j the left limit is
   2^{j+1} = seam = f(gamma_j)). So f^k(A) is a connected subset of the
   circle minus {seam, gamma_j}, whose two components (2^j, gamma_j) and
   (gamma_j, 2^{j+1}) each carry one letter. Cut points: letter cells and
   branch domains are closed on the left, so f and the coding are
   right-continuous, and composition preserves right-continuity because
   f(x) >= f(c) for x just right of c on the same branch. Hence
   p_j(m) <= #arcs = |S_m| <= m+1. Sound.
2. **(c): the arc-plus-Lemma-T count.** An odd x with dwell_j(x) >= L takes
   L-1 continuing steps, each equal to f with valuation equal to the region
   letter ((a)(iv)), so its integer v-word of length L-1 equals the
   f-itinerary of the arc of S_{L-1}'s complement containing x. Its letter
   sum E_w >= E_min(L) because the internal word of a run has no 11
   (L329(b)), so among m = L-1 letters at most ceil(m/2) are 1s. The parity
   vector of the first E_w T-steps is determined by w (each letter v gives
   one odd step and v-1 even steps), so by the Terras bijection (L329(c))
   all such x in a given arc share one residue class mod 2^{E_w}, and a
   residue class mod 2^E meets a half-open interval of length ell in at most
   ell/2^E + 1 points. Summing over at most L arcs of total length 2^j
   gives 2^{j-E_min(L)} + L. Arcs sharing an itinerary are handled because
   the count is per arc. gamma_j has dwell 1 and never enters. Sound.
3. **(e): Abel summation.** For x in X = {L_0 <= dwell < L*}, dwell_j(x)
   = L_0 + #{L : L_0 < L <= dwell_j(x)}; summing over X gives
   L_0 |X| + sum_{L_0 < L < L*} #{x in X : dwell >= L} <= L_0 N(L_0)
   + sum_{L_0 < L < L*} N(L) since |X| <= N(L_0) and each layer count is at
   most N(L) (including x with dwell >= L* only loosens). Inserting (c) and
   bounding the finite geometric sum by the infinite tail gives
   2^j delta'(L_0) + Q_j(L_0). The tail closed forms: E_min = 3t for m = 2t
   and 3t+1 for m = 2t+1, pairs sum to (3/2) 8^{-t}, geometric sum
   (12/7) 8^{-t_0}; the odd-L_0 case adds the lone term (1/2) 8^{-t_0} to
   (3/14) 8^{-t_0}, total 5/7. Sound; all four displays recomputed exactly.

Also re-derived: the comparison algebra. With t = 2^{j-E_min(L)}, W = W(L-1):
if t >= 1/2, old - new = t(2W-1) - L >= W - L - 1/2; if t < 1/2,
old - new = W - t - L > W - L - 1/2; both positive once W(L-1) >= L+1, which
holds for L >= 6 by W(5) = 7 and W(m+1) - W(m) = W(m-4) >= 2 for m >= 5 (from
W(m) = W(m-2) + W(m-3) applied twice; valid for m >= 5). The L <= 5 cases
reduce to the exact list of seven points.

## (d) Strongest attack

The strongest attack was on (b) and its consumer (c): find a real point of
C_j whose m-step itinerary is not constant on its S_m-arc, or a coincidence
or chain death that makes the cut set undercount the itineraries, and hence
an odd x in B_j whose realizers escape the L arcs of (c). I built the
partition by a route different from the author's: forward refinement of
cells with their exact affine images (no preimage computation), splitting a
cell only where its image straddles gamma_j. If the author's backward chain
missed a boundary, the forward route would produce more cells than |S_m|;
if a cut in S_m were spurious, it would produce fewer. Over j = 2..16,
m <= 20 the two routes agree exactly at every (j, m), the cell count is
<= m+1, and every split point is a chain point f^{-k}(gamma_j). Extending to
400 pullbacks for j <= 60, gamma_j is never periodic, and the only ways the
chain stops are deaths in the gap (j = 2..6), which shrink S_m and can only
lower p_j(m) (observed: p_3(m) = 51 for m >= 50). The attack failed because
the containment "every boundary lies in S_m" is forced by the topology
(any letter change at step k on an arc requires f^k to hit gamma_j or the
seam, or f^i to hit the seam for some i < k, all pullbacks in S_m), and the
counting in (c) needs only containment, never exactness (Finding 3 records
that the statement's word "exactly" outruns the proof without affecting the
bound).

A second serious attack targeted (c) directly by exhaustive census to
j = 20 (about one million odd integers, dwell computed independently of
`tools`), looking for any (j, L) with N_j(L) > 2^{j-E_min(L)} + L, and (e)
for every admissible L_0. None was found; the bound is never within a
factor 2.25 of being tight on this range, consistent with the +L being a
worst-case allowance for arcs rather than a typical cost.

## (e) Dependencies

Dependency reading used: the frozen `standing_rows.md` at 715492558, as
supplied. I could not read the live ledger under the no-search rule
(Limitation 1); the grader should confirm none of the three rows changed
between 715492558 and verdict filing.

| Claim | Row at 715492558 | How L335 uses it | Consumed? |
| --- | --- | --- | --- |
| L329 | proved, tier 1 | Setting and definitions (T, Syracuse step, B_j, j-run, dwell, internal word, b_j, E_min, W and its recurrence, L*, hover run). Load-bearing: (a) letter dichotomy in (a)(iv) and (c); (b) no-11 exclusion giving E_w >= E_min(L) in (c); (c) Lemma T / residue pinning in (c); (c)'s multiplicative law and W's recurrence in the comparison. (d), (e), (f) and the GUARD are compared or carried, not consumed. | Yes, load-bearing; tier 1, no stale mark in the supplied row. Nothing beyond the statement is used: the proof uses L329(a) exactly as stated ("3x+1 >= 2^{j+2}" iff "x >= b_j+1"), L329(b)'s no-11 only (not no-222), and the Terras bijection in the form stated. |
| L325 | proved, tier 1 | (a): non-eventually-periodic orbits have pairwise distinct values, used for the orbit corollary of (c) and the distinct hover entries in (f). (c)(5) names the occupancy currency in (f). (b), (e) not used. | Yes, load-bearing for the orbit corollaries only; tier 1. The block-integer clauses (a)-(e) do not consume it. |
| L330 | proved, tier 1 | (e) is cited in (f) as the criterion being widened ("which remains true"); the 18/25 figure is quoted. No proof step uses L330; (a)-(d) are not cited. | No (comparison only). Declared in `depends_on`; harmless over-declaration. |
| L327 | not supplied; assignment marks it undeclared | FENCES "(the L327(c) ceiling applies)", the proof's Remark, and (implicitly) the 2^j/3 + 3 capacity figure in (f) Display 2. | No; limitation and comparison text only (Finding 4). No inequality in (a)-(f) depends on it. |
| L93 | context only (scope paragraph) | "existence half ... context, not an input". | No. |

Every claim consumed as a premise on which the proof's validity rests (L329,
L325) stands at tier 1 with no stale mark in the supplied rows. No
batch-internal citations. The conditional structure of (f) (cap hypothesis)
and of the orbit corollaries (distinct values) is exposed in the statement.

## Verdict

**refutation-failed.**

Every quantified clause of (a)-(f) was re-derived and, where computational,
recomputed by a structurally different route or on a wider range than the
author's evidence, and no defect in a load-bearing step was found. The
findings are evidence-coverage and wording matters: the sharpness census
sentence is not re-run by the subject's evidence (but is true, verified
here), (g) carries an unproved heuristic sentence under an explicit
exploratory label, "exactly" in (b) outruns the proof without affecting the
bound, L327 is cited but undeclared in limitation text, and dwell_j may be
infinite in an open edge case that the clauses tolerate. None of these is a
disproof of the frozen statement nor an unsupported inference in a step the
theorem content rests on. Clause (g) is not certified by this verdict; it is
carried under the statement's own "not theorem content" label (Finding 2),
and the grader should rule on its placement.

## Limitations

1. Dependency standing was read from the frozen `standing_rows.md` only; the
   live `collatz/standing.md` at verdict filing was not consulted, per the
   no-search rule. The grader should confirm the L325, L329, L330 rows are
   unchanged.
2. L327 and L93 were not opened; their roles were judged from the frozen
   statement and proof text (and the assignment's marked quotations). If
   L327(b)'s capacity figure differs from 2^j/3 + 3, the only affected text
   is the non-load-bearing linear-growth sentence in (f).
3. The claim's card body beyond the statement and scope paragraph, the
   card's front-matter tier, and any prior review material were outside the
   subject and were not read; nothing here speaks to them.
4. The census legs (mine to j = 20, the author's to j = 12) are finite
   verification of clauses that the proof establishes for all j; they add
   confidence, not coverage. The 0-hovers observation to j = 20 is a datum,
   not a cap.
5. The periodicity scan for gamma_j (j <= 60, 400 pullbacks) is finite and
   supports Finding 3's characterisation only on that range; the (b) bound
   does not depend on it.
6. I did not attempt to determine whether a T-cycle inside a single block
   exists (Finding 5); the clauses do not need that question resolved.
7. `evidence/_index.md` in the extraction carries the standard cut; I take
   its remaining text as the complete evidence index within the subject.

## Independence facts (summary)

Fresh context; read only the extraction folder, `tools/` (the four files
and listings named above), `wiki/verification.md` and `wiki/anatomy.md`
"Tiers"; the assignment note (with its marked L327/L93 quotations) was the
only other text received, from the commissioning script; no messages from
any agent; no delegation; no interactive commands; no edits outside the
review folder and scratch; the frozen revision 715492558 resolves in the
read-only worktree and is the revision the extraction names.
