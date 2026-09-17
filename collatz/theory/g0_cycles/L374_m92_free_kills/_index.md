---
name: theory/g0_cycles/L374_m92_free_kills
desc: |
  L374: six free full-window kills as exact-integer certificates vs
  the L238 census cells (K6 decisive: 9 X*_2(93) - 1 <= 6 floor(T_2));
  spine ladder closures [L183 only] -- no spine-2 cycle with m <= 93
  minima, spine-3/4 with m <= 94 (7,026 / 3,928,423 / EMPTY, zero
  survivors); FIFO instrument rebuilt (99.0208% duty-window, LIFO
  form refuted by measurement). m = 94 wide cells do NOT close.
  Proved; map: shortcut C.
tags: []
sources: []
id: L374
statement: |
  Map convention: the shortcut map C(n) = n/2 (n even), (3n+1)/2
  (n odd). At the spine cells (j q', j p'), j = 2, 3, 4, of the
  corner pair (q', p') = (205632218873398596256,
  325919355854421968365), with the pinch integers X*_j(m) consumed
  as named [L183] conditionals and the L238 census cells as the duty
  ledger: (1) the six free full-window kills K1-K6 hold as
  exact-integer certificates -- K1/K2 (anti-merge ray
  N = -(2^k+1)/3) unconditionally, K3/K4 (merge ray N = +(2^k-1)/3)
  via the Hercher exclusion (L119) through L183's consumer map,
  K5 ((2,-3), j = 2, 3, 4, m <= 94) and K6 ((2,-1), j = 2, m <= 93)
  via [L183] only, K6 by the decisive inequality 9 X*_2(93) - 1 =
  50557518750340862916308 <= 6 floor(T_2) = 67410010146558127543806;
  (2) the ladder closures: no spine-2 cycle of C with m <= 93 local
  minima, and no spine-3 or spine-4 cycle with m <= 94 local minima,
  for every root state (k, N) -- [L183] the only import; (3) the
  FIFO certificate-order instrument on the (1,+1)@m94 residual
  reproduces 99.0208% class-certified mass under the duty-window
  denominator (= 99.4831% raw-box; conventions settled, one frontier
  integer), and the $13.7B LIFO certification form is refuted by
  measurement (LIFO at equal budget certifies exactly the root cut
  0.47212, nothing beyond). Honest boundary: the kills and ladders
  do NOT close the m = 94 wide cells (measured power-law tails,
  alpha ~ 0.31). [map: shortcut C]
status: proved
tier: 1
depends_on: [L2, L119, L183, L238, L369]
created: 2026-07-23T19:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L374_m92_free_kills

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L374_m92_free_kills/_proof|_proof]]: Canonical proof of L374: the hover frame (antipode defect, B0
rigidity) derived from the cycle equation; the six kills K1-K6 as
exact-integer certificates; the spine-2/3/4 ladder closures by the
transferred floor-adic discipline; the K7-K10/NS harvest; the FIFO
instrument's exact frame and the LIFO refutation as measurement
record.

[[theory/g0_cycles/L374_m92_free_kills/evidence/_index|evidence/]]: Evidence for L374: certified threshold tower, K1-K6 kill algebra
and decisive window inequalities as exact integers, two-precision
pinch gate, full spine-2 ladder re-kill (7,026, zero survivors),
spine-4 EMPTY, spine-3 census + sample (--full kills all
3,928,423), exact FIFO frame, controls. ~20 s; exit 0 = green.

***

## Significance

The m = 92 economics stack priced the spine-cell duty rows as
enumeration jobs — one fundable ~$2.5K job at (1,+1)@m93 and a
"$6.5B dead end" at k >= 3 — and carried a $13.7B price for
certifying the m = 94 residual. This claim replaces that board with
mathematics and one honest measurement: six census cells die as
one-line exact-integer certificates (the hover frame's defect
rigidity priced against the certified threshold tower
1/(2^{m eps} - 1), m = 1..4); the floor-adic ladder of
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369's corner-slice
certificate]] transfers to the spine cells and
closes every root state at spine-2 m <= 93 and spine-3/4 m <= 94, so
the fundable job and the priced dead end both close at zero cost;
and the rebuilt FIFO instrument shows the $13.7B figure was an
artifact of LIFO certificate ordering, not a real price. What
remains genuinely open at these cells is exactly the m = 94 wide
residual (see the doors).

The kills are stated against the census cells of
[[theory/g0_cycles/L238_wedge_census_pin/_index|L238]] (referenced by id,
never re-derived here). The
spine-2 closure supersedes the priced job rows; the repriced
~$10-100 frontier-export form of the job is fallback pricing only.

## How to verify

Run `evidence/main.py` (~20 s; exit 0 = green): certifies the
threshold tower floors from integer series, verifies the K1-K6 kill
algebra as exact identities, checks every decisive window inequality
as exact integers, gate-checks the [L183] pinch integers at two
precisions, re-runs the spine-2 ladder in full (7,026 candidates,
zero survivors) and the spine-4 EMPTY certificate, censuses spine-3
(3,928,423) with a spread kill sample (`--full` kills all, ~80 s),
re-derives the FIFO denominators and conservation identity exactly,
and runs positive/mutation controls. Then read `_proof.md` alongside
its sections. The engine computations behind the measured legs (the
engine class runs, the FIFO tree builds, the K8/K9/K10/NS drains) are
finite integer workloads whose load-bearing boundary integers the
evidence re-certifies; re-running them wholesale is an hours-scale
compiled workload, documented rather than repeated.

**Dependency roles.**
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2 supplies the
cycle-equation hover frame]],
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119 supplies the
m <= 91 exclusion used only at K3/K4 descent leaves]], and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 supplies the pinch
integers and repaired consumer map]] for the ladder closures.
[[theory/g0_cycles/L238_wedge_census_pin/_index|L238 is the duty-cell
ledger against which K1--K6 are filed]], and
[[theory/g0_cycles/L369_corner_slice_2e58/_index|L369 supplies the
floor-adic ladder transferred to spine 2, 3, and 4]]. The
[[library/hercher_2023_no_mcycles_91/_index|cycles shelf holds the Hercher source
behind the repaired exclusion chain]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the m = 92
spine-cell census and window-kill program that L374 sharpens]].

## Standing

Proved at the stated conditionality: [L183] through the pinch integers
(gate-checked, never re-proved), L119's Hercher exclusion consumed only by
K3/K4's descent leaves, L238 as the duty ledger. The K6 mechanism honestly stops
at m = 93 (9 X*_2(94) - 1 exceeds 6 T_2), shrinking rather than closing the
(2,-1)@m94 residual to 442,119,144,905,105,480,540 points; the m = 94 wide cells
are open (the
[[research/g0_cycles/m92_free_kills_l374/doors/m94_wide_cells/_index|m94_wide_cells
residual door]]). The negative-sector k-uniform classification carries an honest
open residual (s = 0, u >= 3, k >= 15), tracked by the
[[research/g0_cycles/m92_free_kills_l374/doors/negative_sector_classification/_index|negative-sector
classification door]]. The one-scheme kill numbering used here (K1-K6 plus the
K7 addendum and the K8-K10/NS harvest) is the primary filing's; the FIFO
conventions are settled by naming the denominator with every filed number.

Holding at tier 1: an independent fresh-context refutation review
— a self-designed ray-parity leg (anti-merge iff k odd, merge iff k
even, N odd), a 44-check exact-integer battery re-deriving K6's
decisive inequality with both sides exact (margin 0.25), K5 at
j = 2/3/4, the non-extension fence, the m94 residual edge and its
count 442,119,144,905,105,480,540, K7's gap-4/47/unique-point orbit
kill, the spine-2 margin 1,013,975,117,323,197, the spine-4 EMPTY
arithmetic, the FIFO duty/raw denominators with exact mass
conservation and 99.0208/99.4831/0.4721152069643317 recovered from
one frontier integer, and the tower floors at two precisions; the
'[L183] only' conditionality of the ladder closures attacked and
surviving (the Thm-21' pinch valid for every m >= 2, the sub-92
windows nesting in the m = 93 census window, m = 1 classical);
evidence --quick exit 0 and --full exit 0 (spine-3 full census,
3,928,423 killed, zero survivors) — failed to refute the claim. No record of
that verification (revision, scope, verdict) is retained in this repository;
the tier rests on this card's assertion until a record is filed under
`evidence/verify/` or the tier is revised.

## Roadmap

The delivered kills, ladder closures, and FIFO measurement are
folded into Standing. The two honest residuals are:

- [ ] The m = 94 wide-cell residual — return-time mathematics at
  m >= 94 or the 2^74 - 1 floor buy:
  [[research/g0_cycles/m92_free_kills_l374/doors/m94_wide_cells/_index|m94_wide_cells]].
- [ ] The k-uniform negative-sector classification residual (s = 0, u >= 3,
  k >= 15 unclassified):
  [[research/g0_cycles/m92_free_kills_l374/doors/negative_sector_classification/_index|negative_sector_classification]].

**Next:**

1. The floor buy: every spine window top satisfies
   X*_j(94) < 2^74 - 1 exactly, so a verified floor at 2^74 - 1
   retires the whole m = 94 spine duty at once — the same purchase
   [[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|RC-0
   prices on its h_2e74_purchase door]].
2. Return-time mathematics on the wide-cell residual's orbit
   statistics — the alpha ~ 0.31 tails show drain-by-certificate has
   unbounded marginal cost, so only a window-wide inequality closes
   it cheaply.
3. Classify the step-2 states with s = 0, u >= 3 at k >= 15: the
   states are explicit, the measured closures cover k <= 30, and a
   proof turns the finite NS sweep into a theorem for every k.

## Research

Approaches and exploratory work concerning L374 are collected in
[[research/g0_cycles/m92_free_kills_l374/_index|its research collection]].
