---
name: theory/g0_cycles/L183_hercher_thm21_repair/_proof
desc: |
  Part A: the printed proof of Hercher's Theorem 21 breaks at the
  step bounding later window minima (upper bound used as lower;
  counter-configuration shows the cited toolkit cannot close it).
  Part B: Theorem 21' -- cycle-lemma anchored window (Lemma A),
  per-position suffix chains (Lemma B), exponent monotonicity
  (Lemma C); width sum_{l=1}^{m2} 3/(2^{v_l}-1). Consumer map:
  Thm 23 + Cor 24 rows 1-3 consume, all covered by machine check.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:39:09Z
---

# theory/g0_cycles/L183_hercher_thm21_repair/_proof

***

Notation ([H] = Hercher arXiv:2201.00406v3; [HJ] = the same paper as
JIS 26 (2023) art. 23.3.5): C(n) = n/2 for even n, (3n+1)/2 for odd
n; an m-cycle has local minima n_1, ..., n_m (cyclic), k_i >= 1
odd steps directly after n_i, K = sum k_i, L = number of even steps,
delta = log2 3, T(n_i) = sum_{t=0}^{k_i-1} 1/C^t(n_i), and X0 is the
verified floor (every element of a nontrivial cycle exceeds X0;
X0 > 765 throughout, as in [H] Remark 31). Write
S(j) = (delta^j - 1)/(delta - 1).

## A. The gap in the printed proof of Theorem 21

**Theorem 21 as printed.** If a positive integer m2 <= m satisfies

    S(m2) * log2((162/97) X0) <= (m2/m) K,

then with v = (m2/m) K / S(m2):

    delta < (K+L)/K < delta + W/(3 K ln 2),
    W = (97(m-m2)+73)/(54 X0) + 3/(2^v - 1) + 3(m2-1)/(2^v - 1)^delta

(for m2 = m-1 the first term improves to 3/X0; for m2 = m it is
absent).

**Where the printed proof breaks.** Both published renderings agree
([H] pp. 13-14, the quoted step on p. 14; the [HJ] text is identical
up to typesetting). The proof
opens soundly: a pigeonhole/averaging argument picks m2 consecutive
minima with k-sum >= (m2/m) K, w.l.o.g. n_{m-m2+1}, ..., n_m. [H]
Lemma 8 gives k_i <= log2(n_i + 1); [H] Lemma 20 (n_{i+1} <
n_i^delta) chains forward to k_{i+l} < delta^l log2(n_i + 1); summing
over the window bounds its k-sum by log2(n_{m-m2+1} + 1) S(m2),
whence log2(n_{m-m2+1} + 1) >= v: the FIRST window minimum satisfies
n_{m-m2+1} >= 2^v - 1, so T(n_{m-m2+1}) < 3/(2^v - 1) by [H] Remark 7
(T(n) < 3/n). Then, verbatim:

> Now this gives T(n_{m-m2+1}) < 3/(2^v - 1) and, since
> n_{m-m2+1+l} < n_{m-m2+1}^{(delta^l)} <= n_{m-m2+1}^delta,
> we get the inequality T(n_{m-m2+1+l}) < 3/(2^v - 1)^delta.

This step is unjustified twice over:

1. The middle inequality n^{delta^l} <= n^delta is FALSE for l >= 2
   (for n > 1, delta^l > delta makes n^{delta^l} > n^delta).
2. Both displayed bounds on n_{m-m2+1+l} are UPPER bounds (they come
   from Lemma 20 chained forward). An upper bound on n cannot yield
   an upper bound on T(n) ~ 3/n; that needs a LOWER bound on
   n_{m-m2+1+l}, and none is derived.

**Not derivable from the cited toolkit.** The deduction cannot be
rescued by rereading: consider the relaxation actually licensed by
the ingredients the proof invokes at that point -- Lemma 8
(n_i >= 2^{k_i} - 1), Lemma 20 (n_{i+1} < n_i^delta), the floor
(n_i > X0), and the max-sum window (window k-sum >= (m2/m) K). The
following configuration satisfies ALL of them with the window's later
minima at the floor: k_{m-m2+1} = ceil((m2/m) K) - (m2 - 1) with
n_{m-m2+1} = 2^{k_{m-m2+1}} - 1 (huge), and k_i = 1 with n_i = X0 + 1
at every other window position (Lemma 20 downward holds since
X0 + 1 < n_{m-m2+1}^delta; Lemma 8 holds since 2^1 - 1 <= X0 + 1).
In this configuration every later window term contributes
T = 1/(X0+1) -- the generic Theorem-14 rate -- while the printed
conclusion asserts T < 3/(2^v - 1)^delta, astronomically smaller
whenever the premise holds. So the conclusion does NOT follow from
{Lemma 8, Lemma 20, floor, max-sum window}: the step needs new
leverage, not a rereading. (Whether an actual Collatz cycle can
realize such a front-loaded k-vector is irrelevant: the printed proof
claims the deduction from those lemmas alone.) The evidence
machine-checks this configuration at Hercher's own first calibration
round (m = 91, K = 7e11, m2 = 47, X0 = 704 2^60): every cited
constraint verified, the printed conclusion certifiably violated.

## B. The repair: Theorem 21'

The fix is to choose the window at a cycle-lemma anchor instead of by
max-sum. That single change gives every SUFFIX of the window its fair
share of K, so the Lemma 8 + 20 chain can be started at EVERY window
position, giving each window minimum its own certified lower bound.

**Lemma A (cycle-lemma anchor).** Let k_1, ..., k_m > 0 be reals in
cyclic order with sum K. There is an index e* such that for every
l = 1, ..., m, the sum of the l cyclically-consecutive terms ENDING
at e* is at least (l/m) K.

*Proof.* Let S_0 = 0, S_t = k_1 + ... + k_t, and D_t = S_t - (t/m) K,
so D_0 = D_m = 0; extend D periodically (D_{t+m} = D_t, consistent
since D_m = D_0). Choose t* in {1, ..., m} maximizing D_{t*}. For
1 <= l <= m, the sum of the l terms ending at position t* is
S_{t*} - S_{t*-l} read cyclically, which equals
D_{t*} - D_{t*-l} + (l/m) K >= (l/m) K, since D_{t*} >= D_{t*-l} by
maximality (using periodicity when t* - l < 0). QED.

**Lemma B (per-position chain).** In an m-cycle with all elements
> X0 > 3, for any local minimum n_j and any l >= 1 (indices cyclic),

    k_j + k_{j+1} + ... + k_{j+l-1} <= log2(n_j + 1) * S(l),

strictly for l >= 2 (at l = 1 equality is realizable within the
hypotheses: k_j = log2(n_j + 1) exactly when n_j = 2^{k_j} - 1, the
a = 1 case of Lemma 8).

*Proof.* As in the printed proof of Theorem 21 (this part is sound):
k_j <= log2(n_j + 1) by Lemma 8 (n_j = a 2^{k_j} - 1 for a positive
integer a) -- the l = 1 case, with equality iff a = 1; Lemma 20
gives n_{j+1} < n_j^delta, so n_{j+1} + 1 <
n_j^delta + 1 <= (n_j + 1)^delta, hence by induction k_{j+t} <=
log2(n_{j+t} + 1) < delta^t log2(n_j + 1) for t >= 1; sum the
geometric series (every term after the first is strict, so the sum
is strict for l >= 2). Only the non-strict combined form is
consumed downstream (Theorem 21' uses n >= 2^{v_l} - 1).
(Lemma 20's own printed proof is sound and self-contained given
Lemma 8; it needs n_j > 3, supplied by X0 > 765.) QED.

**Lemma C (monotonicity of the exponent ladder).** For K, m fixed,
define v_l = (l/m) K / S(l) for l >= 1. Then v_l is strictly
decreasing in l.

*Proof.* v_l = (K/m)(delta - 1) g(l) with g(x) = x/(delta^x - 1).
h(x) := delta^x - 1 - x delta^x ln(delta) has h(0) = 0 and h'(x) =
-x delta^x ln^2(delta) < 0 for x > 0, so delta^x - 1 <
x delta^x ln(delta) on x > 0, which is exactly g'(x) < 0. QED.

**Theorem 21' (repaired window bound).** Let an m-cycle have K odd
members, L even members, all elements > X0 > 765, and suppose the
positive integer m2 <= m satisfies Theorem 21's premise

    S(m2) * log2((162/97) X0) <= (m2/m) K.

With v_l = (l/m) K / S(l) (so v_{m2} = v, and v_l >= v for l <= m2 by
Lemma C):

    delta < (K+L)/K < delta + W_rep/(3 K ln 2),
    W_rep = (97(m-m2)+73)/(54 X0) + Sum_{l=1}^{m2} 3/(2^{v_l} - 1)

for 1 <= m2 <= m-2; for m2 = m-1 the first term improves to 3/X0; for
m2 = m it is absent.

*Proof.* By Lemma A applied to (k_1, ..., k_m) there is an anchor e*
such that every cyclic run of l terms ending at e* has k-sum >=
(l/m) K, for all l = 1..m. Relabel cyclically (as in the printed
proof's w.l.o.g.) so e* = m, and take the window to be the m2
consecutive minima n_{m-m2+1}, ..., n_m. In particular the FULL
window (l = m2) has k-sum >= (m2/m) K, so this window satisfies
everything the printed max-sum window satisfied, with the same
premise and the same v.

For each l = 1, ..., m2 consider the window minimum n_{m-l+1} (l
steps from the window's end). The l-term run starting there ends at
position m = e*, so by the anchor property its k-sum is >= (l/m) K,
while Lemma B bounds that same k-sum by log2(n_{m-l+1} + 1) S(l).
Combining:

    log2(n_{m-l+1} + 1) >= (l/m) K / S(l) = v_l,

i.e. n_{m-l+1} >= 2^{v_l} - 1 > 0, and by [H] Remark 7 (T(n) < 3/n):
T(n_{m-l+1}) <= 3/(2^{v_l} - 1). Summing over l = 1..m2 bounds the
window's T-sum by Sum_{l=1}^{m2} 3/(2^{v_l} - 1).

The complement is an arc of m - m2 CONSECUTIVE minima (the window is
one consecutive block), so [H] Theorem 14 applies to it verbatim --
[H] ends the proof of Lemma 12 noting that its bound holds for all
sums over m1 consecutive local minima, Theorem 14's proof runs "as in
the proof of Lemma 12", and Corollary 17 applies Theorem 14 to such
cyclic runs -- giving (97(m-m2)+73)/(54 X0) for
1 <= m2 <= m-2. For m2 = m-1 the complement is the single minimum n_1
with T(n_1) < 3/X0 (Remark 7 + floor); for m2 = m it is empty. Adding
the two bounds and inserting into [H] Theorem 16 (delta < (K+L)/K <
delta + sum_i T(n_i)/(3 K ln 2); AM-GM argument, re-read sound)
yields the claim. QED.

**Remarks.**

1. *Same premise, same gate.* Theorem 21' consumes exactly Theorem
   21's premise; the ladder round structure and the m2 selection rule
   are unchanged. Since v_l >= v >= log2((162/97) X0) for every
   l <= m2 (Lemma C + premise), every window minimum also clears
   (162/97) X0 - 1, so the printed proof's sanity remark (window
   terms at least as good as Theorem 14's rate) transfers to ALL
   window terms, not just the first.
2. *Quantitative comparison.* The l = m2 term equals the printed
   leading window term 3/(2^v - 1) exactly. The later terms
   3/(2^{v_l} - 1) (l < m2) decay far faster than the printed flat
   3(m2-1)/(2^v - 1)^delta at the calibration scales: measured on
   Hercher's own Theorem 23 run (m = 91, X0 = 704 2^60, entry 7e11),
   W_rep < W_printed in every round, by 1e-30 to 4.3e-12 relative.
   The repair costs nothing at every calibration point.
3. *Inventory (honest conditionality).* Theorem 21' still consumes
   [H] Lemma 8, Lemma 20, Remark 7, Theorem 14 (with the printed
   arc-validity note), and Theorem 16 -- each re-read at proof level
   (Lemma 20's printed proof sound and self-contained given Lemma 8;
   Theorem 14's arc validity inherited from the note closing Lemma
   12's proof, p. 7; Theorem 16's AM-GM
   argument sound) -- plus the floor X0 (provenance per artifact)
   and, downstream in the ladder, Lemma 22 (printed proof sound,
   re-implemented in the evidence) and the SdW Theorem 3(d)
   entry/ceiling bands (printed inputs, provenance-flagged). No claim
   here depends on the broken step of printed Theorem 21.

## Statement reconciliation

The claim statement and the proof page agree on both parts, the width
form, the weakening flag, and the consumer map; the machine-checked
coverage constants (the seven calibration integers, the 185-ladder
row minima 7.7692e19 / 2.7444e19 / 4.6403e18, the row-3 print
discrepancy against 4.68e18) are recorded on this page and the card,
and the evidence re-derives all of them. No discrepancy to reconcile.

## The weakening flag

Theorem 21' proves a DIFFERENT statement than printed Theorem 21:
W_rep is not comparable to the printed W in general. It is strictly
tighter at every measured calibration and rerun point (large m2), but
for small m2 it can exceed the printed W: at m2 = 2 the repaired
later term is 3/(2^{v_1} - 1) with v_1 = v (delta+1)/2 ~ 1.29 v,
LARGER than the printed 3/(2^v - 1)^delta ~ 3/2^{1.585 v} (and the
two widths share their remaining terms exactly, since v_2 = v).
Termwise domination ((delta - 1) m2 + 1 >= delta^{m2}) holds only at
m2 = 1. So the repair does NOT formally imply printed Theorem 21, and
consumers are NOT lifted automatically: each is covered by machine
check, per the map below. Any other work that consumed the printed
formula at small m2 with tight margins would need its own recheck --
none exists in [HJ] (its small-m2 rounds are complement-dominated,
where the two formulas agree to ~1e-19 relative).

## Consumer map

Every "Theorem 21" occurrence in [HJ], checked at page level (intro
mentions, the statement itself, and four proof-level citations):

- **Theorem 23 (no m-cycles, m <= 91): CONSUMES; covered.** Its proof
  runs seven explicit Theorem 21 rounds. All seven reproduce exactly
  under Theorem 21' -- the same m2 sequence 47/67/77/82/86/88/91 and
  the same seven integers 5267319278509397 ...
  7941964418702608664581, outcome EXCLUDED against the SdW ceiling --
  with W_rep strictly tighter in every round, landing in the same
  Lemma-22 cells (hence the identical integer ladder). Theorem 23's
  conclusion stands under Theorem 21' + the SdW entry input + the
  floor, exactly as before.
- **Corollary 24, rows 1-3 (m <= 98: K > 7.76e19; m <= 117:
  K > 2.74e19; m <= 276: K > 4.68e18): CONSUME; covered at the
  certified values.** All 185 ladders m = 92..276 at the JIS floor
  695 2^60 re-run under Theorem 21': per-band minima of the final
  certified K bounds are 7.7692e19, 2.7444e19, and 4.6403e18. Rows
  1-2 are covered as printed; row 3 is covered at its CERTIFIED value
  4.6403e18 but NOT at its printed 4.68e18 -- independently
  reconfirming, per m, the print discrepancy recorded on L119 (the
  Hercher ladder stall), which predates and is unrelated to the gap.
  (arXiv v3, the held text, prints row 3 as m <= 369: K > 4.64e18 and
  attributes only the first two rows to Theorem 21, p. 16.)
- **Corollary 24, remaining rows except the last: do NOT consume**
  (they follow from Corollary 19, a computer-assisted version of
  Corollary 17, whose chain is Theorem 14 + Theorem 16 -- no window
  argument).
- **Corollary 24, last row (all m: K > 7.2e10): does NOT consume**
  (external inputs plus the floor).
- **Theorem 27 (m-free width): does NOT consume.** Its proof cites
  only the sound Theorem-16 reduction step shared by both proofs; the
  actual bound comes from Lemma 26 plus the Theorem-14-style
  consecutive-partial-sum decomposition. No Lemma-20 chain, no
  window, no broken step.
- **Remark 28: does NOT consume** (pure Theorem 27 consequence).
- **Corollary 29: does NOT consume** (the Lemma-26/Section-4 track;
  computer-assisted, provenance-flagged as such).

Prior corpus consumers L135 (difference lattice autocorrelation),
L136 (q7 ladder anatomy) and L119 (Hercher ladder stall) consumed
printed Theorem 21 statement-level; their empirics (stalls,
fixpoints, floor laws) match repaired-mode re-runs exactly wherever
re-run, so their conclusions inherit the repair through this claim,
except L119's by-product rows (m <= 100/124/186/669): they are not
among the covered consumers above and rest on the printed Theorem 21
statement, as L119 records.

## Machine check

`evidence/main.py` re-implements the full pipeline on the shared
tools layer -- delta = log2 3 enclosures cross-checked against
integer-power anchors, ln 2 by two independent series, fractional
powers of 2 by square-root chains with outward rounding, the premise
and both width formulas with audited bound directions (window terms
with certified floor(v_l) >= 4096 take the over-bound 3/(2^{v_l}-1)
<= 6 2^-4096 instead of an astronomical exact power), and the
least-denominator step by classical simplest-fraction descent on a
certified superset interval. Quick mode (< 1 s) certifies Lemma C on
the grid l < 300, the part-A counter-configuration, the seven-round
calibration in both width modes with exact integer match, the
per-round strict tightening, and the m2 = 2 reversal; full mode
(~3 s) adds the 185-ladder Corollary 24 coverage sweep and the
m = 92 stall (both modes stall identically at X0 = 704 2^60). Exit 0
iff all checks pass.
