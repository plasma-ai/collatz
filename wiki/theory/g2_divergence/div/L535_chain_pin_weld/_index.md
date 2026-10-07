---
name: theory/g2_divergence/div/L535_chain_pin_weld
desc: |
  L535 (the chain-pin weld): the D1--D5 package, return-gap pin,
  and sharing constant assemble a channel-exhaustive accounting
  reducing kill(S) to the corridor middle band and far band.
  Author-recorded, quoted from its door page. Map: T / Syracuse odd
  points.
tags: []
sources: []
id: L535
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, and write its odd points in Syracuse form
  x -> (3x+1)/2^v, v = v_2(3x+1). For j >= 2 put
  B_j = [2^j,2^{j+1}). Use the down-window, gap g, valuation sum
  E, word, cheap/excess, corridor, and exit-type conventions of
  L341. At author-recorded standing, the CHAIN-PIN WELD is the
  following package. (D1--D5): the one-line last-return lemma; the
  unique-realizer lemma, using the return-gap membership pin
  2^{E+1} > 3^g of L341(i); the weld lemma, under which excess >= 2
  forces an interior dip below the weld's recorded ~log2(g)
  threshold and the 3n-1 twin's expensive channel is empty
  by sign; the occupancy cap; and the dip count for both exit types.
  With the sharing constant S_j = g* + G_eps + 1, these lemmas
  give a channel-exhaustive per-level accounting on the dependency
  cone L330 + L341 + L343 and reduce kill(S) to exactly two
  residuals: (I) the corridor middle band and (II) the far band.
  CONSUMER RIDER: this is the weld consumed by L393(d), so if this
  weld falls then L393(d) falls; its two-band output is also the
  decomposition L565 was filed to finance (L565 is refuted as
  stated and re-scoped in place to a conditional schema that
  consumes no band filing). FENCES: “D1--D5”, the interior-dip
  threshold, the occupancy and dip-count formulas, g*, and G_eps
  denote the weld's objects exactly as quoted by the door page that
  records it; that door does not expand their internal formulas, and
  this card invents none. The +1 sign-site is explicit in
  2^{E+1} > 3^g and in the twin sign clause. No independent
  verification or new quantitative strengthening is asserted.
  [map: T; odd points in Syracuse form; blocks and down-windows per
  L341]
status: open
depends_on:
  - L325
  - L330
  - L341
  - L343
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T20:22:38Z
---

# theory/g2_divergence/div/L535_chain_pin_weld

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L535_chain_pin_weld/evidence/_index|evidence/]]: Exact small-level evidence for L535's return-gap pin shadow:
exhaustive returned down-windows through level 17, same-word
congruence modulo 2^E, the per-word occupancy bound, and witnesses
showing that the pin's exponent +1 cannot simply be deleted.

***

**Significance and consumers.** This is the weld on which clause (d) of
[[theory/g2_divergence/L393_exact_factorization/_index|L393]] expressly rides:
if the weld falls, (d) falls, while L393(a)--(c) stand independently.
Its conclusion is the two-band decomposition whose corridor and far
legs [[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]]
was filed to finance; L565 is refuted as stated and re-scoped in place
to a conditional cashing schema whose hypotheses name what a financed
instantiation must prove, and it consumes none of the band filings. The
filed dependency cone is the run ledger
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]], the
window census [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]],
and the dwell cap
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]].

**Sign-site.** The pin is \(2^{E+1}>3^g\), not
\(2^E>3^g\): the displayed \(+1\) is part of the weld's
membership condition. The other sign-sensitive clause is the weld's
recorded assertion that an excess-\(\ge 2\) window forces an interior dip
while the \(3n-1\) twin's expensive channel is empty by sign. The
finite scan in `evidence/main.py` includes witnesses for which deleting
the exponent's \(+1\) makes the pin false, but it does not verify the
general dip or twin-sign lemma.

**Standing and provenance.** Open: on 2026-10-07 the row was set to
open, because the tree holds the statement and no proof of it. The
statement is quoted from the door page that records the weld at
author-recorded standing; no proof of the weld is filed in this
repository, and no independent adversarial pass has touched it here.
The card records the statement, not a proof. In particular, the door
gives only the quoted one-line descriptions of D1--D5 rather than their
expanded formulas; those descriptions are carried without invention.
The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification. On 2026-10-07 the statement's consumer rider
was corrected: it had called the two-band output the decomposition
"financed by L565", but L565 is refuted as stated and re-scoped to a
conditional schema that finances neither band.

**How to verify.** Read the statement clause by clause against
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/chain_pin_entrance_band/_index|the door page that records the weld]],
and read the consumer rider against L393(d). `evidence/main.py`
exhaustively enumerates every odd exit in \(B_j\), \(3\le j\le17\),
follows every returned down-window by exact Syracuse arithmetic, checks
\(2^{E+1}>3^g\), checks same-word congruence modulo \(2^E\), and checks
L341's per-word occupancy bound. That is a finite shadow only. The
general last-return, weld/dip, twin-sign, occupancy/dip-count, sharing,
and channel-exhaustiveness clauses cannot be reconstructed from the
quoted prose and receive no fake evidence stub.

## Roadmap

- [x] The quoted weld and its consumer rider are filed with the
  no-proof-here fence explicit.
- [ ] Recover the expanded D1--D5 formulas and independently audit every
  channel, especially the excess-\(\ge2\) dip and the \(3n-1\) sign
  exclusion; the row stays open until a proof is filed.

**Next:**

1. Expand D1--D5 into independently checkable formulas without
   changing their quantifiers.
2. Audit the sharing boundary \(S_j=g^*(j)+G_\varepsilon(j)+1\) and the
   two-band exhaustiveness in one fresh derivation.
