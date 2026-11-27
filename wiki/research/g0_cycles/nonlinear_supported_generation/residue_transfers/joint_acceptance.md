---
name: research/g0_cycles/nonlinear_supported_generation/residue_transfers/joint_acceptance
desc: "Literal decoder, a jointly repaired ordinary block and simultaneous donor paths with their exact endpoint correction."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# research/g0_cycles/nonlinear_supported_generation/residue_transfers/joint_acceptance

***

For a positive exponent word w, write K for its length, A for its sum,
and $C(w)$ for its affine carry. A joined rounded target must have carry

$$
C'=\frac{35C(w)+2^Aj'-3^Kj}{59}.
$$

The decoder repeatedly subtracts the leading odd power of 3 and divides
by the exact positive power of 2; its last residual is 1 and its remaining
exponent is positive. This is an exact literal-word test, not a formal
character test. The proof and ordinary endpoint propagation are in
[[theory/g0_cycles/nonlinear_supported_generation/L9097_rounded_block_minimum_descent/_index|L9097]].

At a U_b boundary, the canonical residues satisfy
$j'=2^{3-b}j$ modulo 59, with the even lift in 0,2,...,116.
For b=1,...,12 the 59-residue census gives accepted counts
2,4,8,11,10,8,6,5,5,3,2,1. The actual ordinary path beginning at 55
with word U1 rejects: its rounded endpoint pair is (33,97) and carry
775. The U4 path beginning at 16183 succeeds with residues (54,86),
target word (2,2,2,1,3,1), and carry 2983. Boundary integrality alone
therefore proves neither acceptance nor rejection.

For all two-tile words U_b U_c with b,c in 1,...,6 and all 59 canonical
residues, 147 of the 2124 cases decode. In 70 at least one individual
tile fails; 65 of those also pass a sufficient exact affine comparison
for every incoming n>=7. This comparison requires, for each internal
source state $\alpha n+\beta$, some target state $an+b$ with
$a\le\alpha$ and $7a+b<7\alpha+\beta$. It is a sufficient
uniform comparison, not a characterization of every possible decrease.

A specific repair has b=1,c=5 and residues 52,90,52. Both single-tile
decoders reject, while the joined target word is

$$
(1,2,1,1,1,2,1,1,1,2,5,2).
$$

The source begins at 265389623 and ends at 134505203; the target begins
at 157434523 and ends at 79791223. Both clocks are (12,20), every
state is ordinary positive and prime to 3, and all endpoints match the
rounded boundary rule. The evidence reconstructs all states. Support
containment is not claimed for this example.

The separately fixed paths of
[[theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths/_index|L9098]]
add donor payment without lowering the original path minimum: the extra
source ancestors are monotone. The 35-row example pays a homogeneous
six-row target and increases dictionary rank 35 to 40; the 46-row example
pays the nonzero-residue U4 target and increases rank 46 to 52. Every
individual target quadratic class escapes the respective whole source
span. The checker verifies this with pairwise coprime integer bases,
without assuming a factorization of large ancestors.

The rounded products differ by the paid endpoint ratio
$55329677/55311361$. Equal row and dyadic counts do not eliminate that
ratio. An open target with such a correction cannot be represented as
an already closed occupation. The next states 991 and 5129 introduce
unpaid primes, so neither retained path continues to an ordinary cycle
on its frozen support.

Inverse ancestors are valid donors on the fixed paths constructed here.
On a source already known to be cyclic, its cyclic predecessor is fixed.
Choosing a different inverse branch cannot enlarge the paid support of
that cycle. The cyclic donor-incidence theorem remains open.
