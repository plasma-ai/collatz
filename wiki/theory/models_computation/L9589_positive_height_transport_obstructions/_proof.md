---
name: theory/models_computation/L9589_positive_height_transport_obstructions/_proof
title: "Proof of L9589"
desc: "A residue-zero parity argument excludes nontrivial scalar-free products; complete bounded graphs and unique negative quotient coordinates exclude all positive multipliers on two exact sources."
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# Proof of L9589

## Multiplication without scalar division

First reduce F modulo x^k-2, then expand each positive coefficient in
binary and replace its binary powers 2^a by x^(ak). The resulting
monomial exponents are distinct. This preserves its value modulo x^k-2. Factor out
the least monomial; multiplication or division by that monomial permutes
coordinates with power-of-two weights, preserving the power-vector
property. The normalized multiplier contains 1.

If another binary monomial remains, its product with H contributes a
positive even integer to residue zero: H has one term in every residue,
and the total exponent for this contribution is a positive multiple of
k. The constant term of the product contributes 1. Hence residue zero
is an odd integer greater than 1, which cannot be a power of two. Only
one binary monomial can remain, proving the first assertion. The zero
multiplier cannot satisfy the positive-power premise. This argument
does not forbid division by an odd scalar or a torsion coordinate.

## Reduction of the complete positive cone to finite targets

Use the algebra and basis in
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]].
Every positive Laurent monomial reduces to a positive scalar times a
basis element. Consequently every finite nonnegative rational Laurent
polynomial has nonnegative reduced coordinates. This includes arbitrary
degrees and scalar divisions, not just a bounded list of monomials.

For a fixed native source of maximum M, all smaller native cycles are
cycles of the finite deterministic graph on 1<=n<M. Enumerate this
graph by following each unvisited vertex until it exits the interval,
enters an already processed path, or repeats within the current path.
Only the last case contributes a new cycle. Mark all traversed vertices.
Every vertex is processed, so this procedure is exhaustive. Each
discovered cycle is rotated to its minimum; actual native edges, every
phase, its least period and odd count are checked.

A candidate of displayed type (p,k) must have a primitive type (P,K)
with P dividing p and pK=kP. Repeating each compatible primitive word
therefore exhausts all possible output cycles, up to rotation.

Multiplication by the source height vector C is a linear operator. On
the two specified sources its exact determinants are respectively

    55857397656440329,   -155575.

They are nonzero. Hence every fixed target C' has a unique multiplier
P in the algebra with PC=C'. The evidence solves this rational linear
system exactly and checks its residual.

For offset 13, the complete compatible target list consists of seven
cycles of primitive type (8,5), with minima in increasing-maximum order

    319, 283, 251, 287, 227, 259, 211.

For offset 10289, there are exactly 24 compatible target cycles, all of
primitive type (17,10), with minima in increasing-maximum order

    28811,21259,23431,23831,26887,25355,14591,19063,
    21239,20587,22135,25991,24715,20359,26747,22123,
    23159,22283,24695,16535,17911,16895,18935,14143.

Every unique reduced multiplier has a negative coefficient. A change of
target phase or common height origin multiplies the quotient by a
positive monomial permutation, so cannot remove this negative sign.
The finite target list and exact negative coefficients thus exclude
every nonnegative multiplier, not just the ones tried by a search.

For the offset-13 calculation one can also reduce through the torsion
trace. Its coefficients in Q[x]/(x^5-2) are (7,13,10,7,13). Each
target is y-invariant, and invertibility of the source forces its
quotient to be y-invariant too. The seven reduced quotients by this
trace are all signed. The evidence uses the full-dimensional matrices,
so no primitive-factor replacement of D is needed for the conclusion.

The exact inputs and full bounded-graph procedure are retained with the
linked evidence. There is no unit-offset counterexample here. Signed
quotients do reach smaller native targets, and their separate cap and
native phase checks are retained in the research certificates.
