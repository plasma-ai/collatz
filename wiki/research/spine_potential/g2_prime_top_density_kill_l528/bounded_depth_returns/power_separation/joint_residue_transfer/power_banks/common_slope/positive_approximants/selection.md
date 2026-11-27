---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/selection
title: "Positive Padé selection: exact failures and surviving repair"
desc: "Anchored degree and automatic positivity fail on actual power words; changing degree or sacrificing one order repairs the exhibited cases without a uniform cost theorem."
tags: []
sources: []
created: 2026-10-28T07:20:00Z
updated: 2026-10-28T10:26:06Z
---

# Positive Padé selection: exact failures and surviving repair

***

The [[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_proof|positive-certificate inequality]]
needs R=A(x)/B(x)>=0 at x=128/243, along with paid reduced height
and denominator valuation. If B F-A vanishes modulo X^k, the
guaranteed precision is 7k-v_2(B(x)), not 7k alone. The following
failures concern proposed general suppliers for that inequality.
They do not refute the adaptive supplier in the [sketch](_index.md).

## Anchored degree is not automatic

For binary prefix 1001, any polynomials A,B of degree at most two
with B F-A=0 modulo X^4 must satisfy B(0)=0: the coefficient of
X^3 in the product is B(0). No coefficient bound repairs the
anchored condition at these degrees and order.

The extended code 1001011010110011 is a literal accepted macro
future at the ordinary power

    N=261030139826440130462109128529553670,
    z_0=7(3^N-1)/22,
    1 -> 23, 0 -> 32.

At that same source, degree three and order six allow

    A=1-X^2-3X^3, B=1-X^2-4X^3,
    A(128/243)/B(128/243)=4076139/1978987>0.

The smaller certificate fails and the larger one succeeds on
prefixes of one unchanged root. This proves no uniform degree bound.

## A unique approximant can be negative

For code 000101100, degree four, order nine and B(0)=1 force

    A=X^3-2X^4,
    B=1-2X-X^2+X^3+3X^4,
    A(128/243)/B(128/243)=-27262976/160919697<0.

Indeed the four equations at degrees five through eight are
b_2=-1, b_3=-1-b_1, b_4=1-b_1 and b_3=-b_2. They uniquely give
(b_1,b_2,b_3,b_4)=(-2,-1,1,3). This prefix occurs at the fixed
ordinary power N=408986155237754265140, so literal power
integrality does not guarantee the required sign.

Sacrificing one order repairs this example at the same source:

    A=X^3-3X^4,
    B=1-3X-X^2+2X^3+4X^4,
    B F-A=0 modulo X^8,
    R=295698432/897697007>0.

Here B(128/243) is a two-adic unit. The guaranteed precision is
56 bits and the reduced height is 897697007, giving a gain of
approximately 26.25835 bits. The original root easily pays that
finite gain; it is not a contradiction to the accepted prefix.

An exact coefficient search with coefficients in [-4,4] also
finds positive candidates for 01101001, 00110110,
0101101001101011 and 1011001110100101 at degrees two and three.
All evaluated denominator valuations are charged. These finite
tests support varying the order and degree; they do not establish
selection or a cost bound on arbitrary codes.

## The sign cone costs height

The residue -1 modulo 2^T has signed rational representative -1/1
of height one. For a positive representative p/q with q odd and
T>=2, p+q is a positive multiple of 2^T. Height at most 2^(T-1)
would force p=q=2^(T-1), contradicting odd q. Thus its minimum
positive height is 2^(T-1)+1, attained by

    p=2^(T-1)-1, q=2^(T-1)+1.

These are coprime and have the claimed residue. This example is
not claimed to be a binary macro history. It refutes importing
an unrestricted signed shortest-vector bound into a positive
cone without paying for the sign restriction.

## Exact remaining input

The finite repair uses surplus degrees or one fewer matched
coefficient to leave a solution space in which A(x) and B(x)
can have the same sign. A uniform estimate would have to bound
the cost of reaching that sign cone, not merely prove it nonempty.
Coefficient height, v_2(B(x)), reduced rational height and the
full original source must all remain charged.

[[theory/g2_divergence/L4784_positive_gain_rational_sign/_index|The positive-gain characterization]]
shows that demanding unbounded gain on every actual infinite
macro future is equivalent to absence of those futures. This
does not prohibit a code-sensitive construction, but the finite
repairs alone do not supply one. The
[first-boundary cap and two-place repair](source_lattice/_index.md)
also separate that infinite-future problem from finite boundary
exclusion. The count alternative needs actual future multiplicities;
the [scalar target count](scalar_limits.md) supplies neither input.
The [evidence](evidence/_index.md) reconstructs both actual power
words and checks the stated repairs exactly.
