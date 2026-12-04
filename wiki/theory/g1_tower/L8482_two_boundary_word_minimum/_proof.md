---
name: theory/g1_tower/L8482_two_boundary_word_minimum/_proof
desc: Fixed interior words admit exact bank-unrestricted minimization with two paid boundary tolls.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8482_two_boundary_word_minimum/_proof

***

Composition of the interior edges gives
$$
2^B n=q^A m+sS,\qquad
S=\sum_i2^{K_0+\cdots+K_{i-1}}q^{D_{i+1}+\cdots+D_{\ell-1}}C_i.
$$
Because $q^A$ is invertible modulo $2^B$, all integer solutions are
$$
m=r+2^Bz,\qquad n=u+q^Az,\qquad z\in\mathbb Z.
$$
There is no bank cutoff in this parametrization.

The boundary tolls are affine functions of $z$ with opposite nonzero
slopes. Requiring $m,n,x,y>0$ gives a bounded interval, possibly empty.
All relevant residues are periodic modulo $2q$. Their product has
quadratic coefficient
$$
[ z^2 ]\,xy=-2^{k_0+B}q^{d_1+A}<0.
$$
Thus $xy$ is concave, and its minimum on each finite arithmetic
progression of admissible $z$ is at an endpoint. Multiplication by
the fixed positive interior toll product preserves the minimizer.

It remains to justify that endpoint integrality suffices for the whole
word. For a prefix with sums $A_j,B_j$ and composed toll $S_j$,
the full numerator modulo $2^{B_j}$ equals an odd complementary power
of $q$ times $q^{A_j}m+sS_j$. Full integrality therefore implies
divisibility of this prefix numerator by $2^{B_j}$. This proves every
intermediate bank integral.

For $s=1$, positivity propagates forward from $m>0$.
For $s=-1$, solve each edge backwards from $n>0$:
the predecessor is $(2^{K_i}m_{i+1}+C_i)/q^{D_i}>0$.
Every bank before the last one is odd by its outgoing equation;
the last bank is checked directly. Every arriving bank is prime to $q$
because its incoming equation reduces to a nonzero toll modulo $q$.
The endpoint unit tests complete the remaining cases. Hence these
conditions construct exactly the claimed integer cycles.

## Consequence and controls

The proof includes the negative sign and the natural-five domain modulo
$10$. It supplies no actual-orbit constraint.
In each of the twelve retained counterexamples to endpoint-tree
pruning, fixing the middle toll to its minimizing value and using this
parametrization recovers the full minimum. Three further cases use
three-edge interior words, one in each domain.

The optimization is complete only after fixing the word and boundary
exponents. Selecting an unbounded sequence of words with favorable
full toll products remains open.
