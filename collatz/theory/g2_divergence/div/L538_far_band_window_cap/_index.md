---
name: theory/g2_divergence/div/L538_far_band_window_cap
desc: |
  L538 (the source-registry far-band window cap): exact finite-range
  and corroborating j^4 caps beyond the source radius r(j)+1, with
  analytic exponent about 0.9502j. Registry row L383, relocated at
  recorded standing. Map: T / Syracuse odd points.
tags: []
sources: []
id: L538
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, write its odd points in Syracuse form, and use L341's
  blocks, windows, lifetime counts, gaps, and exit-type conventions.
  On every positive T-orbit with pairwise distinct values, the
  source-registry row L383 FAR-BAND WINDOW CAP, at its recorded
  standing, gives: (i) an exact-integer lifetime cap
  <= 2^j/j^3 for 994 <= j <= 100000, for either exit type and gap
  > r(j)+1; (ii) a corroborating cap <= 2^j/j^4 for every
  j >= 1279; and (iii) an analytic per-level law
  ~2^{0.9502j} beyond the exact-certificate range.
  This is L565's second financing leg. With Lemma ST's
  g*(j)+1 ~ 0.664j+1 charge and the displayed comparison
  Theta_eps(j) ~ 0.6637j > r(j)+1 ~ 0.6309j+1 for j >= 40,
  every beyond-Theta_eps non-dipping window routes through this
  far-band cap in the primary charge route.
  FENCES: r(j) is the source rows' far-band threshold, carried at
  recorded standing with its displayed asymptotic
  r(j)+1 ~ 0.6309j+1; its exact in-tree definition is not relocated
  by this filing. Thus the gap quantifier means the source row's
  own threshold convention, not a newly invented function. The
  analytic ~ sign and the exact-integer enumeration are likewise
  imported at recorded standing. The finite exact cap stops at
  j=100000, and no claim is made that the analytic law supplies an
  independently certified up-window tail.
  [map: T; odd points in Syracuse form; blocks and windows per L341,
  with r(j) in the quoted source-registry convention]
status: proved
tier: 0
depends_on:
  - L325
  - L341
  - L536
created: 2026-07-26T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L538_far_band_window_cap

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L538_far_band_window_cap/evidence/_index|evidence/]]: Exact arithmetic shadows for L538: bare-exponent crossovers against
j^3 and j^4 and the 0.6637j versus 0.6309j+1 threshold comparison.

***

**Significance and consumer.** This is the second financing leg of
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]] and the
only band left after
[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]].
L565's primary route combines it with Lemma ST's charge, relocated in
[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]];
its ST-free route uses the \(j^4\)-shaped cap instead.

**Sign-site.** The filing's checkable pinch is the exponent saving
\(1-0.9502=0.0498\) against the \(j^3\) and \(j^4\) charges, together
with the threshold margin
\((0.6637-0.6309)j>1\). These comparisons are sign-blind arithmetic.
The mechanism producing the far-band cap from the \(3n+1\) map is in
the external source warrant, so the crossover alone is never presented
as a proof of the cap.

**Dependency roles.**
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341 supplies the
block and window conventions named in the statement's map bracket (blocks and
windows per L341)]].

**Standing and provenance.** Recorded by its author; tier 0. The
statement relocates source-registry row L383 (recorded standing, not
previously refiled in this corpus) via the in-tree door and L565 pages
that quote it; the claim's warrant lives OUTSIDE the tree -- no
independent adversarial pass has touched it here. The filing relocates
the statement, never the warrant. The companion source-registry row
L384 says the supply deficit is exponential rather than polynomial,
making this cap near-sharp; that contextual judgment is not filed as a
clause of L538.

**How to verify.** Read clauses (i)--(iii) against the “Recorded
frontier” paragraph of
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|the source door]]
and the quantitative details and charge routing against L565.
`evidence/main.py` proves by exact rational arithmetic and dyadic-block
inductions that the *bare* analytic exponent lies below
\(2^j/j^3\) from \(j=994\) and below \(2^j/j^4\) from \(j=1279\).
It also proves the displayed threshold comparison first holds at
integer \(j=31\), hence throughout L565's \(j\ge40\) range. It does not
define \(r(j)\), enumerate windows, certify either exact cap, or control
the asymptotic multiplier hidden by \(\sim\).

## Roadmap

- [x] The quoted far-band cap, source-threshold fence, and consumer
  routing are relocated with the external-warrant disclosure explicit.
- [ ] Recover the exact definition of \(r(j)\) and independently rerun
  the integer certificate on \(994\le j\le100000\).
- [ ] Prove or certify the analytic up-window tail past \(j=100000\);
  L565's corresponding gap remains open.

**Next:**

1. Pin the source window convention and \(r(j)\) exactly.
2. Extend the finite certificate past \(j=100000\), or supply a
   complete analytic estimate with its multiplicative constant.
