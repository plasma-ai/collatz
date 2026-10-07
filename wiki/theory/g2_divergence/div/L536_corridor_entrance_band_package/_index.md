---
name: theory/g2_divergence/div/L536_corridor_entrance_band_package
desc: |
  L536 (the corridor entrance-band package): tilt survival, the
  per-letter ceiling, n=1200 cocycle brackets, uniform confinement,
  entrance-band closure, and Lemma ST's dwell charge.
  Open; quoted from its door page (clause (vi) only names L565's
  charge), with no proof in this tree. Map: T / Syracuse odd points.
tags: []
sources: []
id: L536
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, write its odd points in Syracuse form, and use the block,
  window, corridor-width W, gap gamma, and threshold conventions of
  L341 and the recorded corridor package. Put L3 = log2(3) and
  x* = L3/(L3-1). At author-recorded standing:
  (i) TILT-SURVIVAL: tilting to the iid geometric law at x* gives
  confined-word count
  <= 2^{(h_inf-c1/W^2)m+O(1)}, where h_inf = 1.5056439 and
  c1 is in [0.0598,0.0700]; the Paley--Zygmund block-escape argument
  closes the corridor entrance band uniformly in j and theorem-backs
  L341's capacity-crossing erratum 0.6642j = j/h_inf.
  (ii) CEILING THEOREM: per-letter Collatz--Wielandt certificates
  have certifiable deficit at most
  ~C(x*-1)^{-2W}; the repelling-fixed-point mechanism has measured
  slope -1.5472/W against predicted -1.54717, so this per-letter
  instrument class cannot close the entrance band at corridor
  widths. Phase-aware cocycle certificates with exact beta-enclosure
  attain 84--95 percent of the true deficit for W = 2,...,6.
  (iii) CERTIFIED BRACKETS: exact-rational two-sided
  Collatz--Wielandt brackets at n = 1200 are
  h_2 in [0.827043,0.827955],
  h_3 in [1.120200,1.121809],
  h_4 in [1.256709,1.258755], and
  h_6 in [1.376003,1.378666]. The package's deficit criterion
  delta W^2 >= 0.8 passes at all four widths, and h_2 >= 0.827 > 0
  is the branching lemma of L341's erratum at cocycle-model level.
  (iv) THEOREM U: for every positive integer L, the uniform
  confinement deficit satisfies d(L) >= 0.626/(2L+1)^2; the
  recorded exact-negative-binomial calculation gives
  ~1.8/(2L+1)^2 for L <= 156.
  (v) COROLLARY EB: the entrance band
  (Theta_eps(j),gamma*(j)] closes at the
  2^j/j^{3+eps} shape past explicit thresholds (for eps = 1,
  j >= ~2.8e5 past T3a's certified end and j >= ~7.8e6 past the
  true crossing); the deep tail closes by occupancy; and the sole
  corridor residual is the middle-band wedge
  {(gamma,w): gamma*(j,w) < gamma < 1+j^{3+eps}/2,
  w <= W_F(j)}.
  (vi) LEMMA ST: g*(j)+1 names Lemma ST's per-window dwell charge
  as L565's statement names it; L565 gives it no value and records
  Lemma ST's source-level statement as a dependency debt, the door
  page does not name Lemma ST, and this package asserts neither a
  value of g*(j)+1 nor Lemma ST.
  FENCES: delta, gamma*, W_F, g*, and the O(1) term are the
  package's named quantities carried at author-recorded standing;
  their omitted definitions and the n=1200 factor enumeration are
  not reconstructed by this card. The bracket certification asserts
  rather than proves its factor-enumeration complexity
  ("complexity == n+1"). Approximate signs and displayed decimal
  precision are retained as such, and no uniformity beyond the quoted
  clauses is asserted.
  [map: T; odd points in Syracuse form; blocks and corridor windows
  per L341 and the quoted corridor convention]
status: open
depends_on:
  - L325
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:41:51Z
---

# theory/g2_divergence/div/L536_corridor_entrance_band_package

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L536_corridor_entrance_band_package/evidence/_index|evidence/]]: Exact finite checks for L536's displayed constants: rational
enclosures of log2(3), x*, and the ceiling slope; bracket ordering
and deficit tests; the entropy reciprocal; and coefficient-shape
consistency for Theorem U.

***

**Significance and consumers.** This package records why the corridor
entrance band is not the residual: a phase-aware tilt supplies the
uniform deficit that per-letter certificates cannot, and Corollary EB
leaves the middle-band wedge. Lemma ST's \(g^*(j)+1\) charge names the
class of the primary arithmetic implication of
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]], whose
re-scoped statement carries that charge as a named hypothesis and
consumes none of this package. Together
with the two-band partition of
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], this routes the
program to the middle and far caps without asserting that either cap
has been independently verified.

**Sign-site.** The package's priced point is
\(x_* = L_3/(L_3-1)\). Its entropy
\(h_\infty=1.5056439\), the \(c_1/W^2\) survival deficit, and the
repelling-fixed-point exponent \(-2\log_2(x_*-1)\) are carried
explicitly. This is the package's sign-relevant content; the filing
does not turn its sign-blind negative-binomial budget into a new
sign-sensitive theorem.

**Dependency roles.**
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341 supplies the
capacity-crossing erratum 0.6642j = j/h_inf that clause (i)'s Paley--Zygmund
block-escape argument theorem-backs, at author-recorded standing]].

**Standing and provenance.** Open: on 2026-10-07 the row was set to
open, because the tree holds its statement and no proof of it. The
statement is quoted from the door page that records the package at
author-recorded standing, with clause (vi)'s charge named after L565's
statement; no proof of the package is filed in this repository, and no
independent adversarial pass has touched it here. `evidence/main.py`
certifies by exact rational arithmetic only displayed constant
relations (the enclosures of \(L_3\), \(x_*\), \(1/h_\infty\) and the
ceiling slope, the ordering of the four quoted brackets and their
conservative deficit shadow, and \(0.626\le1.8\)); it proves no clause
of this row. The card records the statement, not a proof. Carried
caveat: the bracket certification asserts its factor-enumeration
complexity ("complexity == n+1") rather than proving it. On
2026-10-07 the statement's quotation of that caveat was corrected to
the door page's exact text; its mathematics is unchanged. On
2026-10-07 clause (vi) was also corrected from "Lemma ST supplies the
per-window dwell charge \(g^*(j)+1\sim0.664j+1\) used by L565's
primary charge route" to a naming clause that asserts neither a
value of \(g^*(j)+1\) nor Lemma ST, since neither source supports
either: the door page does not name Lemma ST, and L565's statement names
\(g^*(j)+1\) as Lemma ST's charge without a value and its body lists
Lemma ST's source-level statement as a dependency debt; the clause is
weakened.
The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification.

**How to verify.** Compare every clause with
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|the door page that records the package]]
and compare Lemma ST's charge with L565's statement.
`evidence/main.py` uses integer powers and `Fraction` arithmetic to
certify a rational interval for \(L_3\), the induced interval for
\(x_*\), \(1/h_\infty\in(0.6641,0.6642)\), bracket well-formedness,
the conservative displayed deficits
\((h_\infty-\overline h_W)W^2>0.8\), and the rounding
\(-2\log_2(x_*-1)=-1.54717\ldots\). It also checks only the displayed
shape comparison \(0.626\le1.8\). It does not rerun the
Paley--Zygmund proof, the n=1200 factor enumeration, the exact-NB
calculation, or Corollary EB's threshold bookkeeping. Neither source
page places Lemma ST inside this package: the door page does not name
Lemma ST, and L565 lists L536 only among its financing legs, which its
re-scoped statement does not consume, and records the source-level
statement and scope of Lemma ST as an explicit dependency debt. L565's
statement names \(g^*(j)+1\) as Lemma ST's per-window dwell charge but
gives it no value: the approximation \(\sim0.664j+1\) that clause (vi)
carried before 2026-10-07 is in neither source page (it matches
\(j/h_\infty\) of clause (i), L341's capacity-crossing erratum 0.6642j).

## Roadmap

- [x] The six quoted package clauses and their caveats are filed with
  the no-proof-here fence explicit.
- [ ] Recompute the n=1200 exact-rational certificates from an
  independently specified cocycle and prove the factor-enumeration
  complexity before any promotion.
- [ ] Audit the Paley--Zygmund constants and the EB threshold
  bookkeeping in fresh context.

**Next:**

1. Specify the cocycle matrices and independently reproduce all four
   brackets with a factor-completeness proof.
2. Re-derive the \(c_1/W^2\) escape bound and trace its constants
   through the two entrance-band thresholds.

## Research

Approaches and exploratory work concerning L536 are collected in
[[research/g2_divergence/div/corridor_entrance_band_package_l536/_index|its research collection]].
