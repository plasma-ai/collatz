---
name: theory/g2_divergence/div/L538_far_band_window_cap
desc: |
  L538 (the far-band window cap): exact finite-range and
  corroborating j^4 caps beyond the recorded radius r(j)+1, with
  analytic exponent about 0.9502j. Open; author-recorded, quoted
  from its door page and L565's superseded statement. Map: T /
  Syracuse odd points.
tags: []
sources: []
id: L538
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, write its odd points in Syracuse form, and use L341's
  blocks, windows, lifetime counts, gaps, and exit-type conventions.
  On every positive T-orbit with pairwise distinct values, the
  FAR-BAND WINDOW CAP, at author-recorded standing, gives: (i) an
  exact-integer lifetime cap
  <= 2^j/j^3 for 994 <= j <= 100000, for either exit type and gap
  > r(j)+1; (ii) a corroborating cap <= 2^j/j^4 for every
  j >= 1279; and (iii) an analytic per-level law
  ~2^{0.9502j} beyond the exact-certificate range.
  This was the second financing leg of L565's superseded
  statement. That route, with Lemma ST's g*(j)+1 ~ 0.664j+1 charge
  and the displayed comparison
  Theta_eps(j) ~ 0.6637j > r(j)+1 ~ 0.6309j+1 for j >= 40,
  routed every beyond-Theta_eps non-dipping window through this
  far-band cap in the primary charge route; the routing holds only
  if the exact functions satisfy Theta_eps(j) > r(j)+1 for
  j >= 40 and Lemma ST, stated for crossing windows, covers the
  windows charged (L565's defect record, G3 and G4).
  FENCES: r(j) is the cap's far-band threshold, carried at
  author-recorded standing with its displayed asymptotic
  r(j)+1 ~ 0.6309j+1; its exact definition is not filed in this
  corpus. Thus the gap quantifier means the cap's own threshold
  convention, not a newly invented function. The analytic ~ sign
  and the exact-integer enumeration are likewise carried at
  author-recorded standing. The finite exact cap stops at
  j=100000, and no claim is made that the analytic law supplies an
  independently certified up-window tail.
  [map: T; odd points in Syracuse form; blocks and windows per L341,
  with r(j) in the quoted far-band convention]
status: open
depends_on:
  - L325
  - L341
  - L536
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:41:14Z
---

# theory/g2_divergence/div/L538_far_band_window_cap

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L538_far_band_window_cap/evidence/_index|evidence/]]: Exact arithmetic shadows for L538: bare-exponent crossovers against
j^3 and j^4 and the 0.6637j versus 0.6309j+1 threshold comparison.

***

**Significance and consumer.** This was the second financing leg of
the superseded statement of
[[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]], and the
far band is the only band left after
[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/_index|L537]].
That statement's primary route combined it with Lemma ST's charge, filed in
[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]];
its ST-free route used the \(j^4\)-shaped cap instead. L565 was refuted as
stated and re-scoped to a conditional cashing lemma that consumes none of the
financing legs: its hypotheses (1)--(5) name what a financed instantiation
must prove, and its defect record lists this cap's stop at \(j=100000\) (G2)
and the rounded-slope stand-in for the exact \(\Theta_\varepsilon(j)\) versus
\(r(j)+1\) comparison (G4) among the gaps.

**Sign-site.** The filing's checkable pinch is the exponent saving
\(1-0.9502=0.0498\) against the \(j^3\) and \(j^4\) charges, together
with the threshold margin
\((0.6637-0.6309)j>1\). These comparisons are sign-blind arithmetic.
The mechanism producing the far-band cap from the \(3n+1\) map is not
proved in this repository, so the crossover alone is never presented
as a proof of the cap.

**Dependency roles.**
[[theory/g2_divergence/div/L341_spray_window_census/_index|L341 supplies the
block and window conventions named in the statement's map bracket (blocks and
windows per L341)]].

**Standing and provenance.** Open: on 2026-10-07 the row was set from
proved at tier 0 to open, because the tree holds its statement and no
proof of it; no fragment of it has been verified. The statement is
quoted from the door page, which records only the cap's
shape \(\sim2^{0.9502j}\), and from L565's superseded statement, which
L565's page no longer carries; L565's verification report
(`evidence/verify/report.md` under L565, Subject 1 checklist) quotes
the finite range \(994\le j\le100000\). No proof of the cap is filed in
this repository, and no independent adversarial pass has touched it
here. The card records the statement, not a proof. `evidence/main.py`
proves exact arithmetic on the bare exponent and the rounded linear
thresholds (see below), which proves no clause of this row. A
companion recorded judgment says the supply deficit is exponential
rather than polynomial, making this cap near-sharp; that contextual
judgment is not filed as a clause of L538.
The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification. On 2026-10-07 the statement's consumer gloss
"This is L565's second financing leg" was corrected to name L565's superseded
statement, since L565's re-scoped statement consumes none of the financing
legs; the statement's mathematics is unchanged. On 2026-10-07 the
statement's routing sentence was corrected from "every
beyond-Theta_eps non-dipping window routes through this far-band
cap" to the superseded route's routing, conditional on the exact
comparison Theta_eps(j) > r(j)+1 for j >= 40 and on Lemma ST's
crossing-window scope (L565's defect record, G3 and G4).

**How to verify.** Read clause (iii)'s shape against the “Recorded
frontier” paragraph of
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|the spray_chain_pinning door]]
and clause (i)'s range against Subject 1 of L565's verification report. The
other figures and the charge routing were quoted from L565's superseded
statement and have no live page to be read against.
`evidence/main.py` proves by exact rational arithmetic and dyadic-block
inductions that the *bare* analytic exponent lies below
\(2^j/j^3\) from \(j=994\) and below \(2^j/j^4\) from \(j=1279\).
It also proves the displayed threshold comparison first holds at
integer \(j=31\), hence throughout L565's \(j\ge40\) range. It does not
define \(r(j)\), enumerate windows, certify either exact cap, or control
the asymptotic multiplier hidden by \(\sim\).

## Roadmap

- [x] The quoted far-band cap, threshold fence, and consumer routing are
  filed with the no-proof-here disclosure explicit.
- [ ] Recover the exact definition of \(r(j)\) and independently rerun
  the integer certificate on \(994\le j\le100000\).
- [ ] Prove or certify the analytic up-window tail past \(j=100000\);
  L565's corresponding gap remains open.

**Next:**

1. Pin the quoted window convention and \(r(j)\) exactly.
2. Supply an estimate or certificate valid at every level \(j>100000\),
   such as a complete analytic estimate with its multiplicative constant.
   No finite extension of the certificate closes L565's G2 gap: the
   countermodel in L565's defect record, zero counts up to the last
   certified level and \(\lfloor 2^j/j\rfloor\) after it, adapts to any
   finite range.
