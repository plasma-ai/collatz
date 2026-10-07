---
name: theory/g0_cycles/L229_w92_window
desc: |
  L229 (Theorem 6, W92*): every 92-cycle of the shortcut map has
  (K, K+L) = (q', p') and x_min in (3.745000e21, 1.723356e22) -- one
  exponent pair, one window. Premise margin 12.15 percent; the
  second-window caveat is closed (X*(90) = 1.85169e22 < xbar_max(91)
  = 1.93267e22; the Cor-5 cap sits below xbar_max(90)); the window
  lower end carries the corrected strict-bound rounding (3.745000e21,
  rounded down). Proved; map: shortcut C.
tags: []
sources: []
id: L229
statement: |
  Theorem 6 (W92*). Map convention: the shortcut map C(n) = n/2
  (n even), (3n+1)/2 (n odd). Conditional on, consumed as stated
  hypotheses: C2 (the verified floor X0 = 2^71 - 1; computational
  provenance), C7 (the SdW printed ceiling band), C8 (the
  21'-certified ladder stall K >= q' -- L119), and Theorem 21'
  (L183); no direct input from SdW Lemma 7 (C7 itself is proved in
  SdW v1.44 through Lemma 16, p. 13, whose proof uses Lemma 7). Every
  nontrivial 92-cycle of C has (K, K+L) = (q', p') =
  (205632218873398596256,
  325919355854421968365), hence L = 120287136981023372109, and
  minimal element x_min in (3.745000e21, 1.723356e22): the lower end
  is Lemma 2's 1/(3 Lambda(q')) - 1 (certified value 3.74500056e21 =
  1.586 X0, printed rounded DOWN as a strict lower bound), the upper
  end is the width bound solved at the cycle's own floor
  (x_min <= X* with X* = 17233559145553948757361). The window is
  a SINGLE interval: the m2 = 91 premise holds up to xbar_max(91) =
  1.9326714e22 = X* + 12.15 percent, floors in (X*, xbar_max(91)]
  kill by the m2 = 91 test, floors above kill by the m2 = 90 branch
  (kill threshold X*(90) = 1.8516947e22 < xbar_max(91)), and Lemma
  2's Cor-5 cap 92/Lambda(q') = 1.033620e24 < xbar_max(90) leaves no
  floor uncovered -- no second window exists. [map: shortcut C]
status: proved
tier: 0
depends_on: [L227, L228, L119, L183]
created: 2026-07-23T17:05:00Z
updated: 2026-10-07T22:39:10Z
---

# theory/g0_cycles/L229_w92_window

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L229_w92_window/_proof|_proof]]: Proof of L229 (Theorem 6): the two-sided window lemma proved
self-contained, the lower end from the corner margin, the upper end
by the width-test contradiction at floor X*, and the certified
second-window closure (m2 = 91 premise margin, the m2 = 90 branch,
the Cor-5 cap).

[[theory/g0_cycles/L229_w92_window/evidence/_index|evidence/]]: Machine evidence for L229: the window lower end certified both ways
(the strict-bound rounding direction), the exact ceil-enclosure of
the kill threshold X*, the m2 = 91 premise at floor X* itself, the
premise ceiling xbar_max(91) with the 12.15 percent margin, and the
second-window closure chain (X*(90) < xbar_max(91), the Cor-5 cap
below xbar_max(90), the m2 = 90 premise above the cap).

[[theory/g0_cycles/L229_w92_window/obstruction_map|obstruction_map]]: The m = 92 obstruction map: the classical analytic channels recorded
as spent at the surviving corner cell (q', p') -- fractional-parts
bounds, irrationality measures, interpolation determinants,
unit-equation counting, the places 2 and 3, counting at the cell,
halo-depth functionals, telescoping -- each with the reason recorded
for it, as author-recorded findings with no proof or verification
record retained. With the band-scale honesty gaps and
the priced procurement line (the floor raise to X* = 2^73.8676 that
closes m = 92 outright).

***

**Significance.** L229 is the headline theorem of the m = 92 endgame:
the population theorem ([[theory/g0_cycles/L227_w92_cor5_population/_index|L227]])
and the width kill ([[theory/g0_cycles/L228_w92_width_kill/_index|L228]]) leave one
exponent pair, and this theorem converts that survivor into a
concrete trap -- any hypothetical 92-cycle lives at the corner cell
(q', p') with its minimal element confined to a single explicit
interval spanning about 2.2 octaves in ratio (3.745e21 to
1.723e22). The lower end is a floor lift: 1.586x above the verified
floor X0, extracted from the margin alone. The upper end is the kill
threshold itself: a cycle whose minimum cleared X* would fall under
the very width test that would then kill it (the boundary minimum
x_min = X* is the one value the test leaves standing). Closing m = 92 outright
therefore reduces to raising the verified floor to X* -- the closing
price, stated exactly in L230.

**The single-window claim.** The statement is deliberately stronger
than "x_min lies in some union of intervals." An earlier framing of
this theorem ran the width test only at the maximal floor
x_min - 1 and left open a caveat: the m2 = 91 premise degrades as the
floor grows, so a second admissible window might have existed above
the premise's ceiling. That caveat is closed here, certified: the
premise holds up to xbar_max(91) = 1.9326714e22, a 12.15 percent
margin above X* (an earlier print of this margin as "0.12 percent"
was wrong and the corrected value strengthens the theorem); floors
between X* and xbar_max(91) kill by the m2 = 91 test; floors above
xbar_max(91) kill by the m2 = 90 branch, whose threshold
X*(90) = 1.8516947e22 already sits below xbar_max(91); and the Cor-5
cap 92/Lambda(q') = 1.033620e24 -- the largest x_min any corner
cycle allows -- sits far below the m2 = 90 premise ceiling
xbar_max(90) = 1.15e35. Every floor the cap allows is covered; the
window is one interval.

**The rounding corrigendum.** The certified value of the lower end is
3.74500056e21. As a strict lower bound it must be printed rounded
DOWN: "x_min > 3.745000e21". Earlier frozen prints carried the
half-up rounding 3.745001e21, which over-claims by roughly 4.4e14
(relative 1.2e-7); the corrected print is part of this statement.
(Older records, not retained in the corpus, name this finding under
two labels; both describe the same rounding-direction fact.) The
substance -- the 1.586x floor lift -- is unaffected.

**Conditionality.** C2/C7/C8 and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's Theorem 21' width
test]] enter through L227 and L228 (the population and the kill) and
through the direct invocations of the width test in the upper-end and
single-window arguments;
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's ladder-stall
certificate]] carries C8. No step of the chain invokes SdW Lemma 7
directly: rows 8-9 of the population die under the width test, not
by Lemma 7. The printed ceiling C7, consumed as a stated hypothesis,
is itself proved in the source through Lemma 7 (Theorem 3(d) for
91 <= m <= 515619 rests on Lemma 16, p. 13, whose proof uses
Lemma 7).

**How to verify.** Re-derive the statement against
[_proof.md](_proof.md): Lemma 2 (the two-sided window, proved
self-contained), the upper-end contradiction at floor X*, and the
second-window closure chain. Then run the machine leg:
`python3 evidence/main.py` (~0.5 s, BITS = 500; `--bits 700` for the
stability rerun). The evidence certifies the lower end both ways
(3.745000e21 < 1/(3 Lambda(q')) - 1 < 3.745001e21), the exact
ceil-enclosure of X*, the m2 = 91 premise at floor X* itself,
xbar_max(91) and the 12.15 percent margin (enclosure inside
(12.1458, 12.1459)), X*(90) < xbar_max(91), and the Cor-5 cap against
xbar_max(90) -- every comparison a certified enclosure separation.

**Literature.** The non-claim pins are shelf-grounded:
the [[../library/barina_2025_improved_verification_limit/_index|Barina 2025
card]] grounds C2's floor provenance (Section 6 with Table 10, dated
2025-01-15: every positive start below 2^71 reaches 1; computation not rerun;
the 2020 report, coverage below 2^68, does not supply this floor), and the
cycles shelf's [[../library/hercher_2023_no_mcycles_91/_index|Hercher card]]
grounds the printed theorems behind the repaired width chain;
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card grounds C7, the printed ceiling band]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the m = 92
endgame this theorem is the headline of: one exponent pair, one
window, and the floor raise that would empty it]].

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the machine leg is
green at both precisions. The claim consumes L227, L228, L119, and L183; C2 and
C7 are non-claim corpus pins named in the statement. What this theorem does NOT
assert: that a 92-cycle exists (the window is a trap for a hypothetical object),
or that the window can be emptied with current inputs -- emptying it is exactly
L230's closing price, and the residue of the m = 92 program beyond this
machinery is recorded on this claim's doors. Author-recorded (tier 0): no
independent verification record (paths, date, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof and evidence named here.
Disclosure (2026-10-07): the Conditionality paragraph's "no input from SdW
Lemma 7 anywhere in the chain" was restated as "no direct invocation", since
the printed ceiling C7 is proved in the source through Lemma 7. On
2026-10-07 the statement's gloss was corrected from "no input from SdW
Lemma 7" to "no direct input from SdW Lemma 7", with C7 named as proved
through Lemma 16 (SdW v1.44, p. 13), whose proof uses Lemma 7.

## Roadmap

The proved theorem, the closed second-window caveat, and the rounding
corrigendum are recorded in the standing prose above. Two doors
remain, one open, one dormant:

- [ ] [[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|m92_residue]]
  (open): the named residue target (M92)/(M92+) -- the one statement
  whose truth closes m = 92 without the brute-force floor raise to X*.
- [ ]
  [[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton]]
  (dormant): (M92) as product-automaton emptiness at the corner, hinging on
  whether the residual word-class is regular at block granularity.

**Next:**

1. Procure the floor raise to X* -- the priced procurement line on the
   [[theory/g0_cycles/L229_w92_window/obstruction_map|obstruction map]]:
   closing m = 92 outright needs a computation, not new mathematics
   ([[theory/g0_cycles/L230_w92_closing_price/_index|L230 states the exact
   closing price]]).
2. Push the m92_residue door's two live currencies against the
   sharpened target (M92+), which any closing argument must respect.
3. Decide the zero_bin_automaton door's sharp unasked question:
   regularity of the residual word-class at block granularity.

## Research

Approaches and exploratory work concerning L229 are collected in
[[research/g0_cycles/w92_window_l229/_index|its research collection]].
