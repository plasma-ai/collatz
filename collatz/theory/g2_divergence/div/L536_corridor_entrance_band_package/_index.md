---
name: theory/g2_divergence/div/L536_corridor_entrance_band_package
desc: |
  L536 (the source-registry corridor entrance-band package):
  tilt survival, the per-letter ceiling, n=1200 cocycle brackets,
  uniform confinement, entrance-band closure, and Lemma ST's dwell
  charge. Registry row L358, relocated at recorded standing. Map:
  T / Syracuse odd points.
tags: []
sources: []
id: L536
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, write its odd points in Syracuse form, and use the block,
  window, corridor-width W, gap gamma, and threshold conventions of
  L341 and the source-registry corridor rows. Put L3 = log2(3) and
  x* = L3/(L3-1). At source-registry row L358's recorded standing:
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
  h_6 in [1.376003,1.378666]. The source deficit criterion
  delta W^2 >= 0.8 passes at all four widths, and h_2 >= 0.827 > 0
  is the branching lemma of L341's erratum at cocycle-model level.
  (iv) THEOREM U: for every positive integer L, the uniform
  confinement deficit satisfies d(L) >= 0.626/(2L+1)^2; the
  source's exact-negative-binomial calculation gives
  ~1.8/(2L+1)^2 for L <= 156.
  (v) COROLLARY EB: the entrance band
  (Theta_eps(j),gamma*(j)] closes at the
  2^j/j^{3+eps} shape past explicit thresholds (for eps = 1,
  j >= ~2.8e5 past T3a's certified end and j >= ~7.8e6 past the
  true crossing); the deep tail closes by occupancy; and the sole
  corridor residual is the middle-band wedge
  {(gamma,w): gamma*(j,w) < gamma < 1+j^{3+eps}/2,
  w <= W_F(j)}.
  (vi) LEMMA ST supplies the per-window dwell charge
  g*(j)+1 ~ 0.664j+1 used by L565's primary charge route.
  FENCES: delta, gamma*, W_F, g*, and the O(1) term are the source
  rows' named quantities carried at recorded standing; their omitted
  definitions and the n=1200 factor enumeration are not reconstructed
  by this filing. The bracket certification asserts rather than
  proves its “complexity = n+1” factor-enumeration claim. Approximate
  signs and displayed decimal precision are retained as such, and no
  uniformity beyond the quoted clauses is asserted.
  [map: T; odd points in Syracuse form; blocks and corridor windows
  per L341 and the quoted source-registry convention]
status: proved
tier: 0
depends_on:
  - L325
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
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
leaves the middle-band wedge. Lemma ST's \(g^*(j)+1\) charge is the
primary financing route of
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]]. Together
with the two-band partition of
[[theory/g2_divergence/div/L535_chain_pin_weld/_index|L535]], this routes the
program to the middle and far caps without asserting that either cap
has been independently verified.

**Sign-site.** The source package's priced point is
\(x_* = L_3/(L_3-1)\). Its entropy
\(h_\infty=1.5056439\), the \(c_1/W^2\) survival deficit, and the
repelling-fixed-point exponent \(-2\log_2(x_*-1)\) are carried
explicitly. This is the package's sign-relevant content; the filing
does not turn its sign-blind negative-binomial budget into a new
sign-sensitive theorem.

**Dependency roles.**
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341 supplies the
capacity-crossing erratum 0.6642j = j/h_inf that clause (i)'s Paley--Zygmund
block-escape argument theorem-backs, at source-registry row L358's recorded
standing]].

**Standing and provenance.** Recorded by its author; tier 0. The
statement relocates source-registry row L358 (recorded standing, not
previously refiled in this corpus) via the in-tree door and L565 pages
that quote it; the claim's warrant lives OUTSIDE the tree -- no independent
adversarial pass has touched it here. The filing relocates the
statement, never the warrant. Carried caveat: the bracket
certification asserts its factor-enumeration complexity
“complexity = n+1” rather than proving it.

**How to verify.** Compare every clause with
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|the source door]]
and compare Lemma ST's charge with L565's statement.
`evidence/main.py` uses integer powers and `Fraction` arithmetic to
certify a rational interval for \(L_3\), the induced interval for
\(x_*\), \(1/h_\infty\in(0.6641,0.6642)\), bracket well-formedness,
the conservative displayed deficits
\((h_\infty-\overline h_W)W^2>0.8\), and the rounding
\(-2\log_2(x_*-1)=-1.54717\ldots\). It also checks only the displayed
shape comparison \(0.626\le1.8\). It does not rerun the
Paley--Zygmund proof, the n=1200 factor enumeration, the exact-NB
calculation, or Corollary EB's threshold bookkeeping. Clause (vi)'s
attribution of Lemma ST to registry row L358 rests on L565's grouping
of the corridor-window vocabulary rows rather than on the door page,
which does not name Lemma ST; the charge itself is quoted from L565's
statement.

## Roadmap

- [x] The six quoted package clauses and their caveats are relocated
  with the external-warrant fence explicit.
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
