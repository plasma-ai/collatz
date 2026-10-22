---
name: theory/g2_divergence/div/L546_gap_forced_cheapness_floor
desc: |
  L546 (gap-forced cheapness floor): the excess of a returned
  Syracuse down-window is exactly the endpoint ratio times the
  accumulated +1-tax, so an expensive window has gap beyond an
  exact carry-capacity threshold and run mass above 3 ln 2; all
  gaps below the certified four-decimal floor are cheap. Map: T /
  odd-point Syracuse convention.
tags: []
sources: []
id: L546
statement: |
  Use the T-map T(x)=(3x+1)/2 for odd x and T(x)=x/2 for even x,
  and use odd points in Syracuse form
  S(x)=(3x+1)/2^v, v=v_2(3x+1).  Put
  B_j=[2^j,2^{j+1}).  Let j>=1 and let
  x_0,x_1,...,x_g be a returned down-window at level j in L341's
  sense: x_0 is odd and lies in B_j, x_1<2^j, x_g is the first
  return to B_j, x_i=S(x_{i-1}), the valuation word is
  (v_1,...,v_g), E=sum_i v_i, and
  D=E-g log2(3).  Then:
  (a) GAP-FORCED FLOOR: if D>=2, then
  (3/2)^g>(4/3)2^{j-1}+3; in particular
  (3/2)^g>2^{j-1}+1 and hence
  g>(j-1)/(log2(3)-1).  The coefficient has the certified strict
  bracket
  1.7095<1/(log2(3)-1)<1.7096; the endpoints are rational
  decimals, not equalities for the coefficient.
  (b) GENERAL EXCESS: every returned down-window obeys the exact
  master inequality
  (3/2)^g >
  1+2^j(1-2*3^g/2^E)
  =1+2^j(1-2^{1-D}).
  Consequently, for every real delta>1, D>=delta implies
  (3/2)^g>1+2^j(1-2^{1-delta}).  Under D>=2 clause (a) is strictly
  the stronger of the two.
  (c) CHEAPNESS CONTRAPOSITIVE: if
  10000g<=17095(j-1), then D<2, so L341(iv)'s E-confinement applies
  automatically.  In particular this forced-cheap band
  asymptotically contains the Theta_epsilon(j)-scale entrance
  quoted in L341(vi), whose limiting gap slope is 1/1.50658 (and
  1/1.50563 under that clause's errata rider); the
  floor-to-entrance slope ratio exceeds 2.57 under either reading.
  (d) EXCESS IDENTITY: with no hypothesis beyond the Syracuse
  steps themselves,
  2^D = (x_0/x_g) prod_{i=0}^{g-1} (1 + 1/(3 x_i)),
  equivalently
  3^g x_0/(2^E x_g) = prod_{i=0}^{g-1} 3x_i/(3x_i+1).
  Every factor exceeds 1, so 2^D > x_0/x_g pointwise, which
  re-proves L341(i)'s pin 2^{E+1} > 3^g on the endpoint ratio alone.
  (e) RUN-MASS CRITERION: D>=2 holds if and only if
  prod_{i<g}(1 + 1/(3 x_i)) >= 4 x_g/x_0; since x_g/x_0 > 1/2 on a
  returned down-window, D>=2 implies
  prod_{i<g}(1 + 1/(3 x_i)) > 2 and hence the run-mass bound
  sum_{i<g} 1/x_i > 3 ln 2 > 207/100.  Every expensive returned
  window therefore carries at least that much reciprocal mass.
  (f) GEOMETRIC FLOOR AND THE SHARPENED GAP BOUND: x_{i+1}+1 <=
  (3/2)(x_i+1), hence x_i+1 >= (2/3)^{g-i}(x_g+1) >=
  (2/3)^{g-i}(2^j+1); and x_i>=3, since an orbit reaching 1 never
  returns to B_j.  Feeding both floors into (e) yields a gap floor
  for D>=2 -- a lower bound on the least gap compatible with D>=2
  -- exactly computable in rationals at each level; it exceeds the
  (a) floor by 2 or 3 gap-steps at every level 3<=j<=100.
  Moreover, if m<=j and every interior point satisfies x_i>=2^m
  (0<i<g), then D>=2 forces g > 3 ln(2) 2^m > (207/100) 2^m.
  FENCES: this is a pointwise arithmetic statement and gives no
  window-count bound.  It does not force cheapness for a
  beyond-Theta window whose gap exceeds 17095(j-1)/10000.  Clause
  (a) is conditional and its antecedent has NO KNOWN WITNESS: an
  exhaustive exact census of all 1134923 returned down-windows
  through level 23 contains no window with D>=2, the largest excess
  observed being 2^D = 2^20/3^12 < 2 (the claim's evidence leg
  re-runs this census: through level 23 by default, through level 17
  with --quick). The finite evidence therefore exercises (b),
  (d), and the unconditional parts of (e) and (f), and supplies no
  instance of the D>=2 antecedent anywhere it appears: clause (a)
  and the D>=2-conditional implications of (e) and (f) stand on
  their proofs alone.  Nothing here bounds the run mass of (e) from
  above, so nothing here shows the antecedent of (a) to be empty.
  [map: T; odd points in Syracuse form; down-windows, gap, valuation
  sum, and excess per L341]
status: proved
tier: 0
depends_on:
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-10-22T05:59:49Z
---

# theory/g2_divergence/div/L546_gap_forced_cheapness_floor

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_proof|_proof]]: Proof of L546: affine window transfer, normalized carry capacity,
the general-excess inequality, the certified coefficient bracket,
and the excess identity with its run-mass and geometric floors.

[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/_index|evidence/]]: Fresh exact checks for L546: exhaustive returned down-windows
through level 23 (--quick: through level 17), the transfer and
carry-capacity bounds, the master inequality, the gap floor and
cheapness contrapositive, exact coefficient certificates, the
excess identity with its run-mass criterion and geometric/dip
floors, and a sharpness probe. Exit 0 = green.

***

**Significance.** [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]
uses cheapness \(D<2\) as the hypothesis that confines \(E\) and finances its
analytic window bands.  This claim supplies an elementary range where that
hypothesis is automatic: an expensive returned window cannot have a gap at or
below the certified \(1.7095(j-1)\) floor.  This is pointwise arithmetic,
strictly upstream of any census.

**Sign-site.** The \(+1\) in each odd step enters the iterated affine transfer
only through
\[
 c_w=\sum_{i=1}^g3^{g-i}2^{A_{i-1}},
 \qquad A_k=\sum_{r=1}^k v_r.
\]
The proof prices that carry exactly.  After normalization its entire capacity
is at most \((3/2)^g-1\); using the forced first valuation \(v_1\ge2\) sharpens
this further.  When \(D\ge2\), the multiplicative term cannot finance even half
the return height, so the accumulated \(+1\)-carry must do so; that pinch is
precisely what forces the gap floor.  A sign-blind multiplicative argument has
no return-financing term and cannot yield the conclusion.

**The identity behind the estimate.** Clause (d) evaluates the same sign-site
exactly instead of bounding it: because \(3x_i+1=2^{v_{i+1}}x_{i+1}\), the
product \(\prod_{i<g}(3x_i+1)\) telescopes against \(2^E\prod_{i\ge1}x_i\), and
the excess is *identically* the endpoint ratio times the accumulated
\(+1\)-tax \(\prod_{i<g}(1+1/(3x_i))\).  Two things follow that the
carry-capacity ceiling of clause (a) cannot see.  First, the pin of L341(i) is
a one-line corollary, in the pointwise form \(2^D>x_0/x_g\).  Second, by
clause (e) expensiveness is a statement about RUN MASS: \(D\ge2\) requires
\(\sum_{i<g}1/x_i>3\ln 2\), so an expensive window is one that spends enough
of its life at small values.  Clause (f) turns that into a gap bound strictly
stronger than clause (a)'s, at the same slope.

**Empirical distance to the antecedent.** The exhaustive census records the
maximal excess as \(2^D=2^{20}/3^{12}<2\).  The maximal run mass per level is
at most \(0.254\) throughout (its value at \(j=3\); \(0.2295\) at \(j=11\)),
not monotone in \(j\), and falls to \(0.00037\) at \(j=23\): at every censused
level it is below an eighth of clause (e)'s \(3\ln 2\) threshold, and at
\(j=23\) below a five-thousandth of it.  This is recorded as measurement, not as
a theorem: no clause here bounds run mass from above.

**Corridor scope.** The slope quoted for the
\(\Theta_\epsilon(j)\)-scale entrance in L341(vi) is more than a factor \(2.57\)
below the certified cheapness threshold.  Thus returned windows at or below
that entrance scale are eventually cheap without an extra hypothesis.  This
does **not** cover every window called “beyond-\(\Theta\)” in L565: a gap larger
than \(1.7095(j-1)\) lies outside the contrapositive, and no conclusion about
its excess is made.

**The coefficient across the faces.** Clause (a)'s slope is carried on both
kill faces.  On the wall,
[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|L402's canonicalization
threshold names the same coefficient \(1/(\log_2 3-1)\), and its fidelity note
consumes this claim's bracket certificate, recording the coincidence with the
AM-9 slope as structural — both are the supercritical word-supply rate]],
while [[theory/g2_divergence/L544_deep_funnel_single_inequality/_index|L544(c) reads
the same four-decimal floor as the AM-9 complexity-slope kill and reconciles
it to L402]].  The cycle face carries the constant unidentified:
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116(C)'s residual window after
any total tower kill has lower edge \(1.7095\,m<K\) — the printed SdW
Theorem 3(d) last-range constant, its only m-growing floor, numerically this
claim's certified four-decimal floor]] — and inverted:
[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_index|L282 proves the
linear Farkas bar \(B=K(\log_2 3-1)\), the reciprocal slope, unbeatable by
any degree-2 certificate at all sixteen registered \((K, m)\) grid
instances, relative to its pre-registered family basis]].  The
tower front meets the rate too:
[[theory/g1_tower/L379_break_rewrite_dissolved/break_ledger|L379's break ledger
carries the twin mean-depth floor \(D/W>1/(\log_2 3-1)\), with its certified
41/24 downward rounding \(3^{41}<2^{65}\)]].  The
identification asserts navigation, never standing: read as one bound family —
odd steps per net unit of 2-adic budget — it makes clause (a)'s
carry-capacity pinch (\((3/2)^g\) financing the return height \(2^{j-1}\))
the divergence-side mirror of L116's flat-case crossing of \(2^{K/m}\)
against \(RK^{14.3}\), lets the integer-power bracket held here and at L544
serve as the in-corpus certificate for a coefficient the cycle face carries
only as a printed decimal, and flags that any m-aware sharpening at L116's
N1/N2 doors has a j-aware candidate mirror on this floor.

**Standing and provenance.** Recorded by the filing author; tier 0.  The
proof is freshly derived from L341's map and down-window vocabulary.  The
imported L341 content is L341(iv)'s \(E\)-confinement, applied after
cheapness has been established, and L341(vi)'s quoted entrance slope in
clause (c)'s corridor comparison.  No external source warrant is used.  Clause
(d)'s product form of the accumulated \(+1\)-correction is elementary and
standard for this map outside this corpus; it is re-derived here rather than
cited, and no priority is claimed for it.

**Independent grading record (report pass; promotion blocked).**  The
commissioner graded the contract-complete report of an isolated
fresh-context verifier against the whole row frozen on
2026-07-27.  The verifier attacked every identity and inequality, all \(D\ge2\)
conditionals, the no-known-witness disclosure, and the finite-census
boundary.  Its strongest attack independently recounted all 1,134,923 returned
down-windows through level 23 by raw map walking and a second word-first route,
reproduced the exact maximum excess and every stated floor difference, and found
no counterexample or proof gap.  The report verdict is **refutation-failed**,
and the commissioner grades the report **pass**. The adopted independent harness
is preserved at
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/evidence/verify/_index|evidence/verify]].
The claim remains at tier 0: clause (c) explicitly invokes L341(iv)'s
\(E\)-confinement and L341(vi)'s entrance-scale conclusion, not merely their
definitions, and L341 stands at tier 0 at this grading.  Although the
\(E\)-confinement content can be recovered in one line from L546(d)'s own
pin and \(D<2\), that alternative derivation does not erase the displayed
row's load-bearing L341 citations.  What is retained of that pass is the
disposition note and the adopted harness; the reviewer's report itself is not
retained, and the grader is named only by the commissioning role while the
reviewed card reads "Recorded by the filing author", so no grade distinct
from the author is shown.  A tier-1 promotion therefore needs a retained
review record as well as the dependency gate. Since 2026-07-27 the statement
field differs from the examined text only in its evidence-mode sentence, which
now reads "through level 23 by default, through level 17 with --quick" since
the program runs its full census by default; the proof's opening paragraph
and section 8 were rewritten to disclose L341(vi)'s quoted entrance slope as
an import beside L341(iv) (the reviewed text named only L341(iv)), and
section 5's last sentence was corrected to name the cheapness
threshold \(17095(j-1)/10000\) instead of equation (11); the reviewed pages
are preserved under `evidence/assets/frozen_subject/`.

## Roadmap

- [x] The carry bound, the general-excess form, the cheapness contrapositive,
  the excess identity, and the run-mass and geometric floors are present with
  fresh finite evidence.
- [x] The gap floor of clause (a) is proved; it carries no finite evidence,
  its antecedent being unwitnessed through level 23.
- [x] An independent fresh-context adversarial verification ran on the
  whole row, which survived it; `evidence/verify/` holds its disposition
  note and adopted harness, not its report or a distinct grade.
- [ ] Tier 1 needs a retained independent refutation review with its report
  and a distinct grader's grade under `evidence/verify/`.
- [ ] Promotion waits on clause (c)'s consumed L341(iv) and L341(vi).
  L341(vi) is one of L341's analytic clauses, carried at recorded standing
  rather than re-derived in-tree, so promoting L341's row alone would not
  put in-tree warrant under that sentence; re-authoring clause (c) to
  stand on clause (d) plus \(D<2\) is the alternative.

**Next:**

1. Audit the strict inequalities at the two endpoint uses
   \(x_0<2^{j+1}\) and \(x_g\ge2^j\), and independently derive the carry bound.
2. Decide clause (a)'s antecedent: bound the run mass of a returned
   down-window from above.  By clause (f) a dip bound suffices — a returned
   down-window that never dips below \(2^m\) (\(m\le j\)) is cheap at every
   gap \(g\le3\ln(2)2^m\), so a dip dichotomy in the shape of L341(vii),
   made quantitative at the levels this claim covers, would make cheapness
   unconditional on the down-window channel and carry L341(iv) with it.

## Research

Approaches and exploratory work concerning L546 are collected in
[[research/g2_divergence/div/gap_forced_cheapness_floor_l546/_index|its research collection]].
