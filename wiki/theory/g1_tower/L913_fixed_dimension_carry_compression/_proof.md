---
name: theory/g1_tower/L913_fixed_dimension_carry_compression/_proof
title: Proof
desc: |
  A primitive equation with one grouped carry, exact valuations and an
  explicit content bound; fixed-dimensional Evertse finiteness, its
  terminal-mass consequence, and the canonical-landing and geometric
  corollaries with their scope fences.
tags: []
sources: []
created: 2026-10-20T23:28:50Z
updated: 2026-10-20T23:28:50Z
---

# Proof

***

All indices in this proof enumerate consecutive canonical anchors, not an
arbitrary subsequence of pd anchors. The gap-one identity from
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] is

    2^(d_(i+1)+1) m_(i+1) = 3^d_i m_i + 1.                 (1)

The hypotheses include positive odd integer banks. Arbitrary depth lists
with real or rational banks do not supply the integer equation to which the
external theorem is applied.

## The compressed equation and its content

Multiply (1) through k hops. With the notation of the statement,

    2^A_k m_k = 3^D_k m_0 + sum_(0<=i<k) t_i.              (2)

For consecutive carry terms,

    t_(i+1)/t_i = 2*(2/3)^d_(i+1) <= 8/9,                 (3)

because every source depth is at least 2. Fix 1<=h<k. The first term of
G_(k,h) is odd and every later term is even, so v2(G_(k,h))=0. Its last
term has 3-adic valuation S_(k,h), and every preceding term has strictly
larger 3-adic valuation. Consequently

    G_(k,h) = 3^S_(k,h) B_(k,h),  gcd(B_(k,h),6)=1.

The first term of B_(k,h) is 3^(D_k-d_0-S_(k,h)). Positivity and the
geometric series with ratio 8/9 give the lower and strict upper bounds in
(a). No prime-to-6 content of B_(k,h) has been discarded: it is exactly
B_(k,h).

There is only one positive coordinate in the displayed h+3-coordinate
equation. A proper vanishing subsum containing it would leave a nonempty
sum of negative coordinates equal to zero; a subsum without it is already
negative. Thus no proper nonempty subsum vanishes. The final coordinate
is -2^A_(k-1), and G_(k,h) is odd, so the coordinate gcd is 1. The isolated
carry coordinates are pure 2-3 units. The two endpoint prime-to-6 parts
are at most m_0 and m_k, giving

    product q_6(z) < 9 m_0 m_k 3^(D_k-d_0-S_(k,h)).         (4)

The positive coordinate is larger than each negative coordinate's absolute
value, and in particular H_k>=m_0 3^D_k. This proves (a).

## Finiteness at a fixed dimension

Fix one positive integer orbit, one initial anchor, h>=1, and 0<eta<1.
At an index satisfying m_k<=3^(S_(k,h)-eta D_k), (4) implies

    product q_6(z) < 9 m_0 3^((1-eta)D_k-d_0)
                  <= 9 m_0 H_k^(1-eta).                   (5)

Apply [[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984),
Corollary 1, equations (9)-(12), printed page 227]], with n=h+2,
S_0={2,3}, c=9m_0 and d=1-eta. Its hypotheses are (2), nondegeneracy,
gcd 1 and (5), all just established. Its exceptional set is finite and
may depend on m_0, h and eta. The coordinate -m_0 3^D_k has strictly
increasing absolute value as k increases, so only finitely many k belong
to that exceptional set. No recovery or counting of all possible depth
lists is needed. This proves (b).

The number of coordinates stays h+3 as k grows. The grouped integer
B_(k,h) need not be an S-unit; the full factor B_(k,h) is included in
(4)-(5). This is why the argument does not assume a count uniform in
the length of an uncompressed unit equation.

## The terminal-mass restriction

Let alpha=log2(3) and mu_i=log2(m_i). The bank telescope of
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(vi)]] reads

    mu_k = mu_0+(alpha-1)D_k+d_0-d_k-k+epsilon_k.           (6)

Here (2)-(3) also give a uniform elementary bound:

    0 < epsilon_k
      = log2(1 + (sum t_i)/(3^D_k m_0))
      < log2(1+9/(3^d_0 m_0)) <= 1.                      (7)

Thus neither a distinct-values hypothesis nor the stronger reciprocal-sum
premise in L579(vi) is needed for this bound.

For each fixed h, clause (b), applied to every fixed positive eta, implies

    liminf_k (mu_k/alpha-S_(k,h))/D_k >= 0.                (8)

Otherwise a negative subsequential limit would supply one eta in (0,1)
and infinitely many indices forbidden by (b). Substitute (6) into (8).
The fixed initial data and the error (7) divided by D_k tend to zero.
This proves (c), including the term k in its numerator.

## Canonical landings with two pd sources

Suppose k>=3, the last two source anchors are pd, and
mu_k<=alpha d_(k-1). The pd inequality from
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] gives

    3d_(k-1) <= 5d_(k-2)+2,
    3d_k <= 5d_(k-1)+2.                                  (9)

Using k<=D_k/2, d_0>=2, mu_0>=0 and epsilon_k>0 in (6),

    (alpha-3/2)D_k
      < d_k+alpha d_(k-1)-d_0
      <= (alpha+5/3)d_(k-1)+2/3-d_0
      < (49/15)d_(k-1).                                  (10)

The exact integer certificates 3^12>2^19 and 3^5<2^8 imply
19/12<alpha<8/5. Thus the left side of (10) is larger than D_k/12.
Also (9) and d_(k-2)>=2 give d_(k-1)<=2d_(k-2). Therefore

    D_k < (196/5)d_(k-1)
        <= (392/5)d_(k-2) < 80d_(k-2).                    (11)

For h=2 and eta=1/80, (11) gives

    m_k <= 3^d_(k-1) < 3^(S_(k,2)-D_k/80).

Clause (b) now proves (d), with the fixed five-coordinate equation and
source exponent 79/80. The initial anchor is fixed; it need not itself
enter through a canonical passage. Intermediate banks are unrestricted,
and the hop distance since any earlier canonical landing is unrestricted.

On a gap-one hop, the CRT least-residue condition
x_(r_k)<2^d_k 3^d_(k-1) is equivalent to m_k<=3^d_(k-1). This identifies
the corollary with the canonical-passage terminology of its consumer.
The term canonical here describes the least residue, independently of
the fact that every r_i is a canonical odd-run anchor.

## Uniformly geometric growth

If d_(i+1)>=rho d_i eventually for fixed rho>1, re-anchor once so that
this holds throughout the tail under consideration. Geometric comparison
gives

    d_k >= (rho-1)D_k,
    D_(k-h) <= rho^(-h)D_k,
    S_(k,h) >= (1-rho^(-h))D_k.                           (12)

Choose a fixed h>=1 with rho^(h+1)>alpha. Then the expression in (c)
has lower limit at least

    rho-1+alpha(1-rho^(-h))
      = alpha-1 + rho-alpha rho^(-h) > alpha-1,

contradicting (c). This proves (e).

## Scope of the contribution

H1 supplies eventual depth bounds only on the pd-anchor substream. It
does not imply d_i>=2 on all anchors, gap one at every hop, or that all
anchors are pd. On the restricted all-pd gap-one face, TENDING permits
the one-time re-anchoring needed for d_i>=2, but the arithmetic result
itself also applies without H1. It is therefore a fragment with H2
overlap, not the requested whole-H1 demand.

The escape depths d_i=i+2 have D_k=k(k+3)/2 and
S_(k,h)=h(2k-h+3)/2. For every fixed h, the ratio in (c) tends to zero.
On this schedule, under a hypothetical integer realization, (6)-(7)
give mu_k=(alpha-1)D_k+O(k). Both the normalized grouped carry and m_k
are prime to 6 (m_k is 3-free by (1)), so the logarithm of the actual
content product divided by log2(H_k) tends to

    (2alpha-1)/alpha = 2-1/alpha > 1.                     (13)

Thus the compressed equation fails the source's fixed-exponent condition
on this mandatory H1 schedule. No contradiction with a finite positive
completion is asserted. Increasing h with k would discard the fixed
dimension that makes (b) valid.

The same height failure holds for any partition of the k carry terms into
s=o(k) consecutive nonempty positive groups, even with adaptively chosen
boundaries. For a group with indices a through b, factor out
`2^A_a 3^(D_k-D_(b+1))`. Its remaining integer is prime to 6: the first
term is odd and the last is prime to 3. Its size is between
`3^(D_(b+1)-D_(a+1))` and nine times that quantity, by (3). Multiplying
over the groups therefore leaves the exponent
`D_k-sum_(group starts a)d_a`. On escape, the removed sum is at most
`s(k+1)=o(D_k)`.

This grouped equation may not itself be primitive. Its first group is
odd, and its positive endpoint is prime to 3 because m_k is prime to 3
by (1). Thus its gcd g is prime to 6; the endpoint `3^D_k m_0` shows
`g | q_6(m_0)`. Dividing all s+2 coordinates by g changes the logarithm
of the content by at most `(s+2)log2(q_6(m_0))=o(D_k)` and the logarithm
of the height by a bounded amount. The normalized content-to-height
ratio consequently still tends to (13). This is a limitation of positive
consecutive grouping, not a theorem about signed or polynomial
certificates.

Mixed pd windows have additional nonunit carry coefficients, whose content
must likewise be paid; (4) is not a bound for those windows.
