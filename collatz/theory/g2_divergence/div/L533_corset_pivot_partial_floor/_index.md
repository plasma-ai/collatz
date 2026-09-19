---
name: theory/g2_divergence/div/L533_corset_pivot_partial_floor
desc: |
  L533 (corset-pivot partial floor): every fixed positive-slope
  mid-dwell band has finite total run mass; the three-channel corset
  pivot then recovers the in-tree entry-count floor criterion, its
  hover leg discharged by the dwell cap. Map: T / Syracuse odd
  points.
tags: []
sources: []
id: L533
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers.  The odd points of a T-orbit are written in Syracuse
  form x -> (3x+1)/2^v, v = v_2(3x+1).  For j >= 2 let
  B_j = [2^j,2^{j+1}); a j-run is a maximal string of consecutive
  odd points in B_j, and its dwell is its number of odd points.
  Put E_min(L) = (L-1)+floor((L-1)/2),
  L*(j) = min{L : E_min(L) >= j+1}
        = ceil(2(j+1)/3)+1,
  tail(L) = sum_{K>L} 2^{-E_min(K)}, and
  delta'(L) = L 2^{-E_min(L)}+tail(L).  For 2 <= L_0 < L*(j), put
  Q_j(L_0) = L_0^2 + sum_{L=L_0+1}^{L*(j)-1} L.  For a > 0 set
  L_0(j)=max(2,ceil(a j)); its mid-band is
  L_0(j) <= dwell < L*(j).  Then, on every positive T-orbit with
  pairwise distinct values: (a) MID-BAND MASS THEOREM:
  sum_{j>=2} sum_{mid-band j-runs} dwell 2^{-j} <= C(a) < infinity,
  where
  C(a) = sum_{j>=2, L_0(j)<L*(j)}
         (delta'(L_0(j))+Q_j(L_0(j))2^{-j});
  moreover C(1/6)<22.4, C(1/3)<12.4, and C(1/2)<9.3.
  (b) CORSET PIVOT: if R_j is the number of j-runs and D_j^hov is
  the maximum dwell of a run with dwell >= L*(j) (zero if none),
  then, for every 0<a<2/3, the run mass in blocks j>=2 is at most
  sum_{j>=2}(a j+2)R_j2^{-j} + C(a)
    + sum_{j>=2}L*(j)D_j^hov2^{-j}.
  The omitted blocks B_0,B_1 form a finite exceptional prefix.
  (c) PARTIAL FLOOR, ENTRY-COUNT FORM: if
  sum_{j>=2}jR_j2^{-j}<infinity and
  sum_{j>=2}jD_j^hov2^{-j}<infinity, then the reciprocal sum over
  the orbit's odd points is finite.  On the quantified orbit class
  the second hypothesis can never fail: L343(a) caps every run's
  dwell at 2L*(j)-1, and j < (3/2)L*(j), so
  sum_{j>=2}jD_j^hov2^{-j}
   < (3/2)sum_{j>=2}L*(j)(2L*(j)-1)2^{-j}
   = (3/2)(1385/98) = 4155/196
  by L343(b)'s exact ledger constant.  With that hypothesis
  discharged, (c) is equivalent to the in-tree single-residual
  reduction L343(c): the conditional form is proved by the pivot
  alone, the discharge is L343's, and no proposition beyond L343(c)
  is asserted.  FENCES: the band is useful in
  the small-slope direction (at a=2/3 it has only bounded width,
  while at a=3/4 it is empty for every j>=30); (a) bounds neither
  the short channel nor the hover channel and is not itself the
  floor; all conclusions are for one fixed a, C(a)=Theta(1/a) as
  a tends to zero, and no uniform-in-a or diagonal dwell=o(j)
  assertion is made. [map: T; odd points in Syracuse form; blocks,
  runs, dwell, and hover threshold as defined above]
status: proved
tier: 0
depends_on:
  - L325
  - L329
  - L330
  - L335
  - L343
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L533_corset_pivot_partial_floor

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_proof|_proof]]: Proof of L533: Abel summation of the universal run-count law,
summability of the moving-cutoff bound, the three-channel corset
pivot, and the entry-count partial floor.

[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/_index|evidence/]]: Fresh exact-arithmetic checks for L533: corrected tail ratios,
moving-cutoff multiplicities, C(a) caps and certified tails,
threshold arithmetic, and exhaustive all-entry block censuses.

***

**Significance.** This is the scale-summable form of the suppression estimate
in [[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335]].  That
claim bounds one block after a fixed dwell cutoff; here the cutoff grows as
\(\lceil aj\rceil\), so its \(2^{-3L/2}\)-rate becomes summable across blocks.
The resulting exact decomposition isolates only short runs (priced by entry
counts) and hover runs.  The run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a) then turns
those two series into a reciprocal-sum floor.

**Relation to the dwell cap.** On the quantified orbit class the pivot's third
channel is not open:
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a) caps every run's
dwell at \(2L^*(j)-1\), and L343(b)'s exact ledger bounds the total hover mass
by \(787/98<9\) outright.  Clause (c)'s second hypothesis is therefore
unconditional, and the entry-count criterion it recovers is exactly L343(c)'s
single-residual reduction.  What this claim adds against L343 is clause (a) --
the moving mid-band mass bound, which no fixed-\(L_0\) instance of L335(e)
sums across blocks -- and the exact three-channel decomposition (b), whose
hover term it prices as a variable only to keep the decomposition exact.

**Sign-site.** The \(+1\) in \(3x+1\) enters at the pinch through
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]](b): its exact
no-\(11\) inequality has the constants \(9\cdot2^j+3>8\cdot2^j-4\), and its
no-\(222\) obstruction has the affine iterate \(27x+37\).  More precisely,
no-\(11\) forces at least \(\lfloor(L-1)/2\rfloor\) letters \(2\) and therefore
gives \(E_{\min}(L)=(L-1)+\lfloor(L-1)/2\rfloor\); no-\(222\) supplies the
companion upper bracket but is not load-bearing here.  The \(3/2\)-rate in
\(E_{\min}\) is consumed by the run-count law re-proved in
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]].  No sign-blind
packing estimate supplies the contraction used here.

**Fidelity-critical arithmetic.** The tail ratios are \(5/12\) after an even
cutoff and \(3/10\) after an odd cutoff; \(3/14\) is instead the value
\(\operatorname{tail}(2)\), not a ratio.  Thus both the tail part and the
\(L2^{-E_{\min}(L)}\) part of \(\delta'\) contract by at most \(3/4\).
The \(a=3/4\) empty-band fence has two pieces: exact checking at
\(30\le j\le400\), and the all-large-\(j\) inequality
\[
  8(j+1)+24\le9j\qquad(j\ge32),
\]
which gives
\(L^*(j)\le\frac23(j+1)+2\le\frac34j\le L_0(j)\).  A finite scan is not
substituted for that analytic tail.

**Statement fences.** Clause (a) says nothing about dwells below \(aj\) or at
least \(L^*(j)\).  Clause (b) prices those channels but does not bound either
series.  The result is pointwise in \(a\): the \(L_0=2\) plateau alone makes
\(C(a)=\Theta(1/a)\) as \(a\downarrow0\).  In particular, no limit in \(a\)
may be interchanged with the block sum.

**Standing and provenance.** Author-recorded (tier 0): this card describes
an independent fresh-context adversarial pass that the whole statement
survived (the description below); the reviewer's report and a grade shown
distinct from the author are not retained, so the description confers no
tier.  The
proposition was extracted from a source-registry row whose independent audit
is not carried here: the claim's source-recorded warrant lives OUTSIDE the
tree.  This filing does not spend that external warrant:
[_proof.md](_proof.md) re-authors the deduction from in-tree claims and
`evidence/main.py` recomputes the finite certificates from exact arithmetic.
L325, L329, L330 and L335 read tier 1 in the live ledger on the refutation
reviews filed under their `evidence/verify/` (L335 on
`refutation_review_715492558/`, after reading tier 0 from a9fa24a6a for want
of a retained record of its own; at 6c1c2eefb all four read tier 1); the four
are consumed at the standing on their own cards; so does the directly
consumed re-proof of the universal law in L343 (lowered with this row for
want of a retained report and distinct grade; at 6c1c2eefb it read tier 1).

**Standing addendum (verification pass).**  The commissioning manager graded
the contract-complete report of the isolated fresh-context verifier (label
`verify_l533`) against the whole displayed row frozen at pin
`ad19553d879e3e6fa09c922a75dd2da959ef9a69`.
The verifier was charged to refute clauses (a)--(c), every constant, the hover
discharge, and every fixed-slope and uniformity fence.  Its strongest attack
exhaustively tested every admissible band floor through block \(j=17\),
recomputed the three \(C(a)\) caps by a disjoint exact-tail method, and
attacked the \(a=3/4\) emptiness boundary; it found no counterexample and no
proof gap.  The report verdict is **refutation-failed**, and the commissioner
grades the report **pass**.  Clause (c)'s hover discharge and equivalence
sentence consume L343(a) and L343(c), and L343(b)'s exact constant was
independently re-derived by the adopted leg; every consumed premise stood at
tier 1 at filing, L343 by the same filing's preceding grade, and L343 was
graded and promoted ahead of this row in the same filing, an order the
disposition records.  What is retained of that pass is the disposition note
and the adopted independent harness at
[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/evidence/verify/_index|evidence/verify]],
with the four reviewed pages preserved as a frozen-subject snapshot under
`evidence/assets/frozen_subject_ad19553d/`.  The reviewer's report itself is
not retained, and the grader is named only by the commissioning role while
the reviewed card reads "Recorded by the filing author", so no grade distinct
from the author is shown; the description therefore confers no tier, and the
row is author-recorded at tier 0.  L343 now reads tier 0 in the live ledger
(at 6c1c2eefb it read tier 1) and is consumed at the standing on its own
card.

## Roadmap

- [x] Standalone statement, proof, sign-site, three channel fences, and fresh
  finite evidence are present.
- [x] An independent fresh-context adversarial verification ran on the
  whole row, which survived it; the paragraph above describes it, and
  `evidence/verify/` holds its disposition note and adopted harness.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's
  grade retained under `evidence/verify/`; the described pass left neither
  its report nor a grade shown distinct from the author, and the consumed
  premises L343(a) and L343(c) read tier 0 in the live ledger.

**Next:**

1. Re-run both evidence modes and audit the Abel endpoint
   \(M_{L^*}\), the two corrected tail ratios, and the analytic half of the
   \(a=3/4\) crossover before any consumer promotes this result.
2. Seek mechanisms below every fixed slope only as new claims --
   [[theory/g2_divergence/div/L547_logarithmic_corset/_index|L547]] lowers the cutoff
   to \(c\log_2 j\) (\(c>2/3\)); a genuinely uniform-in-\(a\) or diagonal
   mechanism remains excluded from this statement.
