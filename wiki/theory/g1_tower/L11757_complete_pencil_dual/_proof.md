---
name: theory/g1_tower/L11757_complete_pencil_dual/_proof
desc: "The full contact pencil has a unit resultant, two essential dual endpoints and an exact weighted transference formulation."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# theory/g1_tower/L11757_complete_pencil_dual/_proof

***

## Half-cross coordinates and the full pencil

For contacts of grade<T, reduce the contact equation modulo 2 and
multiply by 1-X. Since G=(1-X^T)/(1-X) modulo 2, the degree bound yields
Q=(1-X)R modulo 2. The cross of any two such contacts is consequently
even coefficientwise. This proves N_b=2L_b, with the reconstruction in
the statement. At b=1 the chosen Z-basis gives L_1=dZ^2.

L11755's block recursion implies L_b=sum_(i=0)^(b-2) X^i L_2.
The cyclic hypothesis on L_2 therefore gives exactly

    L_b=dZ^(2b)+{p g:deg p<=b-2}.                    (PC)

The displayed d-coordinate vectors include both endpoints. This is an
equality of full integer lattices; the cyclic and recursion hypotheses
are explicit antecedents, not cofinal conclusions.

## Unit resultant from polynomial division

The full coordinate module has primitive-polynomial saturation: if P
is a primitive integer polynomial and P v reconstructs to an integer
pair, then v reconstructs to an integer pair. Indeed its rational pair
already satisfies the contact equation, and Gauss's lemma applied to
each component removes P without adding a scalar denominator.

Suppose det H vanishes modulo a prime p dividing d. The reduction of g
is nonzero, since g has order d modulo dZ^4. Its two columns are then
proportional, so g modulo p is a nonzero constant vector times a scalar
polynomial of degree at most one. Normalize a nonzero scalar coefficient
to1, and lift this scalar polynomial primitively to Z[X]. Multiplying
by d/p and adjusting d-multiples gives either a constant vector in L_1
not divisible by d, or that primitive polynomial times such a vector
in L_2. Division in the latter case gives the same contradiction to
L_1=dZ^2. Thus det H is prime to d, including its prime-two factor.

H^(-1) sends p g to(p,Xp) modulo d. This proves injectivity of the b-1
code parameters and |L_b/dZ^(2b)|=d^(b-1), hence det L_b=d^(b+1).

## Both dual boundaries

Pairing with every shift of g gives exactly the recurrence in the
statement. The invertible change

    a_i=m_0 f_i+n_0 j_i,    z_i=m_1 f_i+n_1 j_i

turns it into a_i+z_(i+1)=0. There are b-1 interior parameters and TWO
free endpoints, z_0 and a_(b-1). The displayed reversed pencil gives
one interior parameter at a time (multiplied by the unit det H), and
the displayed endpoints give the two boundary parameters. The code is
free of rank b+1 over Z/d. This proves the generator list, determinant
and dual identities, including the factor 2 for N_b. Keeping only the
interior parameters leaves index d^2.

## Transference and the precise hard estimate

For any Euclidean rank-s lattice L,

    1<=lambda_s(L)lambda_1(L^*)<=s^(s/2).           (TR)

For the lower bound, a nonzero dual vector pairs nontrivially with some
member of every full independent family. The pairing is an integer.
For the upper bound choose independent v_i with ||v_i||<=lambda_i(L).
The functional x -> det(v_1,...,v_(s-1),x)/covol(L) belongs to L^* and
has norm at most product_(i<s)lambda_i/covol(L). Minkowski's second
theorem gives product_i lambda_i<=2^s covol(L)/vol(B_s).
The cube [-1/sqrt(s),1/sqrt(s)]^s lies inside B_s, proving(TR).
No basis claim about the v_i is needed.

Now det(L_b^(t))=t^b d^(b+1), and its dual is D_b^(1/t)/d.
The factor 2 between N_b and L_b cancels in normalized minima.
Substitution in(TR) gives the claimed equivalence. Since s=O(k),
log2(s^(s/2))=O(k log k)=o(kT).

## Scope of the arithmetic problem

These structural properties alone cannot imply balance. For g=(1,X)
and any d>1, PC and a unit resultant hold, but lambda_(2b)(L_b)=d:
the second component's constant coefficient is always divisible by d,
and some vector in every full independent family must have that
coefficient nonzero. The shifts and d-coordinate vectors give the reverse
bound. The normalized logarithmic skew is((b-1)/(2b))log2 d.
This is a countermodel to a code-only inference, not a trace counterexample.

Complete character orthogonality gives d^(b-1) on the displayed dual
recurrence and zero off it. It identifies the set whose short points
must be excluded; it does not provide cancellation on that set.
