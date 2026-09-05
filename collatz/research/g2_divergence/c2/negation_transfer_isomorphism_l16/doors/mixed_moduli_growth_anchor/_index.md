---
name: research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/mixed_moduli_growth_anchor
desc: |
  Open door: restate the anchor axiom so that growth soundness
  extends to mixed moduli 2^j 3^k. Transfer already extends
  verbatim; growth does not, because the doubling orbit reaches only
  the classes (0 mod 2^j) x (unit mod 3^k). Candidate: anchor odd
  2-adic classes via odd-step elements.
tags: []
sources: []
status: open
created: 2026-07-23T20:40:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/mixed_moduli_growth_anchor

[[research/g2_divergence/c2/negation_transfer_isomorphism_l16/doors/_index|..]]

***

**Status: open.**

**The gap.** The negation isomorphism and all transfer statements hold
at mixed moduli 2^j 3^k (_proof.md, extension paragraph), but the
growth soundness theorem of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] is proved
for pure 3^k moduli only. Its anchor step rides the doubling orbit,
and 2 is not a unit mod 2^j: the orbit stabilizes into the classes
== 0 (mod 2^j), so the class-blind anchor (vii) -- "every unit class
is eventually inhabited" -- cannot be verified for the true tree at
mixed levels by doubling alone. Applying the growth theorem at mixed
levels without a restated anchor is unsound; the caveat is pinned on
both claim pages.

**The approach.** Anchor the odd 2-adic classes through odd backward
steps: an odd preimage u = (2m - eps)/3 is odd by construction, so
words mixing odd steps into the doubling ray reach classes with odd
2-part. What needs proving is a reachability lemma -- from one
unit-class element, backward words reach every class of
(Z/2^j) x (unit classes of Z/3^k) within an effective number of
steps -- replacing the primitive-root fact. The lift structure mod
3^k is adversarial as always; the 2-part of an odd child is
determined (3 is invertible mod 2^j), so the reachability question is
a deterministic covering question in the 2-part interleaved with the
adversarial 3-part. Nothing here looks deep; it has simply never been
done, and until it is, mixed-level growth claims stay off the table.

**Why it matters.** Mixed-level certificates would let window/parity
data (naturally 2-adic) enter the same certified-counting frame that
the 3-adic ladder uses, and every transfer/barrier statement is
already in place at mixed levels waiting for the growth half.
