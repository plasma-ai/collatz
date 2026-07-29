---
name: g2_divergence/div/L534_corset_pivot_enemy_form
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
tier: 1
depends_on:
  - L330
  - L343
  - L533
created: 2026-07-26T00:00:00Z
updated: 2026-07-28T10:51:05Z
---

# g2_divergence/div/L534_corset_pivot_enemy_form

[[g2_divergence/div/_index|..]]

[[g2_divergence/div/L534_corset_pivot_enemy_form/_proof|_proof]]:
Proof of L534: nonnegative channel partition with the hover channel
discharged by the dwell cap, arbitrary fixed-slope enemy form,
log-weighted consequence, logarithmic closing cap, and the
capacity-honesty calculation.

[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/_index|evidence/]]:
Fresh exact checks for L534: the empty-band crossover, non-hover
cap, logarithmic closing comparison, and capacity-honesty display.

[[g2_divergence/div/L534_corset_pivot_enemy_form/leads/_index|leads/]]:
The claim's lead folder: durable graded observations on the
corset-pivot enemy form -- currently the entropy-decrement lead,
matching the capacity-honesty leg's demand for a non-counting
cross-scale sparsity mechanism to Tao's published entropy
decrement argument, with the return-gap pin as the candidate
per-entry information cost. Tier-0 by construction; one
directory per idea.

***

**Significance.** This is the contrapositive-facing half of
[[g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533]].  The hover
channel is closed outright by
[[g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a)-(b), and L533
removes every fixed positive-slope middle band.  Therefore a DIV-face
realization must carry infinite *actual* mass below every line
\(\operatorname{dwell}=aj\), not merely make an upper envelope infinite.  The
remaining numerical obstruction is the log-weighted entry series -- whose
divergence, clause (b), is through the run-mass identity
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) the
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
[[g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](b), inserted
at \(a=1/3\), leaves the divergent capacity envelope \(j/18+O(1)\) per block.
This is an honest no-go for that upper-bound method: a divergent majorant does
not prove that actual up entries attain capacity.  The descent channel has no
stronger count ceiling here.  Any closure must therefore use a non-counting
coupling rather than silently treating the available slots as sparse.  This
paragraph carries the capacity-honesty leg; none of it is dropped.

**Standing and provenance.** Tier 1, warranted inside this tree: the whole
statement survived the independent fresh-context adversarial pass recorded
below.  The
proposition was extracted from a source-registry row whose independent audit
is not carried here: the claim's source-recorded warrant lives OUTSIDE the
tree.  The proof on this page is freshly derived from L533 and L343, and the
finite boundary arithmetic is freshly executable.  L533 and L343 both stand at tier 1,
and so, with its own row independently verified, does this claim.

**Tier 1.**  The commissioning manager (label
`presail.collatz.filings`) graded the contract-complete report of the
isolated fresh-context verifier (label `verify_l534`) against the whole
displayed row frozen at pin `ad19553d879e3e6fa09c922a75dd2da959ef9a69`.
The verifier was charged to refute the every-fixed-slope quantifier, hover
closure, contrapositive, closing cap, and count-ceiling insufficiency fence.
Its strongest attack pressed the ceiling boundary for slopes arbitrarily close
to \(2/3\) with exact scans through \(j=3000\) and an all-\(j\) integer
certificate, using \(a=3/4\) as a live convicting control; it found no
counterexample and no proof gap.  The report verdict is **refutation-failed**,
and the commissioner grades the report **pass**.  The adopted independent
harness is preserved at
[[g2_divergence/div/L534_corset_pivot_enemy_form/evidence/verify/_index|evidence/verify]].
The hover closure consumes L343(a)--(c) and the enemy-form mid-band closure
consumes L533(a); both rows now stand at tier 1.  The filing order is L343,
then L533, then this row, exactly the order the dependency chain requires,
and it is part of this record.  The whole row therefore holds at tier 1.

## Roadmap

- [x] Enemy form, actual-short-mass strengthening, log-weighted consequence,
  closing cap, and capacity-honesty leg are present.
- [x] Independent fresh-context adversarial verification is complete: the
  whole row survived the campaign recorded above.
- [x] The consumed premises L343 and L533(a) both stand at tier 1, so the
  whole row is promoted; tier 1 is the standing this tree warrants.

**Next:**

1. Audit the nonnegative-series partition and the distinction between a
   divergent count ceiling and actual capacity realization.
2. Seek a non-counting cross-scale mechanism that forces entry sparsity; no
   packing-only continuation is licensed by this claim.
