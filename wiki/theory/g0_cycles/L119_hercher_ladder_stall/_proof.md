---
name: theory/g0_cycles/L119_hercher_ladder_stall/_proof
title: Proof of L119 (Hercher ladder stall)
desc: |
  Proof of L119: the re-derived Theorem-21 + Lemma-22 iteration with
  its soundness arguments, the calibration gate (Hercher's seven
  printed rounds exact), the m = 92 stall theorem with the
  strategy-independent certificate, the by-product per-m K table
  with its worst-case-at-M range form, the floor scan with the
  sharp (2^73 - 1, 2^74 - 1] clearing threshold and the general
  floor-route pricing, and the Cor-24 line-3 defective-print
  finding.
tags: []
sources: []
created: 2026-07-23T17:39:29Z
updated: 2026-10-07T20:19:30Z
---

# Proof of L119 (Hercher ladder stall)

***

Conventions: shortcut map T(x) = (3x+1)/2 for odd x, x/2 for even
(Hercher's operator C); an m-cycle is a nontrivial cycle with exactly
m local minima n_1, ..., n_m (cyclic order), K its odd-member count,
L its even count; delta := log_2 3. [H] = Hercher,
arXiv:2201.00406v3 = JIS 26 (2023) art. 23.3.5 (the two versions are
verbatim-identical at every locus consumed here; where they differ
the divergence is pinned explicitly). [SdW] = Simons-de Weger
(Acta Arith 117 (2005); v1.44 (2010)), Main Theorem 3(d), band
91 <= m <= 515619: entry K > 7.5311e11 and ceiling
K < 1.4784 m delta^m, printed at their floor x_min > 5*2^60 and
valid a fortiori at any larger verified floor (the lower bounds only
strengthen with the floor). The floor consumed here is
X_0 = 2^71 - 1: "The convergence of all numbers below 2^71 is
verified" (Barina, J. Supercomputing 81:810 (2025), p. 12, Table 10,
entry 2025-01-15; sec. 6), which gives [H] Def. 4's "for all
positive integers n <= X_0 their Collatz sequences reach the trivial
cycle" via falls-below-start semantics and strong induction. [H]
Remark 31 is the license to re-run at a raised floor: all results
except Cor 19/24/29 are X_0-parametric ("we needed at most X_0 > 765").

## A. The ladder

The printed inputs, exactly:

**Theorem 21 ([H]).** If some positive integer m2 <= m satisfies the
premise ((delta^{m2} - 1)/(delta - 1)) * log_2((162/97) X_0) <=
(m2/m) K, then with v = (m2/m) K (delta - 1)/(delta^{m2} - 1):
delta < (K+L)/K < delta + W/(3 K ln 2), where W = B1 + 3/(2^v - 1) +
3(m2 - 1)/(2^v - 1)^delta and B1 = (97(m - m2) + 73)/(54 X_0) in
general, B1 = 3/X_0 when m2 = m - 1, B1 = 0 when m2 = m.

**Lemma 22 ([H]).** If 0 < alpha < beta have continued fractions
sharing the prefix a_0; a_1, ..., a_{k-1} and diverging at index k
with terms a_k, b_k, then every fraction in the open interval
(alpha, beta) has denominator >= that of
gamma = [a_0; a_1, ..., a_{k-1}, min(a_k, b_k) + 1].

The iteration per target m, from a certified state "K >= B"
(entered at B = 753110000001, the [SdW] band entry as an integer
bound):

1. m2* = the largest m2 in {1..m} whose premise holds at K = B,
   certified with the left side's upper enclosure (sound direction).
2. eps = W/(3 B ln 2) at m2 = m2*, every rounding outward.
3. K >= q_min = the least denominator of any fraction in the open
   interval (delta, delta + eps) -- since delta < (K+L)/K <
   delta + eps by Thm 21 and the reduced denominator of (K+L)/K
   divides K. Computed both paper-faithfully (Lemma 22 on certified
   interval continued fractions of the endpoints) and by an exact
   Stern-Brocot simplest-fraction walk on the rational superset
   (delta_lo, delta_hi + eps); the two must agree at every round.
4. EXCLUDED when B >= 1.4784 m delta^m (upper enclosure) -- then
   K >= B contradicts the [SdW] ceiling; STALLED when q_min <= B
   (eps is a function of B alone, so a stalled state stays stalled).

Soundness of evaluating at K = B for the true K >= B: the premise's
right side (m2/m)K is increasing in K, so a premise certified at B
holds for K; with m2 fixed, eps is decreasing in K (both the 1/K
prefactor and the 2^v terms, v increasing in K), so
eps(K) <= eps(B). Every transcendental constant enters only as a
certified rational enclosure (atanh series with explicit geometric
tail bounds; the delta enclosure at width < 2^-400 doubles as the
certified interval continued fraction of delta, whose prefix
[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, ...] matches the
[SdW] print). Cor 19 is computed alongside and logged at every
round: at these floors the Thm-21 width beats the [HJ]-printed
Cor-19 width at every round of every run (the flag never fires), so
no conclusion here carries Cor-19 conditionality; Cor 29 is never
touched.

## B. Calibration gate

At [H]'s own configuration -- X_0 = 695*2^60 ([HJ] Def. 4; arXiv v3
prints 704*2^60), m = 91, entry K > 7e11 -- the iteration reproduces
the seven printed Theorem-23 rounds EXACTLY: m2* sequence
47/67/77/82/86/88/91 and exact integer thresholds

    5267319278509397, 397560349370386783, 4640282259296926456,
    27444133206411171953, 77692117359936589403,
    205632218873398596256, 7941964418702608664581,

terminating EXCLUDED at K >= 7941964418702608664581 ~ 7.94e21
against the certified ceiling(91) <= 2.1408e20 (printed "< 2.2e20").
Sensitivities: the arXiv-v3 floor 704*2^60 and the "+1" typo variant
of B1's printed proof display (statement says +73) leave every
output bit-identical. Stall-mode gate: at the [HJ] floor the per-m
fixpoints reproduce [HJ] Cor 24 Table 1's Thm-21-attributed rows
m <= 98 -> K >= 77692117359936589403 (~7.769e19, printed 7.76e19)
and m <= 117 -> K >= 27444133206411171953 (~2.744e19, printed
2.74e19) exactly (line 3 is the version finding, part F).

## C. Main result: the stall at m = 92, with certificate

**Theorem (the honest negative).** At X_0 = 2^71 - 1 (identically at
2^71), the ladder at m = 92 stalls at the fixpoint

    K >= q' = 205632218873398596256  (~2.0563e20; q' = q_43, the
    43rd convergent denominator of delta),

with certified ceiling 1.4784 * 92 * delta^92 in
[3.4302597e20, 3.4302598e20]: q' is a factor ~1.668 below the
ceiling. Hence the chartered conclusion "no nontrivial m-cycles for
91 < m <= m*" holds only vacuously, m* = 91. The full trace
(m2* / exact K per round): 47 / 69 / 77 / 82 / 86 / 88 / 91, with
round 1 returning K = 11985484530117643 (a semiconvergent, between
the calibration integers), K joining the calibration integers from
round 2 and climbing them up to q', and the seventh round returning
q' again -- the stall. The ladder stalls
identically at m = 93, 94, 95 (larger m only weakens every term).

**Stall certificate (rounding-, entry-, and m2-strategy-independent).**
The stall is a property of the exact printed method:

1. The least-denominator fraction at the stall rung is p'/q' =
   325919355854421968365 / 205632218873398596256, with certified
   p'/q' - delta in [6.24468e-43, 6.24469e-43]. The next rung is
   the semiconvergent q_43 + q_44 = 7941964418702608664581
   (q_44 = 7736332199829210068325); there is no fraction with
   denominator between q' and q_43 + q_44 inside the upper window
   (exact Stern-Brocot structure of delta's continued fraction).
2. At every bound B <= q', Theorem 21's premise at m2 = 92
   certifiably FAILS: its left side is >= 3.093e20 > q' >= (m2/m)B
   (lower enclosure). So every valid m2 has m2 <= 91, hence
   B1 >= 3/X_0 exactly.
3. Therefore the true Thm-21 width at any B <= q' and ANY valid m2
   satisfies eps >= eps_min = (3/X_0)/(3 q' ln 2), certified
   eps_min >= 2.97134e-42 > 6.24469e-43 >= p'/q' - delta (margin
   factor > 4.75). The interval (delta, delta + eps) always contains
   p'/q' itself, so Lemma 22's output never exceeds q'. Since the
   entry bound is below q', the exact ladder never passes q' at
   m = 92 -- independent of implementation rounding (any sound
   outward rounding only widens the interval), of the entry bound
   (any entry <= q' stalls at or below q'), and of the m2 strategy
   (step 2 covers every admissible m2). And q' < ceiling. QED.

The refuted heuristic: the survey reading "~20x headroom at m = 92"
extrapolated the m = 91 final iterate (7.94e21 vs ceiling 3.4e20).
That explosion lived on the B1 = 0 (m2 = m) branch, which step 2
proves unreachable at m = 92 at this floor.

## D. By-product: improved per-m K bounds at the 2^71 floor

The same runs strengthen the printed Cor-24 per-m rows at the new
floor, Cor-19-free (inclusive semantics: read K >= B):

| for all m <= | K >= (exact) | ~ |
| --- | --- | --- |
| 100 | 205632218873398596256 | 2.0563e20 |
| 124 | 77692117359936589403 | 7.7692e19 |
| 186 | 27444133206411171953 | 2.7444e19 |
| 669 | 4640282259296926456 | 4.6403e18 |

(The fixpoint at m = 670 drops to 397560349370386783 ~ 3.98e17;
deeper rows have diminishing returns, and [H]'s own deeper rows are
Cor-19-derived, not comparable Cor-19-free.) Soundness of the range
form is Hercher's own worst-case-at-M argument (Theorem 23's "Let
m <= 91"): for fixed m2, every width term is worst at m = M --
B1's 97(m - m2) largest, the premise's (m2/m)K smallest, v
smallest -- so the M-run's rounds are simultaneously valid for every
m <= M (every round here has m2 <= 91 < 92 <= m, so the m2 <= m
hypothesis holds range-wide). For 92 <= m <= 100 this nearly
triples the best printed Cor-19-free row ([HJ]'s m <= 98 ->
7.76e19), and the 4.6403e18 rung reaches m = 669 against the
printed 276 ([HJ]) / 369 (v3). Conditionality: exactly the stack in
the claim statement -- the 2^71 floor, printed Thm 21 (proved at
printed strength by L183's part C, the author's corrigendum
re-derived; L183's Theorem 21' covers only the Thm-23/Cor-24
consumers, by per-consumer machine check), printed [SdW] Thm 3(d).

## E. Floor pricing: what would buy m = 92

Full certified runs of the m = 92 ladder at floors 2^k - 1:

| X_0 | outcome | mechanism |
| --- | --- | --- |
| 2^71 - 1 .. 2^73 - 1 | STALL at q', certified exact-method | eps_min > p'/q' - delta at every floor in the range (at 2^73 - 1: 7.43e-43 > 6.24e-43) |
| 2^74 - 1 | EXCLUDED, certified with sharp still-outward enclosures | at B = q' the m2 = 91 round's width falls below the rung distance (eps <= 5.8878e-43 < 6.24468e-43), so Lemma 22 jumps to the semiconvergent rung 7941964418702608664581 > ceiling |
| 2^75 - 1 | EXCLUDED | the m2 = 90 path; v ~ 117 kills the 2^v terms |

The clearing threshold is therefore exactly (2^73 - 1, 2^74 - 1]:
one more verified bit (~8x verification) buys m = 92. Under
printed-Thm-21 widths the exact-method transition sits at adjacent
integers 17233559145608796768219 (stall) / 17233559145608796768220
(excluded), ~2^73.87, certified two-sidedly (the q'-round width
strictly exceeds the rung distance at the lower integer and falls
strictly below it at the upper) -- a width-formula-relative pin:
under the strictly tighter repaired widths (Theorem 21', L183) it
moves down by ~5.485e10 to 17233559145553948757360 / ...361.
Interior bisection navigation assumes outcome monotonicity in X_0
(unproved); the adjacent pair itself and the one-bit bracket table
are unconditional. One-bit
brackets for the following circuits (first-clear exponents b in
X_0 = 2^b - 1, each with the stall at b - 1 recorded):
m = 92..100 -> b = 74, 75, 75, 76, 76, 76, 76, 76, 76 -- measured
local slope ~0.25 bits per unit m.

**The floor route in general (why floor growth is not an
amplifier).** The stall bound scales ~linearly in X_0 (the width's
complement term floors at B1/(3 K ln 2) with B1 >= 3/X_0, while
Lemma 22's output is <= 1/eps + 1), whereas the endgame branch
m2 = m opens only at K >= S(m) log_2((162/97) X_0),
S(m) = (delta^m - 1)/(delta - 1) ~ 1.71 delta^m. Punch-through
therefore forces the required floor X_0_req(m) to grow at ceiling
scale delta^m (~0.66 bits per unit m asymptotically, log_2 delta =
0.6644; the measured 0.25 bits/m over m = 92..100 is the
pre-asymptotic regime). On the
premise side, the endgame branch is enterable below the ceiling only
while log_2((162/97) X_0(m)) <= 1.4784 (delta - 1) m (1 + o(1)) ~
0.865 m: floor bits can be SPENT at most linearly in m. Combined,
extending the exclusion to all m by floor growth demands verified
floors of bit-length ~0.66 m -- verified ranges of size delta^m,
which is the ceiling itself. The floor route is brute force
restated. Hercher's Remark 25 anticipates only "slightly better
results in Corollary 24" from floor growth; the quantized rung
structure (q_43 to the semiconvergent q_43 + q_44, nothing between)
is exactly why.

## F. Version finding: [HJ] Cor 24 Table 1, line 3

[HJ] prints line 3 as "m <= 276 -> K > 4.68e18" and attributes lines
1-3 to Theorem 21; arXiv v3 prints "369 -> 4.64e18" attributing its
first two lines to Thm 21 (v3's line 3 goes to its Cor 19). The
exact rerun at [HJ]'s own floor shows:

1. The Thm-21 ladder fixpoint at m = 276 is exactly
   4640282259296926456 (~4.6403e18) and CERTIFIABLY cannot reach
   4.68e18: at the 4.64e18 rung every valid m2 is <= 80 (the m2 = 81
   premise fails, lower enclosure), so the width is >= its B1-only
   floor >= 4.57112e-38 > 8.38469e-39 >= the rung fraction's
   distance to delta -- the rung fraction never leaves the window.
   The printed 4.68e18 is unreachable by the attributed mechanism at
   the stated floor.
2. The threshold 276 is exactly right for the TRUE rung:
   fixpoint(m = 276) = 4.6403e18, fixpoint(m = 277) = 3.98e17.
3. v3's K value 4.64e18 equals the true rung; its threshold 369 is
   attributed to its Cor 19 and is not reproduced by the ladder with
   printed Cor 19 either (not chased; Cor 24 is consumed nowhere in
   this corpus).

Net: [HJ] Table 1 line 3's K value "4.68e18" is a defective print
(the true Thm-21 rung is 4.6403e18, which is what v3 prints);
immaterial to Theorem 23 and to everything consumed here.

## G. Audit notes

Weakest steps, ranked: (1) the premise/width monotonicity-in-K
argument (part A; also load-bearing in Hercher's own Theorem 23,
"reiterate this process"); (2) the worst-case-at-M range form of the
by-product table (Hercher's own argument, restated with the
m2 <= m caveat explicit); (3) the interval-continued-fraction
certification of Lemma 22's divergence index, cross-checked at every
round by the independent Stern-Brocot computation (which relies only
on elementary mediant theory). The verification floor enters only as
the exact hypothesis of printed reductions ([H] Def. 4 / the [SdW]
floor hypothesis) -- never as more than base-case coverage.
Independent cross-checks available: [SdW]'s printed k_2(91) <
1.4784 and K_2(91) < 2.1408e20 against the certified ceiling
enclosure; the printed Theorem-23 rounds themselves.
