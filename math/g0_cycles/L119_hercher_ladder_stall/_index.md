---
name: g0_cycles/L119_hercher_ladder_stall
desc: |
  L119 (Hercher ladder stall): at the verified floor X_0 = 2^71 - 1
  the Hercher Thm-21 + Lemma-22 per-m exclusion ladder stalls at
  m = 92 -- fixpoint K >= q_43 = 205632218873398596256 (~2.0563e20)
  below the SdW ceiling 1.4784*92*delta^92 (~3.43e20), factor 1.668
  short, so m* = 91: the 2^71 floor buys no new per-m exclusion.
  Strategy-independent stall certificate; by-product per-m K bounds;
  clearing threshold (2^73 - 1, 2^74 - 1]. Proved; map: T.
tags: []
sources: []
id: L119
statement: |
  Hercher ladder stall (shortcut map T(x) = (3x+1)/2 for odd x, x/2
  for even -- Hercher's operator C; an m-cycle is a nontrivial cycle
  with exactly m local minima, K its odd-member count, L its even
  count; delta := log_2 3). At the verification floor X_0 = 2^71 - 1
  (identically at 2^71), Hercher's Theorem-21 + Lemma-22 per-m
  exclusion ladder with the Simons-de Weger entry bound
  K >= 753110000001 STALLS at m = 92: the ladder's fixpoint is
  K >= q' = 205632218873398596256 (~2.0563e20; q' = q_43, the 43rd
  convergent denominator of delta), strictly below the SdW ceiling
  1.4784 * 92 * delta^92, certified enclosure
  [3.4302597e20, 3.4302598e20] -- factor ~1.668 short. Hence
  m* = 91: the 2^71 floor buys NO new per-m exclusion through this
  machinery, and the chartered lemma "no nontrivial m-cycles for
  91 < m <= m*" is vacuous. The stall is rounding-, entry-, and
  m2-strategy-independent: at every bound B <= q' the m2 = 92
  premise certifiably fails (so B1 >= 3/X_0), forcing
  eps >= eps_min = (3/X_0)/(3 q' ln 2) >= 2.97134e-42 >
  6.24469e-43 >= p'/q' - delta with
  p' = 325919355854421968365 -- the stall rung never leaves the
  Thm-21 window (margin factor > 4.75). BY-PRODUCT rows (inclusive
  semantics K >= B; conditional on the 2^71 floor, on Hercher
  Thm 21 -- printed statement, proof gap repaired as Theorem 21',
  L183, coverage machine-checked per consumer -- and on printed SdW
  Thm 3(d); no Cor 19, no Cor 29): m <= 100 -> K >= 2.0563e20;
  m <= 124 -> K >= 7.7692e19; m <= 186 -> K >= 2.7444e19;
  m <= 669 -> K >= 4.6403e18 (exact integers in the proof). FLOOR
  PRICING: the exact-method stall persists through X_0 = 2^73 - 1
  and m = 92 clears at X_0 = 2^74 - 1 (sharp still-outward
  enclosures; the cleared run exits via the m2 = 91 round to the
  semiconvergent rung q_43 + q_44 = 7941964418702608664581 >
  ceiling) -- clearing threshold exactly (2^73 - 1, 2^74 - 1],
  ~8x more verification per increment. [map: T]
status: proved
tier: 1
depends_on: [L183]
created: 2026-07-23T17:40:00Z
updated: 2026-07-31T03:39:09Z
---

# g0_cycles/L119_hercher_ladder_stall

[[g0_cycles/_index|..]]

[[g0_cycles/L119_hercher_ladder_stall/_proof|_proof]]: Proof of L119: the
re-derived Theorem-21 + Lemma-22 iteration with its soundness arguments, the
calibration gate (Hercher's seven printed rounds exact), the m = 92 stall
theorem with the strategy-independent certificate, the by-product per-m K table
with its worst-case-at-M range form, the floor scan with the sharp (2^73 - 1,
2^74 - 1] clearing threshold and the general floor-route pricing, and the Cor-24
line-3 defective-print finding.

[[g0_cycles/L119_hercher_ladder_stall/doors/_index|doors/]]: Doors on L119: the
conditional ladder formalization (open -- mint "(floor >= 2^71 - 1) -> no
m-cycles m <= 91" plus per-m floor-price conditionals at kernel grade), the
uniform-margin route (walled -- refuted by exhibited witness convergents at
every computed m), and the surviving integrality route at the witnessed
convergents (open -- per-witness exclusions with the sign 2^{K+L} > 3^K consumed
explicitly).

[[g0_cycles/L119_hercher_ladder_stall/evidence/_index|evidence/]]: Machine
evidence for L119: the re-authored Hercher ladder in exact arithmetic --
calibration gate (the seven printed rounds exact with floor/typo sensitivities),
the m = 92 stall at 2^71 - 1 with the strategy-independent certificate, the
ceiling enclosure and semiconvergent rung anatomy, the by-product fixpoints, the
floor ladder with the sharp 2^74 - 1 exclusion, and the Cor-24 line-3
defective-print certificate. Exact arithmetic only.

[[g0_cycles/L119_hercher_ladder_stall/leads/_index|leads/]]: Leads attached to the Hercher ladder stall -- one directory per idea,
filed at the rung its artifacts support.

***

**Significance.** This claim is the quantitative frontier of the
per-m cycle-exclusion program: it prices, exactly, what the best
verified convergence floor buys through the strongest published
per-m machinery. Hercher's theorem (arXiv:2201.00406v3 = JIS 26
art. 23.3.5) excludes all m-cycles with m <= 91 by an iteration
("the ladder") that alternates a window bound on (K+L)/K around
delta (Theorem 21) with a least-denominator jump (Lemma 22), climbing
K until it exceeds the Simons-de Weger ceiling K < 1.4784 m delta^m.
The natural question -- does the raised verification floor 2^71
extend the exclusion past m = 91? -- is answered NO, with a
certificate: the ladder stalls at m = 92 on the rung
q' = q_43 = 205632218873398596256, a factor ~1.668 below the
ceiling, and the stall is a property of the exact printed method,
not of any implementation's rounding, entry bound, or m2 strategy.
This stall (m = 92, floor X_0 = 2^71 - 1, K >= q_43) is the C8
ladder input that the W92* endgame (L227-L232) consumes: m = 92 is
the first open circuit count, and everything the corpus knows about
it starts from this fixpoint.

**The stall mechanism, in one paragraph.** Theorem 21's window width
has three terms; the endgame term-killer is the m2 = m branch, where
the complement term B1 vanishes and the width collapses through the
rung gap. At m = 91 the printed ladder reaches m2 = 91 = m and
explodes past the ceiling (final bound 7941964418702608664581 ~
7.94e21 against a ceiling < 2.2e20). At m = 92 the m2 = 92 premise
certifiably fails at every bound B <= q' (the premise's left side
exceeds 3.09e20 > q' >= (m2/m)B), so every reachable branch carries
B1 >= 3/X_0, the width never drops below eps_min = (3/X_0)/(3 q'
ln 2), and eps_min exceeds the distance p'/q' - delta of the stall
rung's fraction: the interval (delta, delta + eps) always contains
p'/q', so Lemma 22 can never output a denominator beyond q'. The
survey heuristic "~20x headroom at m = 92" (from the m = 91 final
iterate) is thereby refuted -- the m = 91 explosion lived on the
B1 = 0 branch, which m = 92 certifiably cannot reach at this floor.

**Correction history folded in.** Four post-landing confirmations
and refinements are folded into the statement in corrected form.
(1) The floor-pricing clause originally read "first clears at
2^75 - 1, 2^74 borderline-undecided within outward-rounding slack,
~16x"; sharper still-outward enclosures of the same printed method
resolve 2^74 - 1 to EXCLUDED while the stalls at 2^71-1 .. 2^73-1
are certified exact-method, so the clearing threshold is exactly
(2^73 - 1, 2^74 - 1] and the pricing ~8x. Under printed-Thm-21
widths the exact-method transition sits at adjacent integers
17233559145608796768219 (stall) / 17233559145608796768220
(excluded), ~2^73.87, certified two-sidedly -- a
width-formula-relative pin (under the strictly tighter repaired
widths of L183 it moves down by ~5.5e10 to
17233559145553948757360/...361). (2) The rung
7941964418702608664581 above q' is the first upper-side
SEMICONVERGENT q_43 + q_44 (exact identity; q_44 =
7736332199829210068325), not a convergent -- the next upper-side
convergent is q_45 = 31150961018190238869556; the label is
corrected everywhere here, the substance (the rung exceeds the
m = 92 ceiling) survives verbatim. (3) A units slip lived in an
external digest's transcription of the linear form Lambda(q') as
~4.33e-43 -- that value is the RATIO gap p'/q' - delta relabeled;
the certified linear form is Lambda(q') = (K+L) ln 2 - K ln 3 at
the rung pair, in [8.900755224e-23, 8.900755225e-23] ~ 2^-73.250.
The stall certificate uses the ratio convention correctly and no
value here required recomputation. (4) The by-product table's
displayed "K > B" carries inclusive stall semantics -- read
"K >= B" as the conservative form.

**Conditionality stack (which conclusion consumes which input).**
The NEGATIVE results -- the stall, m* = 91, the defective-print
finding below -- are unconditional computational facts about the
printed formulas. The POSITIVE by-product rows consume exactly:
(1) the 2^71 verification floor ("all n below 2^71 converge",
Barina, J. Supercomputing 81:810 (2025), sec. 6 + project page
pcbarina.fit.vutbr.cz entry 2025-01-15), consumed at X_0 = 2^71 - 1
in Hercher's Def.-4 sense via falls-below-start semantics and
strong induction; (2) Hercher's Theorem 21 + Lemma 22 as printed
statements ([HJ] and arXiv v3 verbatim-identical), noting that
Thm 21's printed PROOF has a gap -- the window-minima tail step is
not derivable from its cited toolkit -- repaired as Theorem 21'
([[g0_cycles/L183_hercher_thm21_repair/_index|L183, the Hercher Thm 21'
repair]]), which proves a formally
incomparable width bound that is strictly tighter at every
calibration round and whose coverage of the Thm-21 consumers is
machine-checked per consumer (Thm 23 and Cor 24 rows 1-3 only;
row 3 covered at the certified 4.6403e18, not the printed 4.68e18);
and (3) printed SdW Theorem 3(d) (entry K > 7.5311e11 and ceiling
K < 1.4784 m delta^m for 91 <= m <= 515619, consumed at its
monotone floor hypothesis, valid a fortiori at any larger floor).
Cor 19 is computed alongside and logged at every round of every
run: it never once beats the Thm-21 width, so nothing here carries
Cor-19 conditionality; Cor 29 is never touched. Hercher's
Remark 31 is the license to re-run at a raised floor: everything
consumed is X_0-parametric as printed.

**Version finding ([HJ] Cor 24 Table 1, line 3).** [HJ] prints
"m <= 276 -> K > 4.68e18" attributing lines 1-3 to Theorem 21; the
exact rerun at [HJ]'s own floor shows the true Thm-21 rung at
m = 276 is 4640282259296926456 (~4.6403e18, which is also what
arXiv v3 prints), and 4.68e18 is CERTIFIABLY unreachable by the
attributed mechanism at the stated floor (at the 4.64e18 rung every
valid m2 is <= 80 and the B1-only width already exceeds the rung
fraction's distance to delta). The m-threshold 276 is exactly right
for the true rung (the fixpoint drops at m = 277). Immaterial to
Theorem 23 and to everything consumed here, but any citation of
[HJ] Cor 24 intermediate rows should carry this flag.

**How to verify.** [_proof.md](_proof.md) contains the re-derived
iteration, the stall certificate, the by-product table with its
range-form soundness argument, and the floor scan.
`evidence/main.py` re-runs everything in exact arithmetic (int /
Fraction only; certified atanh-series enclosures for ln 2, ln 3;
delta enclosures and sign decisions on the shared integer-power
tools): the calibration gate (Hercher's seven printed rounds
reproduce exactly, with floor and typo sensitivities), the m = 92
stall trace at 2^71 - 1 and 2^71, the strategy-independent stall
certificate, the ceiling enclosure and semiconvergent identity, the
by-product rows m <= 100/124/186/669 as exact fixpoints, the
Cor-24 stall-mode gate, the defective-print certificate, and the
floor ladder 2^72 - 1 .. 2^75 - 1 with the sharp 2^74 - 1
exclusion. `--quick` runs in a couple of seconds; `--full` adds the
deeper floor scan m = 92..100 and the transition-pair pin.

**Standing.** Proved, in the honest-negative sense: the machinery's exhaustion
at this floor is certified, and what remains is priced. Holding at tier 1: an
independent fresh-context refutation campaign -- the kernel recomputed from
first principles (independent atanh-series enclosures and a certified continued
fraction of delta), the least-denominator fraction certified two-sidedly by
Stern-Brocot descent, and a fully independent exact ladder reproducing all seven
calibration rounds, the m = 92 stall at q', and the floor-transition pair --
failed to refute the claim. The three doors carry the live routes: formalizing
the conditional ladder as a kernel theorem
([[g0_cycles/L119_hercher_ladder_stall/doors/conditional_ladder_formalization/_index|conditional_ladder_formalization]]),
the uniform-margin route
([[g0_cycles/L119_hercher_ladder_stall/doors/margin_route_uniformity/_index|margin_route_uniformity]],
walled -- refuted by exhibited witness convergents at every computed m), and the
surviving integrality route at the witnessed convergents
([[g0_cycles/L119_hercher_ladder_stall/doors/integrality_at_witnessed_convergents/_index|integrality_at_witnessed_convergents]]).
Floor growth alone is priced out in [_proof.md](_proof.md) part E: punching the
ladder through at general m demands verified floors of bit-length ~0.66 m --
verified ranges of size delta^m, the ceiling itself -- so the floor route is
brute force restated, not an amplifier.

**Literature.** The three printed inputs are all shelf-held:
[[library/collatz/cycles/_index|the cycles shelf's Hercher 2023 card
grounds Theorem 21 + Lemma 22, consumed as printed statements at the
conditionality stack's exact strength]] (the printed proof gap and its
in-tree repair are L183's object, not this page's);
[[library/diophantine/linear_forms/_index|the linear-forms shelf's
Simons-de Weger 2010 card grounds printed Theorem 3(d) -- the entry
bound and the ceiling K < 1.4784 m delta^m, consumed at its monotone
floor hypothesis]]; and
[[library/collatz/cycles/_index|the cycles shelf's Barina card grounds
the verified-floor input's computational provenance]] -- the held
paper documents the verification method, while the 2^71 record
consumed here as the named conditional input X_0 = 2^71 - 1 is the
project's later figure, cited on this page to its own printed source.

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames the
ladder-anatomy stratum whose m = 92 stall this claim certifies -- the
stall that names the area's frontier and hands the W92* endgame its
C8 input]].

## Roadmap

- [x] The stall proved: m* = 91 at X_0 = 2^71 - 1, fixpoint q_43,
  with the strategy-independent certificate; by-product per-m K
  rows and the sharp clearing threshold (2^73 - 1, 2^74 - 1]
  certified.
- [x] Tier 1: an independent fresh-context refutation campaign
  survived (independent exact ladder, Stern-Brocot descent,
  independent enclosures).
- [x]
  [[g0_cycles/L119_hercher_ladder_stall/doors/margin_route_uniformity/_index|margin_route_uniformity]]
  walled -- refuted by exhibited witness convergents at every computed m.
- [x] Floor growth priced out ([_proof.md](_proof.md) part E):
  punching through at general m needs verified floors of bit-length
  ~0.66 m -- brute force restated.
- [ ]
  [[g0_cycles/L119_hercher_ladder_stall/doors/integrality_at_witnessed_convergents/_index|integrality_at_witnessed_convergents]]
  -- per-witness exclusions by integrality/counting input at the odd-index
  convergents, consuming the sign 2^{K+L} > 3^K.
- [ ]
  [[g0_cycles/L119_hercher_ladder_stall/doors/conditional_ladder_formalization/_index|conditional_ladder_formalization]]
  -- mint the conditional ladder ("floor >= 2^71 - 1 -> no m-cycles with
  m <= 91", plus per-m floor-price conditionals) at kernel grade.
- [ ]
  [[g0_cycles/L119_hercher_ladder_stall/leads/unconditional_corner_m_floor/_index|unconditional_corner_m_floor]]
  -- the stall row's m >= 92 conclusion re-derived at the corner cell from
  L2 + the run law + Theta alone (candidate, tier 0): drops the floor and
  both literature legs at the one cell the corner map needs; saturates at
  exactly m = 92.

**Next:**

1. Integrality at the witnessed convergents: the surviving
   amplifier route past the stall -- exclusion by the exact cycle
   equation at the specific pairs, never by margin size.
2. Conditional ladder formalization: formalization labor with no
   research risk, so every future floor purchase drops into a
   waiting kernel theorem instead of a paper argument.
