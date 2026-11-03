---
name: theory/g0_cycles/L183_hercher_thm21_repair/_proof
desc: |
  Part A: the printed proof of Hercher's Theorem 21 breaks at the
  step bounding later window minima (upper bound used as lower); a
  whole-cycle witness shows the cited toolkit cannot close it for
  the printed window. Part B: Theorem 21' -- cycle-lemma anchor
  (Lemma A), suffix chains (Lemma B), exponent monotonicity
  (Lemma C). Part C: the printed statement -- window of maximal
  x-sum (Lemma D), convex vertex bound (Lemma E). Consumer map:
  Thm 23 + Cor 24 rows 1-3.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T22:39:09Z
---

# theory/g0_cycles/L183_hercher_thm21_repair/_proof

***

Notation ([H] = Hercher arXiv:2201.00406v3; [HJ] = the same paper as
JIS 26 (2023) art. 23.3.5; [HC] = the author's corrigendum to [HJ],
dated June 14, 2026 on the JIS article page and recorded on the
library card): C(n) = n/2 for even n, (3n+1)/2 for odd
n; an m-cycle has local minima n_1, ..., n_m (cyclic), k_i >= 1
odd steps directly after n_i, K = sum k_i, L = number of even steps,
delta = log2 3, T(n_i) = sum_{t=0}^{k_i-1} 1/C^t(n_i), x_i =
log2(n_i + 1), and X0 is the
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
rescued by rereading. The printed proof's window is any m2
consecutive minima with k-sum >= (m2/m) K, and the ingredients it
cites constrain a cycle through Lemma 8 (k_i <= log2(n_i + 1)),
Lemma 20 (n_{i+1} < n_i^delta on every cyclic pair, n_{m+1} := n_1),
the floor (n_i > X0) and the total sum k_i = K. At Hercher's own
first calibration round (m = 91, K = 7e11, m2 = 47, X0 = 704 2^60)
the following configuration satisfies all of them, with the window
n_45, ..., n_91:

- n_t = 2^{e_t} - 1 for t = 1, ..., 49, where e_1 = 109 and
  e_{t+1} = floor(delta e_t) - 1, so the minima climb from the floor
  at nearly the largest rate Lemma 20 allows (e_44 = 42446166136,
  e_45 = 67275581623, e_48 = 267864052923, e_49 = 424554479173);
- n_t = X0 + 1 for t = 50, ..., 91;
- k_t = 1 except k_47 = 7581467816, k_48 = e_48 and k_49 = e_49,
  which make sum k_t = K exactly.

Lemma 8 holds at every minimum (2^e - 1 is -1 mod 2^k for k <= e,
and X0 + 1 is odd); Lemma 20 holds on all 91 cyclic pairs, since
e_{t+1} + 1 <= delta e_t with e_t >= 2 gives 2^{e_{t+1}} - 1 <
(2^{e_t} - 1)^delta, the descent into the floor and the steps along
it are immediate, and the closing pair n_1 < (X0 + 1)^delta follows
from e_1 + 1 <= delta log2(X0 + 1). The window's k-sum, K - 44, is
the largest of the 91 cyclic window sums. The printed proof's sound
step holds here (log2(n_45 + 1) = e_45 >= v ~ 84.02), but each of the
42 window minima equal to X0 + 1 has T = 1/(X0 + 1), far above
3/(2^v - 1)^delta, and together they give a window T-sum of at least
42/(X0 + 1) > 5.1e-20, against
3/(2^v - 1) + 46 * 3/(2^v - 1)^delta < 1.6e-25. So neither the
per-term conclusion nor the aggregate bound the proof goes on to use
follows from these ingredients: the step needs new leverage, not a
rereading. (Whether an actual Collatz cycle can realize such a
configuration is irrelevant: the printed proof claims the deduction
from those lemmas alone.) The evidence machine-checks every one of
these constraints and both failures.

The simplest window of this kind is front-loaded -- k_{m-m2+1} =
ceil((m2/m) K) - (m2 - 1) with n_{m-m2+1} = 2^{k_{m-m2+1}} - 1, and
every other window minimum at X0 + 1 with k = 1 -- and it meets the
cited constraints along the window. It completes to no cycle at this
round, however: Lemma 20 on the m - m2 + 1 pairs from n_m through the
complement to n_{m-m2+1} forces log2(n_{m-m2+1} + 1) <
delta^45 log2(X0 + 2) < 7.1e10, while k_{m-m2+1} = 361538461493. The
witness above lets the complement climb for that reason, and puts
nearly all of K into the window, which makes the window k-maximal as
well; part C uses that.

## B. The repair: Theorem 21'

The fix is to choose the window at a cycle-lemma anchor instead of by
the printed averaging argument. That single change gives every SUFFIX
of the window its fair share of K, so the Lemma 8 + 20 chain can be
started at EVERY window position, giving each window minimum its own
certified lower bound.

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
everything the printed proof's window satisfied, with the same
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
delta + sum_i T(n_i)/(3 K ln 2); AM-GM argument, read sound)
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
   The repair costs nothing at every calibration point; part C's
   vertex width is smaller still in every round.
3. *Inventory (honest conditionality).* Theorem 21' still consumes
   [H] Lemma 8, Lemma 20, Remark 7, Theorem 14 (with the printed
   arc-validity note), and Theorem 16 -- each read at proof level
   (Lemma 20's printed proof sound and self-contained given Lemma 8;
   Theorem 14's arc validity inherited from the note closing Lemma
   12's proof, p. 7; Theorem 16's AM-GM
   argument sound) -- plus the floor X0 (provenance per artifact)
   and, downstream in the ladder, Lemma 22 (printed proof sound,
   re-implemented in the evidence) and the SdW Theorem 3(d)
   entry/ceiling bands (printed inputs, provenance-flagged). Part C
   consumes the same inventory. No claim here depends on the broken
   step of printed Theorem 21.

## C. The printed statement: the window of maximal x-sum

[HC] repairs the printed proof itself and keeps the printed width:
it chooses the window differently, so that the Lemma 20 chain closes
around the window, and then bounds the window's sum by convexity.
This part re-derives that argument, with the window choice it needs
made explicit.

**Lemma D (closing constraint).** In an m-cycle with all elements
> X0 > 3, fix 1 <= m2 <= m and let the window of m2 cyclically
consecutive minima n_{s+1}, ..., n_{s+m2} maximize sum x_i over the m
such windows. Then (i) its x-sum is at least (m2/m) K; (ii) x_{i+1} <
delta x_i for every pair of consecutive minima n_i, n_{i+1} of the
cycle; and (iii) x_{s+1} < delta x_{s+m2}.

*Proof.* (i) Lemma 8 gives x_i >= k_i, so sum_i x_i >= K. Each
minimum lies in exactly m2 of the m windows, so the m window sums add
up to m2 sum_i x_i, and the largest is at least (m2/m) sum_i x_i >=
(m2/m) K. (ii) Lemma 20 gives n_{i+1} < n_i^delta, so n_{i+1} + 1 <
n_i^delta + 1 <= (n_i + 1)^delta (t^delta is superadditive on t >= 0
for delta >= 1); taking log2 gives x_{i+1} < delta x_i, and Lemma 20
holds for i = m with n_{m+1} := n_1. (iii) If m2 = m, the minima
n_{s+m2} and n_{s+1} are consecutive in the cycle and (ii) applies.
If m2 < m, the window n_s, ..., n_{s+m2-1} has x-sum equal to the
chosen window's minus x_{s+m2} plus x_s, so maximality gives
x_s <= x_{s+m2}; with (ii) at the pair (n_s, n_{s+1}),
x_{s+1} < delta x_s <= delta x_{s+m2}. QED.

Maximality of the k-sum would give only k_s <= k_{s+m2}, which does
not compare x_s with x_{s+m2}. The part-A witness has a k-maximal
window with x_44 > x_91, and that window's T-sum is far above the
bound proved below, so the window must be chosen by its x-sum.

**Lemma E (vertex bound).** Let m2 >= 1 and V > S(m2), and let P be
the set of y in R^{m2} with y_j >= 1 for all j, y_{j+1} <= delta y_j
for j = 1, ..., m2 - 1, y_1 <= delta y_{m2}, and
y_1 + ... + y_{m2} >= V. With u = V/S(m2), every y in P satisfies

    f(y) := sum_j 3/(2^{y_j} - 1) <= sum_{j=0}^{m2-1} 3/(2^{delta^j u} - 1).

*Proof.* On t > 0, 3/(2^t - 1) = 3 sum_{r>=1} 2^{-rt} is convex and
decreasing, so f is convex and decreasing in each coordinate. P is a
polyhedron containing no line (y >= 1), so it is the convex hull of
its vertices plus its recession cone, whose directions are
nonnegative (the bound y >= 1 must survive along the ray). Moving
along a recession direction does not increase f, and a convex
function on a polytope peaks at a vertex, so f on P is at most its
largest value at a vertex. No point of P has a coordinate equal to 1:
if y_i = 1, the chain read cyclically from position i gives
y_{i+t} <= delta^t, so the coordinates sum to at most S(m2) < V. A
vertex therefore has m2 linearly independent active constraints among
the m2 chain constraints and the sum constraint. All m2 chain
constraints active force y_{m2} = delta^{m2} y_{m2}, so y = 0, which
is not in P; hence the sum constraint is active, together with
m2 - 1 chain constraints. If the inactive one runs from position p
to position p + 1 (cyclically), the coordinates read from position
p + 1 are u', delta u', ..., delta^{m2-1} u', and the active sum
constraint gives u' S(m2) = V, so u' = u. Every vertex is thus a
cyclic rotation of (u, delta u, ..., delta^{m2-1} u), and f takes the
right-hand side at each. QED.

**Theorem 21 (as printed; part C).** Let an m-cycle have K odd
members, L even members, all elements > X0 > 765, and suppose the
positive integer m2 <= m satisfies Theorem 21's premise. With
v = (m2/m) K / S(m2):

    delta < (K+L)/K < delta + W/(3 K ln 2),
    W = (97(m-m2)+73)/(54 X0) + 3/(2^v - 1) + 3(m2-1)/(2^v - 1)^delta

for 1 <= m2 <= m-2; for m2 = m-1 the first term improves to 3/X0; for
m2 = m it is absent.

*Proof.* Choose the window of Lemma D and relabel cyclically so that
it is n_{m-m2+1}, ..., n_m. By [H] Remark 7, T(n_i) < 3/n_i =
3/(2^{x_i} - 1), so the window's T-sum is below
f(x_{m-m2+1}, ..., x_m). By Lemma D that vector lies in P with
V = (m2/m) K, and V > S(m2) because the premise gives
V >= S(m2) log2((162/97) X0) with log2((162/97) X0) > 1. Lemma E
with u = v then bounds the window's T-sum by the vertex sum, and

    sum_{j=0}^{m2-1} 3/(2^{delta^j v} - 1)
        <= 3/(2^v - 1) + 3(m2-1)/(2^{delta v} - 1)
        <= 3/(2^v - 1) + 3(m2-1)/(2^v - 1)^delta,

the first step because delta^j v >= delta v for j >= 1, the second
because (2^v - 1)^delta + 1 <= 2^{delta v} (superadditivity of
t^delta). The complement is the consecutive arc n_1, ..., n_{m-m2},
bounded exactly as in part B ([H] Theorem 14; 3/X0 at m2 = m-1; empty
at m2 = m), and [H] Theorem 16 finishes. QED.

The vertex width W_vtx, the complement term plus
sum_{j=0}^{m2-1} 3/(2^{delta^j v} - 1), is what the argument proves
before its last relaxation; the evidence runs it as a third ladder
mode, and it reproduces Hercher's seven round integers exactly.

**Remark (part B against part C).** For 1 <= j <= m2 - 1,
v_{m2-j} < delta^j v. Write A(n) = S(n)/n, the average of 1, delta,
..., delta^{n-1}, so that v_l = (K/m)/A(l). Then delta^j A(m2 - j) is
the average of the top m2 - j terms delta^j, ..., delta^{m2-1} of the
increasing sequence 1, delta, ..., delta^{m2-1}, which exceeds the
average A(m2) of all m2 terms; that is the claim. So for j >= 1 the
vertex sum's term 3/(2^{delta^j v} - 1) is below W_rep's term with
l = m2 - j, and the two share the term for j = 0, l = m2:
W_vtx < W_rep whenever m2 >= 2. Part B keeps one thing part C does
not give: a lower bound on each window minimum separately
(log2(n_{m-l+1} + 1) >= v_l), where part C bounds only the window's
sum.

## Statement reconciliation

The claim statement and the proof page agree on all three parts, the
width forms, the weakening flag, and the consumer map; the
machine-checked constants (the witness exponents, the seven
calibration integers, the 185-ladder row minima 7.7692e19 /
2.7444e19 / 4.6403e18, the row-3 print discrepancy against 4.68e18)
are recorded on this page and the card, and the evidence re-derives
all of them. No discrepancy to reconcile.

## The weakening flag

Theorem 21' proves a DIFFERENT statement than printed Theorem 21:
W_rep is not comparable to the printed W in general. It is strictly
tighter at every measured calibration and rerun point (large m2), but
for small m2 it can exceed the printed W: at m2 = 2 the repaired
later term is 3/(2^{v_1} - 1) with v_1 = v (delta+1)/2 ~ 1.29 v,
LARGER than the printed 3/(2^v - 1)^delta ~ 3/2^{1.585 v} (and the
two widths share their remaining terms exactly, since v_2 = v).
Termwise domination ((delta - 1) m2 + 1 >= delta^{m2}) holds only at
m2 = 1. So Theorem 21' does NOT formally imply printed Theorem 21.
Part C proves the printed statement directly, so no consumer of the
printed formula needs a check against Theorem 21'; the map below
records, for each consumer in [HJ], its coverage by Theorem 21' as
well.

## Consumer map

Every "Theorem 21" occurrence in [HJ], checked at page level (intro
mentions, the statement itself, and four proof-level citations). Each
consumer rests on part C as printed; the entries also record its
coverage by Theorem 21':

- **Theorem 23 (no m-cycles, m <= 91): CONSUMES; covered.** Its proof
  runs seven explicit Theorem 21 rounds. All seven reproduce exactly
  under Theorem 21' -- the same m2 sequence 47/67/77/82/86/88/91 and
  the same seven integers 5267319278509397 ...
  7941964418702608664581, outcome EXCLUDED against the SdW ceiling --
  with W_rep strictly tighter in every round, landing in the same
  Lemma-22 cells (hence the identical integer ladder). Theorem 23's
  conclusion stands under part C or under Theorem 21', with the SdW
  entry input and the floor.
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

The corpus consumers L135 (difference lattice autocorrelation), L136
(q7 ladder anatomy) and L119 (Hercher ladder stall) consume printed
Theorem 21 statement-level, which part C proves; their empirics
(stalls, fixpoints, floor laws) also match repaired-mode re-runs
exactly wherever re-run. L119's by-product rows (m <=
100/124/186/669), which are not among the Theorem 21' coverage checks
above, rest on part C.

## Machine check

`evidence/main.py` re-implements the full pipeline on the shared
tools layer -- delta = log2 3 enclosures cross-checked against
integer-power anchors, ln 2 by two independent series, fractional
powers of 2 by square-root chains with outward rounding, the premise
and all three width formulas with audited bound directions (window
terms with certified floor(v_l) >= 4096 take the over-bound
3/(2^{v_l}-1) <= 6 2^-4096 instead of an astronomical exact power),
and the least-denominator step by classical simplest-fraction descent
on a certified superset interval. Quick mode (under a second)
certifies Lemma C on the grid l < 300, the part-A whole-cycle witness
(the floor, Lemma 8 at every minimum, Lemma 20 on all 91 cyclic
pairs, sum k = K, k-maximality of the window, x_44 > x_91, and both
failures) together with the front-loaded configuration's missing
completion, the seven-round calibration in all three width modes with
exact integer match, the printed formula's last-round width (above the
1.11e-43 the proof of Theorem 23 prints), the per-round strict ordering
W_vtx < W_rep < W_printed, and the m2 = 2 reversal; full mode (about
four seconds) adds the 185-ladder Corollary 24 coverage sweep and the
m = 92 stall (both modes stall identically at X0 = 704 2^60). Exit 0
iff all checks pass.
