---
name: theory/g1_tower/L3979_guarded_image_value_rank/_proof
desc: Exact-zero rank controls the penultimate congruence-basis length, while an odd modular class supplies the integer-root guard.
tags: []
sources: []
created: 2026-10-28T23:44:50Z
updated: 2026-10-28T23:44:50Z
---

# theory/g1_tower/L3979_guarded_image_value_rank/_proof

***

[[theory/g1_tower/L3979_guarded_image_value_rank/_index|Claim and scope]].
Fix an integer basis of L and identify its coordinates with Z^r. Since
the basis and degree bound are fixed, its coordinate Euclidean norm and
the polynomial coefficient norm are comparable by fixed positive constants.
Write alpha_i for its basis values at xi. Evaluation on QL has rank s,
so its exact-zero integer kernel has rank r-s: every vector in the rational
kernel can be multiplied by a denominator to lie in the integer kernel.

## Sufficiency

Suppose s>=2. Put h=min_i v2(alpha_i), with the valuation of zero
understood as infinity. For V>=h the subgroup

    Gamma_V={z in Z^r: sum_i z_i alpha_i = 0 mod 2^V}

has index 2^(V-h). Indeed one alpha_i/2^h is a two-adic unit, so the
evaluation map modulo 2^(V-h) is onto. In particular every Gamma_V has
full rank and some vector with nonzero source value.

Choose a size-reduced basis b_1,...,b_r of Gamma_V with Gram--Schmidt
lengths l_i satisfying

    |mu_ij|<=1/2,       l_i^2 >= l_(i-1)^2/2.

For completeness, such a basis is obtained with Lovasz parameter 3/4:
subtract nearest-integer multiples of earlier vectors, and swap adjacent
vectors when the Lovasz inequality fails. The product of the Gram
determinants of all initial basis segments is a positive integer. Size
reductions leave it unchanged; each offending swap decreases it by a
factor less than 3/4. Thus the swaps terminate. The terminal inequalities
give the displayed length bound. This uses finite integer operations in
a fixed Euclidean space, not a shortest-vector oracle.

Since ||b_1||>=1, all l_i have positive lower bounds depending only on r.
Moreover l_(r-1) tends to infinity with V. If it stayed bounded on a
subsequence, the reduction inequalities would bound l_1,...,l_(r-1),
and size reduction would bound b_1,...,b_(r-1). An independent tuple
would recur infinitely often. Each of its evaluations would be divisible
by arbitrarily large powers of two, hence zero. This would give r-1
independent exact-zero vectors, contrary to r-s<=r-2.

The determinant formula now gives

    product_i l_i=2^(V-h),       l_r=o(2^V).

To see the second assertion, divide the product by l_(r-1) and the
positive fixed lower bounds for the other r-2 factors. The reduction
inequalities bound every earlier l_i by a fixed multiple of l_r;
size reduction then gives ||b_i||=o(2^V) for every i.

Let z_0 in Z^r represent a root-free coefficient class of L modulo three.
The coordinate matrix with rows b_i has determinant a power of two,
so it is invertible modulo three. A combination of the b_i with
coefficients in {-1,0,1} therefore represents z_0 modulo three. Its
coefficient norm is o(2^V), and it lies in Gamma_V. If its value is
zero, add three times a basis vector with nonzero value. The resulting
polynomial Q_V retains its modular guard and norm estimate and has

    Q_V(xi) != 0,       v2(Q_V(xi))>=V,
    v2(Q_V(xi))-log2||Q_V||_1 -> infinity.

Finally divide the gcd g of all coefficients. Saturation places the
primitive polynomial P_V back in L. The guard implies 3 does not divide
g, so primitive division preserves the root-free class up to a nonzero
scalar. Writing g=2^a b with b odd, its gain changes by log2 b>=0:

    v2(P_V(xi))-log2||P_V||_1
      =v2(Q_V(xi))-log2||Q_V||_1+log2 b.

This proves sufficiency. Since degree is bounded, the gain per positive
degree also tends to infinity; constant polynomials cannot furnish such
a sequence. Without saturation the existence assertion before primitive
division still holds, but the card does not assert primitive membership
in a nonsaturated lattice.

## Necessity

Rank zero gives no nonzero values. If s=1, choose a nonzero theta in Q_2
and coprime fixed integers c_i such that alpha_i=theta c_i. Such a choice
exists by clearing the rational ratios among the alpha_i. For coordinates
z_i of a polynomial P, its nonzero value is theta times the nonzero integer
n=sum c_i z_i. Norm equivalence gives |n|<=C||P||_1 for a fixed C. Thus

    v2(P(xi)) <= v2(theta)+log2|n|
              <= log2||P||_1+v2(theta)+log2 C.

The gain is bounded even without any root guard. This proves necessity.

## Scope, integrality and controls

The source xi in this theorem can be algebraic or transcendental; it is
not assumed to be a positive integer. For L=Z[X] of degree at most two,
the values have rank at least two exactly when xi is irrational. For
xi=sqrt(73) in Q_2 they have rank two rather than three. Its exact-zero
quadratic X^2-73 has roots modulo three, while the retained guarded
quadratics have nonzero values. This tests why full rank is unnecessary.

If xi=M is any integer, the value rank is one and the criterion supplies
no unbounded nonzero family. A finite congruence-lattice vector can
instead be an exact zero. In the complete original-source application,
the same M is used for every polynomial, and

    v2(P(M)) <= log2||P||_1+deg(P)log2 M

holds for M>=1 and P(M) nonzero. No sequence of independently chosen
finite parity realizers can replace that fixed M.

The actual 3x-1 period through 5 gives X-5 and the 5x+1 period through 1
gives 7(1-X); these source-zero directions are fully consistent with
rank one. The seed-seven form 9(s-7)/4096 retains its zero. The criterion
does not remove it or prove a hypothesis that those cycles fail to have.
