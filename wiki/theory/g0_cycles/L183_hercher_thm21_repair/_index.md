---
name: theory/g0_cycles/L183_hercher_thm21_repair
desc: |
  L183 (Hercher Thm 21 repair): (A) the printed proof of Hercher's
  Theorem 21 uses upper bounds on later window minima where lower
  bounds are needed; for its window the bound does not follow from
  the cited lemmas (whole-cycle witness). (B) Theorem 21':
  cycle-lemma anchored window, width sum_l 3/(2^{v_l}-1), reproducing
  Hercher's integer ladder exactly. (C) The printed statement holds:
  the author's corrigendum, re-derived. Proved.
tags: []
sources: []
id: L183
statement: |
  For the accelerated map C(n) = n/2 (n even), (3n+1)/2 (n odd), let
  an m-cycle have local minima n_1..n_m (cyclic), k_i >= 1 odd steps
  after n_i, K = sum k_i odd members, L even members, all elements
  > X0 > 765, delta = log2 3, S(j) = (delta^j - 1)/(delta - 1),
  x_i = log2(n_i + 1), T(n_i) = sum_{t=0}^{k_i-1} 1/C^t(n_i), and
  v = (m2/m) K / S(m2) for a window length m2.
  (A) GAP: in the printed proof of Theorem 21 of Hercher
  (arXiv:2201.00406v3; its Theorem 21 and proof read identically in
  JIS 26 (2023) art. 23.3.5), the step
  concluding T(n_{m-m2+1+l}) < 3/(2^v - 1)^delta from
  n_{m-m2+1+l} < n_{m-m2+1}^{delta^l} <= n_{m-m2+1}^delta is
  unjustified twice over (the middle inequality is false for l >= 2;
  both displayed bounds are upper bounds where a lower bound on
  n_{m-m2+1+l} is needed). For the window the printed proof takes
  (any m2 consecutive minima with k-sum >= (m2/m) K), neither that
  conclusion nor the aggregate window bound
  sum T(n_i) < 3/(2^v - 1) + 3(m2 - 1)/(2^v - 1)^delta follows from
  the ingredients it cites: at m = 91, K = 7e11, m2 = 47,
  X0 = 704 2^60 an explicit configuration satisfies [H] Lemma 8 at
  every minimum, Lemma 20 on all m cyclic pairs, the floor and
  sum k_i = K, with a window that is k-maximal among the m cyclic
  windows and contains 42 minima equal to X0 + 1, where both bounds
  fail. (B) THEOREM 21' (repair): if a positive
  integer m2 <= m satisfies Theorem 21's premise
  S(m2) log2((162/97) X0) <= (m2/m) K,
  then with v_l = (l/m) K / S(l): delta < (K+L)/K < delta +
  W_rep/(3 K ln 2), where W_rep = (97(m-m2)+73)/(54 X0) +
  sum_{l=1}^{m2} 3/(2^{v_l} - 1) for m2 <= m-2 (first term 3/X0 at
  m2 = m-1, absent at m2 = m). The l = m2 term equals the printed
  leading window term (v_{m2} = v); W_rep is strictly tighter than
  the printed W at every Theorem 23 calibration round and reproduces
  Hercher's printed integer ladder exactly. (C) PRINTED STATEMENT
  (the author's corrigendum to JIS art. 23.3.5, re-derived): Theorem
  21 holds as printed. Under its premise, for a window of m2
  consecutive minima maximizing sum x_i, the window's sum of T(n_i) is
  < sum_{j=0}^{m2-1} 3/(2^{delta^j v} - 1) <= 3/(2^v - 1) +
  3(m2 - 1)/(2^v - 1)^delta; maximizing sum k_i instead does not
  suffice (the window in (A) is k-maximal). The vertex sum is below
  W_rep's window sum for m2 >= 2, and with it the seven Theorem 23
  rounds give the same integers. WEAKENING FLAG: Theorem
  21' does not formally imply printed Theorem 21 (at m2 = 2 the
  repaired later term exceeds the printed one); consumers of the
  printed formula rest on (C). [map: accelerated C;
  odd-step blocks]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:30:00Z
updated: 2026-11-05T19:55:59Z
---

# theory/g0_cycles/L183_hercher_thm21_repair

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L183_hercher_thm21_repair/_proof|_proof]]: Part A: the printed proof of Hercher's Theorem 21 breaks at the
step bounding later window minima (upper bound used as lower); a
whole-cycle witness shows the cited toolkit cannot close it for
the printed window. Part B: Theorem 21' -- cycle-lemma anchor
(Lemma A), suffix chains (Lemma B), exponent monotonicity
(Lemma C). Part C: the printed statement -- window of maximal
x-sum (Lemma D), convex vertex bound (Lemma E). Consumer map:
Thm 23 + Cor 24 rows 1-3.

[[theory/g0_cycles/L183_hercher_thm21_repair/evidence/_index|evidence/]]: Machine evidence for L183: certified constants from independent
routes, Lemma C on the working grid, the part-A whole-cycle witness
checked against every cited ingredient (and the front-loaded
configuration's missing completion), the seven-round m = 91
calibration ladder re-derived from scratch in all three width
modes (exact integer match), per-round strict ordering of the
widths, the m2 = 2 reversal, and (full) the 185-ladder Corollary 24
coverage sweep plus the m = 92 stall.

***

Hercher's Theorem 21 is the window width bound feeding the m-cycle
exclusion ladder: whenever a window length m2 satisfies the premise,
the cycle ratio (K+L)/K is pinned to a certified-width interval above
delta, and the least-denominator step (Hercher's Lemma 22) converts
each width into a jump of the K lower bound. The printed proof of
that theorem contains a genuinely broken step; this claim documents
the gap (part A), proves a repaired theorem that bounds every window
minimum separately (part B, Theorem 21'), and re-derives the author's
own repair of the proof (part C), which proves the printed statement.

## Significance

Theorem-21-based certificates in the corpus re-rest on Theorem 21'
where their coverage is machine-checked. The W92* endgame
(L227-L232), the ladder-stall analysis (L119, the Hercher ladder
stall) and the q7 ladder anatomy (L136) all consume window-width
bounds of this shape, and the crown's width-kill arithmetic quotes
W_rep's window sum directly. Consumers of the printed formula itself,
L119's by-product rows (m <= 100/124/186/669) among them, rest on
part C, which proves the printed statement at every m2 satisfying
the premise. Hercher's printed integer ladder -- and with it Theorem
23's statement "There is no m-cycle with m <= 91" -- stands under
each repair: part C proves the printed widths themselves, and the
sharper widths of part B and of part C's vertex bound land in the
same Lemma-22 cells at every calibration round.

The honest conditionality is part of the claim: parts B and C consume
[H] Lemma 8, Lemma 20 (part C also at the pair entering its window),
Remark 7, Theorem 14 (its proof runs as Lemma 12's, which ends with
the printed note that the bound holds for all sums over consecutive
local minima), and Theorem 16, plus the floor X0 (provenance per
artifact) -- each re-derived or read at proof level; see
[[theory/g0_cycles/L183_hercher_thm21_repair/_proof|_proof]]. Downstream in
the ladder sit Lemma 22 and the printed SdW Theorem 3(d) entry and
ceiling bands. No claim here depends on the broken printed step.

## The weakening flag

Theorem 21' proves a different statement than printed Theorem 21, and
the two widths are incomparable in general: strictly tighter at every
measured calibration point (large m2), but at m2 = 2 the repaired
later term 3/(2^{v_1} - 1), with v_1 = v (delta+1)/2 ~ 1.29 v,
exceeds the printed 3/(2^v - 1)^delta ~ 3/2^{1.585 v}; the inequality
(delta - 1) m2 + 1 >= delta^{m2} needed for termwise domination holds
only at m2 = 1. So the repair does NOT formally imply printed Theorem
21. The printed statement does not need it: part C proves it
directly, so a consumer of the printed formula at any m2 satisfying
the premise rests on part C without a per-consumer check. The consumer map (in
[[theory/g0_cycles/L183_hercher_thm21_repair/_proof|_proof]]) enumerates every
Theorem-21 consumer in the published paper -- Theorem 23 and
Corollary 24 rows 1-3 consume, and each is also covered by Theorem 21'
by machine check; Corollary 19, the other Corollary 24 rows, Theorem
27, Remark 28 and Corollary 29 do not consume.

## How to verify

Run `evidence/main.py` (sub-second quick, about four seconds full). It
re-derives the constants from independent routes, certifies Lemma C
and the m2 = 2 reversal, machine-checks the part-A whole-cycle witness
against every cited ingredient (and that the front-loaded
configuration has no whole-cycle completion), re-runs the seven-round
m = 91 calibration ladder from scratch in all three width modes --
printed, Theorem 21' and part C's vertex width (premise, m2 selection,
widths, least-denominator step, SdW ceiling -- all re-implemented;
every mode must reproduce Hercher's seven printed integers exactly)
-- and certifies W_vtx < W_rep < W_printed in every round; the full
mode re-runs the 185-ladder Corollary 24 coverage sweep (m = 92..276
at the JIS floor 695 2^60) and the m = 92 stall. Then read the proof
page: part A is checkable against the published proof text; parts B
and C are self-contained given the [H] inventory above.

## Standing

Proved (part A: the printed step is not derivable from the cited
ingredients for the printed proof's window; part B: Theorem 21' with
the stated inventory; part C: the printed statement, with the same
inventory and the window of maximal x-sum). The calibration and
coverage findings: all seven Theorem 23 rounds reproduce exactly under
Theorem 21' with strictly tighter widths (relative tightening between
1e-30 and 4.3e-12 per round), and under part C's vertex width, which
is below W_rep in every round; Corollary 24 rows 1-2 are covered as
printed, row 3 at its certified value 4.6403e18 rather than the JIS
print's 4.68e18 at m <= 276 (arXiv v3, the held text, prints row 3 as
m <= 369, K > 4.64e18) -- independently reconfirming the print
discrepancy recorded on L119, the Hercher ladder stall, which predates
and is unrelated to the gap. The m = 92 stall is mode-independent
(identical fixpoints), while the m = 92 transition pair moves down by
~5.5e10 (relative ~3e-12) under the tighter width -- the only measured
divergence, in the expected direction. Qualifier, mirroring L119's:
what is certified per mode is the adjacent pair itself -- STALL at X0*
and EXCLUDED at X0* + 1, unconditional; reading X0* as the exact
largest stalling X0 additionally assumes ladder-outcome monotonicity
in X0, which is unproved. Part C answers the
[[research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth/_index|printed_statement_truth]]
door. Author-recorded (tier 0): no independent verification record
(paths, date, scope, verdict) is retained under `evidence/verify/`;
the standing rests on the proof and evidence named here.

**Literature.** [[../library/hercher_2023_no_mcycles_91/_index|The cycles shelf's
Hercher 2023 card holds this claim's object text and records the
author's corrigendum]]: part A is a finding about the printed proof of
its Theorem 21, part B repairs it from the paper's own inventory ([H]
Lemma 8, Lemma 20, Remark 7, Theorem 14, Theorem 16, each re-derived
or read at proof level), and part C re-derives the corrigendum's
argument from the same inventory, with the window choice it needs
made explicit, so the source is consumed at printed strength
throughout.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the Hercher-capstone stratum's foundation: the repaired
Theorem 21' is the window bound every ladder and W92* width
certificate re-rests on]].

## Roadmap

- [x] Part A: the printed gap documented, the whole-cycle witness
  machine-checked against every cited ingredient.
- [x] Part B: Theorem 21' proved; all seven calibration rounds
  reproduce exactly in every width mode with strictly tighter
  widths; consumer coverage machine-checked per consumer (Theorem
  23, Corollary 24 rows 1-3).
- [x] Part C: the printed statement proved along the author's
  corrigendum, answering
  [[research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth/_index|printed_statement_truth]].
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [ ] Ladder-outcome monotonicity in X0 is unproved: the transition
  pair is certified as the adjacent pair itself, and reading X0* as
  the exact largest stalling X0 assumes the unproved monotonicity.

**Next:**

1. Prove (or refute) ladder-outcome monotonicity in X0 -- it would
   upgrade the transition-pair reading here and on L119.

## Research

Approaches and exploratory work concerning L183 are collected in
[[research/g0_cycles/hercher_thm21_repair_l183/_index|its research collection]].
