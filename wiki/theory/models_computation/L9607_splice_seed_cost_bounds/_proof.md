---
name: theory/models_computation/L9607_splice_seed_cost_bounds/_proof
title: "Proof of L9607"
desc: "Endpoint spacing, parity cylinders and an explicitly qualified unit size estimate give the stated word and seed costs."
tags: []
sources: []
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:15:00Z
---

# Proof of L9607

***

Use L9606's ordinary identities m-m'=qh and n-Z=ah. If h=0 the two
ordinary cycles share n, hence are the same cycle by determinism, contrary
to strict maximum descent. Thus |h|>=1. Source labels lie in [1,M] and
target labels in [1,M-1], so q,a<=M-1.

When t>=1 and y,c>=1, Z=y+Qt and m'=c+At imply Q,A<=M'-1. Multiply
the two powers of two and the two powers of three to obtain

    p'=log2(qQ)<=floor(log2(M-1))+floor(log2(M'-1)),
    3^k'=aA< M^2.

These bounds concern the displayed word, regardless of its least period or
the seed's behavior after U. They use actual integer spacing at both ends.

Now put H=floor(log2(M-1)) and suppose p_T>2H. For every retained arc,
|R|<=H, whereas every displayed target length is at least p_T. Therefore
|U|>H and Q>=2^(H+1)>=M. Any two ordinary inputs following the same U
are congruent modulo Q: their endpoint difference is A(y-Z)/Q, integral,
and gcd(A,Q)=1. Since 0<Z<M<=Q, Z is the least positive representative.
If the target avoids 1, Z does not reach 1. An ordinary seed which does
reach 1 must thus satisfy y>=Z+Q>M and t<=-1. This conclusion holds for
every terminating representative, not merely a power-endpoint completion.

For the unit corollaries, a nonterminal positive integer source has minimum
X>=3. Multiplying the actual step ratios around the source gives

    2^p=product_(odd x)(3+1/x)<=(10/3)^k<2^(7k/4),

where 10^4<2^7*3^4. L9583, with its stated source qualification, gives
M<540 k^14 2^(p-k). Since 540<2^10,

    p'<2p-2k+28log2(k)+20.

For k>=2048 let 2^j<=k<2^(j+1), j>=11. The inequality
2^(j-2)>28(j+1)+20 holds at j=11 and persists on incrementing j:
doubling the left side exceeds the required additive increase 28.
Consequently 28log2(k)+20<k/4, and the displayed bound is less than p
because p<7k/4.

For odd counts, the same inputs yield

    M^2<540^2 k^28 (25/9)^k.

The exact integer comparison

    27^4096>540^2 *4096^28 *25^4096

is checked in the retained evidence. Its ratio increases for k>=4096:
the binomial coefficients are at most 28^j, whence

    (1+1/k)^28<=1/(1-28/k)<27/25.

The last inequality is 27(k-28)>25k, true at 4096 and increasing.
Thus M^2<3^k throughout this range, proving k'<k. For a primitive source
these also compare primitive complexities; inflating a source display by
repetition is not a new primitive-period restriction.

The unit estimates are not asserted for 3x-1 or 5x+1. The elementary
endpoint costs and the signed decoder alone do not distinguish these
control maps, and no existence conclusion follows from the costs.
