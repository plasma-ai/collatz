---
name: theory/g0_cycles/L2592_integral_root_antichain_example/_proof
desc: Exact subset-sum dynamic programming and rational closure give a dense common-integer-root class, rejected only by information outside that class.
tags: []
sources: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T14:56:00Z
---

# theory/g0_cycles/L2592_integral_root_antichain_example/_proof

***

The retained ordinary values at phases 0 through 37 are

    31,47,71,107,161,121,91,137,103,155,233,175,263,395,593,
    445,167,251,377,283,425,319,479,719,1079,1619,2429,911,
    1367,2051,3077,577,433,325,61,23,35,53.

Every consecutive pair determines its unique positive exponent by
2^e z_next=3z+1. Appending 25 exponents one and a final exponent
17 gives K=63,E=100. The unique exponent 17 proves primitivity;
gcd(63,100)=1. Exact affine closure and reduction give

    q=123089326797391906610753508949,
    y_0=4081300147459224879293812683851/q,
    min_i y_i=3015419914832527329951768439211/q.

All literal rows are checked with these common-denominator integers.
The minimum exceeds five and 33<y_0<34. Thus these are actual shared
vertices of one connected closed rational source.

Write each prefix value as (3^i*x+B_i)/2^S_i. At x=31 these are
the listed integers z_i. For a subset T of phases 1 through 36,
put A_T=sum_(i in T)3^i/2^S_i and let B_T be its summed affine
constant. On the fibre with sum z_i=10014,

    B_T=10014-31*A_T.

Different subsets have different slopes: their largest differing index
has uniquely least dyadic valuation in the signed slope difference.
Thus the fibre points are distinct and form a coordinatewise antichain.

## Exact finite count and extremal slopes

The count is recomputed from the listed values, not taken from a stored
result. Let C_j(k,s) count k-element subsets of {1,...,j} with
ordinary sum s. Initialize C_0(0,0)=1 and all other counts zero; use

    C_j(k,s)=C_(j-1)(k,s)+C_(j-1)(k-1,s-z_j).

Induction on j proves this recurrence counts each subset exactly once.
The finite checker evaluates j<=36,k<=18 and obtains

    sum_s C_36(18,s)=binomial(36,18)=9075135300,
    C_36(18,10014)=3242308.

For each occupied state it also stores the minimum and maximum slope,
using the same exclusion/inclusion recurrence and adding 3^j/2^S_j
on inclusion. Slopes are stored as integers with common denominator
2^57. In this fibre the exact width is

    max A_T-min A_T=189760036552223337/144115188075855872.

Consequently the actual subset-value width is

    (y_0-31)(max A_T-min A_T)
      =349631264511997314804563868972/q <3.

At every interior vertex the incoming row fixes its residue modulo 3
and the outgoing row fixes its residue modulo 4. These rows have the
same exponents in the ordinary prefix and the closed rational source.
Hence y_i=z_i modulo 12, in the localization with denominator prime
to six. Every fibre sum has residue 10014 modulo 12. Separate past
and future histograms need not coincide; collective residues do.

Each distinct pair therefore gives a balanced simple form divisible
by 12 and of absolute value less than 3. Its slope is nonzero and its
only zero is 31, while the actual anchor lies between 33 and 34.

## Explicit cut and repairs

One pair of retained subsets cancels to positive support
(14,29,31,32) and negative support (15,23,26,34). Its form is

    F=-421489390651209*(y_0-31)/9007199254740992
     =(-88122961*y_14+52256915873)/34359738368
     =-12425450273664319596950518464/q.

Thus -1<F<0; its first-support root is the genuine ordinary value
593. Testing the support-boundary anchors by the reduction in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/certified_cuts|certified
cut argument]] finds no same-sign affine representation at any anchor.
Its integer offset-q clearing has

    F_cleared/12=-1035454189472026633079209872,

so clearing loses the strict size condition. No integer control is
excluded by a scale-invariant interpretation of this cut.

For the original unit word, setting its root to 31 follows the listed
prefix exactly to 53. But 3*53+1=160 has valuation 5, while the next
proposed exponent is 1. This is a genuine continuation failure beyond
the cut's last support, phase 34.

There is also a different class: y_37-y_1 has both incoming and
outgoing exponents one at each endpoint. Its modulus is 12 and its
value lies strictly between 6 and 7. Anchored at phase 37, its unique
zero is 12023442669499/1170495537221, which is nonintegral.
This cross-boundary pair rejects the same source. The large antichain
does not obstruct either repair or classify all possible weighted cuts.
