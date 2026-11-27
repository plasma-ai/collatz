---
name: theory/g1_tower/L12400_translated_reset_obligations/_proof
desc: Unrolling the forced recurrence gives both reset prices; complete exact coefficients certify the three finite failures.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12400_translated_reset_obligations/_proof

***

## Original source and consumers

Use the literal word whose ith stage is O^(4i+8) E (OE)^(i-1), followed
by OE if epsilon_i=0 and EO if epsilon_i=1. Its complete original
source has coefficient c_j=2^E(2^e-1) at an even block of length e
after j odd steps and E earlier even steps. Put F(z)=sum c_j z^j and
C_epsilon=-F(2/3) in Q_2. The terms converge two-adically.
[[theory/g1_tower/L12399_shallow_clock_polynomial_exclusion/_index|L12399 proves the arbitrary-swap formal H1 property and the original-state normalization]].
Every finite prefix has its own ordinary parity realizer; no claim identifies
one such integer with this infinite formal source.

Let q=243/64, alpha1=512/6561 and alpha2=128/2187. In the original C,

    v_0=2C,
    v_n=q^n v_(n-1)+(4+epsilon_n/2)alpha1^n-3alpha2^n,
    v_n=2^13(2^13/3^8)^n z_(n+1).

Here z_i=(x_i+1)/2^(4i+8) at the scheduled deep start. Unrolling gives

    C_epsilon=C_0-(1/4)sum_(k>=1) epsilon_k alpha1^k q^(-k(k+1)/2).

The kth added summand has binary order 3k^2+12k-2, so this identity
and every tail used below converge. For power-of-two forcing and M a
power of two, put

    c_M=(1/4)sum_(k<=M) epsilon_k alpha1^k q^(-k(k+1)/2),
    t_M=(1/4)sum_(k>M) epsilon_k alpha1^k q^(-k(k+1)/2).

There are no new resets for M<n<2M. The homogeneous multiplier of
the recurrence therefore proves, including n=M,

    v_n^epsilon(C)=v_n^0(C+c_M),   M<=n<2M,
    C_epsilon+c_M=C_0-t_M.

The last nonzero summand of c_M has strictly least ternary valuation,
-8M-5M(M+1)/2. The first summand of t_M is at k=2M and has strictly
least binary valuation 12M^2+24M-2. Later powers of two have larger
binary orders. This proves both stated exact valuations.

For D_(a,h)(C)=det(v_(a+i+j)(C)), all entries in the clean window
translate together. Row/column scalars converting v to z disappear
under COMPLETE primitive coefficient normalization. Thus the same
primitive polynomial is obtained from the translated base determinant
or from the full perturbed original recurrence.

For any rational polynomial P and its primitive integer normalization W,

    v2(W(alpha))-log2||W||_1
      =v2(P(alpha))-log2||P||_1+sum_(p odd)nu_p(P)log2 p.

This follows by writing P=sW and applying the product formula to s.
Binary clearing cancels; every odd denominator and coefficient divisor
remains payable. At one ordinary positive integer C and W(C)!=0,

    v2(W(C))-log2||W||_1 <= deg(W) log2 C.

For C=a/b, b odd, multiplying by b^deg(W) gives the corresponding
ceiling deg(W) log2 max(|a|,|b|). Nonvanishing precedes this consumer.

## Exact finite losses

For a primitive integer polynomial W, its bit margin means
v2(W(C_epsilon))-bit_length(||W||_1). It is the conservative integer
version of the logarithmic margin used by the consumer.

Let W0 be the primitive base polynomial at a=M,h=M/2. Taylor's exact
formula at C_0 gives sufficient strict stability inequalities

    v2(W0^(k)(C_0)/k!)+k v2(t_M)-v2(W0(C_0))>0,
    1<=k<=h.

The complete exact calculations give:

| M,h | Minimum Taylor margin | Consuming k | nu3(W0(C+c_M)) | Consuming original power | Primitive bit margin |
|---|---:|---:|---:|---:|---:|
| 8,4 | 29 | 1 | -56 | 1 | -148 |
| 16,8 | -263 | 1 | -356 | 2 | -996 |
| 32,16 | -2636 | 2 | -2299 | 4 | -6061 |

The full lists of Taylor margins are

    29,280,746,1372;
    -263,-68,598,1660,3129,4932,7078,9496;
    -1783,-2636,-2506,-1508,409,3132,6710,11032,
      16145,21940,28462,35604,43409,51772,60734,70192.

The negative minima are unique. Hence these are actual value losses,
not just failures of sufficient conditions. For M=32, the k=2 term
has order 109928+2*13054=136036, below the base order 138672.

Every coefficient of the translated polynomial is computed. Its constant
coefficient attains the complete ternary minimum, by a unique term:

    188-244=-56,
    1260-2*808=-356,
    9285-4*2896=-2299.

The full rational content has no factor outside two and three in these
three windows. The retained checker clears all coefficient denominators,
takes the entire integer gcd, and compares the resulting primitive
polynomial with a determinant independently rebuilt from the perturbed
recurrence. Every binary value and derivative is certified nonzero
modulo 2^200000, strictly below that precision. Determinant interpolation
is checked at an unused evaluation point. These computations constitute
the exact finite witnesses; the general translation proof is above.

An h-square contiguous clean window obeys a>=M and a+2h-2<2M.
Consequently a/h>=2-1/h. Requiring a/h<=2-eta for fixed eta>0 cannot
give unbounded clean degrees. This excludes that additional proposed
window condition only. Arbitrary adaptive degrees, noncontiguous choices,
and complete original-source polynomial suppliers remain open.

## Verification and scope

Author-recorded proof and executable exact finite arithmetic. The
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/evidence/_index|shared evidence owner]] retains all exact inputs and replays every displayed finite clause.
No independent review is claimed. The signed and quinary roots are not
removed, and the fixed-clock cubic allowance is not generalized to
multiplier five. The proof makes no assertion that a formal H1 source
is one ordinary positive integer.
