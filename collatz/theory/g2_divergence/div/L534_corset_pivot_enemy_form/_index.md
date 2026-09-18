---
name: theory/g2_divergence/div/L534_corset_pivot_enemy_form
desc: |
  L534 (corset-pivot enemy form): on the DIV face -- infinite run
  mass, the hover channel closed unconditionally by the dwell cap --
  the actual short-channel mass diverges below every fixed positive
  slope, hence log-weighted entry-count divergence; a
  two-polynomial-factor entry cap closes the residue. Map: T /
  Syracuse odd points.
tags: []
sources: []
id: L534
statement: |
  Use the T-map, odd-point Syracuse convention, blocks B_j, runs,
  dwell, E_min, L*(j), L_0(j)=max(2,ceil(a j)), entry counts R_j,
  and hover dwells D_j^hov of L533.  Let the run mass be
  sum_{j-runs} dwell 2^{-j}, and call its divergence the DIV-face
  condition.  Suppose a positive T-orbit has pairwise distinct
  values and its run mass is infinite.  No hover hypothesis enters:
  on this orbit class L343(a)-(b) close the hover channel outright,
  at sum_j sum_{hover j-runs} dwell 2^{-j} <= 787/98 < 9.  Then:
  (a) ENEMY FORM, EVERY FIXED SLOPE: for every a in (0,2/3), the
  actual short-channel mass
  sum_{j>=2} sum_{j-runs with dwell<L_0(j)} dwell 2^{-j}
  is infinite, and therefore
  sum_{j>=2}(a j+2)R_j2^{-j}=infinity.
  (b) A-INDEPENDENT CONSEQUENCE:
  sum_{j>=2}jR_j2^{-j}=infinity -- in-tree already as the
  contrapositive of L343(c) through the run-mass identity L330(a);
  carried as a consequence of the partition, not as a new
  proposition.
  (c) CLOSING CAP: for every epsilon>0, any eventual bound
  R_j=O(2^j/(j^2(log j)^{1+epsilon})) makes
  sum_j jR_j2^{-j} finite and hence, by L343(c), yields a finite
  reciprocal sum.
  CAPACITY FENCE: L330(b)'s count ceiling for entries from below,
  U_j<=2^{j-1}/3+4, gives at slope a=1/3 the normalized count-only
  envelope
  (j/3+2)(1/6+4/2^j)
   = j/18+1/3+(4j/3+8)2^{-j};
  this majorant itself diverges, so that counting ceiling cannot
  close (a).  This last sentence asserts insufficiency of the cap,
  not existence of an orbit attaining it.  All slope conclusions
  are per fixed a; no uniform-in-a statement about every run is
  asserted. [map: T; odd points in Syracuse form; blocks, runs,
  dwell, and channels per L533]
status: proved
tier: 0
depends_on:
  - L330
  - L343
  - L533
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L534_corset_pivot_enemy_form

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/_proof|_proof]]: Proof of L534: nonnegative channel partition with the hover channel
discharged by the dwell cap, arbitrary fixed-slope enemy form,
log-weighted consequence, logarithmic closing cap, and the
capacity-honesty calculation.

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/_index|evidence/]]: Fresh exact checks for L534: the empty-band crossover, non-hover
cap, logarithmic closing comparison, and capacity-honesty display.

***

**Significance.** This is the contrapositive-facing half of
[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533]].  The hover
channel is closed outright by
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)-(b), and L533
removes every fixed positive-slope middle band.  Therefore a DIV-face
realization must carry infinite *actual* mass below every line
\(\operatorname{dwell}=aj\), not merely make an upper envelope infinite.  The
remaining numerical obstruction is the log-weighted entry series -- whose
divergence, clause (b), is through the run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) the
contrapositive of L343(c)'s single-residual reduction: what this claim adds
is (a), the location of the divergence (below every fixed slope), not the
weighted divergence itself.

**Arbitrary-slope scope.** Clause (a) is quantified separately for each fixed
\(a\).  It says the mass below that line diverges.  It does not say that every
large run has \(o(j)\) dwell, and it does not interchange \(a\downarrow0\) with
the block sum.  This distinction carries L533's no-diagonal fence.

**Sign-site.** The argument is sign-sensitive through L533: the moving-band
summability uses \(E_{\min}\), whose \(3/2\)-rate comes from the exact
\(+1\)-bearing no-\(11\)/no-\(222\) exclusions in L329.  The channel
partition performed here is elementary, but without that imported sign-site
the finite mid-band term is unavailable.

**Capacity honesty (corollary leg (iii), carried).** Counting alone does not
close the enemy form.  The in-tree up-entry ceiling
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](b), inserted
at \(a=1/3\), leaves the divergent capacity envelope \(j/18+O(1)\) per block.
This is an honest no-go for that upper-bound method: a divergent majorant does
not prove that actual up entries attain capacity.  The descent channel has no
stronger count ceiling here.  Any closure must therefore use a non-counting
coupling rather than silently treating the available slots as sparse.  This
paragraph carries the capacity-honesty leg; none of it is dropped.

**Standing and provenance.** Author-recorded (tier 0): this card describes
an independent fresh-context adversarial pass that the whole statement
survived (the description below); the reviewer's report and a grade shown
distinct from the author are not retained, so the description confers no
tier.  The
proposition was extracted from a source-registry row whose independent audit
is not carried here: the claim's source-recorded warrant lives OUTSIDE the
tree.  The proof on this page is freshly derived from L533 and L343, and the
finite boundary arithmetic is freshly executable.  L533 and L343 both read
tier 0 in the live ledger (lowered with this row for want of a retained
report and distinct grade; at 6c1c2eefb they read tier 1) and are consumed at
the standing on their own cards.

**Standing addendum (verification pass).**  The commissioning manager graded
the contract-complete report of the isolated fresh-context verifier (label
`verify_l534`) against the whole displayed row frozen at pin
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.
The verifier was charged to refute the every-fixed-slope quantifier, hover
closure, contrapositive, closing cap, and count-ceiling insufficiency fence.
Its strongest attack pressed the ceiling boundary for slopes arbitrarily close
to \(2/3\) with exact scans through \(j=3000\) and an all-\(j\) integer
certificate, using \(a=3/4\) as a live convicting control; it found no
counterexample and no proof gap.  The report verdict is **refutation-failed**,
and the commissioner grades the report **pass**.  The hover closure consumes
L343(a)--(c) and the enemy-form mid-band closure consumes L533(a); both rows
stood at tier 1 at filing by the same filing's preceding grades.  The filing
order was L343, then L533, then this row, exactly the order the dependency
chain requires, and the disposition records it.  What is retained of that
pass is the disposition note and the adopted independent harness at
[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify/_index|evidence/verify]],
with the four reviewed pages preserved as a frozen-subject snapshot under
`evidence/assets/frozen_subject_ad19553d/`.  The reviewer's report itself is
not retained, and the grader is named only by the commissioning role while
the reviewed card reads "Recorded by the filing author", so no grade distinct
from the author is shown; the description therefore confers no tier, and the
row is author-recorded at tier 0.  L343 and L533 now read tier 0 in the live
ledger (at 6c1c2eefb they read tier 1) and are consumed at the standing on
their own cards.

## Roadmap

- [x] Enemy form, actual-short-mass strengthening, log-weighted consequence,
  closing cap, and capacity-honesty leg are present.
- [x] An independent fresh-context adversarial verification ran on the
  whole row, which survived it; the paragraph above describes it, and
  `evidence/verify/` holds its disposition note and adopted harness.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's
  grade retained under `evidence/verify/`; the described pass left neither
  its report nor a grade shown distinct from the author, and the consumed
  premises L343 and L533(a) read tier 0 in the live ledger.

**Next:**

1. Audit the nonnegative-series partition and the distinction between a
   divergent count ceiling and actual capacity realization.
2. Seek a non-counting cross-scale mechanism that forces entry sparsity; no
   packing-only continuation is licensed by this claim.

## Research

Approaches and exploratory work concerning L534 are collected in
[[research/g2_divergence/div/corset_pivot_enemy_form_l534/_index|its research collection]].
