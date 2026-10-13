---
name: theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill
desc: |
  L537 (the corridor middle-band wedge kill): lifetime corridor
  down-window counts are at most 2^j/j^4 from j=2311 onward, with
  analytic exponent 0.94996j+O(log j), leaving only the far band.
  Open; quoted from its door page; L565 names it as a financing
  leg. Map: T / Syracuse odd points.
tags: []
sources: []
id: L537
statement: |
  Let T(x) = (3x+1)/2 for odd x and x/2 for even x on the positive
  integers, write its odd points in Syracuse form, and use L341's
  blocks, down-windows, lifetime counts, and corridor conventions.
  On every positive T-orbit with pairwise distinct values, the
  CORRIDOR MIDDLE-BAND WEDGE KILL, at author-recorded standing,
  bounds the lifetime number of corridor down-windows at level j by
  2^{0.94996j+O(log j)} <= 2^j/j^4
  for every j >= 2311, with exact-integer closure at all large j.
  Consequently the corridor middle-band wedge is closed at a
  summable count shape and the spray residual reduces to the far
  band alone. This is the wedge-kill financing leg named by
  L565, whose re-scoped statement consumes none of its financing
  legs. FENCES: the corridor wedge, the hidden constant in
  O(log j), and “exact-integer closure” are the wedge kill's objects
  carried at author-recorded standing; this card does not
  reconstruct the omitted enumeration or turn the bare 0.94996
  exponent into a proof of the stated threshold. No statement is
  made about non-corridor windows or the remaining far band.
  [map: T; odd points in Syracuse form; blocks and down-windows per
  L341]
status: open
depends_on:
  - L325
  - L341
created: 2026-07-26T00:00:00Z
updated: 2026-10-07T22:11:43Z
---

# theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L537_corridor_middle_band_wedge_kill/evidence/_index|evidence/]]: Exact crossover evidence for L537: a rational dyadic-block
certificate that 0.05004j > 4 log2(j) for every integer j >= 2311,
hence the displayed bare exponent lies below 2^j/j^4.

***

**Significance and consumer.** This is the first financing leg named
by [[theory/g2_divergence/L565_ks_mass_closing_composite/_index|L565]].
L565's re-scoped statement consumes none of the financing legs: its
hypotheses (1)--(5) name what a financed instantiation must prove, and
its defect record notes that the legs' own evidence does not prove them.
Combined with the entrance-band closure
[[theory/g2_divergence/div/L536_corridor_entrance_band_package/_index|L536]],
both open rows quoted with no proof in this tree, it would remove the
corridor residual and leave the far-band cap as the remaining window-count
purchase.

**Sign-site.** The filing's priced comparison is
\[
  1-0.94996=0.05004,
  \qquad 0.05004j>4\log_2 j.
\]
This is where exponential saving beats the \(j^4\) charge. It does not
itself explain how the \(+1\) Syracuse map produces the exponent; that
mechanism is not proved in this repository. Any argument using
only the displayed crossover is sign-blind and is not a proof of the
wedge kill.

**Standing and provenance.** Open: on 2026-10-07 the row was set to
open, because the tree holds its statement and no proof of it. The
statement is quoted from the spray_chain_pinning door's “Recorded
frontier” paragraph at author-recorded standing (L565 names it as a
financing leg without restating it); no proof of the wedge kill is
filed in this repository and no independent adversarial pass has
touched it. `evidence/main.py` proves by exact rational arithmetic that
the bare exponent satisfies \(2^{0.94996j}<2^j/j^4\) for every integer
\(j\ge2311\), a consistency check of the two displayed shapes that
certifies neither the \(O(\log j)\) factor, the threshold, the
exact-integer closure nor the channel coverage; it proves nothing of
this row. The statement text was reworded to remove predecessor
identifiers and stale standing glosses; its mathematical content is unchanged;
there is no verification record to update because the claim has had no
independent verification. On 2026-10-07 the statement's consumer gloss
"consumed by L565" was corrected to "named by L565", since L565's
re-scoped statement consumes none of its financing legs; the mathematics
is unchanged.

**How to verify.** Compare the statement with the “Recorded frontier”
paragraph of
[[research/g2_divergence/div/divclose_equivalence_package_l325/doors/spray_chain_pinning/_index|the spray_chain_pinning door]];
L565's roadmap lists the leg without restating it. `evidence/main.py` proves by exact
rational arithmetic and a dyadic-block induction that the *bare*
exponent satisfies
\(2^{0.94996j}<2^j/j^4\) for every integer \(j\ge2311\).
This checks consistency of the two displayed shapes. It cannot certify
the \(O(\log j)\) factor, the exact-integer window enumeration, the
threshold 2311, or the reduction's channel coverage; no in-tree data
specifies those objects.

## Roadmap

- [x] The quoted wedge kill and its consumer relation are filed with the
  no-proof-here fence explicit.
- [ ] Independently recover the hidden \(O(\log j)\) constant and rerun
  the exact-integer closure through the stated threshold.
- [ ] Audit that the lifetime census covers every corridor middle-band
  window under [[theory/g2_divergence/div/L341_spray_window_census/_index|L341]]'s exact convention.

**Next:**

1. Reconstruct the exact integer inequality whose terminal threshold is
   2311 and make its enumeration reproducible.
2. Verify the corridor-to-far partition jointly with L535 and L536.
