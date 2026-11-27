---
name: theory/g0_cycles/L2797_polynomial_denominator_bound
desc: "A degree bound controls full target denominator powers; a cross-count conductor gcd restricts support without forbidding changed counts."
tags: []
sources: []
id: L2797
statement: |
  Let source rational unit-forcing 3x+1 phases have common reduced
  denominator b and counts (K,A), with D=2^A-3^K. Suppose one phase
  of a literal target of counts (K',A'), D'=2^A'-3^K', is a polynomial
  of total degree at most h in source phases, and all polynomial
  coefficients have denominators coprime to D'. Then its common target
  denominator b' divides gcd(|D'|,b^h). If mu=|AK'-A'K|>0, then
  gcd(|D|,|D'|) divides G_mu=gcd(2^mu-1,3^mu-1), including prime powers,
  and b' divides gcd(|D'|,G_mu^h). Thus for h=1, b' divides G_mu.
  For larger degree the bound b'<=G_mu is false in general. These
  restrictions do not prohibit literal changed-count transformations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T18:30:11Z
---

# theory/g0_cycles/L2797_polynomial_denominator_bound

[[theory/g0_cycles/_index|..]]

***

## Proof

At a prime dividing D', each polynomial coefficient is integral and
each source variable has valuation at least -v_p(b). A monomial of
total degree at most h therefore has valuation at least -h v_p(b).
The same holds for their sum. Literal target closure also puts its
denominator in |D'|. This proves b' divides gcd(|D'|,b^h), without
discarding prime powers.

Put g=gcd(|D|,|D'|), a unit modulus for 2 and 3. Modulo g,
2^A=3^K and 2^A'=3^K'. Cross-powering first with K,K' and then
with A,A' gives 2^mu=1 and 3^mu=1. Thus g divides G_mu as an
integer, not merely after taking radicals. Since b divides |D|,
primewise valuation comparison gives
gcd(|D'|,b^h) divides gcd(|D'|,g^h), proving the final bound.

## Exact limitations

For w=(1,1,3), x=19/5 and target f=(7), y=1/125, one has
y=(x/19)^3. The coefficient denominator 19^3 is coprime to D'=125.
Here mu=16 and G_mu=85<125. The degree-three bound is respected,
while the degree-independent bound on full prime powers fails.

A nontrivial changed-count affine dictionary also exists. Take the
unit-rational normalization of the forcing-five period-17 high cycle,
whose odd values are

    (347,523,787,1183,1777,667,1003,1507,2263,
     3397,2549,1913,359,541,407,613,461)/5.

Its target is (19,31,49)/5 of word (1,1,3). Assign labels
(0,1,2,2,...,2), and use y_label=(x+b_j)/2^h_j with

    (h_j,b_j)=((3,-39),(3,-55),(3,-79),(1,-217),(3,-277),
      (3,-55),(1,-181),(3,-223),(1,-433),(3,-601),(0,-500),
      (1,-363),(0,-62),(2,-69),(3,-3),(1,-103),(2,-53)).

The inverse is x=2^h_j y_label-b_j. Three source edges emit a target
edge and fourteen emit none; the seam emits the last target edge.
Both literal cycles close. Their counts are (17,27) and (3,5), and
mu=4 gives G_mu=5, exactly their common denominator. This is a
target-dependent dictionary, not a uniform supplier.

For an ordinary source b=1 the theorem makes an admitted target
ordinary. That is an integrality implication; it is not an obstruction
to constructing such a target. Nor need a source-dependent rule apply
to rational sources outside its domain.

**Standing.** Author-recorded proof, tier 0. The
[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|exact evidence checks both counterexamples and every dictionary inverse]].

## Roadmap

The degree-qualified denominator bound is proved.
[[theory/g0_cycles/L2798_changed_count_quotient_images/_index|A conditional changed-count consumer preserves literal forcing and the full conductor]].
Its [[research/g0_cycles/nonaffine_words/quotient_images/_index|uniform ordinary nontrivial-output supplier]]
remains open, with the original primitive rank fixed.
