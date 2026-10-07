---
name: theory/g0_cycles/L183_hercher_thm21_repair
desc: |
  L183 (Hercher Thm 21 repair): (A) the printed proof of Hercher's
  Theorem 21 has an unjustified step -- an upper bound on later
  window minima used where a lower bound is needed -- not derivable
  from the paper's own toolkit (counter-configuration). (B) Theorem
  21': same premise, cycle-lemma anchored window; width
  sum_l 3/(2^{v_l}-1), strictly tighter at every calibration round,
  reproducing Hercher's integer ladder exactly. Weakening flag: 21'
  does not imply printed 21. Proved.
tags: []
sources: []
id: L183
statement: |
  For the accelerated map C(n) = n/2 (n even), (3n+1)/2 (n odd), let
  an m-cycle have local minima n_1..n_m (cyclic), k_i >= 1 odd steps
  after n_i, K = sum k_i odd members, L even members, all elements
  > X0 > 765, delta = log2 3, S(j) = (delta^j - 1)/(delta - 1).
  (A) GAP: in the printed proof of Theorem 21 of Hercher
  (arXiv:2201.00406v3; its Theorem 21 and proof read identically in
  JIS 26 (2023) art. 23.3.5), the step
  concluding T(n_{m-m2+1+l}) < 3/(2^v - 1)^delta from
  n_{m-m2+1+l} < n_{m-m2+1}^{delta^l} <= n_{m-m2+1}^delta is
  unjustified twice over (the middle inequality is false for l >= 2;
  both displayed bounds are upper bounds where a lower bound on
  n_{m-m2+1+l} is needed), and the conclusion is not derivable from
  the ingredients the proof cites ([H] Lemma 8, Lemma 20, the floor,
  the max-sum window): an explicit front-loaded configuration
  satisfies all of them with later window terms T = 1/(X0+1), at the
  generic order-1/X0 rate. (B) THEOREM 21' (repair): if a positive
  integer m2 <= m satisfies Theorem 21's premise
  S(m2) log2((162/97) X0) <= (m2/m) K,
  then with v_l = (l/m) K / S(l): delta < (K+L)/K < delta +
  W_rep/(3 K ln 2), where W_rep = (97(m-m2)+73)/(54 X0) +
  sum_{l=1}^{m2} 3/(2^{v_l} - 1) for m2 <= m-2 (first term 3/X0 at
  m2 = m-1, absent at m2 = m). The l = m2 term equals the printed
  leading window term (v_{m2} = v); W_rep is strictly tighter than
  the printed W at every Theorem 23 calibration round and reproduces
  Hercher's printed integer ladder exactly. WEAKENING FLAG: Theorem
  21' does not formally imply printed Theorem 21 (at m2 = 2 the
  repaired later term exceeds the printed one); consumer coverage is
  per-consumer machine check, never automatic. [map: accelerated C;
  odd-step blocks]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:50:03Z
---

# theory/g0_cycles/L183_hercher_thm21_repair

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L183_hercher_thm21_repair/_proof|_proof]]: Part A: the printed proof of Hercher's Theorem 21 breaks at the
step bounding later window minima (upper bound used as lower;
counter-configuration shows the cited toolkit cannot close it).
Part B: Theorem 21' -- cycle-lemma anchored window (Lemma A),
per-position suffix chains (Lemma B), exponent monotonicity
(Lemma C); width sum_{l=1}^{m2} 3/(2^{v_l}-1). Consumer map:
Thm 23 + Cor 24 rows 1-3 consume, all covered by machine check.

[[theory/g0_cycles/L183_hercher_thm21_repair/evidence/_index|evidence/]]: Machine evidence for L183: certified constants from independent
routes, Lemma C on the working grid, the part-A
counter-configuration checked against every cited ingredient, the
seven-round m = 91 calibration ladder re-derived from scratch in
both width modes (exact integer match), per-round strict
tightening, the m2 = 2 reversal, and (full) the 185-ladder
Corollary 24 coverage sweep plus the m = 92 stall.

***

Hercher's Theorem 21 is the window width bound feeding the m-cycle
exclusion ladder: whenever a window length m2 satisfies the premise,
the cycle ratio (K+L)/K is pinned to a certified-width interval above
delta, and the least-denominator step (Hercher's Lemma 22) converts
each width into a jump of the K lower bound. The printed proof of
that theorem contains a genuinely broken step; this claim documents
the gap (part A) and proves a repaired theorem (part B, Theorem 21')
that every downstream consumer can rest on instead.

## Significance

Theorem-21-based certificates in the corpus re-rest on Theorem 21'
where their coverage is machine-checked. The W92* endgame
(L227-L232), the ladder-stall analysis (L119, the Hercher ladder
stall) and the q7 ladder anatomy (L136) all consume window-width
bounds of this shape; L119's by-product rows (m <= 100/124/186/669)
are not among the covered consumers and rest on the printed Theorem
21 statement; the crown's width-kill
arithmetic quotes W_rep's window sum directly. Because the repair is
strictly tighter at every calibration point and lands in the same
Lemma-22 cells, Hercher's printed integer ladder -- and with it
Theorem 23's statement "There is no m-cycle with m <= 91" -- survives the
repair unchanged, with a sound proof underneath.

The honest conditionality is part of the claim: Theorem 21' consumes
[H] Lemma 8, Lemma 20, Remark 7, Theorem 14 (its proof runs as Lemma
12's, which ends with the printed note that the bound holds for all
sums over consecutive local minima), and Theorem 16, plus the floor X0
(provenance per artifact) -- each re-derived or re-read at proof level; see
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
21, and no consumer is lifted automatically: each is covered by
machine check. The consumer map (in
[[theory/g0_cycles/L183_hercher_thm21_repair/_proof|_proof]]) enumerates every
Theorem-21 consumer in the published paper -- Theorem 23 and
Corollary 24 rows 1-3 consume and are covered; Corollary 19, the
other Corollary 24 rows, Theorem 27, Remark 28 and Corollary 29 do
not consume. Any other work consuming the printed formula at small
m2 with tight margins would need its own recheck.

## How to verify

Run `evidence/main.py` (sub-second quick, ~3 s full). It re-derives the
constants from independent routes, certifies Lemma C and the m2 = 2
reversal, machine-checks the part-A counter-configuration, re-runs
the seven-round m = 91 calibration ladder from scratch in BOTH width
modes (premise, m2 selection, widths, least-denominator step, SdW
ceiling -- all re-implemented; both modes must reproduce Hercher's
seven printed integers exactly), and certifies W_rep < W_printed in
every round; the full mode re-runs the 185-ladder Corollary 24
coverage sweep (m = 92..276 at the JIS floor 695 2^60) and the m = 92
stall. Then read the proof page: part A is checkable against the
published proof text; part B is self-contained given the [H]
inventory above.

## Standing

Proved (part A: the printed step is not derivable from the cited ingredients;
part B: Theorem 21' with the stated inventory). The calibration and coverage
findings: all seven Theorem 23 rounds reproduce exactly under Theorem 21' with
strictly tighter widths (relative tightening between 1e-30 and 4.3e-12 per
round); Corollary 24 rows 1-2 are covered as printed, row 3 at its certified
value 4.6403e18 rather than the JIS print's 4.68e18 at m <= 276 (arXiv v3, the
held text, prints row 3 as m <= 369, K > 4.64e18) -- independently reconfirming
the print discrepancy recorded on L119, the Hercher ladder stall, which predates
and is unrelated to the gap. The m = 92 stall is mode-independent (identical
fixpoints), while the m = 92 transition pair moves down by ~5.5e10 (relative
~3e-12) under the tighter width -- the only measured divergence, in the expected
direction. Qualifier, mirroring L119's: what is certified per mode is the
adjacent pair itself -- STALL at X0* and EXCLUDED at X0* + 1, unconditional;
reading X0* as the exact largest stalling X0 additionally assumes ladder-outcome
monotonicity in X0, which is unproved. Whether the printed Theorem 21 statement
is itself true remains open and unpursued; see the
[[research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth/_index|printed_statement_truth]]
door. Author-recorded (tier 0): no independent verification record (paths,
date, scope, verdict) is retained under `evidence/verify/`; the standing rests
on the proof and evidence named here. On 2026-10-07 the statement's part (A)
clause on the counter-configuration's later window terms was corrected from "at
the generic 3/X0 rate" to "T = 1/(X0+1), at the generic order-1/X0 rate", the
value the configuration gives (_proof.md section A, "Not derivable from the
cited toolkit"; evidence/main.py check 3(b)). On 2026-10-07 the
statement's citation gloss "(arXiv:2201.00406v3 = JIS 26 (2023) art.
23.3.5)" was narrowed to say that Theorem 21 and its proof read
identically in the two texts (_proof.md section A, "Where the printed
proof breaks"), since L4's proof page records that the two texts
differ elsewhere in load-bearing constants (its Definition 4 floor
X_0 and Corollary 19).

**Literature.** [[../library/hercher_2023_no_mcycles_91/_index|The cycles shelf's
Hercher 2023 card holds this claim's object text]]: part A is a
finding about the printed proof of its Theorem 21, part B repairs it
from the paper's own inventory ([H] Lemma 8, Lemma 20, Remark 7,
Theorem 14, Theorem 16, each re-derived or re-read at proof level),
so the source is consumed at printed strength throughout.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the Hercher-capstone stratum's foundation: the repaired
Theorem 21' is the window bound every ladder and W92* width
certificate re-rests on]].

## Roadmap

- [x] Part A: the printed gap documented, the counter-configuration
  machine-checked against every cited ingredient.
- [x] Part B: Theorem 21' proved; all seven calibration rounds
  reproduce exactly in both width modes with strictly tighter
  widths; consumer coverage machine-checked per consumer (Theorem
  23, Corollary 24 rows 1-3).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [ ]
  [[research/g0_cycles/hercher_thm21_repair_l183/doors/printed_statement_truth/_index|printed_statement_truth]]
  (dormant) -- whether the printed Theorem 21 statement is true despite its
  broken proof; no published consumer needs the answer.
- [ ] Ladder-outcome monotonicity in X0 is unproved: the transition
  pair is certified as the adjacent pair itself, and reading X0* as
  the exact largest stalling X0 assumes the unproved monotonicity.

**Next:**

1. Prove (or refute) ladder-outcome monotonicity in X0 -- it would
   upgrade the transition-pair reading here and on L119.
2. The printed-statement question stays dormant until a consumer
   needs the printed width at small m2; L119's by-product rows
   (m <= 100/124/186/669) rest on the printed Theorem 21 statement
   and are the corpus's standing case, unless a per-row recheck under
   Theorem 21' covers them.

## Research

Approaches and exploratory work concerning L183 are collected in
[[research/g0_cycles/hercher_thm21_repair_l183/_index|its research collection]].
