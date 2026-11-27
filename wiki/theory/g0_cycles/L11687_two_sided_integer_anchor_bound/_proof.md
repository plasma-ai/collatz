---
name: theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_proof
desc: "Two-sided agreement with a distinct periodic anchor forces a fully priced integer separation."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g0_cycles/L11687_two_sided_integer_anchor_bound/_proof

***

The periodic rational anchor at the selected phase is rho=d*C_u/D_u.
Subtract its affine recurrence from the source recurrence. Along the
matching future,

    2^f(D_u*x_(j+q)-d*C_(u,q))=m^q M.

The bracket is integral. Since gcd(2,m)=1, 2^f divides M. Matching
p letters into the past similarly gives 2^e M=m^p M' for an integer
M', so m^p divides M. These two divisors are coprime.

If M=0, the source equals an anchor phase. All anchor phases then
are integers: forward transport gives only powers of two in their
denominators, while rotated anchor reconstruction gives denominators
dividing the odd D_u. Their integer values are odd, since d, the
rotated carries and D_u are odd. Consequently each displayed positive
exponent is its literal valuation. The source and anchor have identical
future states and itineraries. Primitivity makes their words conjugate,
contrary to the hypothesis. Thus M is a nonzero integer and

    2^f*m^p <= |M| <= |D_u|*|x_j|+|d*C_u|.

This is the use of ordinary integrality. For normalized native points
X_j/d, the corresponding spacing is divided by d. The native forcing
cannot be dropped.

For a positive ordinary 3x+1 cycle, multiplication of its rows gives

    Lambda=sum_i log(1+1/(3x_i)) <= K/(3 min x).

A forward segment multiplies its initial value by 3^t/2^e and a
subproduct of the factors 1+1/(3x_i). The latter is at most exp(Lambda).
The base-two logarithm of the pure clock ratio is a difference of the
prefix heights i log2(3)-P_i; a wrapped segment subtracts Lambda/log 2.
It is therefore at most Delta. Combining the two bounds proves the
stated maximum estimate, and hence the anchored necessary condition

    2^f*3^p <= |C_u|+|D_u|*K*2^Delta*exp(Lambda)/(3Lambda).

The anchor term |C_u| stays explicit; it is not a uniform constant.

## Exact prescribed-word application

The mechanical paired word specified by
[[theory/g0_cycles/L11678_isolated_defect_full_divisor_exclusion/_index|the prescribed source construction]] has original primitive
counts (K,A)=(31202,49454). At phase 13828 take its next 1693 letters
as u. Direct reconstruction gives q=1767, f=2801 and p=6034. The
anchor divisor has 2682 bits and B=2^f*3^p-|C_u|>0 has 12365 bits.
For h_i=K P_i-Ai, exact integer checks give range(h)<9K and
2^A<2*3^K. Thus Delta+Lambda/log 2<11. Also
Lambda=log(2^A/3^K)>=D/2^A. The maximum estimate implies

    x_j < K*2^(A+11)/(3D),

whereas exact integer comparison gives

    3D*B > |D_u|*K*2^(A+11).

This contradicts the local anchor bound for an ordinary source. The
whole D, wrapper and altered clocks enter the literal reconstructed
word. No logarithmic lower-bound theorem or unrelated-family height
estimate is used. This is one specified-word exclusion, not coverage
of all ordinary sources.

## Sign, clock, and coverage limits

The local integer bound holds with signs as written. The positive
height estimate does not extend to negative cycles merely by absolute
values. The fixed point -1 of 3x+1 has K=1 and |Lambda|=log(3/2)>1/3,
so 1/(3|Lambda|)<1. For positive 3x-1, with L=-Lambda>0, the valid
bound is min x <= (1+K/L)/3, from
-log(1-1/(3x))<=1/(3x-1).

One altered block containing u consecutive exponent-two letters has
prefix-height change u(2-log2(3))>2u/5. Defect count alone therefore
does not bound Delta. The
[[research/g0_cycles/nonaffine_words/phase_certificates/limits|endpoint-inclusive oscillation estimate]] pays actual inserted and replaced clocks. It leaves open whether an
arbitrary source has a sufficiently long inexpensive anchor. Failed
searches of selected anchors do not certify the absence of all anchors
up to a stated period.
