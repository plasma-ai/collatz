---
name: theory/g2_divergence/div/L547_logarithmic_corset
desc: |
  L547 (the logarithmic corset): the mid-dwell band survives a cutoff
  as low as c log2 j for every c > 2/3, so the reciprocal-sum floor
  needs only LOG-weighted entry counts -- a factor j/log2 j sharper
  than the linear-weighted criterion. Map: T / Syracuse odd points.
tags: []
sources: []
id: L547
statement: |
  Setting as in L329/L335/L343: T(x) = (3x+1)/2 for odd x, x/2 for
  even x; odd points in Syracuse form; B_j = [2^j, 2^{j+1}); j-runs,
  dwell, E_min(L) = (L-1)+floor((L-1)/2),
  L*(j) = min{L : E_min(L) >= j+1} = ceil(2(j+1)/3)+1,
  tail(L) = sum_{K>L} 2^{-E_min(K)},
  delta'(L) = L 2^{-E_min(L)} + tail(L),
  Q_j(L_0) = L_0^2 + sum_{L=L_0+1}^{L*(j)-1} L, and R_j = the number
  of j-runs (= entries into B_j).  For c > 0 put the LOGARITHMIC
  CORSET L_0^{(c)}(j) = max(2, ceil(c log2 j)).  Then, on every
  positive T-orbit with pairwise distinct values:
  (a) LOGARITHMIC MID-BAND MASS THEOREM: for every c > 2/3,
  sum_{j>=2} sum_{j-runs with L_0^{(c)}(j) <= dwell < L*(j)}
  dwell 2^{-j} <= C_log(c) := sum_{j>=2, L_0^{(c)}(j) < L*(j)}
  (delta'(L_0^{(c)}(j)) + Q_j(L_0^{(c)}(j)) 2^{-j}) < infinity;
  in particular C_log(1) < 21.
  (b) THRESHOLD, SHARP FOR THIS MAJORANT: for every c <= 2/3 the
  series defining C_log(c) DIVERGES, because its block-j term is at
  least c (log2 j)/j and sum_j (log2 j)/j = infinity.  (This is
  sharpness of the majorant, NOT a proof that the mid-band mass
  itself is infinite at c <= 2/3.)
  (c) LOG-WEIGHTED PARTIAL FLOOR: if sum_{j>=2} (log2 j) R_j 2^{-j}
  < infinity, then the reciprocal sum over the orbit's odd points is
  finite.  No hover hypothesis is required: L343(a)'s cap
  dwell <= 2L*(j)-1 and L343(b)'s per-block ledger close that
  channel outright, at mass sum_j L*(j)^2 2^{-j} = 787/98 < 9.
  (d) LOG ENEMY FORM: on an orbit of infinite run mass,
  sum_{j>=2} (log2 j) R_j 2^{-j} = infinity, and for every c > 2/3
  the ACTUAL mass carried by runs of dwell < c log2 j is infinite.
  (e) SHARPENED CLOSING CAP: for every eps > 0, any eventual bound
  R_j = O(2^j / (j (log2 j)^{2+eps})) makes (c)'s hypothesis hold and
  yields the floor.
  FENCES: (a) bounds neither the short channel nor -- by itself --
  the hover channel; C_log(c) -> infinity as c decreases to 2/3, so
  no uniform-in-c statement is made and no diagonal is licensed; (b)
  is sharpness of the stated majorant only; nothing here bounds R_j,
  which remains the sole open residual.
  [map: T; odd points in Syracuse form; blocks, runs, dwell, and the
  hover threshold as defined above]
status: proved
tier: 0
depends_on:
  - L329
  - L330
  - L335
  - L343
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T20:09:20Z
---

# theory/g2_divergence/div/L547_logarithmic_corset

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L547_logarithmic_corset/_proof|_proof]]: Proof of L547: the exact delta' envelope, the corset threshold at
c = 2/3, the three-channel pivot with the hover channel discharged
by L343, and the log-weighted floor.

[[theory/g2_divergence/div/L547_logarithmic_corset/evidence/_index|evidence/]]: Machine evidence for L547: the delta' closed forms and envelope in
squared rational form (L = 2..600); certified convergence of the
logarithmic corset at c = 1 and c = 7/10 by exact partial sums
plus an analytic tail (closed-form contraction ratio, exact
Q-tail); the harmonic-log divergence scan at c = 2/3 and c = 1/2;
the dyadic p-series closing-cap comparison at eps = 1, 2 with its
j/log2 j gain; the corset partition on four reference orbits; and
the L343(a) run cap on each. Exit 0 = green.

***

**Significance.** This replaces the *fixed-slope* corset by a *logarithmic* one
and thereby moves the floor criterion down a full polynomial factor. The
in-tree single-residual reduction
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c) prices the floor at
`sum_j j R_j 2^{-j} < infinity`; clause (c) prices it at
`sum_j (log2 j) R_j 2^{-j} < infinity`, a weight smaller by `j / log2 j`.
Equivalently, the entry-count sparsity that suffices to close the DIV face
relaxes from `O(2^j / (j^2 (log2 j)^{1+eps}))` to
`O(2^j / (j (log2 j)^{2+eps}))` — from two polynomial factors below block
capacity to one.

**Where the gain comes from.** The fixed-slope argument bounds `delta'` by its
crude per-step contraction `delta'(L+1) <= (3/4) delta'(L)` and then counts how
often each cutoff value recurs. But `3/4` is not the true rate: `E_min` grows at
`3/2` per dwell step, so `delta'(L) = Theta(L 2^{-3L/2})`, and the exact
envelope `delta'(L) <= (4L + 41/20) 2^{-3L/2}` is available. Against that rate a
cutoff of `c log2 j` contributes `~ (log2 j) j^{-3c/2}` per block, which is
summable precisely when `3c/2 > 1`. The crude `3/4` rate would also admit a
logarithmic cutoff, but only for `c > 1/log2(4/3) ~ 2.41`; the gap between the
`3/4` bound and the `2^{-3/2}` truth is what places the threshold at `2/3`.

**Sign-site.** Unchanged and load-bearing: the `3/2` rate in `E_min` is the
exact no-`11` exclusion of
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329]](b), whose affine
inequality `9 * 2^j + 3 > 8 * 2^j - 4` carries the `+1` of `3x+1`. The threshold
`c > 2/3` is exactly `3c/2 > 1` — it is the `3/2` of the sign-site, read off
directly. A sign-blind packing estimate supplies no such rate, and the threshold
moves with the rate: a rate `r` in place of `3/2` would give `c > 1/r`.

**The two thresholds are one threshold.** The hover cutoff sits at
`L*(j) ~ (2/3) j` and the corset cutoff at `(2/3) log2 j`, and the shared `2/3`
is not a coincidence: both are the dwell at which the word-pin modulus
`2^{E_min(L)} ~ 2^{3L/2}` reaches a scale — the block width `2^j` in the first
case, the harmonic scale `j` in the second. Read that way, `L*` and the corset
are the same construction evaluated at two scales, and `3/2` is the exchange
rate between dwell and modulus that `E_min` fixes.

**What is not gained.** `C_log(c)` blows up as `c` decreases to `2/3`, exactly
as `C(a) = Theta(1/a)` blows up as `a` decreases to `0`; the threshold is a wall
of the method, not an artifact. Clause (b) shows the majorant fails at `c = 2/3`
but does not show the mid-band mass is infinite there. And nothing here bounds
`R_j`: the spray residual named at
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c) is untouched — this
claim lowers the bar the spray must clear, it does not clear it.

**Relation to L327(c).** No conflict. L327(c) walls off value-multiset packing
and congruence sieves *at any fixed modulus*, on the ground that a constant
per-block density can never imply summability, and demands that a closer
"couple occupancy across scales". The corset does exactly that: the cutoff
`L_0^{(c)}(j)` moves with `j`, so the pinning modulus
`2^{E_min(L_0^{(c)}(j))} ~ j^{3c/2}` grows with the block index. It is a
cross-scale coupling, not a fixed-modulus sieve.

**Dependency roles.**
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335(e) supplies
the proof's imported per-block estimate (1), the exact mid-band dwell bound for
every admissible pair (j, L_0), cited and not re-derived, its independent
quantifiers letting L_0 be chosen as a function of j]].
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330(a)'s
universal run-mass identity converts finite run mass into the finite
reciprocal sum of clause (c)]].

**Standing and provenance.** Author-recorded (tier 0): this card describes
an independent fresh-context adversarial pass that the whole statement
survived (the description below); the reviewer's report and a grade shown
distinct from the author are not retained, so the description confers no
tier. Freshly
derived here from in-tree claims only — no external warrant is spent or
inherited. L329, L330 and L335 read tier 1 in the live ledger on the
refutation reviews filed under their `evidence/verify/` (L330 and L335
on `refutation_review_3/`; L335 read tier 0 from 2026-09-18 for want of a
retained record of its own until `refutation_review_2/` was filed); L343
reads tier 0 (lowered for want of a retained record of its own; on
2026-09-17 all four read tier 1); the four
are consumed at the standing on their own cards. On 2026-10-07 the
proof's §7 per-group bound was corrected from \(k^{-(1+\varepsilon)}\) to
\(Kk^{-(1+\varepsilon)}\), restoring the constant of the hypothesis on
\(R_j\); convergence and clause (e) are unaffected.

**Standing addendum (verification pass).**  The commissioning manager graded
the contract-complete report of the isolated fresh-context verifier against
the whole displayed row frozen on 2026-07-27.
The verifier was charged to refute convergence for \(c>2/3\), divergence
of the defining majorant for \(c\le2/3\), the log-weighted floor and enemy
form, and every non-uniformity fence.  Its strongest attack targeted the
per-block lower bound at small \(j\), including the ceiling and
exact-integer edge cases, then ran an exact-bracket scan through
\(j=8192\) at three boundary-side \(c\)-values with a \(c=4/5\) control
that convicts at \(j=33\); it found no counterexample and no proof gap.
The report verdict is **refutation-failed**, and the commissioner grades
the report **pass**.  Clauses (c)--(e) consume L343(a)'s dwell cap and
L343(b)'s hover ledger, and L329, L330 and L335 read tier 1 at that pin;
every consumed premise stood at tier 1 at filing, L343 by the same filing's
preceding grade, and L343 was graded and promoted ahead of this row in the
same filing, an order the disposition records.  What is retained of that
pass is the disposition note and the adopted independent harness at
[[theory/g2_divergence/div/L547_logarithmic_corset/evidence/verify/_index|evidence/verify]],
with the four reviewed pages preserved as a frozen-subject snapshot under
`evidence/assets/frozen_subject/`.  The reviewer's report itself
is not retained, and the grader is named only by the commissioning role
while the reviewed card reads "Recorded by the filing author", so no grade
distinct from the author is shown; the description therefore confers no
tier, and the row is author-recorded at tier 0.  L343 reads tier 0 in
the live ledger (as of 2026-09-17 it read tier 1) and is consumed at the
standing on its own card.

## Roadmap

- [x] Envelope, threshold, sharpness of the majorant, log-weighted floor,
  enemy form, and closing cap are present with fresh exact evidence.
- [x] An independent fresh-context adversarial verification ran on the
  whole row, which survived it; the paragraph above describes it, and
  `evidence/verify/` holds its disposition note and adopted harness.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject date, paths, scope,
  verdict, independence section, parts (a)-(e)) and a distinct grader's
  grade retained under `evidence/verify/`; the described pass left neither
  its report nor a grade shown distinct from the author, and the consumed
  premises L343(a) and L343(b) read tier 0 in the live ledger.

**Next:**

1. Audit the `delta'` envelope and the tail certificate: the block-count
   over-estimate `2^{ceil(n/c)}` is crude, and a sharper count would lower
   `C_log(c)` substantially for `c` near `2/3`.
2. Ask whether the corset can be pushed below `c = 2/3` by a mechanism that
   does not price the band through `delta'` alone — the threshold is a wall of
   this majorant, and its status as a wall of the problem is open.

## Research

Approaches and exploratory work concerning L547 are collected in
[[research/g2_divergence/div/logarithmic_corset_l547/_index|its research collection]].
