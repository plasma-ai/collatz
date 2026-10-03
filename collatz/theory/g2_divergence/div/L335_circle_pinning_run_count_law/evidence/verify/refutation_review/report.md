---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review/report
title: L335 — refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L335 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): twelve attacks with
  exact-arithmetic checks (the itinerary count by forward refinement on the
  whole stated census range, the law and the pinning step against an
  exhaustive census to j = 15, the comparison law proved uniformly in j,
  the (f) exponent attack, seven planted controls); verdict
  refuted-as-stated, narrowly, on the closing sentence of clause (f); seven
  findings.
tags: []
sources: []
created: 2026-09-18T21:05:00Z
updated: 2026-09-18T21:05:00Z
---

# L335 — refutation-charge whole-claim review

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: no
  authorship of, or prior contact with, L335 or its premises; given only the
  assignment text and the frozen extraction; no messages received; no
  delegation; no search of the tree.
- Frozen subject: the paths named below as of 2026-09-18 (verified in a
  read-only worktree of the repository as it stood on that date;
  `git status --short` is empty).
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing exactly: statement.md, _proof.md, evidence/_index.md,
  evidence/main.py, premises/L325_statement.md, premises/L329_statement.md,
  premises/L330_statement.md, premises/L327_statement.md (marked undeclared),
  standing_rows.md.
- Repository-relative paths the extraction names (the files' own `name:`
  fields and headers give them without the `collatz/` wiki-root prefix):
  - collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md
    (statement field only; depends_on: L325, L329, L330; the card has no
    separate Conventions/Scope paragraph, the statement carries its setting,
    GUARD, FENCES and [map: ...] bracket)
  - collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof.md
  - collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/_index.md
  - collatz/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py
  - premise statement fields of
    collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md,
    collatz/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md,
    collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md,
    collatz/theory/g2_divergence/div/L327_occupancy_criterion_capacity/_index.md
  - collatz/standing.md rows for L325, L329, L330 as of 2026-09-18.
- Law pages read in the worktree: wiki/verification.md (whole page);
  wiki/anatomy.md lines 270-330 (the 'Tiers' section; the line-range read also
  showed the last paragraph of the preceding evidence section, general corpus
  law, not claim-specific).
- Shared package read in the worktree (definitions the evidence imports):
  tools/__init__.py, tools/core/__init__.py, tools/core/maps.py (`syr_step`,
  `v2`, `__all__`), tools/core/harness.py (`Checker`, `evidence_parser`).
- Not read: the L335 card body, any other card, any research page, any
  evidence/verify/ folder, any review or grade (including L330's pending
  review), the L329/L330/L325/L327 proofs.
- Exact claim scope and convention: as restated in section (a) below; setting
  per L329 (T, B_j, b_j, runs, dwell, internal words, E_min, W, L*); the
  statement's own GUARD and FENCES; [map: T; odd points in Syracuse form; runs,
  dwell, and internal words per L329's setting].
- Reviewer code and rerun: `independent.py` in this record folder
  (`python3 independent.py`; pure standard library, exact Fractions, exit 0 on
  pass; ~13 s CPU, about one minute wall), `chain_death.py` beside it (where
  the gamma preimage chain dies), and `plants/` beside it (seven
  planted-control mutations of the author's main.py with their logs, filed as
  unified diffs against the frozen `evidence/main.py`).
- Author evidence rerun (verbatim lines):
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<the read-only worktree root> python3 main.py --quick`
  -> `ALL CHECKS PASS (20 checks)`, exit 0, 0.34 s user (about 1.1 s wall with
  interpreter start-up). Full mode (omit `--quick`) -> `ALL CHECKS PASS
  (20 checks)`, exit 0, 0.35 s user. Interpreter: Python 3.13.12 with `typer`
  installed (needed: `tools/__init__.py` re-exports `tools.cli`, which imports
  typer, so `import tools` fails without it; main.py itself imports only
  `sys`, `fractions` and `tools`).

## (a) Restatement

Setting: T(x) = (3x+1)/2 for odd x, x/2 for even x; j >= 2; B_j = [2^j,
2^{j+1}); b_j = floor((2^{j+2}-2)/3); for odd x, v = v_2(3x+1) and the
Syracuse step x -> (3x+1)/2^v; runs, dwell, internal words,
E_min(L) = (L-1) + floor((L-1)/2), W(m) (no-11, no-222 words), L*(j) =
min{L : E_min(L) >= j+1} as in L329. New: gamma_j = (2^{j+2}-1)/3 (real)
and, for odd x in B_j, dwell_j(x) = number of odd points (x included) that
the T-orbit of x produces in B_j before first leaving it. Clauses (a)-(f)
quantify over ALL odd integers of a block; orbit hypotheses appear only in
the orbit corollaries.

(a) f(x) = (3x+1)/2 on [2^j, gamma_j), (3x+1)/4 on [gamma_j, 2^{j+1}). (i)
Each branch strictly increasing, images [(3 2^j+1)/2, 2^{j+1}) and [2^j,
(3 2^{j+1}+1)/4), inside B_j. (ii) Images disjoint, abutting the gap
[3 2^{j-1}+1/4, 3 2^{j-1}+1/2) of length 1/4; f injective. (iii) (3gamma_j
+1)/2 = 2^{j+1}, (3gamma_j+1)/4 = 2^j; on the circle C_j (2^{j+1} ~ 2^j) f
is an injective orientation-preserving map, continuous except one jump at
the seam, with f^{-1}(seam) = {gamma_j}. (iv) For odd x != gamma_j: x <= b_j
iff x < gamma_j (b_j < gamma_j <= b_j + 1, equality iff j even); gamma_j is
an integer iff j even, then odd, v_2(3gamma_j+1) = j+2 >= 4, next odd point
1, dwell_j(gamma_j) = 1, never internal to a run; while a run continues, the
integer step equals f and the emitted letter v equals the region letter (1
low, 2 high).

(b) p_j(m) = number of length-m letter itineraries of f realized by points of
C_j. The m-step coding partition is cut by S_m = {seam} u {f^{-k}(gamma_j) :
0 <= k <= m-1}, |S_m| <= m+1, itineraries constant on complementary arcs, so
p_j(m) <= m+1 for every m >= 1, j >= 2, cut points included
(right-continuity). Sharpness is a measured-range datum only: equality at
m = L*(j)-1 for j = 2..16 and at every (j, m) with 3 <= j <= 16, m <= 20; at
j = 2 the chain dies at level 1 (19/3 in [25/4, 13/2)), p_2(m) = 3 for
m >= 2; m+1 < W(m) from m = 5 on.

(c) For every j >= 2, L >= 2: #{odd x in B_j : dwell_j(x) >= L} <=
2^{j-E_min(L)} + L. Orbit corollary (distinct-values orbits, L325(a)):
R_j(L) <= 2^{j-E_min(L)} + L. Compared with L329(c)'s W(L-1) max(1,
2^{j+1-E_min(L)}): new smaller for every L >= 6 at every j; old smaller at
exactly (2,3), (2,4), (2,5), (3,4), (3,5), (4,5), (5,5); both stand.

(d) H_j = #{odd x in B_j : dwell_j(x) >= L*(j)} <= L*(j) <= (2/3)(j+1) + 3.

(e) tail(L_0) = sum_{L > L_0} 2^{-E_min(L)} = (12/7) 8^{-L_0/2} (even L_0),
(5/7) 8^{-(L_0-1)/2} (odd L_0); delta'(L_0) = L_0 2^{-E_min(L_0)} +
tail(L_0). For every j >= 2 and 2 <= L_0 < L*(j): 2^{-j} sum_{x odd in B_j,
L_0 <= dwell_j(x) < L*(j)} dwell_j(x) <= delta'(L_0) + Q_j(L_0) 2^{-j},
Q_j(L_0) = L_0^2 + sum_{L_0 < L < L*(j)} L <= L_0^2 + L*(j)^2/2. Displays
delta'(5) = 5/56, delta'(10) = 73/57344 < 13/10^4, delta'(15) = 55/7340032
< 8/10^6, delta'(20) = 143/1879048192 < 8/10^8; decay 2^{-3/2} per step;
Q_j 2^{-j} summable in j; delta' never sums over blocks.

(f) If a divergent orbit's hover runs in B_j (j >= j_1) have dwell <= D_j,
then sum_{hover runs} dwell 2^{-j} <= sum_{j >= j_1} L*(j) D_j 2^{-j} +
finite prefix; any D_j with sum_j L*(j) D_j 2^{-j} < infinity closes the
hover channel. Displays: D_j = 2^j/(j+1)^3 (sum_{j>=2} L*(j)/(j+1)^3 <=
13/12 exactly); D_j = 2^{beta j} for any beta < 1, widening L330(e)'s beta <
18/25; L330(e) "remains true"; the trivial capacity-order cap gives "linear
divergence" and "the hover residual gap is one factor of j^{1+eps} below
capacity".

(g) EXPLORATORY route ledger, "not theorem content": restates (e), (d), (f);
adds "mass mu_j forces non-hover dwells <= c log(1/mu_j), c = (2/3)(1+o(1))";
the spray residual is untouched ((c) prices dwell >= 2 at 2^{j-1} + 2 and
cannot see dwell-1 runs).

GUARD: nothing consumes sub-L3 strip-language results for full T-orbits.
FENCES: real-arc counting bounds integer realizers from above only; no dwell
cap is proved; (c) is per-block and cannot alone give a summable-over-j bound
(L327(c) ceiling); census legs are finite verification only.

## Attacks run

1. **(a) exact recomputation, j = 2..64** (independent.py): branch images,
   gap endpoints (6 2^j+1)/4 < (6 2^j+2)/4, seam identities 3gamma_j + 1 =
   2^{j+2}, low-branch seam candidate (2^{j+1}-1)/3 < 2^j, b_j < gamma_j <=
   b_j+1 with equality iff j even, gamma_j = b_j + 1/3 for odd j, gamma_j odd
   with v = j+2 and successor 1 for even j. Also by hand: 2^{j+2} == 1 (mod 3)
   iff j even; 4^k == 4 (mod 6) gives gamma_j odd. Outcome: all hold.
2. **(a)(iv) integer interface, exhaustive j <= 15** (author: j <= 8, m <= 6):
   for every odd x and every continuing step, v equals the region letter and
   the integer step equals f(x); dwell_j(gamma_j) = 1 for even j; x = b_j and
   b_j + 1 behave per L329(a); no internal word contains 11. Outcome: holds.
3. **(b) itinerary count by a structurally different route**: forward
   refinement of the two-cell partition (cell(a) intersected with f^{-1}(cell(w))
   as exact half-open intervals; sanity: the cells partition B_j with total
   length 2^j), versus the author's backward gamma chain with midpoint
   sampling. p_j(m) <= m+1 for j = 2..16, m <= 20; the SHARPNESS datum holds
   on its whole stated range (equality at m = L*(j)-1 for j = 2..16 and at
   every (j, m), 3 <= j <= 16, m <= 20); p_2(1) = 2, p_2(m) = 3 for
   2 <= m <= 20; all realized words avoid 11 and 222 with letter sum >=
   E_min(m+1). Attempt to construct a circle point whose itinerary no arc
   realizes: fails -- f and the coding are right-continuous and f is locally
   order-preserving from the right, so every cut point carries the itinerary
   of the half-open arc starting at it; the seam is a cut at level 0, so every
   arc is an interval of [2^j, 2^{j+1}). Outcome: (b) holds; datum verified.
   Informational: the chain dies (enters the image gap) at level 49 for j =
   3, 45 for j = 5, 92 for j = 4, 81 for j = 6, so p_3(m) < m+1 from m = 51
   and p_5(m) < m+1 from m = 47 -- the statement's refusal to claim sharpness
   for all m is necessary, not cautious.
4. **(c) composition letters -> parity vector -> Lemma T -> class count**:
   re-derived (section (c) below); exhaustive check j <= 15 that all
   realizers of a common length-(L-1) word lie in one class mod 2^{E_w} with
   E_w >= E_min(L); the law against my own dwell census j = 2..15 (author:
   j <= 12), all L; in-block cycles: a step cap flags none for j <= 15; the
   count for dwell = infinity would still be covered by the argument.
   Tightest ratio count/bound = 0.444 at (j, L) = (15, 3). Outcome: holds.
5. **(c) comparison for all j**: the proof offers only the grid j <= 60,
   L <= 40 plus a growth remark. Reviewer's general argument: with t =
   2^{j-E_min(L)}, if t >= 1/2 then old - new = t(2W(L-1) - 1) - L >=
   W(L-1) - L - 1/2; if t < 1/2 then old - new = W(L-1) - t - L > W(L-1) -
   L - 1/2; so both cases need W(L-1) >= L+1, which holds for L >= 6 because
   W(5) = 7 and W(m+1) - W(m) = W(m-1) - W(m-3) >= 2 for m >= 5. The seven
   exceptions for all j by cases L = 2..5: old < new iff W(L-1) max(1,2t) <
   t + L; L = 2 never (4t < t+2 needs t < 2/3, but t >= 2); L = 3 only j = 2;
   L = 4 only j = 2, 3; L = 5 only j = 2..5 (for t >= 1, 2tW < t + L needs
   t < L/(2W-1) < 1). Grid check j = 2..300, L = 2..120 agrees. Outcome:
   statement true; proof incomplete (Finding 2).
6. **(d)**: H_j <= L*(j) + 1/2 with H_j an integer; L*(j) <= 1 +
   ceil((2j+3)/3) <= (2/3)(j+1) + 2 <= (2/3)(j+1) + 3, and L*(j) >=
   (2/3)(j+1) + 1 (from E_min(L) <= 3(L-1)/2); verified j <= 20000. Outcome:
   holds.
7. **(e)**: tails re-derived (pairs (3/2) 8^{-t}, geometric sum (12/7) 8^{-t_0};
   odd start (1/2) 8^{-t_0} + (3/14) 8^{-t_0} = (5/7) 8^{-t_0}); closed forms
   bracketed by exact partial sums to L = 400 for L_0 = 2..59; four display
   fractions and three decimal comparisons exact (730000 < 745472; 55 10^6 <
   58720256; 143 10^8 < 15032385536); Abel layer sum re-derived; census-mass
   bound checked for every 2 <= L_0 < L*(j), j <= 15 (author: L_0 <= 5);
   Q_j <= L_0^2 + L*(j)^2/2. Outcome: holds.
8. **(f) criterion and displays**: at most H_j <= L*(j) hover runs per block
   by distinct entries; Display 1: (2/3)/n^2 + 3/n^3 <= 1/n^2 iff n >= 9;
   exact partial sum j = 2..300 is 0.35289..., plus 1/301 gives 0.35621... <=
   13/12 -- the certificate is exact (a valid inequality chain), merely loose
   (true total about 0.355); Display 2: linear times geometric; 2 934^10 >
   10^30. Outcome: holds.
9. **(f) closing sentence, exponent attack**: with D_j = 2^j/j^{1+eps},
   sum_j L*(j) D_j 2^{-j} = sum_j L*(j)/j^{1+eps} >= (2/3) sum_j
   (j+1)/j^{1+eps} = infinity for every 0 < eps <= 1 (using L*(j) >=
   (2/3)(j+1) + 1). Numerically, partial sums to j = 2 10^5: 597.7 for eps =
   1/2, and 9.07 for the cap 2^j/j^2. The proof's own sufficient cap is
   2^j/j^{2+eps}, a factor j^{2+eps} below capacity. Outcome: the sentence
   "one factor of j^{1+eps} below capacity" is false as worded (Finding 1).
10. **(f) L330(e) sentences under both dependency readings**: L330(e)'s
    conclusion follows from L329(e) (tier 1: H_j < 6 2^{(7/25)(j+1)}) plus
    distinct entries and the cap hypothesis, exactly as L330(e) displays; it
    also follows from L335(f) Display 2 since 18/25 < 1. So "which remains
    true" is verified independently of L330's standing. Outcome: holds under
    both readings; not a load-bearing premise.
11. **(g), GUARD, FENCES**: separated the (g) sentences that restate (c)-(f)
    from the unproved "c = (2/3)(1+o(1))" inversion (Finding 4); confirmed
    the proof consumes only L329(a), (b), (c), L325(a) and definitions
    (GUARD respected); each FENCE consistent with the proof. The (f) proof's
    parenthetical "(every dwell <= 2^j/3 + 3)" is L327(b)'s capacity figure;
    the remark survives with the elementary cap dwell <= 2^{j-1} (Finding 5).
12. **Evidence rerun and planted controls**: both modes exit 0 with 20
    checks. Mutations of main.py (`plants/`): wrong gamma -> 3 legs fail;
    tail constant 12/7 -> 11/7 -> 2 legs fail; E_min off by one -> 4 legs
    fail; 13/12 -> 1/3 -> certificate leg fails; but weakening the (c) census
    leg to 2^{j-E_min} + L - 1, dropping "+ L", or halving the main term all
    still pass (j <= 9), so the census leg cannot see the law's additive
    structure or a factor 2 (Finding 6). The "0 hovers" leg is a pass/fail
    gate on a datum the statement never asserts (Finding 6). The sharpness
    datum beyond j = 12, m = 12 is quoted, not recomputed (Finding 3).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not found. (a)-(f) quantify over all odd
  x explicitly; orbit corollaries carry the distinct-values hypothesis.
- Induction presupposing termination: not applicable; no induction over
  orbits. Infinite dwell (an in-block cycle, none known) is covered by the
  counting argument, which only uses the first L-1 steps.
- Probabilistic/averaging heuristics presented as proofs: none in (a)-(f).
  (g)'s "c = (2/3)(1+o(1))" is heuristic and labelled EXPLORATORY (Finding
  4).
- Circular use of an equivalent statement: none. Consumed premises are prior
  tier-1 facts (L329(a), (b), (c); L325(a)).
- Exceptional sets dropped: none. gamma_j (dwell 1), cut points (right
  continuity), the seam (a level-0 cut), infinite dwell -- each handled.
- Finite verification cited as more than base-case coverage: **found** for
  the (c) comparison sentence (grid j <= 60 for a for-all-j claim; Finding
  2). The sharpness datum and the census legs are correctly fenced.
- Relaxed/averaged system standing in for the actual objects: the real map f
  is used only for upper bounds on integer realizers, as the FENCE says; the
  integer interface (a)(iv) is exact. Pass.

Named patterns:

- Model-class transport instead of entailment: not applicable.
- Uniformity over an infinite family from finitely many instances: **found**
  in the proof of the comparison sentence (Finding 2); the statement is true
  and the reviewer's argument is uniform in j. Display 1 and the L*(j)
  bound are proved analytically, not by their finite checks. Pass elsewhere.
- Extremal claims audited in the claim's own units: the sharpness datum was
  recomputed as an exact count of realized words by an independent route;
  the "exactly seven points" set recomputed exactly; "smaller for every
  L >= 6" proved. Pass.
- Consequence sentences are claim surfaces: each attacked separately --
  "which remains true" (holds), "widening beta < 18/25" (holds), "p_j(m) =
  m+1 wins from m = 5" (holds), "Q_j 2^{-j} summable" (holds), "decay
  2^{-3/2} per step" (holds as a rate), "(c) cannot see dwell-1 runs"
  (holds), "trivial cap gives linear divergence" (loose: terms grow
  linearly, partial sums quadratically), "one factor of j^{1+eps} below
  capacity" (**fails**, Finding 1).
- Carry hypotheses actually used: orbit corollaries carry distinct values;
  (f) carries divergence and the cap hypothesis; (a)-(e) need none. Pass.
- A composition inherits its unproved premises: L330(e) is not consumed as a
  premise; L327(b)'s figure appears only in a non-load-bearing remark
  (Finding 5). Pass.
- Reproducibility notes are claims: "exit 0, 20 checks, ~0.2 s / ~0.3 s"
  reproduced (exit 0, 20 checks, 0.34 s / 0.35 s user); evidence/_index.md's
  "both modes cover every check" holds. The docstring's PROVENANCE note
  correctly says the fresh scan covers a subrange only (Finding 3).
- Verifier quotations are claims: outside the reviewer's subject (card text
  not read); for the grader.
- Verdict words spelled in full: done throughout.
- Certified-bracket functions fail loudly: main.py's `dwell_of` has no step
  cap and would hang, not lie, on an in-block cycle; acceptable. The
  reviewer's version caps and flags.
- A harness leg with no failing input is decoration: legs 1, 2, 5, 7, 8
  fail under planted errors; the (c) census leg can fail only on gross
  errors (Finding 6); the "0 hovers" leg tests a non-claim (Finding 6).
- A gate that reads caches is defective: main.py recomputes every check
  except that the sharpness datum beyond j = 12, m = 12 is quoted "as
  recorded" (Finding 3).
- Collatz-specific, 2-adic conjugacy misuse: Lemma T is used only in the
  integer direction (equal length-N parity vectors imply congruence mod 2^N);
  no shift-space property is transported. Pass.

Two neighbouring disciplines: correlated samples -- no statistics used, not
applicable; coverage matching -- each computational check is labelled with
its finite range and the statement's fences match, except the retained
evidence's coverage of the sharpness datum (Finding 3).

## (c) Weakest steps, re-derived

1. **Arcs -> residue classes -> count ((b) into (c)).** Discontinuities of
   c o f^i lie in f^{-i}({seam, gamma}) u U_{k<i} f^{-k}(seam) (f is
   discontinuous only at the seam; on the circle f is continuous at gamma
   since f(gamma^-) = 2^{j+1} ~ 2^j = f(gamma)). Since f^{-1}(seam) = {gamma},
   all of these lie in S_m = {seam} u {f^{-k}(gamma) : k <= m-1}; injectivity
   gives at most one point per level, so |S_m| <= m+1. On each open
   complementary arc the itinerary is locally constant, hence constant. Each
   cut point takes the itinerary of the half-open arc starting at it (f and
   the coding are right-continuous and f maps a right neighbourhood into a
   right neighbourhood). For odd x with dwell_j(x) >= L, the first L-1
   integer letters are exactly the f-itinerary of x (a)(iv), the letter sum
   E_w is the T-step count and fixes the parity vector, so Lemma T puts all
   such x in one class mod 2^{E_w}; E_w >= E_min(L) since the word has no 11
   (unconditional arithmetic: (3x+1)/2 >= (3 2^j+1)/2 > b_j). A class meets a
   half-open interval of length l in at most l/2^{E_w} + 1 points; summing
   over the at most L half-open arcs of total length 2^j gives
   2^{j-E_min(L)} + L.
2. **The integer interface (a)(iv).** L329(a): for odd x in B_j the v = 1
   step stays iff x <= b_j, the v = 2 step stays iff x > b_j, v >= 3 always
   exits. If the next odd point stays, v in {1, 2} and matches the region
   letter (x <= b_j iff x < gamma_j for x != gamma_j; gamma_j itself has v =
   j+2 and exits), and the step (3x+1)/2^v is f(x).
3. **(e) layers and tails.** sum_{x in X} dwell = sum_{L>=1} #{x in X : dwell
   >= L} = L_0|X| + sum_{L_0<L<L*} #{x in X : dwell >= L} <= L_0 N(L_0) +
   sum_{L_0<L<L*} N(L); insert (c), extend the finite tail to all L > L_0,
   and divide by 2^j. E_min(L) = 3t for m = 2t and 3t+1 for m = 2t+1 gives
   the two closed forms.

## (d) Strongest attack

The strongest attack on the theorem content targeted the (b)->(c) composition:
find odd x, y in B_j with the same length-(L-1) itinerary but different
classes mod 2^{E_w}, or a circle point whose itinerary no half-open arc
realizes, or an arc count exceeding L. It failed for the reasons in (c)1:
Lemma T is a bijection, right-continuity assigns every cut point to its right
arc, and the seam is a level-0 cut so no arc wraps. Exhaustive checks to
j = 15 found the law loose by a factor above 2 everywhere.

The strongest attack that succeeded is on a consequence sentence of (f): the
exponent in "the hover residual gap is one factor of j^{1+eps} below
capacity". Witness: for D_j = 2^j/j^{3/2} the criterion's series sum_j
L*(j)/j^{3/2} diverges (lower bound (2/3) sum_j j^{-1/2}; partial sum to
2 10^5 exceeds 597), and the same holds for every 0 < eps <= 1; the proof's
own display gives closure only at 2^j/j^{2+eps}. See Finding 1.

## (e) Dependencies

Standing rows read (standing_rows.md as of 2026-09-18):

- L325 -- proved, tier 1 (Lean: `Collatz.L325.claim`).
- L329 -- proved, tier 1.
- L330 -- proved, tier 0 (grade pending in this wave).
- L327 -- not in depends_on; its extraction header records status proved,
  tier 0 (no standing row supplied).

What the proof consumes, and whether it exceeds the premise's statement:

- **L325** (tier 1). (a) pairwise distinct values on non-eventually-periodic
  positive orbits -- load-bearing in (c)'s orbit corollary and (f). (c)(5) --
  named only as the currency sum_j V_j/2^j; definitional. (b), (e) not
  consumed. Nothing beyond the statement is used.
- **L329** (tier 1). The whole setting (definitional). (a) letter dichotomy
  including "every v >= 3 step lands below 2^j" -- load-bearing in (a)(iv)
  and (c). (b) no-11 implies E >= E_min(L) -- load-bearing in (c); L329(b)
  states it for internal words of runs on distinct-values orbits, while L335
  applies it to the first L-1 in-block letters of an arbitrary odd x; the
  arithmetic reason L329(b) itself quotes ("9 2^j + 3 > 8 2^j - 4") is
  unconditional and I re-derived it, so no substantive overreach, though the
  proof could say so. (c) Lemma T -- load-bearing in (c), unconditional. (c)'s
  multiplicative law, (d)'s delta and sqrt2/3, (e)'s hover definition and
  6 2^{(7/25)(j+1)} -- comparison targets and a definition. (f) not consumed.
- **L330** (tier 0, pending). Consumed only by two sentences in (f):
  "supersedes-by-improvement L330(e), which remains true" and "widening
  L330(e)'s beta < 18/25". No step of L335's proof depends on L330(e)'s
  validity. *Current reading (L330 at tier 0 as the frozen row shows):* the
  mentions are identification of the improved target plus an assertion of
  its truth; the assertion is verified here from L329(e) (tier 1) with the
  same distinct-entries argument and the cap hypothesis, and independently
  from L335(f) Display 2 (18/25 < 1). A tier-0 citation that is not
  load-bearing does not fail (e). *Pending-accepted reading (L330 at tier 1):*
  the same, with the "remains true" sentence additionally backed by L330's
  own record. Under both readings (e) is satisfied. Caveat for the grader:
  if L330's pending review had refuted clause (e) specifically, L335's
  "remains true" sentence would fall; my independent derivation says L330(e)
  is true given L329(e), so that can happen only if L329(e) falls.
- **L327** (tier 0, undeclared). Cited by the FENCES sentence ("the L327(c)
  ceiling applies") and the proof's closing Remark as a self-limitation, and
  the (f) proof's parenthetical "(every dwell <= 2^j/3 + 3)" is L327(b)'s
  capacity figure. None of (a)-(f) consumes L327 for a positive assertion;
  the "linear divergence" remark survives with the elementary cap dwell <=
  2^{j-1} (Finding 5). Not an (e) citation.

Dependency reading used for the verdict: the frozen standing as of
2026-09-18 (L325 tier 1, L329 tier 1, L330 tier 0). The verdict does not
change under the pending-accepted reading for L330.

## Findings

1. **(f) closing sentence false as worded -- severity medium; load-bearing
   for itself only (a claim surface), not for the criterion or the two
   displays.** "the hover residual gap is one factor of j^{1+eps} below
   capacity": under the standard reading (any eps > 0), a cap D_j =
   2^j/j^{1+eps} does not satisfy the criterion -- sum_j L*(j)/j^{1+eps} >=
   (2/3) sum_j (j+1)/j^{1+eps} = infinity for 0 < eps <= 1 (L*(j) >=
   (2/3)(j+1) + 1) -- and the proof's own sufficient cap is 2^j/j^{2+eps},
   a factor j^{2+eps} below capacity. The proof sentence "what separates the
   hover channel from closure is exactly one factor of j^{1+eps}: D_j <=
   2^j/j^{2+eps} suffices" is internally inconsistent. The companion phrase
   "the capacity-order trivial cap gives linear divergence" is loose: with
   D_j = 2^j/3 + 3 the terms L*(j)/3 ~ (2/9)(j+1) grow linearly and the
   partial sums grow quadratically; linear growth of partial sums occurs at
   D_j = 2^j/j, which is probably the origin of the one-power slip. (g)'s
   "one polylog below capacity" is consistent with the correct j^{2+eps}.
   Repair: replace "j^{1+eps}" by "j^{2+eps}" in the statement and the proof
   (and say "terms growing linearly" or drop "linear divergence").
2. **(c) comparison sentence proved only on a finite grid -- severity low to
   medium; load-bearing for that sentence only; statement true.** "the new
   law is smaller for every L >= 6 at every j" is supported in _proof.md by
   the grid j = 2..60, L = 2..40 and a growth remark about L, with no
   argument uniform in j (checklist: finite verification cited beyond base
   cases; uniformity over an infinite family from finitely many instances).
   Reviewer's proof: both cases t >= 1/2 and t < 1/2 reduce to W(L-1) >
   L + 1/2, and W(L-1) >= L+1 for L >= 6 by the difference recurrence. The
   "exactly seven points" sentence likewise holds for all j by the case
   analysis in attack 5. Repair: insert the two-case argument.
3. **Retained evidence does not recompute the stated sharpness datum --
   severity low; not load-bearing (the datum is a fenced measured-range
   sentence); datum verified true here.** The statement asserts equality for
   j = 2..16 at m = L*(j)-1 and for all 3 <= j <= 16, m <= 20; main.py
   recomputes j = 3..12, m <= 12 (full mode) plus the j = 2 exception and
   quotes the rest "as recorded" from "the source estate", which is not in
   the extraction. Under the evidence contract cached output warrants
   nothing. The full range costs seconds (my forward-refinement run covers
   it). Repair: set the full-mode ranges to j <= 16, m <= 20.
4. **EXPLORATORY clause (g) inside a proved claim's statement -- severity
   low; not load-bearing.** The sentences restating (c)-(f) are fine. "mass
   mu_j forces non-hover dwells <= c log(1/mu_j) with c = (2/3)(1+o(1))" is
   established nowhere in the proof (it is an informal inversion of
   delta'(L_0) ~ L_0 2^{-3L_0/2}, in forcing phrasing). The label makes the
   clause distinguishable, as corpus law requires, but a tier assertion on
   the statement field would cover text the proof does not establish. For
   the grader: whether a tier-1 statement field may carry a labelled
   exploratory clause, or whether (g) belongs on the research page.
5. **Undeclared row L327 -- severity low; not load-bearing.** Cited in FENCES
   and the proof's Remark as a limitation; the (f) proof's "(every dwell <=
   2^j/3 + 3)" is L327(b)'s tier-0 capacity figure used for an illustrative
   remark that survives with dwell <= 2^{j-1}. No clause (a)-(f) consumes
   L327. Repair: declare it as a cited-context row or reword the remark.
6. **Evidence hygiene -- informational.** (i) The "census fence: 0 hovers in
   scanned range" leg gates the exit code on a datum the statement never
   asserts (a future hover in j <= 12 would turn the evidence red without
   the claim being false); make it informational. (ii) The (c) census leg
   passes even when the checked law is weakened to drop "+ L" or to halve
   the main term (j <= 9; tightest ratio 0.444 at j = 15), so it cannot see
   the law's additive structure; it can fail on gross errors. (iii) `import
   tools` needs the third-party `typer` via `tools/__init__.py`'s re-export
   of `tools.cli`, undeclared for a stdlib-only evidence program.
7. **(b) wording "cut exactly by S_m" -- informational.** The argument
   proves containment of the discontinuity set in S_m, which suffices;
   exactness is not proved or needed. Chain deaths observed: level 1 (j = 2),
   49 (j = 3), 92 (j = 4), 45 (j = 5), 81 (j = 6), so |S_m| < m+1 and
   p_j(m) < m+1 beyond those levels -- consistent with the statement's fence.

## Verdict

**refuted-as-stated**, narrowly: the frozen statement's clause (f) closes
with the quantitative sentence "the hover residual gap is one factor of
j^{1+eps} below capacity", which is false as worded (Finding 1, witness
D_j = 2^j/j^{3/2}); the correct figure, and the proof's own, is j^{2+eps}.
Everything else survived serious attack: (a) in full; (b)'s bound and its
measured-range datum on the whole stated range by an independent route; (c)'s
law, its orbit corollary and both comparison sentences (the latter with the
reviewer's argument supplying the missing for-all-j step, Finding 2); (d);
(e) with all four displays exact; (f)'s criterion, both displays, the
"widening" and "which remains true" sentences under both L330 readings; the
GUARD and every FENCE. The repair is local (one exponent and one phrase in
(f), the two-case argument in (c)'s proof, the evidence ranges of Finding 3);
after it, the record here supports refutation-failed on the repaired
statement, subject to the grader's decision on how much re-review a local
repair needs. If the grader rules the (f) sentence a non-mathematical gloss,
the same record supports refutation-failed on the frozen bytes with Findings
1-3 filed as required repairs.

## Limitations

- Read only the extraction, the two law pages (anatomy: the Tiers section by
  line range, which also showed the last paragraph of the preceding section),
  and the four tools files named above. Did not read any card body, research
  page, evidence/verify/ folder, review or grade; L330's pending grade is
  unknown to me, so the L330 reading is reported both ways.
- The proofs of L325, L329, L330, L327 were not in scope; their statements
  were taken at their recorded standing.
- The claim's card-level Standing/Status text and any verifier quotation on
  it are outside the subject.
- My censuses are finite (j <= 15; sharpness j <= 16, m <= 20, informational
  to j <= 30, m <= 60); they are sanity checks of proved bounds, not
  coverage.
- The (g) heuristic "c = (2/3)(1+o(1))" is not assessable as a theorem and
  was not attempted.
- Bytecode caches: `tools/__pycache__`, `tools/core/__pycache__`,
  `tools/cli/__pycache__` in the shared read-only worktree carry mtime
  14:14:26 today, inside this session's window but matching none of my run
  timestamps; every run I made set `PYTHONDONTWRITEBYTECODE=1`, which I
  verified suppresses bytecode on this interpreter, and 17 other review
  folders were active against the same worktree. No tracked file changed
  (`git status --short` empty). I created, edited or deleted nothing under
  the worktree or the main checkout.

## Independence

- Fresh context: this session received only the assignment text; it has no
  authorship of, or prior involvement with, L335, its premises or the
  divergence area.
- Material allowed and actually read: the frozen extraction listed in the
  subject block; wiki/verification.md and wiki/anatomy.md 'Tiers'; the four
  tools files the evidence imports. Nothing else in the tree was opened; no
  tree-wide search was run (the only listing outside the extraction was the
  names of the other review folders beside this review's own scratch folder,
  not their contents, while checking the bytecode-cache timestamps).
- Subject unchanged: the worktree held the repository as it stood on
  2026-09-18 and its paths are what was read; the extraction folder still
  holds exactly the nine files listed.
- No messages received from any agent or person during the review; no
  delegation; no excluded communication or search exposure occurred.
- Code used: `independent.py` (exact Fractions, standard library only, a
  forward-refinement route structurally different from the author's backward
  cut chain), `chain_death.py`, `plants/` (planted controls), all filed in
  this record folder. The author evidence was rerun verbatim in both modes
  (exit 0, 20 checks each).
