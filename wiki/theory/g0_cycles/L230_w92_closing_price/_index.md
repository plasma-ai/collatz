---
name: theory/g0_cycles/L230_w92_closing_price
desc: |
  L230 (Corollary 7, the closing price): raising the verified
  no-cycle floor to X* = ceil(1/(Lambda(q') - wsum(q'))) =
  17233559145553948757361 = 2^73.8676 (a 7.30x raise over 2^71)
  closes m = 92 outright. The ceil-enclosure is exact, the transition
  is certified on both sides (floor X* kills, X* - 1 stalls), and the
  premise is certified at X* itself; independent implementations
  agree on the 23-digit integer. Proved; map: shortcut C.
tags: []
sources: []
id: L230
statement: |
  Corollary 7 (the closing price). Map convention: the shortcut map
  C(n) = n/2 (n even), (3n+1)/2 (n odd). Conditional on, consumed as
  stated hypotheses: C2 (the verified floor X0 = 2^71 - 1;
  computational provenance), C7 (the SdW printed ceiling band), C8
  (the 21'-certified ladder stall K >= q' -- L119), and Theorem 21'
  (L183); no direct input from SdW Lemma 7 (C7 itself is proved in
  SdW v1.44 through Lemma 16, p. 13, whose proof uses Lemma 7).
  Raising the verified no-cycle floor to
  X* = ceil(1/(Lambda(q') - wsum(q', 91))) = 17233559145553948757361
  = 2^73.8676 = 7.30x the floor 2^71 closes m = 92 outright: for an
  integer floor X, the width test excludes the corner cell (q', p')
  exactly when 1/X + wsum(q', 91) <= Lambda(q'), and X* is the least
  such integer. The ceil-enclosure is
  EXACT (both endpoints of the certified enclosure of
  1/(Lambda(q') - wsum(q', 91)) = 1/5.80263190e-23 give the same
  ceiling), the m2 = 91 premise is certified at floor X* itself, and
  the transition is certified both ways (1/X* <= Lambda(q') -
  wsum(q', 91) < 1/(X* - 1)); independent implementations agree on
  the integer to the last digit. [map: shortcut C]
status: proved
tier: 0
depends_on: [L228, L229, L119, L183]
created: 2026-07-23T17:25:00Z
updated: 2026-10-07T22:39:10Z
---

# theory/g0_cycles/L230_w92_closing_price

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L230_w92_closing_price/_proof|_proof]]: Proof of L230 (Corollary 7): the closing floor price in closed form
-- the width test at floor X kills the surviving cell exactly when
1/X <= Lambda(q') - wsum(q'), so the least closing integer is
X* = ceil(1/(Lambda(q') - wsum(q'))) = 17233559145553948757361, with
the ceil-enclosure exact, the premise certified at X* itself, and
the transition certified on both sides.

[[theory/g0_cycles/L230_w92_closing_price/evidence/_index|evidence/]]: Machine evidence for L230: the survivor's margin width
Lambda(q') - wsum(q', 91) = 5.80263190e-23, the exact
ceil-enclosure of the closing price X* = 17233559145553948757361,
the two-sided transition in exact rational arithmetic (floor X*
kills, X* - 1 stalls), the m2 = 91 premise at floor X* itself, and
the context prints 2^73.8676 and 7.30x the verified floor.

***

**Significance.** L230 converts the m = 92 endgame into a price tag.
The window theorem ([[theory/g0_cycles/L229_w92_window/_index|L229]]) traps
any hypothetical 92-cycle's minimum in (3.745000e21, 1.723356e22);
this corollary states the exact cost of emptying the trap: verify no
cycle below X* = 17233559145553948757361 and m = 92 is closed with no
new mathematics. The price is a 7.30x raise over the verified floor of
record -- a real-world computation to procure, not a theorem to
discover (the procurement stance is recorded on
[[theory/g0_cycles/L229_w92_window/obstruction_map|L229's obstruction map]]).
The integer itself is exact: the ceiling enclosure pins all 23 digits,
and the transition is two-sided -- floor X* kills the surviving cell
while floor X* - 1 stalls -- so the price is the unique
width-equals-margin crossing of the single surviving candidate, not a
rounded estimate.

**Why the closed form matters.** The same integer was reached by
implementations sharing no code: a bisected ladder run bracketing the
stall/excluded transition at ...360/...361, an exact wedge
computation, and a clean-room interval verification; this claim's
evidence re-derives it once more from the statement alone. The closed
form X* = ceil(1/(Lambda(q') - wsum(q', 91))) explains the agreement:
every correct implementation must land on the unique integer crossing
of 1/X against the survivor's exactly-computed margin width.

**Conditionality.** C2/C7/C8 and Theorem 21' (L183) enter through
L229 (which carries L227 and L228) and through the direct invocation
of the width test at the raised floor; L119 carries C8. No step of the
chain invokes SdW Lemma 7 directly; the printed ceiling C7, consumed as
a stated hypothesis, is itself proved in the source through Lemma 7
(Lemma 16, p. 13). The corollary asserts closure
conditional on the raise being performed and verified; it does not
perform the raise, and it does not assert any cycle exists below X*.

**Dependency roles.**
[[theory/g0_cycles/L228_w92_width_kill/_index|L228 supplies the repaired
width test and unique surviving cell]],
[[theory/g0_cycles/L229_w92_window/_index|L229 traps every hypothetical
92-cycle in that cell's window]],
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119 supplies the C8
corner denominator]], and
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183 supplies
Theorem 21' at the raised floor]]. The
cycles shelf holds the
[[../library/hercher_2023_no_mcycles_91/_index|Hercher source]] behind
this repaired conditional chain, and the
[[../library/barina_2025_improved_verification_limit/_index|Barina (2025)
card]] grounds C2's floor provenance (the reported convergence of every
n < 2^71, Section 6 and Table 10); the
[[../library/simons_de_weger_2010_mcycles_bounds/_index|linear-forms shelf's
Simons-de Weger card grounds C7, the printed ceiling band]].

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the m = 92
window endgame whose exact procurement price L230 states]].

**How to verify.** Re-derive the closed form against
[_proof.md](_proof.md) (the width test solved for the floor, the least
closing integer, legitimacy of the premise at X* itself). Then run the
machine leg: `python3 evidence/main.py` (~0.3 s, BITS = 500;
`--bits 700` for the stability rerun). The evidence certifies the
margin width print 5.80263190e-23, the exact ceil-enclosure at
17233559145553948757361, the two-sided transition in exact rational
arithmetic, the m2 = 91 premise at floor X* itself, and the context
prints 2^73.8676 and 7.30x.

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine leg is green at both precisions. The claim consumes L228, L229,
L119, and L183; C2 and C7 are non-claim corpus pins named in the
statement. The residue -- what remains of m = 92 if the raise is never
procured -- is the target recorded on L229's
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|m92_residue]]
door. Author-recorded (tier 0): no independent verification record
(paths, date, scope, verdict) is retained under `evidence/verify/`; the
standing rests on the proof and evidence named here. Disclosure
(2026-10-07): the statement's gloss "no input from SdW Lemma 7" was
corrected to "no direct input from SdW Lemma 7", with C7 named as proved
through Lemma 16 (SdW v1.44, p. 13), whose proof uses Lemma 7.

## Roadmap

Closed -- nothing open on this theorem card: the exact price and
two-sided transition are delivered, while the external computation
procuring the exact X* floor stated above (which would close m = 92)
and the remaining unprocured population live on
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|L229's
m92_residue door]]. The multi-target procurement line that clears X*
with margin -- a verified floor at 2^74 - 1, since X* = 2^73.8676
lies below it -- is priced on
[[research/g0_cycles/rc0_statement_l367/doors/h_2e74_purchase/_index|RC-0's
h_2e74_purchase door, whose ledger consumes this claim's closing
price as its m = 92 clearing threshold]].
