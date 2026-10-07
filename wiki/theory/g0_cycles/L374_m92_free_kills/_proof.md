---
name: theory/g0_cycles/L374_m92_free_kills/_proof
title: 'L374 — proof: the m = 92-stack free kills, ladder closures, and instrument rebuild'
desc: |
  Canonical proof of L374: the hover frame (antipode defect, B0
  rigidity) derived from the cycle equation; the six kills K1-K6 as
  exact-integer certificates; the spine-2/3/4 ladder closures by the
  transferred floor-adic discipline; the K7-K10/NS harvest; the FIFO
  instrument's exact frame and the LIFO refutation as measurement
  record.
tags: []
sources: []
created: 2026-07-23T19:09:39Z
updated: 2026-10-07T20:04:49Z
---

# L374 — proof: the m = 92-stack free kills, ladder closures, and instrument rebuild

***

Map convention throughout: the shortcut map C(n) = n/2 (n even),
(3n + 1)/2 (n odd); on odd elements we use the odd map
x -> (3x + 1)/2^{v_2(3x+1)} and write the cycle by its odd elements.

## 1. Setting

Corner pair (q', p') = (205632218873398596256, 325919355854421968365),
eps := p' - q' log2 3 > 0 (the m = 92 near-miss; L119 stalls the
ladder at K >= q', L183 repairs Theorem 21'), Lambda := eps ln 2. The
spine-j cell is the exponent pair (K, A) = (j q', j p'), j = 2, 3, 4 —
the only multiples that meet the L238 census at m <= 94. Thresholds
(all certified as exact integer floors by the evidence, from integer
atanh series with directed rounding):

- hover thresholds T_j := 1/(2^{(j-1) eps} - 1), so floor(T_2) =
  11235001691093021257301, floor(T_3) = 5617500845546510628650,
  floor(T_4) = 3745000563697673752433;
- Lemma-F cell floors T'_j := (3^K - 2^K)/(2^A - 3^K) at the spine-j
  cell; since 2^A - 3^K = 3^K (2^{j eps} - 1), T'_j is
  1/(2^{j eps} - 1) minus a (2/3)^K-scale correction, and its floor
  coincides with the tower floor at multiplier j (spine-2: ...628650,
  spine-3: ...752433, spine-4: 2808750422773255314324).

The pinch integers X*_j(m) — the largest possible minimum of a
spine-j cycle whose word has m local minima, m in {92, 93, 94} — are
consumed as named [L183] conditionals exactly as filed (values
gate-checked by a two-precision re-derivation of the pinch formula in
the evidence; their truth stands on L183, not on this page):
X*_2(92) = 5617500845546510628651 = floor(T_2)/2 rounded up,
X*_2(93) = 5617502083371206990701, X*_2(94) = 9258477707015769427028,
X*_3(93) = 3745000563697673752438, X*_3(94) = 3745018765190677345614,
X*_4(93) = 2808750422773255314326, X*_4(94) = 2808750422773266481959.

A hypothetical cycle at the spine-j cell has odd elements x_r,
r in Z/K, with v_r := v_2(3 x_r + 1) summing to A. Its minimum x_min
satisfies x_min == 3 (mod 4) and v_2(3 x_min + 1) = 1 (at a minimum
both odd neighbors are >= x_min; x == 1 (mod 4) would give
x_1 <= (3x + 1)/4 < x).

## 2. The hover frame

Write y_r := x_{r+q'} (the antipode orbit at lag q'), A_r := the sum
of v over the window [r, r + q'), e_r := A_r - p' in Z, and the
integer defect N_r := 2^{e_r^+} y_r - 2^{e_r^-} x_r (a^+ = max(a, 0),
a^- = max(-a, 0)). Composing the odd map q' times,
2^{A_r} y_r = 3^{q'} x_r + S_r with S_r > 0 the accumulated carry, so
log2(y_r / x_r) = s_r - eps - e_r where s_r := the sum of
lambda_l := log2(1 + 1/(3 x_l)) over the window. Around the whole
cycle the lambda sum is exactly j eps (the cycle equation
2^A = 3^K prod(1 + 1/(3 x_l)) with lambda > 0 termwise — this is
where the +1's sign enters), and a q'-window is a proper subwindow,
so s_r lies in the OPEN interval (0, j eps), i.e.
|s_r - eps| < (j - 1) eps.

**(B0) Rigidity.** From the two displays,
N_r = 2^{e_r^-} x_r (2^{s_r - eps} - 1) = 2^{e_r^+} y_r (1 - 2^{eps - s_r}),
and |2^u - 1| < 2^{(j-1) eps} - 1 for |u| < (j - 1) eps gives

|N_r| < (2^{(j-1) eps} - 1) x_r 2^{e_r^-} and
|N_r| < (2^{(j-1) eps} - 1) y_r 2^{e_r^+},

i.e. **the relevant element (x_r if e_r >= 0, y_r if e_r <= 0, both
at e_r = 0) strictly exceeds |N_r| T_j** (both signs of u are
covered by |1 - 2^{-u}| < 2^u - 1 for u > 0, and
T_j (2^{(j-1) eps} - 1) = 1 exactly).

**(min)** Every element of both orbit halves is >= x_min.

**(descent)** If N_r = 0 at any offset then e_r = 0 and y_r = x_r
exactly (both odd), so the orbit has period dividing q'; since
gcd(q', p') = 1 the word is u^j for the corner word u, and the cycle
is the corner cycle at (q', p') traversed j times, with m/j local
minima per traversal of the whole word.

**(root)** At the minimum, with the pinch window in force
(x_min <= X*_j(94) < 2 T_j): first, e_0 <= 0 — from
e_0 = (s_0 - eps) - log2(y_0 / x_min) with y_0 >= x_min (min) and
|s_0 - eps| < (j - 1) eps << 1, the integer e_0 is at most 0. Parity
(one side of the defect even, the other odd) makes N_0 even iff
e_0 = 0; so if e_0 = 0 then either N_0 = 0 (descent fires) or
|N_0| >= 2 and B0 on both sides forces x_min > 2 T_j — impossible in
the window. Hence either descent fires, or e_0 = -k with k >= 1 and
y_0 = 2^k x_min + N, N odd: the **root state (k, N)**. The six kills
below exclude root states; the census of root states with |N| bounded
through B0 (|N| < 2^k x_min / T_j <= 2^k X*_j(94) / T_j), taken at the
spine (K, A) cells of the L238 census, is the cell structure the kills
are filed against (L238 itself lists only the (K, A) exponent pairs).

## 3. The six kills

**K1 (anti-merge ray; unconditional).** No cycle at any spine cell,
any m, has root state N = -(2^k + 1)/3 (k odd — the only k giving
integral N). Proof: 3N + 1 = -2^k exactly, so
3 y_0 + 1 = 2^k (3 x_min - 1). With x_min = 4t + 3,
3 x_min - 1 = 4(3t + 2), so v_2(3 y_0 + 1) >= k + 2 and
y_1 <= (3 x_min - 1)/4 < x_min: an odd cycle element strictly below
the minimum — (min) is violated at step 1. No window, no floor, no
pinch. Uniqueness rider (under the B0 box, making the k <= 2 census
rows complete): within |N| < 2^k X*_2(94)/T_2, since
X*_2(94) < T_2, any root with v_2(3N + 1 - 2^k) >= k + 1 has
c := 3N + 1 - 2^k in {0, +-2^{k+1}}; c = 0 is K3's merge ray,
c = +2^{k+1} would need 3 to divide 3·2^k - 1 (false), and
c = -2^{k+1} is this anti-merge ray — so the two rays are the ONLY
high-valuation root families in the box.

**K2 ((k, N) = (1, -1); unconditional).** The k = 1 member of K1,
filed separately because it is its own census cell: y_0 = 2 x_min - 1
dies at step 1 for every x_min == 3 (mod 4), every window.

**K3 (merge ray; via [H] = L119, through L183's consumer map).** Any
root state N = +(2^k - 1)/3 (k even — the only k giving integral N)
at any spine cell with m <= 94 local minima forces the corner
collapse: 3N + 1 = 2^k exactly, so 3 y_0 + 1 = 2^k (3 x_min + 1) and
y_1 = x_1 — the defect N_1 = 0, (descent) fires, the cycle is the
corner cycle traversed j, with m/j <= 47 <= 91 local minima: excluded
by the Hercher m <= 91 exclusion consumed through L183's consumer
map. Descent is a REDUCTION, not an exclusion: on the twin map 3n - 1
the mirror family N = -(2^k - 1)/3 is realized by the twin's actual
cycles and is correctly not excluded.

**K4 ((k, N) = (2, +1); via [H].)** The k = 2 member of K3
(y_0 = 4 x_min + 1 merges in one step).

**K5 ((k, N) = (2, -3), j in {2, 3, 4}, m <= 94, full window;
[L183] only).** From the root y_0 = 4x - 3 (x := x_min == 3 mod 4):
3 y_0 + 1 = 4 (3x - 2) with 3x - 2 odd, so y_1 = 3x - 2, e_1 = -1,
N_1 = y_1 - 2 x_1 = (3x - 2) - (3x + 1) = -3. B0 at offset 1 (y-side)
requires y_1 > 3 T_j, i.e. x > T_j + 2/3; but the pinch window gives
x <= X*_j(94), and 3 X*_j(94) - 2 < 3 T_j holds as an exact integer
inequality at j = 2, 3, 4 (margins ~0.18, ~0.33, ~0.25 of 3 T_j). So
B0 fails at offset 1 for every window point: no such root, zero
enumeration.

**K6 ((k, N) = (2, -1), j = 2, m <= 93, full window; [L183] only —
the sixth kill, the mispriced point job).** From the root
y_0 = 4x - 1: step 0 gives v_2(3 y_0 + 1) = 1, y_1 = 6x - 1,
e_1 = -2, N_1 = -3; step 1 gives 3 y_1 + 1 = 2 (9x - 1) with
v_2(9x - 1) = 1 at x == 3 (mod 4), so y_2 = (9x - 1)/2 and

N_2 = y_2 - 2^{v_2(3 x_1 + 1)} x_2 = y_2 - (3 x_1 + 1) = -3

**for every value of the x-branch** (2^v x_2 = 3 x_1 + 1 is the
one-line identity) — the step-2 defect state is branch-free, so the
kill needs no tree search and no case split. B0 at offset 2 (y-side)
requires y_2 > 3 T_2, i.e. x > (6 T_2 + 1)/9; the m <= 93 window
gives x <= X*_2(93), and the decisive inequality

9 X*_2(93) - 1 = 50557518750340862916308
<= 6 floor(T_2) = 67410010146558127543806

(margin ~0.25 of 6 T_2, exact integers) kills every window point.

*Non-extension (the honest fence).* The kill does NOT extend to
m = 94: 9 X*_2(94) - 1 exceeds 6 T_2 (exact, margin ~1.6e22). The
mechanism instead shrinks the (2, -1)@m94 residual: B0 at offset 2
kills every x <= floor((6 T_2 + 1)/9) = 7490001127395347504867, so
the residual cell is x in (7490001127395347504867, X*_2(94)] with
x == 3 (mod 4): exactly 442,119,144,905,105,480,540 points (a 2.06x
free reduction of the previous 9.1e20 edge). The branch-free defect
persistence ends exactly at step 2 (at step 3 the defect renormalizes
to small values on some branches), which is why no uniform step-3
edge exists and the kill stops at m = 93.

**Census consequence.** With K1-K6 filed against the L238 cells:
j = 2, m <= 93 closes at k <= 2 up to exactly one enumeration job —
(k, N) = (1, +1) at m = 93, window [X*_2(92), X*_2(93)],
309,456,174,090,513 points after x == 3 (mod 4) — and the spine-2
ladder (sec 4) then closes that job too, at zero cost.

## 4. The spine ladders (the closure theorems)

The floor-adic ladder of [[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]] is
generic in the cell (K, A): the Lemma-F floor (x_min > T'_cell, from
the cycle equation with the all-ones word excluded by
non-integrality), the zero-run law (eta := (x - T')/T' in
((2/3)^{r+1}, (2/3)^r) forces x == -1 mod 2^{r+1}), and the exact
DIP/BUDGET kill certificates all depend on the cell only through T'
and the (2/3)^K correction terms, which the safe inequality forms
absorb (K >= 2 q' here, vastly larger than at the corner). The
evidence re-runs the whole discipline per cell:

- **Spine-2 (m <= 93 closure).** X*_2(93) <= floor(T'_2) + 2^51 with
  margin exactly 1,013,975,117,323,197, so the bottom slice
  (T'_2, floor + 2^51] covers the whole m <= 93 pinch window. Census:
  7,026 pinch-consistent candidates; every one dies by an exact
  BUDGET certificate (max depth 98), zero survivors. With Lemma F
  below T'_2 and the [L183] pinch above: **no spine-2 cycle with
  m <= 93 local minima, for every root state (k, N)** — the one
  fundable job of sec 3 and the priced k >= 3 rows close at $0.
- **Spine-3 (m <= 94 closure).** The slice (T'_3, X*_3(94)] holds
  3,928,423 pinch-consistent candidates; all die (zero survivors;
  the evidence kills the full census under --full, a spread sample by
  default). **No spine-3 cycle with m <= 94 local minima.**
- **Spine-4 (m <= 94 closure, EMPTY).** The slice height
  X*_4(94) - floor(T'_4) = 11,167,635 (~2^23.4) forces
  eta <= ~4e-15, hence zero-run r >= 80 and x == -1 (mod 2^81) with
  2^81 - 1 far above the window top: **zero pinch-consistent
  integers** — the census itself is empty.

Closure logic per cell: (i) Lemma F excludes minima <= T'_j; (ii) the
ladder kill excludes minima in (T'_j, top]; (iii) the [L183] pinch
puts any spine-j cycle with m <= 93/94 local minima at
x_min <= X*_j(93/94) <= top. Contradiction — no such cycle. For
m < 92 the pinch itself retires the duty: Thm 21' ([L183]) applies
for every m >= 2, and X*_j(m) is monotone in m, so each sub-92
window nests inside the m = 93 census window closed above; m = 1
(the 1-cycle) is classical. The m-range of the closure is therefore
as stated, with [L183] the only import.

## 5. The harvest beyond the six (same mechanisms, further cells)

**K7 ((2, -1) at j = 3, m <= 93; [L183] only).** The K6 step-2
algebra is j-independent; B0 at offset 2 against T_3 kills
x <= floor((6 T_3 + 1)/9) = 3745000563697673752433 (the edge point
itself is covered: 9 · edge - 1 <= 6 floor(T_3), exact integers with
gap 4). The window top X*_3(93) = 3745000563697673752438 leaves the
boundary 47 parts in 3.4e22 short (9 X*_3(93) + 5 - 6 floor(T_3) =
47): exactly ONE residual point x = 3745000563697673752435
(== 3 mod 4), and its own forward orbit kills it unconditionally —
x_2 = 2106562817079941485745 < x_0 at step 2 (v-word (1), (3)); (min)
violated with no rigidity input. At j = 4 the same boundary honestly
does NOT kill (edge 2496667042465115834955 < X*_4(93)).

**K8, K9/K10, NS (measured drains and tree exhaustions, recorded).**
(2, +3)@j4 m <= 94 killed by a 2,791,909-point exact drain (twice,
independently); (2, -1)@j3/j4 FULL m <= 94 by finite trees that
EXHAUST at 340/752 nodes (node counts identical across two
implementations; the handful of pinned points all die by
unconditional min-violation within <= 4 odd steps); all N < 0 slices
at k = 3..30, j = 2, m = 93 CLOSED at class+point level with zero
descent leaves (so no [H] anywhere in NS). These are finite integer
computations in the same frame; their load-bearing boundary integers
are documented here rather than re-certified (the evidence
re-certifies K1-K7, the ladders, and the FIFO frame), and the
tree/drain runs are engine workloads documented rather than re-run.

## 6. The FIFO instrument (measurement record, not mathematics)

The certificate-order instrument on the residual mass at
(1, +1)@m94: a class tree over the duty window whose nodes are killed
by the K-certificates classwise, mass-conserving at every checkpoint.
The exact frame re-derives independently: duty-window denominator
#((T_2/2, X*_2(94)] cap 3 mod 4) = 910,244,215,367,314,699,595; raw
box #((2^71, X*_2(94)] cap 3 mod 4) = 1,724,323,616,395,236,705,045.
The measured 30k-node build gives the ledger (class_kill
1,258,589,436,343,296,077,967; descent-reduction
456,821,259,829,009,679,219 — the one [H]-via-L183-flavored mass;
frontier 8,912,920,222,930,947,859), which conserves mass EXACTLY
against the independently derived raw root mass. One frontier integer
under two denominators is the settled convention pair: 99.0208%
certified (duty window) = 99.4831% (raw box) — every filed number
must name its denominator. LIFO ordering at equal budget certifies
exactly the root cut (raw - duty)/raw = 0.4721152069643317... and
nothing beyond it — ten orders of magnitude worse than FIFO; the
$13.7B enumeration price of the LIFO certification form was an
artifact of certificate ORDER, refuted by this measurement. The
repriced job (~$10-100, frontier-export form) is fallback pricing
only: sec 4's spine-2 closure supersedes it at m <= 93.

## 7. What this proof consumes

[L183] (through the pinch integers X*_j(m) and the sub-92 duty
retirement; K5/K6/K7 and the ladder closures consume nothing else);
[H] = L119's Hercher exclusion, consumed ONLY by K3/K4's descent
leaves through L183's consumer map; the
[[theory/g0_cycles/L238_wedge_census_pin/_index|L238]] census cells as the duty
ledger the kills are filed against (referenced, never re-derived);
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] for the
cycle equation frame;
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369]] for the ladder
derivations transferred in sec 4. K1/K2 consume nothing. Nothing
here proves or strengthens L183, L119, or L238; nothing touches
m >= 95 or the m = 94 wide cells (see the doors).
