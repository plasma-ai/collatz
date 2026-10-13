---
name: theory/wall/adelic/L221_deep_agreement_rigidity
desc: |
  L221 (deep-agreement rigidity, R/R1/R2): for the signed shortcut
  maps, an integer whose parity itinerary agrees with a candidate
  word's periodization for ell letters satisfies 2^ell <=
  |Delta(V) n - d C(V)|; past the threshold log2(|Delta| x_max) on
  a window, agreement forces n to BE the fixed point (an exact
  cycle); with the in-window candidate-word hypothesis, one period
  plus 27 letters suffices at the certified corner: 2^26 <
  Lambda(q') x_max(92) < 2^27. Proved; map: signed shortcut T_d.
tags: []
sources: []
id: L221
statement: |
  Map convention: the signed shortcut maps T_d(n) = n/2 (n even),
  (3n + d)/2 (n odd), d in {+1, -1} (d = +1 is the shortcut map T —
  collatz_t of the shared tools package — and d = -1 the 3n-1 twin
  read directly). Words, C(V), Delta(V) = 2^A - 3^k, the branch
  fixed point x_d(V) = d C(V)/Delta(V) in Z_2, itineraries W(.)
  and the agreement length ell(., .) are as in
  [[theory/wall/adelic/L219_halo_law/_index|L219]]. CLAIM. (R, valuation
  rigidity) For every d, every word V of length A with k ones, and
  every integer n with n != x_d(V): writing ell = ell(W(n),
  V^infinity) and D = Delta(V) n - d C(V) (a nonzero integer),
  2^ell <= |D| = |Delta(V)| |n - x_d(V)|: 2^ell divides D, so
  2^ell <= |D|. (R1, window rigidity) If n and
  the rational/2-adic value x_d(V) both lie in a window (X_0,
  x_max) of positive reals and ell >= log2(|Delta(V)| x_max), then
  D = 0: n = x_d(V) is an integer branch fixed point and its orbit
  is an exact T_d-cycle through the window. (R2, near-return
  classification, WITH the in-window candidate-word hypothesis)
  Let (A, k) satisfy Lambda = A ln 2 - k ln 3 > 0, let V be a word
  of length A with k ones whose fixed point x_d(V) lies in the
  window (0, x_max), and let n be an integer in the window whose
  itinerary agrees with V^infinity for at least A + t letters.
  Then T_d^A(n) = n - j where j = D/2^A is an integer multiple of
  2^t and |j| < Lambda x_max; at most 2 Lambda x_max / 2^t + 1
  drift values j survive, and j = 0 — an exact cycle — is forced
  as soon as t > log2(Lambda x_max). The in-window hypothesis on
  x_d(V) is load-bearing: without it R2 is FALSE (witness in the
  standing prose). (Corner certification) With the hypothesis
  constants q' = 205632218873398596256, p' = 325919355854421968365
  (so K = q', A = p', Delta = 2^{p'} - 3^{q'}), X_0 = 2^71 - 1 and
  x_max(92) = 5.1825e7 * 92^2 * (log2 3)^92 ~ 1.106273e30 =
  2^{99.804}: the certified enclosure 2^26 < Lambda(q') x_max(92)
  < 2^27 holds (Lambda(q') ~ 8.900755e-23 = 2^{-73.250}), so
  agreement for one period plus 27 letters with an in-window
  candidate word forces an exact cycle. Transcendence-free:
  certified rational interval arithmetic only. [map: signed
  shortcut T_d on Z_2, both twins via d]
status: proved
tier: 0
depends_on:
  - L219
created: 2026-07-23T23:00:00Z
updated: 2026-10-07T20:11:58Z
---

# theory/wall/adelic/L221_deep_agreement_rigidity

[[theory/wall/adelic/_index|..]]

[[theory/wall/adelic/L221_deep_agreement_rigidity/_proof|_proof]]: Proof of L221: R from the halo law (the discrepancy is a nonzero
integer divisible by 2^ell), R1 by the size contradiction on a
window, R2 by reading the drift j = D/2^A through both bounds
(divisibility by 2^t, size below Lambda x_max) with the exact
count of surviving drifts, and the corner certification by
rational interval arithmetic (atanh series with tail bounds).
Includes the worked counterexample showing R2's in-window
candidate-word hypothesis cannot be dropped.

[[theory/wall/adelic/L221_deep_agreement_rigidity/evidence/_index|evidence/]]: Machine evidence for L221: R exhaustive on small cells both
twins; the exact (0, 100) reach set {17} with cross-agreements;
the (65, 41) toy-cell counterexample sweep with the cubic gap
certificate; the corner sandwich 2^26 < Lambda(q') x_max(92) <
2^27 re-derived from scratch in exact rational interval
arithmetic (atanh enclosures, explicit tails); the LTE ruler at
the corner; and the R2 drift-count conclusions. Quick ~0.10 s,
full ~0.10 s.

***

**Significance.** This page converts the halo law of
[[theory/wall/adelic/L219_halo_law/_index|L219]] into the family's only
FORCING theorem: deep parity agreement with a candidate word does not
merely constrain an integer — past an explicit, certified threshold
it forces the integer to close an exact cycle. R is the one-line
bridge from valuation to size: the discrepancy D = Delta(V) n -
d C(V) is a nonzero integer divisible by 2^ell, so the place 2 hands
the archimedean side a lower bound 2^ell <= |D| with no analytic
input. R1 reads that bound on a window: once ell clears
log2(|Delta| x_max) the bound contradicts |D| = |Delta| |n - x_d(V)|
< |Delta| x_max, so D = 0 exactly. R2 refines the count between the
trivial and the forced regime: each extra letter of agreement beyond
one period halves the surviving drift set, in the exact form
#{j} <= 2 Lambda x_max / 2^t + 1, never as rhetoric. At the wedge
corner the whole chain is certified in rational interval arithmetic:
2^26 < Lambda(q') x_max(92) < 2^27, so ONE PERIOD PLUS 27 LETTERS of
agreement with an in-window candidate word is an exact cycle — the
decisive depth that the depth-blindness wall on L219's walled
[[research/wall/adelic/halo_law_l219/doors/halo_depth_exclusion/_index|halo-depth
door]] proves no shallower functional can reach. The same forcing,
run at the elementary Cor-5 ceiling x_c = 92/Lambda(q') ~ 2^{79.77}
in place of the imported window row, stands certified
transcendence-free on
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239, whose
Theorem E* pins the corner threshold at p' + 7 — slack log2 92, under
seven bits, the sharpened instance the dormant corner-slack door
below describes — with the engine re-proved self-contained there, not
consumed from this page]]. Rigidity FORCES
cycles from deep
agreement; it never excludes anything: the twins' realized cycles are
exactly the equality cases, and any exclusion argument must arrive
with different, non-halo input (the open door below is that
frontier's honest map).

**Conventions.** T_d, words, C, Delta, x_d(V), W and ell are the
conventions of [[theory/wall/adelic/L219_halo_law/_index|L219]] (plain
words, both twins via the sign d, no negation conjugacy). Windows
(X_0, x_max) are intervals of positive reals; "in-window" for the
2-adic value x_d(V) means: x_d(V) is the rational d C(V)/Delta(V)
and lies in the interval. The drift of a window integer n under a
length-A word is j = n - T_d^A(n) when the itinerary of n begins
with V (so that T_d^A(n) = (3^k n + d C(V))/2^A and j = D/2^A);
sign conventions for j differ across sources — only j = 0 versus
j != 0 carries content. Lambda = A ln 2 - k ln 3 is the wedge gap
of the cell (A, k); Lambda > 0 says 2^A > 3^k, i.e. Delta > 0.

**The corner hypotheses.** The constants q', p' (a continued-fraction
denominator/numerator pair of log2 3 with p'/q' - log2 3 certified inside
[6.2446e-43, 6.2447e-43]), the window floor X_0 = 2^71 - 1, and the ceiling
x_max(92) = 5.1825e7 * 92^2 * (log2 3)^92 are STATED HYPOTHESES imported from
the wedge geometry (the 91 <= m <= 515619 row of Simons-de Weger's Theorem
3(d), the ceiling x_min < 5.1825e7 m^2 (log2 3)^m, instantiated at m = 92 —
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the Simons–de Weger card, whose Theorem 3(d) ceiling x_min < 5.1825e7 m^2 (log2 3)^m for 91 <= m <= 515619, instantiated at m = 92, supplies the imported x_max(92) hypothesis at the card's claims-checked standing]], is the literature source of the imported ceiling; the wedge-cell pricing at these same corner constants q',
X_0 is the g0_cycles w92 lane's terrain,
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227's exact Cor-5 population at
m = 92]]). This page certifies the arithmetic AT those constants — the enclosure
of Lambda(q'), of x_max(92), and of their product between 2^26 and 2^27 (product
log2 ~ 26.553) — by exact rational interval arithmetic (atanh series for ln
2 = 2 atanh(1/3) and ln(3/2) = 2 atanh(1/5) with explicit tail bounds), with no
floating point and no transcendence theory. The LTE ruler gives
v2(3^{q'} - 1) = v2(q') + 2 = 7 exactly (v2(q') = 5): the 2-adic leverage
available at the corner cell is 7 bits, against a literature p-adic linear-forms
bound of order 1.87e13 for the same quantity (the calibration is recorded on
L218's walled
[[research/wall/adelic/adelic_dichotomy_void_l218/doors/two_three_adic_leverage/_index|2/3-adic
leverage door]]).

**Why the in-window candidate-word hypothesis is load-bearing.** The
shorthand "one period of agreement plus t letters forces j = 0 once
Lambda x_max < 2^t" is FALSE if the candidate word's own fixed point
is allowed outside the window, and the failure is instructive. Toy
cell (A, k) = (65, 41): Delta = 2^65 - 3^41 = 420491770248316829 >
0, and the zero-slack window is (0, 87] since floor(2^65 / Delta) =
87. Here 87 Lambda <= 0.99728 < 1 (certified by the exact rational
cubic bound 87 (x - x^2/2 + x^3/3) < 1 at x = Delta/3^41; note the
naive route fails — 87 Delta > 3^41, so linearizing Lambda <=
Delta/3^41 is NOT enough). Every n in 1..87 trivially agrees with
its OWN 65-letter word's periodization for at least A letters
(t = 0), so a hypothesis-free R2 would force j = 0 with |j| <
Lambda 87 < 1 — yet T_+^65(n) != n for ALL 87 of them (minimal
displacement 1). The forcing sentence only applies in the k = 41
stratum (the other strata have Lambda_k 87 >> 1, so nothing is
forced there), and that stratum is nonempty: n = 73 is the unique
window integer whose word has exactly 41 ones, and T_+^65(73) = 80
!= 73. What fails is the size bound: |j| < Lambda x_max needs |n -
x_d(V)| < x_max, i.e. BOTH n and x_d(V) in the window, and x_+(V_73)
= C(V_73)/Delta ~ 687.17 is expelled from (0, 87]. The repaired
statement carries the hypothesis; the equality D = Delta (n -
x_d(V)) shows it is exactly what the proof consumes.

**Reach sets are exact.** R1 on a finite window computes the full
reach set of a word. Window (0, 100), d = -1, V = 11110111000 (the
11-letter word of the realized 3n-1 cycle through 17, |Delta| =
139): the threshold is ell >= ceil(log2(139 * 100)) = 14, and the
set of window integers with agreement >= 14 is EXACTLY {17} — not a
superset, not empty. The other window integers' agreements with
V^infinity are computed by the halo law as v2(Delta (n - 17)) = v2(n - 17),
Delta being odd: the deepest non-member agreement in the window is 6 (at n = 81).
Each rotation of V whose orbit element lies in the window reaches
exactly that element; the rotation with fixed point 136 sits outside
(0, 100), and its reach set at depth 14 is empty (v2(n - 136) <= 7
for window n).
Rigidity finds the realized cycle and nothing else — the equality
case is the twins' existence, which is why any future exclusion
bound must consume sign(Delta) (the soundness duties recorded on
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]]).

**Scope.** R/R1/R2 are theorems of the place 2 plus a window: the
only inputs are the halo law and |D| < |Delta| x_max. Nothing here
bounds ell from above for non-cycle integers (that is a wild-place
question — the open door below), and nothing here prices the wedge
(Lambda's size at admissible cells is the SdW/wedge terrain, cited
as hypothesis). The forcing direction never excludes: emptying a
window of deep-agreement integers requires input at the odd primes
of Delta, which no theorem on this page supplies.

**Area frame.** [[theory/wall/_index|The wall chapter frames deep-agreement
rigidity as the adelic family's forcing theorem — the
decisive-depth brick the halo-depth wall cites, whose open
wild-places door carries the family's honest exclusion frontier]].

**Standing.** Proved (see [_proof.md](_proof.md)); R and R1 are
elementary consequences of the halo law, R2 adds the exact drift
count, and the corner enclosure is certified arithmetic. Machine
evidence green in quick and full modes: R exhaustively on small
cells and by seeded sampling both twins; the (0, 100) reach-set leg
exact; the (65, 41) toy-cell sweep exact (all drifts nonzero, the
unique k = 41 witness, the fixed-point expulsion, the cubic
certificate of 87 Lambda < 1 and the failure of its linearization);
the corner enclosure re-derived from scratch in exact rationals
(2^26 < Lambda(q') x_max(92) < 2^27); the LTE leg v2(3^{q'} - 1) =
7 by the ruler identity verified exhaustively below 400 and applied
at v2(q') = 5; and the R2 drift-count bound checked on wedge cells.
On 2026-10-07 the statement's R clause was corrected from the
garbled "|n - x_d(V)|_infinity-scaled exactly" to the plain
"|n - x_d(V)|", the identity the proof's R section proves.

## Roadmap

- [x] R/R1/R2 proved ([_proof.md](_proof.md)); the corner enclosure
  2^26 < Lambda(q') x_max(92) < 2^27 is certified in exact rational
  interval arithmetic; machine evidence green in both modes.
- [x] The load-bearing in-window candidate-word hypothesis is
  documented with the (65, 41) worked counterexample; the (0, 100)
  reach set is exact.
- [ ] The exclusion frontier — the four obstructions O1-O4, the Form C variants,
  and the g(A) bit-position target —
  [[research/wall/adelic/deep_agreement_rigidity_l221/doors/wild_places_obstruction/_index|wild_places_obstruction]]
  (open).
- [ ] Corner slack sharpening from ~26.55 toward ~6.52 bits via the literature's
  refined window row —
  [[research/wall/adelic/deep_agreement_rigidity_l221/doors/corner_slack_sharpening/_index|corner_slack_sharpening]]
  (dormant: nothing downstream consumes the difference; the sharpened
  certification already stands, self-contained, on
  [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
  page]], so waking is citation, not computation).
- [ ] Tier 0 — author-recorded only; independent fresh-context
  adversarial verification is what a tier-1 assertion would need.

**Next:**

1. Attack the open door's g(A) bit-position target — the stated
   sufficient condition an exclusion argument at the corner cell
   could aim for, with the four obstructions as the honest map.
2. Obtain the independent fresh-context verification the
   tier ladder requires; the certified-arithmetic legs replay from
   scratch, and
   [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
   described fresh-context refutation review (its harness retained
   without a report or grade, so L239 reads tier 0) has already
   re-derived the d = +1 rigidity and Part-II drift mechanics by hand,
   with empirical sub-threshold drift forced to zero at the ceiling]] —
   ready-made material, never a substitute for the fresh-context pass
   this page needs.
3. Wake the corner-slack door only if a consumer of the sharper
   threshold appears; the certified-arithmetic re-derivation of the
   refined window row already stands on
   [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
   page (the Cor-5 ceiling self-contained, threshold p' + 7)]], so
   the move is a citation, not a computation.

## Research

Approaches and exploratory work concerning L221 are collected in
[[research/wall/adelic/deep_agreement_rigidity_l221/_index|its research collection]].
