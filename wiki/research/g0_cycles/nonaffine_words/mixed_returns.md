---
name: research/g0_cycles/nonaffine_words/mixed_returns
desc: "Literal terminal-three repairs, an introduced-prime countermodel, and mixed-return state failures."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# research/g0_cycles/nonaffine_words/mixed_returns

Put U_r=(1,2)^r(1,1,3). The
[[theory/g0_cycles/L2783_terminal_three_block_descent/_index|denominator-six dictionaries handle every r>=1]],
including arbitrary switching among these returns. The main missing
case is not an upper bound on r; it is admitting U_0 together with
expanding returns in one literal, positive, decreasing construction.
Every claim below is at author standing.

## Why an introduced prime matters

For terminal (1,1,k), keeping the analogous target terminal k-1 gives
the common affine coefficients

\[
 \lambda_k=\frac{11\,2^k-57}{15\,2^k-87},\qquad
 \mu_k=\frac{34}{15\,2^k-87}.
\]

The k=4 map is (7x+2)/9. At k=3 it becomes (31x+34)/33, with an
extra denominator prime 11. Integrality at that prime does not supply
the needed residue. The primitive word U_1^55 U_2^24 has counts
(443,704), gcd(c,D)=11^3 and unit-forcing rational minimum strictly
between 36 and 37. Its reduced denominator q is 10 modulo 11, and its
boundary value is 10 modulo 11. The map requires 6 modulo 11 instead,
and its output denominator is exactly 11q. This is a rational
countermodel, not an ordinary integer cycle; scaling by q makes its
whole source an actual integer 3x+q orbit. It disproves the proposed
local-prime implication even with a large positive minimum.

The all-target-word repair finds (5x-13)/6 and (170x+191)/243, whose
uniform formulas are proved in L2783. On the same rational source,
the first map keeps q and changes the minimum floor from 36 to 28.
Thus the normalizer failure does not close the terminal-three route.

## The zero return and contextual padding

The first repaired map assigns U_0 the required carry 5, below the
minimum possible carry 19 at counts (3,5). The whole U_1 U_0 return
also fails its literal carry decoder. The second map fails numerator
integrality there. No argument allows deleting U_0 from an ordinary source.

The alternative J(x)=(23x+80)/27 accepts U_0,U_1,U_2, with targets
(1,3,1), (1,1,2,2,2), and (1,1,2,1,1,1,4). It is positive and lowers
a boundary above 20. For r=3,4,5,6 it accepts U_r U_0^4; appending
the target of U_0 then proves every larger padding depth works.
However,
[[theory/g0_cycles/L2784_contextual_padding_clock_obstruction/_index|L2784 rules out every padding depth at r=7 and r=9]].
The first misses the target cycle; the second reaches it with the wrong
pair of clocks. Padding is therefore not a uniform completion mechanism.

## Exact varying-state tests

Let H_b(x)=(5x+b)/6. For a source return with counts (K,A,c_U) and a
literal target carry c_V, the exact row is

\[
 2^A b_{next}=3^K b+6c_V-5c_U.
\]

Odd b in [-181,37] guarantee 0<H_b(x)<x at every x>=39. This finite
graph has 110 candidate states. For U_0,U_1,U_2,U_3,U_7,U_9 its edge
counts are respectively 20,17,12,4,4,4. It has no closing path on
U_0 U_1 U_2, U_3 U_0^2, U_7 U_0^4, or U_9 U_0^6.

Removing the constant bound does not repair these controls. At each
actual rational boundary x, exhaust every odd integer b in the complete
finite interval -5x<b<x. This is the entire positive, pointwise
contracting family at slope 5/6, not a chosen search radius. All four
sources still fail to close. The stronger controls have exact minima

\[
 \min(U_7 U_0^4)=\frac{345744931386335}{1738366812781}>198,
\]

\[
 \min(U_9 U_0^6)=\frac{2312026548587104261}{50830078673491967}>45.
\]

Their counts are (29,46) and (39,62), both coprime and therefore primitive.
The failure is not explained by a small minimum. Both remain rational
controls; none of these tests disproves an ordinary-specific selector.

A whole-word relaxation allows intermediate boundaries to increase.
Anchor at the actual source minimum x and, at each slope p/q in

    1/2, 2/3, 3/4, 5/6, 5/9, 7/9, 8/9, 23/27, 170/243,

exhaust every integer b with 0<(p*x+b)/q<x. The forced target carry is
(p*c_U+b*D)/q. Its exact decoder yields no output on U_3 U_0^2 or the
two stronger controls. U_0 U_1 U_2 is repaired by p/q=23/27 and b=80.
These are complete finite interval tests at the displayed slopes only;
they do not rule out other slopes or rational offsets.

The decoder itself is exact: c_w=3^(K-1)+2^e0*c_tail with c_tail odd.
For K>1, e0 must be v2(c_w-3^(K-1)); its positivity and the remaining
count budget are checked, then the rule recurses. The last carry must
be 1 and the last exponent is the remaining dyadic count. Thus each
triple (K,A,c) has at most one positive-word preimage, which is found or
rejected without a desired target or orbit lookup.

The [[research/g0_cycles/nonaffine_words/evidence/_index|retained executable tests]]
reconstruct the rational sources, exact state intervals, and all required
target words. Their role is to reject these proposed sufficient conditions.
The still-open repair must use ordinary integer closure to force an
admissible state path, or exclude an ordinary source where all paths fail.
Merely substituting large values, local prime integrality or an unbounded
zero tail for that input is contradicted here.
