---
name: theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent/_proof
desc: "Proof and exact scope of L9097."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent/_proof

***

For a positive exponent word $w=(a_0,\ldots,a_{K-1})$, put

$$
A=\sum_i a_i,\quad
C(w)=\sum_{i=0}^{K-1}3^{K-1-i}2^{a_0+\cdots+a_{i-1}},\quad
D(w)=2^A-3^K.
$$

The corresponding affine map is $F_w(n)=(3^Kn+C(w))/2^A$.
For concatenation, $C(uv)=3^{|v|}C(u)+2^{\sum u}C(v)$.
More generally, suppose each source block v has a positive-exponent
same-clock target v' satisfying
$C(v')=\lambda C(v)+\mu D(v)$, for fixed rational coefficients.
The affine map $H(n)=\lambda n+\mu$ intertwines the block maps,
and the carry and conductor concatenation identities preserve this relation.
At a positive ordinary cyclic source every target boundary is both
$H(n)$ and the corresponding rotated target carry divided by the full D.
Its reduced denominator therefore divides both D and a common denominator
q of the two coefficients. If gcd(q,D)=1, every boundary is integral.
Since the target carries and D are positive odd integers, those integral
boundaries are positive odd. The intermediate-state argument below then
makes the whole target ordinary. If q and D share a prime, the actual
boundary valuation is required; coprimality is sufficient, not necessary.
This lemma supplies normalization conditional on a decoded cyclic cover,
not the cover itself or support of its new numerators.

Direct expansion gives

$$
C(U_b)=1121=19\cdot59,\qquad C(V_b)=665=19\cdot35.
$$

Hence $F_{V_b}(35n/59)=35F_{U_b}(n)/59$, and concatenation
preserves that equality. All full source carries at U-boundaries are
multiples of 59. At an ordinary cyclic boundary $n=C/D$, the condition
$59\mid n$ is exactly $v_{59}(C)\ge v_{59}(D)+1$. If $59\nmid D$
it is automatic. Once true at one boundary, the block equation propagates
it to all boundaries.

For $r$ tiles, $K=6r$ and $A=7r+\sum b_i$. Since 2 has order 58
modulo 59 and $3^6=2^{10}$ modulo 59, the shared case is exactly
$\sum b_i\equiv3r\pmod {58}$. The order assertion is checked by
$2^{58}=1$, $2^{29}\ne1$ and $2^2\ne1$ modulo 59.

An integral positive odd pair $y,y'$ satisfying
$2^A y'=3^K y+C(t)$ for a positive exponent word $t$ produces an
ordinary path with precisely those exponents. To see integrality at an
intermediate prefix, reduce the whole equation modulo its dyadic power
and use the concatenation identity. To see oddness, work backwards from
the final odd state: each integral predecessor has the form
$(2^a z-1)/3$ and is odd. Positivity follows by forward recurrence
from the positive initial state. Thus every decoded block is literal;
matching boundary values join blocks without an occupation assumption.
All rows are used with nonnegative integer multiplicity.

The six internal U-states at incoming $n$ are

$$
n,\quad\frac{3n+1}{2},\quad\frac{9n+5}{4},\quad
\frac{27n+19}{32},\quad\frac{81n+89}{64},\quad
\frac{243n+331}{128}.
$$

Each coefficient exceeds $35/59$ and each constant is nonnegative.
Therefore the homogeneous target boundary is below every state in its
tile. Apply this comparison at the tile containing a source global minimum.
This proves global minimum descent, not just a boundary decrease.

For rounding, the even residue $j(n)$ makes
$R(n)=(35n+j(n))/59$ the least odd integer at least $35n/59$.
At a block with actual endpoints $n,n'$ its required target carry is

$$
2^A R(n')-3^K R(n)
=\frac{35C(w)+2^A j(n')-3^K j(n)}{59}.
$$

If this integer decodes, the preceding integrality argument supplies
all literal target rows and the required endpoint. The target need not
be the homogeneous V-word. The shared-59 issue has been replaced by
literal decoding, not silently assumed away.

For one U-tile and $n\ge7$, the potentially smallest comparison satisfies

$$
\frac{27n+19}{32}-\frac{35n+116}{59}
=\frac{473n-2591}{1888}>0.
$$

The other internal source states are at least $n$, and
$(35n+116)/59<n$. A nontrivial positive cycle avoids 1,3,5 because
their explicit trajectories reach 1. Its minimum is therefore at least 7.
For joined blocks a comparison with every internal source state is an
explicit hypothesis; no one-tile bound is extended through an arbitrary
joined word without checking it.

Finally, multiplying the original cyclic equations gives
$2^A=\prod_i(3+1/n_i)<4^K$. The target has the same total K,A.
If it were the fixed cycle 1 presented repeatedly, it would have A=2K,
a contradiction. Thus the constructed target is nontrivial. The same
argument applies to the homogeneous and rounded covers.

The hypotheses are substantive. The ordinary U1 path
$(55,83,125,47,71,107,161)$ rounds its boundaries to 33 and 97,
but its required carry 775 does not decode at clock (6,8).
At offset 5 the cyclic U3 presentation has source $(19,31,49)$
repeated, but the homogeneous boundary $665/59$ is not integral.
At offset 1319, U4 folds integrally from
$(1121,2341,4171,1729,3253,5539)$ to
$(665,1657,3145,5377,8725,13747)$, introducing the unpaid prime 5.
These controls separate coverage, normalization, decoding and support.
