---
name: theory/models_computation/source_elimination/L5290_disjoint_repair_prefix_obstruction/_proof
title: "Proof: A prefix obstruction to frozen positive-gadget repairs"
desc: "Binary prefix congruences prevent half or quarter equal-constant completions after the specified first complete positive gadget."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: A prefix obstruction to frozen positive-gadget repairs

Verification record: author-recorded. The congruence proof is uniform;
finite prefix checks are supplementary exact author evidence.

Write E(a)=(a+1)/2 and O(a)=3a/2. Every word of length L with
o letters O has affine constant B in (3^o a+B)/2^L. If two equal-length
words have the same constant and odd-count difference delta>0, and share
an initial prefix of length j>=1 starting E, that prefix's constant C
is odd. Decomposing both words at the prefix and reducing the equality
of their constants modulo 2^j gives

    2^j | C(3^u-3^v), hence 2^j | 3^delta-1.                (1)

For delta odd the latter valuation is 1; for delta even it is
2+v2(delta). The odd case follows modulo 4. For delta=2s, use
3^(2s)-1=9^s-1: an odd s gives valuation 3, and each further squaring
adds one since a number congruent to 1 modulo 8 has x+1 of valuation 1.

Now suppose the first mismatch freezes a whole pair

    W_g=O E^a O^r EE,
    V_g=EO E^(a-1) O^r EO,

with a>=2 even and r>=0. Let C0,C1 be the constants of the actual
and alternative prefixes through this gadget, and let their length be L.
The alternative has one extra O at this point. Completing them to
equal total constants with final excess delta requires

    3^delta C1 = 3 C0 mod2^L.                              (2)

Indeed their suffix odd counts differ by delta-1, and the contributions
of all suffix constants are divisible by 2^L. Both C0 and C1 are odd.

For a preceding prefix E or EO, direct composition gives respectively
C1/C0=5 or 7 modulo 8. Equation (2) would require 3^delta to be
7 or 5 modulo 8, while every power of 3 is 1 or 3. Thus neither first
block can have any such equal-constant completion, whatever the suffix.

For delta=1, (1) forces j=1, so the preceding prefix is E and the
preceding paragraph proves impossibility.

For delta=2, (1) forces j<=3. On an actual word starting EO the only
possible shared prefixes at the first mismatch are E, EO, EOE and EOO.
The first two have just been excluded. In the other cases the preceding
constant C is respectively 7 or 9. Direct composition gives

    (3C1-C0)/8 = 3^r(3C+2^(a+4)-7)+3*2^(a+r+2).           (3)

For C=7 the right-hand side has valuation 1: its first term is twice
an odd integer and the second is divisible by 16. For C=9 it instead
has valuation 2: its first term is four times an odd integer and the
second is divisible by 16. Thus v2(3C1-C0) is respectively 4 or 5.
The full prefix length is L=a+r+6>=8, contradicting (2) for delta=2.
This also clarifies that the valuations 4 and 5 concern the numerator
3C1-C0, not the divided expression in (3).

## Why the scope matters

The signed-update construction has normalized constant debt s and excess
delta. With actual prefix (j,p,C) and d=(2C+2^j c_a)/3^p, positive
and negative disjoint edits have exact updates

    (s,delta) -> (3s+d,delta+1),
    (s,delta) -> ((s-d)/3,delta-1).

The resulting original input is (U-s)/3^delta. These updates make
offset cancellation conceivable. The theorem explains why freezing the
specified first positive block prevents the intended half or quarter
equal-constant completion. It does not exclude all signed sequences.
For example, the known length-28 quarter pair has first mismatch after
EOE, but its actual next letter is E, rather than this gadget's O.
It is outside the hypotheses.

No obstruction to other final excesses after other shared prefixes,
changed odd units, overlapping modifications before the first block is
frozen, or legal suffix cuts is asserted. Positive-source admission and
the binary guard must still be checked for any construction escaping
this congruence. The equal-constant algebra for 3x-1 changes both
constant signs and preserves a congruence obstruction; it is not a
termination argument for that control. Multiplier 5 has different
constants. The native control cycles remain intact.
